"""Transpilador VBA -> Python para o código das planilhas do Haug.

Cobre o subconjunto usado no CD do livro: Function/Sub, Dim/ReDim/Const,
If/ElseIf/Else (bloco e linha), For/Next, While/Wend, Do While/Loop,
Select Case, Exit Function/For. Gera um módulo Python por projeto VBA
(planilha), preservando a semântica que afeta números: precedência e
associatividade de ^, arredondamento bancário em Integer/Long, Option
Base, Option Compare Text e retorno pelo nome da função.

Uso: python vba2py.py arquivo.vb saida.py
"""
from __future__ import annotations

import keyword
import re
import sys
from dataclasses import dataclass, field

# ------------------------------------------------------------------ léxico
TOKEN_RE = re.compile(
    r"""
    (?P<ws>[ \t]+)
  | (?P<str>"(?:[^"]|"")*")
  | (?P<num>&H[0-9A-Fa-f]+&?|(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?[#!&%@]?)
  | (?P<id>[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*[$%&#!]?)
  | (?P<op><=|>=|<>|:=|[-+*/\\^&=<>(),:.])
    """,
    re.X,
)

KEYWORD_OPS = {"and", "or", "not", "mod", "xor", "is", "to", "step", "then", "else"}


@dataclass
class Tok:
    kind: str
    val: str


def tokenize(s: str) -> list[Tok]:
    out = []
    i = 0
    while i < len(s):
        m = TOKEN_RE.match(s, i)
        if not m:
            raise SyntaxError(f"caractere inesperado {s[i]!r} em: {s}")
        i = m.end()
        k = m.lastgroup
        v = m.group()
        if k == "ws":
            continue
        if k == "id":
            v = v.rstrip("$%&#!")
            if v.lower() in KEYWORD_OPS:
                k = "kw"
        out.append(Tok(k, v))
    return out


# ----------------------------------------------------------- pré-processo
def strip_comment(line: str) -> str:
    out = []
    in_str = False
    for i, ch in enumerate(line):
        if ch == '"':
            in_str = not in_str
        if ch == "'" and not in_str:
            break
        out.append(ch)
    s = "".join(out).rstrip()
    if re.match(r"^\s*Rem\b", s, re.I):
        return ""
    return s


def split_colons(line: str) -> list[str]:
    parts, cur, in_str = [], [], False
    for ch in line:
        if ch == '"':
            in_str = not in_str
        if ch == ":" and not in_str:
            parts.append("".join(cur))
            cur = []
            continue
        cur.append(ch)
    parts.append("".join(cur))
    # ":=" (argumento nomeado) não deve separar instruções
    merged = []
    for p in parts:
        if merged and p.startswith("="):
            merged[-1] += ":" + p
        else:
            merged.append(p)
    return [p.strip() for p in merged if p.strip()]


def logical_lines(text: str) -> list[str]:
    raw = text.replace("\r", "").split("\n")
    lines, buf = [], ""
    for ln in raw:
        ln = strip_comment(ln)
        if ln.endswith(" _") or ln == "_":
            buf += ln[:-1] + " "
            continue
        buf += ln
        if buf.strip():
            lines.append(buf.strip())
        buf = ""
    if buf.strip():
        lines.append(buf.strip())
    return lines


# ------------------------------------------------------------ expressões
@dataclass
class Node:
    kind: str  # num str id call bin un paren
    val: object = None
    args: list = field(default_factory=list)


BIN_PREC = {
    "imp": 1, "eqv": 1, "xor": 2, "or": 3, "and": 4,
    "=": 6, "<>": 6, "<": 6, ">": 6, "<=": 6, ">=": 6, "is": 6,
    "&": 7, "+": 8, "-": 8, "mod": 9, "\\": 10, "*": 11, "/": 11, "^": 13,
}
NOT_PREC = 5
NEG_PREC = 12


class ExprParser:
    def __init__(self, toks: list[Tok]):
        self.t = toks
        self.i = 0

    def peek(self, k=0):
        j = self.i + k
        return self.t[j] if j < len(self.t) else None

    def take(self):
        tk = self.t[self.i]
        self.i += 1
        return tk

    def at_end(self):
        return self.i >= len(self.t)

    def parse(self, min_prec=0) -> Node:
        tk = self.peek()
        if tk is None:
            raise SyntaxError("expressão vazia")
        if tk.kind == "kw" and tk.val.lower() == "not":
            self.take()
            left = Node("un", "not", [self.parse(NOT_PREC)])
        elif tk.kind == "op" and tk.val in "-+":
            self.take()
            left = Node("un", tk.val, [self.parse(NEG_PREC)])
        else:
            left = self.primary()
        while True:
            tk = self.peek()
            if tk is None:
                break
            op = tk.val.lower() if tk.kind in ("op", "kw") else None
            if op not in BIN_PREC:
                break
            p = BIN_PREC[op]
            if p < min_prec:
                break
            self.take()
            # todos os binários do VBA são associativos à esquerda (inclusive ^)
            right = self.parse(p + 1)
            left = Node("bin", op, [left, right])
        return left

    def primary(self) -> Node:
        tk = self.take()
        if tk.kind == "num":
            return Node("num", tk.val)
        if tk.kind == "str":
            return Node("str", tk.val[1:-1].replace('""', '"'))
        if tk.kind == "op" and tk.val == "(":
            e = self.parse()
            self._expect(")")
            return Node("paren", None, [e])
        if tk.kind == "id":
            node = Node("id", tk.val)
            while self.peek() is not None and self.peek().kind == "op" and self.peek().val == "(":
                self.take()
                args = []
                if not (self.peek().kind == "op" and self.peek().val == ")"):
                    while True:
                        if self.peek().kind == "op" and self.peek().val == ",":
                            args.append(None)  # argumento omitido
                        else:
                            # argumento nomeado  nome:=valor
                            if self.peek(1) is not None and self.peek(1).val == ":=":
                                name = self.take().val
                                self.take()
                                args.append(("named", name, self.parse()))
                            else:
                                args.append(self.parse())
                        if self.peek().kind == "op" and self.peek().val == ",":
                            self.take()
                            continue
                        break
                self._expect(")")
                node = Node("call", node, args)
            return node
        raise SyntaxError(f"token inesperado {tk}")

    def _expect(self, v):
        tk = self.take()
        if tk.val != v:
            raise SyntaxError(f"esperava {v!r}, veio {tk.val!r}")


def parse_expr(s_or_toks) -> Node:
    toks = tokenize(s_or_toks) if isinstance(s_or_toks, str) else s_or_toks
    p = ExprParser(toks)
    n = p.parse()
    if not p.at_end():
        raise SyntaxError(f"sobrou {[t.val for t in p.t[p.i:]]} em {' '.join(t.val for t in toks)}")
    return n


# --------------------------------------------------------- tabela símbolos
BUILTINS = {
    n.lower(): n
    for n in [
        "Log", "Exp", "Sqr", "Abs", "Sgn", "Atn", "Sin", "Cos", "Tan", "Int", "Fix",
        "CDbl", "CInt", "CLng", "CStr", "Val", "Round", "UCase", "LCase", "Len",
        "Left", "Right", "Mid", "IsNumeric", "IsArray", "IsEmpty", "CVErr", "xlErrValue", "xlErrNA", "xlErrDiv0", "Rnd", "Randomize", "Timer",
        "DoEvents", "MsgBox", "Array", "LBound", "UBound", "IsMissing", "Application",
        "WorksheetFunction",
    ]
}
PY_RESERVED = set(keyword.kwlist) | {"print", "exec"}


def py_local(name: str) -> str:
    n = name.lower()
    if n in PY_RESERVED:
        n += "_"
    return n


TYPE_INIT = {
    "double": "0.0", "single": "0.0", "currency": "0.0", "integer": "0", "long": "0",
    "byte": "0", "boolean": "False", "string": '""', "variant": "None", "object": "None",
    None: "None",
}
INT_TYPES = {"integer", "long", "byte"}


@dataclass
class Func:
    name: str
    params: list  # (name, type, optional, default, byval)
    ret_type: str | None
    body: list  # linhas lógicas
    module: str
    base: int
    text_cmp: bool
    is_sub: bool = False


@dataclass
class Project:
    funcs: dict = field(default_factory=dict)  # lower -> Func
    consts: dict = field(default_factory=dict)  # lower -> (name, expr_str)
    globals_: dict = field(default_factory=dict)  # lower -> (name, type)
    warnings: list = field(default_factory=list)
    dup: list = field(default_factory=list)


HEADER_RE = re.compile(
    r"^(?:(?:Public|Private|Friend)\s+)?(?:Static\s+)?(Function|Sub)\s+(\w+)\s*\((.*)\)\s*(?:As\s+(\w+(?:\.\w+)?)(?:\(\))?)?\s*$",
    re.I,
)


def split_top(s: str, sep=",") -> list[str]:
    out, depth, cur, in_str = [], 0, [], False
    for ch in s:
        if ch == '"':
            in_str = not in_str
        if not in_str:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            elif ch == sep and depth == 0:
                out.append("".join(cur).strip())
                cur = []
                continue
        cur.append(ch)
    if "".join(cur).strip():
        out.append("".join(cur).strip())
    return out


def parse_params(s: str):
    params = []
    for p in split_top(s):
        m = re.match(
            r"^(Optional\s+)?(ByVal\s+|ByRef\s+)?(ParamArray\s+)?(\w+)(\(\))?\s*(?:As\s+(\w+(?:\.\w+)?))?\s*(?:=\s*(.+))?$",
            p,
            re.I,
        )
        if not m:
            raise SyntaxError(f"parâmetro não reconhecido: {p}")
        opt, byval, _, name, isarr, typ, default = m.groups()
        params.append(
            dict(name=name, type=(typ or "variant").lower(), optional=bool(opt), default=default,
                 byval=bool(byval), is_array=bool(isarr))
        )
    return params


def load_project(text: str) -> Project:
    proj = Project()
    modules = re.split(r"^'==== MODULE (.+)$", text, flags=re.M)
    for mi in range(1, len(modules), 2):
        mod_name = modules[mi].strip()
        if mod_name.lower().endswith(".txt"):
            continue  # restos de macro XLM
        lines = logical_lines(modules[mi + 1])
        base, text_cmp = 0, False
        cur = None
        for ln in lines:
            low = ln.lower()
            if cur is None:
                if low.startswith("option base"):
                    base = int(low.split()[-1])
                    continue
                if low.startswith("option compare text"):
                    text_cmp = True
                    continue
                if low.startswith("option"):
                    continue
                m = HEADER_RE.match(ln)
                if m:
                    kind, name, params, rtype = m.groups()
                    cur = Func(name, parse_params(params), (rtype or "variant").lower(), [], mod_name,
                               base, text_cmp, is_sub=kind.lower() == "sub")
                    continue
                mc = re.match(r"^(?:(?:Global|Public|Private)\s+)?Const\s+(.+)$", ln, re.I)
                if mc:
                    for part in split_top(mc.group(1)):
                        mm = re.match(r"^(\w+)\s*(?:As\s+\w+)?\s*=\s*(.+)$", part, re.I)
                        proj.consts[mm.group(1).lower()] = (mm.group(1), mm.group(2))
                    continue
                mg = re.match(r"^(?:Global|Public|Private|Dim)\s+(.+)$", ln, re.I)
                if mg:
                    for part in split_top(mg.group(1)):
                        mm = re.match(r"^(\w+)(\(.*\))?\s*(?:As\s+(\w+))?$", part, re.I)
                        if mm:
                            proj.globals_[mm.group(1).lower()] = (mm.group(1), (mm.group(3) or "variant").lower(), mm.group(2))
                    continue
                proj.warnings.append(f"[{mod_name}] linha de módulo ignorada: {ln}")
            else:
                if re.match(r"^End\s+(Function|Sub)\b", ln, re.I):
                    key = cur.name.lower()
                    if key in proj.funcs:
                        proj.dup.append((cur.name, proj.funcs[key].module, mod_name))
                    if not (cur.is_sub and re.match(r"(workbook|worksheet)_", cur.name, re.I)):
                        proj.funcs[key] = cur
                    cur = None
                else:
                    cur.body.append(ln)
    return proj


# -------------------------------------------------------------- emissão
class FuncEmitter:
    def __init__(self, proj: Project, f: Func):
        self.p = proj
        self.f = f
        self.locals: dict[str, str] = {}  # lower -> tipo
        self.implicit: list[str] = []
        self.arrays: set[str] = set()
        self.global_assigned: set[str] = set()
        self.out: list[str] = []
        self.loop_vars: list[str] = []
        self.sel_n = 0
        self.warn = proj.warnings

    # ---------- símbolos
    def collect(self):
        for prm in self.f.params:
            self.locals[prm["name"].lower()] = prm["type"]
            if prm["is_array"]:
                self.arrays.add(prm["name"].lower())
        for ln in self.f.body:
            for st in self._statements(ln):
                m = re.match(r"^(?:Dim|Static|ReDim(?:\s+Preserve)?)\s+(.+)$", st, re.I)
                if m:
                    for part in split_top(m.group(1)):
                        mm = re.match(r"^(\w+)\s*(\(.*\))?\s*(?:As\s+(?:New\s+)?(\w+))?$", part, re.I)
                        if not mm:
                            raise SyntaxError(f"Dim não reconhecido: {part}")
                        nm = mm.group(1).lower()
                        if nm not in self.locals or mm.group(3):
                            self.locals[nm] = (mm.group(3) or self.locals.get(nm) or "variant").lower()
                        if mm.group(2) is not None:
                            self.arrays.add(nm)
                    continue
                m = re.match(r"^Const\s+(.+)$", st, re.I)
                if m:
                    for part in split_top(m.group(1)):
                        mm = re.match(r"^(\w+)\s*(?:As\s+(\w+))?\s*=", part, re.I)
                        self.locals[mm.group(1).lower()] = (mm.group(2) or "variant").lower()
                    continue
                m = re.match(r"^For\s+(?:Each\s+)?(\w+)\s*(?:=|In\b)", st, re.I)
                if m and m.group(1).lower() not in self.locals:
                    self.locals[m.group(1).lower()] = "variant"
                m = re.match(r"^(?:Set\s+|Let\s+)?(\w+)\s*(?:\(.*\))?\s*=(?!=)", st, re.I)
                if m:
                    nm = m.group(1).lower()
                    if nm == self.f.name.lower() or nm in self.locals:
                        continue
                    if nm in self.p.globals_:
                        self.global_assigned.add(nm)
                    elif nm not in ("if", "elseif", "while", "case", "select", "do", "loop", "for"):
                        self.locals[nm] = "variant"
                        self.implicit.append(nm)
                        self.warn.append(f"[{self.f.name}] variável implícita: {m.group(1)}")

    def _statements(self, ln):
        if re.match(r"^If\b.*\bThen\b\s*\S", ln, re.I):
            return [ln]
        return split_colons(ln)

    # ---------- expressões
    def ex(self, n: Node | None, ctx=None) -> str:
        if n is None:
            return "MISSING"
        k = n.kind
        if k == "num":
            v = n.val
            if v.upper().startswith("&H"):
                return str(int(v[2:].rstrip("&"), 16))
            v = v.rstrip("#!&%@")
            if re.fullmatch(r"\d+", v):
                return v
            if v.startswith("."):
                v = "0" + v
            return repr(float(v))
        if k == "str":
            return repr(n.val)
        if k == "paren":
            return "(" + self.ex(n.args[0]) + ")"
        if k == "id":
            return self.name_ref(n.val, called=False)
        if k == "call":
            return self.call(n)
        if k == "un":
            a = self.ex(n.args[0])
            if n.val == "not":
                return f"_vnot({a})" if not self._is_bool(n.args[0]) else f"(not {a})"
            return f"({n.val}{a})"
        if k == "bin":
            return self.binop(n)
        raise SyntaxError(f"nó desconhecido {n}")

    def _is_bool(self, n: Node) -> bool:
        if n.kind == "paren":
            return self._is_bool(n.args[0])
        if n.kind == "bin" and n.val in ("=", "<>", "<", ">", "<=", ">=", "is"):
            return True
        if n.kind == "bin" and n.val in ("and", "or"):
            return self._is_bool(n.args[0]) and self._is_bool(n.args[1])
        if n.kind == "un" and n.val == "not":
            return self._is_bool(n.args[0])
        if n.kind == "id" and n.val.lower() in ("true", "false"):
            return True
        if n.kind == "id" and self.locals.get(n.val.lower()) == "boolean":
            return True
        return False

    def _is_str(self, n: Node) -> bool:
        if n.kind == "str":
            return True
        if n.kind == "id" and self.locals.get(n.val.lower()) == "string":
            return True
        if n.kind == "paren":
            return self._is_str(n.args[0])
        if n.kind == "bin" and n.val == "&":
            return True
        return False

    def binop(self, n: Node) -> str:
        op = n.val
        a, b = n.args
        A, B = self.ex(a), self.ex(b)
        if op in ("=", "<>"):
            if self._is_str(a) or self._is_str(b):
                s = f"_streq({A}, {B}, {self.f.text_cmp})"
                return s if op == "=" else f"(not {s})"
            return f"({A} {'==' if op == '=' else '!='} {B})"
        if op in ("<", ">", "<=", ">="):
            return f"({A} {op} {B})"
        if op == "^":
            if b.kind == "num" or (b.kind == "un" and b.args[0].kind == "num"):
                return f"({A} ** {B})"
            return f"_pow({A}, {B})"
        if op in ("+", "-", "*", "/"):
            if op == "+" and (self._is_str(a) or self._is_str(b)):
                return f"_cat({A}, {B})"
            return f"({A} {op} {B})"
        if op == "\\":
            return f"_idiv({A}, {B})"
        if op == "mod":
            return f"_mod({A}, {B})"
        if op == "&":
            return f"_cat({A}, {B})"
        if op in ("and", "or"):
            if self._is_bool(a) and self._is_bool(b):
                return f"({A} {op} {B})"
            return f"_v{op}({A}, {B})"
        if op == "xor":
            return f"(_bool({A}) != _bool({B}))"
        if op == "is":
            return f"({A} is {B})"
        raise SyntaxError(f"operador {op}")

    def name_ref(self, name: str, called: bool) -> str:
        low = name.lower()
        if "." in low:
            head, rest = name.split(".", 1)
            if head.lower() in ("application", "worksheetfunction"):
                parts = rest.split(".")
                if parts[0].lower() == "worksheetfunction":
                    parts = parts[1:]
                attr = {a.lower(): a for a in dir(__import__("haug._vba", fromlist=["x"])._WorksheetFunction) if not a.startswith("_")}
                attr["volatile"] = "Volatile"
                fn = attr.get(parts[0].lower())
                if fn is None:
                    raise SyntaxError(f"Application.{parts[0]} não implementado")
                return f"Application.{fn}"
            if head.lower() == "math":
                return self.name_ref(rest, called)
            if head.lower() in self.locals:
                chain = rest.lower()
                base = py_local(head)
                if chain in ("rows.count",):
                    return f"_nrows({base})"
                if chain in ("columns.count",):
                    return f"_ncols({base})"
                if chain in ("areas.count",):
                    return "1"
                if chain in ("count",):
                    return f"len({base})"
                if chain in ("value",):
                    return base
                if chain == "cells":
                    return base
            raise SyntaxError(f"referência com ponto não suportada: {name}")
        if low == self.f.name.lower() and not called:
            return "_ret"
        if low in self.locals:
            return py_local(name)
        if low in ("true", "false"):
            return low.capitalize()
        if low in ("empty", "null", "nothing"):
            return "None"
        if low in self.p.funcs:
            return self.p.funcs[low].name
        if low in self.p.consts:
            return self.p.consts[low][0]
        if low in self.p.globals_:
            return self.p.globals_[low][0]
        if low in BUILTINS:
            return BUILTINS[low]
        if low == "pi":
            return "Pi"
        raise SyntaxError(f"[{self.f.name}] nome desconhecido: {name}")

    def call(self, n: Node) -> str:
        callee = n.val
        name = callee.val if callee.kind == "id" else None
        low = name.lower() if name else None
        if low == "array":
            return f"Array({', '.join(self.ex(a) for a in n.args)}, base={self.f.base})"
        if low == "iif":
            c, a, b = n.args
            return f"({self.ex(a)} if _bool({self.ex(c)}) else {self.ex(b)})"
        if low == "ismissing":
            return f"({self.ex(n.args[0])} is MISSING)"
        fn = self.ex(callee) if callee.kind != "id" else self.name_ref(name, called=True)
        args = []
        for a in n.args:
            if isinstance(a, tuple):
                args.append(f"{py_local(a[1])}={self.ex(a[2])}")
            else:
                args.append(self.ex(a))
        return f"{fn}({', '.join(args)})"

    # ---------- instruções
    def emit(self, s, ind):
        self.out.append("    " * ind + s)

    def assign_target(self, lhs_toks):
        node = parse_expr(lhs_toks)
        if node.kind == "id":
            return self.name_ref(node.val, called=False), node.val.lower()
        if node.kind == "call" and node.val.kind == "id":
            nm = node.val.val.lower()
            base = self.name_ref(node.val.val, called=False)
            idx = ", ".join(self.ex(a) for a in node.args)
            return f"{base}[{idx}]", None
        raise SyntaxError(f"alvo de atribuição inválido: {lhs_toks}")

    def coerce(self, var_low, expr):
        t = self.locals.get(var_low) if var_low else None
        if var_low == self.f.name.lower():
            t = self.f.ret_type
        if var_low in self.p.globals_ and var_low not in self.locals:
            t = self.p.globals_[var_low][1]
        if t in INT_TYPES:
            return f"_cint({expr})"
        if t in ("double", "single"):
            return f"_cdbl({expr})"
        if t == "string":
            return f"_str({expr})"
        return expr

    def dims(self, s):
        # "(1 To n, 0 To m)" ou "(n)" -> lista de (lo, hi)
        inner = s.strip()[1:-1].strip()
        if not inner:
            return None
        out = []
        for d in split_top(inner):
            m = re.match(r"^(.+?)\s+To\s+(.+)$", d, re.I)
            if m:
                out.append(f"({self.ex(parse_expr(m.group(1)))}, {self.ex(parse_expr(m.group(2)))})")
            else:
                out.append(f"({self.f.base}, {self.ex(parse_expr(d))})")
        return "[" + ", ".join(out) + "]"

    def stmt(self, st: str, ind: int, ctx: list):
        low = st.lower()
        # ---- blocos
        m = re.match(r"^If\s+(.+?)\s+Then\s*$", st, re.I)
        if m:
            self.emit(f"if _bool({self.ex(parse_expr(m.group(1)))}):", ind)
            ctx.append("if")
            return ind + 1
        m = re.match(r"^ElseIf\s+(.+?)\s+Then\s*$", st, re.I)
        if m:
            self.emit(f"elif _bool({self.ex(parse_expr(m.group(1)))}):", ind - 1)
            return ind
        if re.match(r"^Else\s*$", st, re.I):
            self.emit("else:", ind - 1)
            return ind
        if re.match(r"^End\s+If\s*$", st, re.I):
            self._close(ctx, "if", ind)
            return ind - 1
        m = re.match(r"^If\s+(.+?)\s+Then\s+(.+)$", st, re.I)
        if m:
            cond, rest = m.group(1), m.group(2)
            # separa Else de uma linha (fora de strings)
            parts = re.split(r"\s+Else\s+(?=(?:[^\"]*\"[^\"]*\")*[^\"]*$)", rest, maxsplit=1, flags=re.I)
            self.emit(f"if _bool({self.ex(parse_expr(cond))}):", ind)
            for s2 in split_colons(parts[0]):
                self.stmt(s2, ind + 1, ctx)
            if len(parts) > 1:
                self.emit("else:", ind)
                for s2 in split_colons(parts[1]):
                    self.stmt(s2, ind + 1, ctx)
            return ind
        m = re.match(r"^For\s+(\w+)\s*=\s*(.+?)\s+To\s+(.+?)(?:\s+Step\s+(.+))?$", st, re.I)
        if m:
            v, a, b, s = m.groups()
            var = py_local(v)
            A, B = self.ex(parse_expr(a)), self.ex(parse_expr(b))
            S = self.ex(parse_expr(s)) if s else "1"
            if self.locals.get(v.lower()) in INT_TYPES:
                A, B, S = f"_cint({A})", f"_cint({B})", (S if not s else f"_cint({S})")
            self.emit(f"for {var} in _vrange({A}, {B}, {S}):", ind)
            ctx.append("for")
            return ind + 1
        m = re.match(r"^For\s+Each\s+(\w+)\s+In\s+(.+)$", st, re.I)
        if m:
            self.emit(f"for {py_local(m.group(1))} in {self.ex(parse_expr(m.group(2)))}:", ind)
            ctx.append("for")
            return ind + 1
        if re.match(r"^Next\b", st, re.I):
            self._close(ctx, "for", ind)
            return ind - 1
        m = re.match(r"^(?:While|Do\s+While)\s+(.+)$", st, re.I)
        if m:
            self.emit(f"while _bool({self.ex(parse_expr(m.group(1)))}):", ind)
            ctx.append("while")
            return ind + 1
        m = re.match(r"^Do\s+Until\s+(.+)$", st, re.I)
        if m:
            self.emit(f"while not _bool({self.ex(parse_expr(m.group(1)))}):", ind)
            ctx.append("while")
            return ind + 1
        if re.match(r"^Do\s*$", st, re.I):
            self.emit("while True:", ind)
            ctx.append("do")
            return ind + 1
        if re.match(r"^(Wend|Loop)\s*$", st, re.I):
            self._close(ctx, ("while", "do"), ind)
            return ind - 1
        m = re.match(r"^Loop\s+(While|Until)\s+(.+)$", st, re.I)
        if m:
            c = self.ex(parse_expr(m.group(2)))
            cond = f"not _bool({c})" if m.group(1).lower() == "while" else f"_bool({c})"
            self.emit(f"if {cond}:", ind)
            self.emit("break", ind + 1)
            self._close(ctx, "do", ind)
            return ind - 1
        m = re.match(r"^Select\s+Case\s+(.+)$", st, re.I)
        if m:
            self.sel_n += 1
            sv = f"_sel{self.sel_n}"
            self.emit(f"{sv} = {self.ex(parse_expr(m.group(1)))}", ind)
            ctx.append(("select", sv, [True]))
            return ind
        m = re.match(r"^Case\s+(.+)$", st, re.I)
        if m:
            if ctx and ctx[-1] == "case":
                ctx.pop()
                ind -= 1
            _, sv, first = ctx[-1]
            if re.match(r"^Else$", m.group(1).strip(), re.I):
                self.emit("else:", ind)
            else:
                conds = []
                for c in split_top(m.group(1)):
                    mi = re.match(r"^Is\s*(=|<>|<=|>=|<|>)\s*(.+)$", c, re.I)
                    mt = re.match(r"^(.+?)\s+To\s+(.+)$", c, re.I)
                    if mi:
                        op = {"=": "==", "<>": "!="}.get(mi.group(1), mi.group(1))
                        rhs = parse_expr(mi.group(2))
                        if op in ("==", "!=") and rhs.kind == "str":
                            e = f"_streq({sv}, {self.ex(rhs)}, {self.f.text_cmp})"
                            conds.append(e if op == "==" else f"not {e}")
                        else:
                            conds.append(f"({sv} {op} {self.ex(rhs)})")
                    elif mt:
                        conds.append(f"({self.ex(parse_expr(mt.group(1)))} <= {sv} <= {self.ex(parse_expr(mt.group(2)))})")
                    else:
                        rhs = parse_expr(c)
                        if rhs.kind == "str":
                            conds.append(f"_streq({sv}, {self.ex(rhs)}, {self.f.text_cmp})")
                        else:
                            conds.append(f"({sv} == {self.ex(rhs)})")
                kw = "if" if first[0] else "elif"
                self.emit(f"{kw} {' or '.join(conds)}:", ind)
                first[0] = False
            # o corpo do Case fica um nível abaixo; marcador para fechar
            ctx.append("case")
            return ind + 1
        if re.match(r"^End\s+Select$", st, re.I):
            if ctx and ctx[-1] == "case":
                ctx.pop()
                ind -= 1
            ctx.pop()
            return ind
        # ---- simples
        if re.match(r"^Exit\s+(Function|Sub)$", st, re.I):
            self.emit("return _ret", ind)
            return ind
        if re.match(r"^Exit\s+(For|Do)$", st, re.I):
            self.emit("break", ind)
            return ind
        m = re.match(r"^(Dim|Static)\s+(.+)$", st, re.I)
        if m:
            for part in split_top(m.group(2)):
                mm = re.match(r"^(\w+)\s*(\(.*\))?\s*(?:As\s+(?:New\s+)?(\w+))?$", part, re.I)
                nm, dd, tp = mm.groups()
                t = (tp or self.locals.get(nm.lower()) or "variant").lower()
                if dd is not None:
                    d = self.dims(dd)
                    if d is None:
                        self.emit(f"{py_local(nm)} = None", ind)
                    else:
                        self.emit(f"{py_local(nm)} = VArray({d}, {TYPE_INIT.get(t, 'None')})", ind)
                else:
                    self.emit(f"{py_local(nm)} = {TYPE_INIT.get(t, 'None')}", ind)
            return ind
        m = re.match(r"^ReDim\s+(Preserve\s+)?(.+)$", st, re.I)
        if m:
            pres = bool(m.group(1))
            for part in split_top(m.group(2)):
                mm = re.match(r"^(\w+)\s*(\(.*\))\s*(?:As\s+(\w+))?$", part, re.I)
                nm, dd, tp = mm.groups()
                t = (tp or self.locals.get(nm.lower()) or "variant").lower()
                v = py_local(nm) if nm.lower() in self.locals else self.name_ref(nm, False)
                fill = TYPE_INIT.get(t, "None")
                if pres:
                    self.emit(f"{v}.redim({self.dims(dd)}, True, {fill})", ind)
                else:
                    self.emit(f"{v} = VArray({self.dims(dd)}, {fill})", ind)
            return ind
        m = re.match(r"^Const\s+(.+)$", st, re.I)
        if m:
            for part in split_top(m.group(1)):
                mm = re.match(r"^(\w+)\s*(?:As\s+\w+)?\s*=\s*(.+)$", part, re.I)
                self.emit(f"{py_local(mm.group(1))} = {self.ex(parse_expr(mm.group(2)))}", ind)
            return ind
        if re.match(r"^(Debug\.Print|Application\.Volatile|Application\.ScreenUpdating|Application\.Calculation|Erase|On\s+Error|Beep|Calculate)\b", st, re.I):
            self.emit(f"pass  # VBA: {st}", ind)
            return ind
        m = re.match(r"^Call\s+(.+)$", st, re.I)
        if m:
            self.emit(self.ex(parse_expr(m.group(1))), ind)
            return ind
        # atribuição
        toks = tokenize(re.sub(r"^(Set|Let)\s+", "", st, flags=re.I))
        depth = 0
        eq = None
        for i, t in enumerate(toks):
            if t.val == "(":
                depth += 1
            elif t.val == ")":
                depth -= 1
            elif t.val == "=" and depth == 0:
                eq = i
                break
        if eq is not None:
            tgt, var_low = self.assign_target(toks[:eq])
            rhs = self.ex(parse_expr(toks[eq + 1 :]))
            self.emit(f"{tgt} = {self.coerce(var_low, rhs)}", ind)
            return ind
        # chamada de Sub sem parênteses: Nome arg1, arg2
        if toks and toks[0].kind == "id":
            name = toks[0].val
            if name.lower() in self.p.funcs or name.lower() in BUILTINS:
                rest = toks[1:]
                args = []
                if rest:
                    joined = " ".join(t.val for t in rest)
                    args = [self.ex(parse_expr(a)) for a in split_top(joined)]
                self.emit(f"{self.name_ref(name, True)}({', '.join(args)})", ind)
                return ind
        if re.match(r"^\w+:$", st):
            self.warn.append(f"[{self.f.name}] rótulo ignorado: {st}")
            return ind
        raise SyntaxError(f"[{self.f.name}] instrução não suportada: {st}")

    def _close(self, ctx, kind, ind):
        if ctx and ctx[-1] == "case":
            raise SyntaxError("Case sem End Select")
        top = ctx.pop() if ctx else None
        kinds = kind if isinstance(kind, tuple) else (kind,)
        if top not in kinds:
            raise SyntaxError(f"[{self.f.name}] bloco {top} fechado como {kind}")
        if self.out and self.out[-1].rstrip().endswith(":"):
            self.emit("pass", ind)

    def run(self) -> str:
        self.collect()
        f = self.f
        sig = []
        for prm in f.params:
            nm = py_local(prm["name"])
            if prm["optional"]:
                if prm["default"] is not None:
                    sig.append(f"{nm}={self.ex(parse_expr(prm['default']))}")
                elif prm["type"] == "variant":
                    sig.append(f"{nm}=MISSING")
                else:
                    sig.append(f"{nm}={TYPE_INIT.get(prm['type'], 'MISSING')}")
            else:
                sig.append(nm)
        self.emit(f"def {f.name}({', '.join(sig)}):", 0)
        self.emit(f'"""VBA {f.module}: {f.name} (tradução literal)."""', 1)
        if self.global_assigned:
            self.emit("global " + ", ".join(self.p.globals_[g][0] for g in sorted(self.global_assigned)), 1)
        for prm in f.params:
            nm = py_local(prm["name"])
            t = prm["type"]
            if prm["is_array"] or t not in INT_TYPES | {"double", "single", "string"}:
                if t == "variant" and not prm["is_array"]:
                    self.emit(f"if isinstance({nm}, (list, tuple)): {nm} = as_range({nm})", 1)
                continue
            fn = "_cint" if t in INT_TYPES else ("_str" if t == "string" else "_num")
            self.emit(f"{nm} = {fn}({nm})", 1)
        self.emit(f"_ret = {TYPE_INIT.get(f.ret_type, 'None')}", 1)
        for nm in self.implicit:
            self.emit(f"{py_local(nm)} = 0  # variável implícita (Empty)", 1)
        ctx: list = []
        ind = 1
        for ln in f.body:
            for st in self._statements(ln):
                ind = self.stmt(st, ind, ctx)
        if ctx:
            raise SyntaxError(f"[{f.name}] blocos abertos no fim: {ctx}")
        self.emit("return _ret", 1)
        return "\n".join(self.out)


def transpile(text: str, src_name: str) -> tuple[str, Project, list]:
    proj = load_project(text)
    head = [
        f'"""Tradução literal do VBA de {src_name} (Haug, 2006).',
        "",
        "Gerado por tools/vba2py.py. Não editar à mão: correções ficam em",
        'haug.errata e são documentadas em ERRATA.md."""',
        "# ruff: noqa",
        "from haug._vba import *  # noqa: F401,F403",
        "from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa",
        "",
    ]
    for low, (nm, ex) in proj.consts.items():
        dummy = Func("__module__", [], None, [], "module", 0, False)
        fe = FuncEmitter(proj, dummy)
        head.append(f"{nm} = {fe.ex(parse_expr(ex))}")
    if "pi" not in proj.consts:
        head.append("Pi = 3.14159265358979")
    for low, (nm, t, dd) in proj.globals_.items():
        head.append(f"{nm} = {TYPE_INIT.get(t, 'None')}")
    body = []
    failed = []
    for f in proj.funcs.values():
        try:
            body.append(FuncEmitter(proj, f).run())
        except SyntaxError as e:
            failed.append((f.name, str(e)))
            body.append(f"def {f.name}(*args, **kw):\n    raise NotImplementedError({str(e)!r})")
    code = "\n".join(head) + "\n\n\n" + "\n\n\n".join(body) + "\n"
    # Rnd e Timer sem parênteses são chamadas no VBA
    code = re.sub(r"(?<![\w.])(Rnd|Timer)\b(?!\s*\()", r"\1()", code)
    return code, proj, failed


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    code, proj, failed = transpile(open(src, encoding="latin-1").read(), src.split("/")[-1])
    import os
    man = os.path.join(os.path.dirname(__file__), "manual", os.path.basename(dst))
    if os.path.exists(man):
        code += open(man).read()
        manual = set(re.findall(r"^def (\w+)", open(man).read(), re.M))
        failed = [(n, e) for n, e in failed if n not in manual]
    open(dst, "w").write(code)
    print(f"{src}: {len(proj.funcs)} funções, {len(failed)} falhas, {len(proj.warnings)} avisos, {len(proj.dup)} duplicadas")
    for n, e in failed:
        print("  FALHA", n, e)
