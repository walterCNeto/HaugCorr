"""Valida as funções Python contra os valores que o Excel guardou nas planilhas.

Para cada célula cuja fórmula chama uma UDF do Haug, reavalia a fórmula
inteira em Python, lendo os valores em cache (da .xls original) das
células referenciadas, e compara com o valor em cache da própria célula.

Uso: python xlcheck.py PlainVanilla [--sheet NOME] [--show N]
"""
from __future__ import annotations

import argparse
import importlib
import json
import math
import os
import sys
from collections import defaultdict

import openpyxl
import xlrd
from openpyxl.formula.tokenizer import Token, Tokenizer
from openpyxl.utils import column_index_from_string, range_boundaries
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from haug import _vba  # noqa: E402

SRC = os.environ.get("HAUG_XLS", "/home/claude/haug_src")
XLSX = os.environ.get("HAUG_XLSX", "/home/claude/haug_xlsx")


class XLErr(Exception):
    pass


# ----------------------------------------------------------- parser Excel
class P:
    def __init__(self, toks):
        self.t = [t for t in toks if t.type != Token.WSPACE]
        self.i = 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def take(self):
        t = self.t[self.i]
        self.i += 1
        return t


PREC = {"=": 1, "<>": 1, "<": 1, ">": 1, "<=": 1, ">=": 1, "&": 2, "+": 3, "-": 3, "*": 4, "/": 4, "^": 5}


def parse(p: P, minp=0):
    t = p.peek()
    if t.type == Token.OP_PRE:
        p.take()
        left = ("un", t.value, parse(p, 6))
    else:
        left = primary(p)
    while True:
        t = p.peek()
        if t is None:
            break
        if t.type == Token.OP_POST:  # %
            p.take()
            left = ("pct", left)
            continue
        if t.type != Token.OP_IN or t.value not in PREC:
            break
        pr = PREC[t.value]
        if pr < minp:
            break
        p.take()
        right = parse(p, pr + 1)
        left = ("bin", t.value, left, right)
    return left


def primary(p: P):
    t = p.take()
    if t.type == Token.OPERAND:
        if t.subtype == Token.NUMBER:
            return ("num", float(t.value))
        if t.subtype == Token.TEXT:
            return ("str", t.value[1:-1].replace('""', '"'))
        if t.subtype == Token.LOGICAL:
            return ("num", t.value.upper() == "TRUE")
        if t.subtype == Token.RANGE:
            return ("ref", t.value)
        if t.subtype == Token.ERROR:
            return ("err", t.value)
    if t.type == Token.PAREN and t.subtype == Token.OPEN:
        e = parse(p)
        p.take()
        return e
    if t.type == Token.FUNC and t.subtype == Token.OPEN:
        name = t.value[:-1]
        args = []
        if not (p.peek().type == Token.FUNC and p.peek().subtype == Token.CLOSE):
            while True:
                if p.peek().type == Token.SEP:
                    args.append(None)
                else:
                    args.append(parse(p))
                if p.peek().type == Token.SEP:
                    p.take()
                    if p.peek().type == Token.FUNC and p.peek().subtype == Token.CLOSE:
                        args.append(None)
                    continue
                break
        p.take()
        return ("call", name, args)
    raise XLErr(f"token inesperado {t.type}/{t.subtype} {t.value!r}")


# ------------------------------------------------------------- avaliador
class Book:
    def __init__(self, name):
        self.name = name
        self.xls = xlrd.open_workbook(os.path.join(SRC_INDEX[name]))
        self.xlsx = openpyxl.load_workbook(os.path.join(XLSX, name + ".xlsx"))
        self.cache = {}
        for s in self.xls.sheets():
            d = {}
            for r in range(s.nrows):
                for c in range(s.ncols):
                    cell = s.cell(r, c)
                    if cell.ctype in (0, 6):
                        continue
                    if cell.ctype == 5:
                        v = ("#ERR", xlrd.error_text_from_code.get(cell.value, "#ERR"))
                    elif cell.ctype == 4:
                        v = bool(cell.value)
                    else:
                        v = cell.value
                    d[(r + 1, c + 1)] = v
            self.cache[s.name] = d
        self.names = {}
        for n, dn in self.xlsx.defined_names.items():
            self.names[n.lower()] = dn.attr_text
        self.local_names = {}
        for ws in self.xlsx.worksheets:
            for n, dn in getattr(ws, "defined_names", {}).items():
                self.local_names[(ws.title, n.lower())] = dn.attr_text
        mod = importlib.import_module(f"haug.vba.{name}")
        self.udf = {k.lower(): getattr(mod, k) for k in dir(mod) if callable(getattr(mod, k)) and not k.startswith("_")
                    and getattr(getattr(mod, k), "__module__", "") == mod.__name__}

    def value(self, sheet, r, c):
        return self.cache[sheet].get((r, c))

    def ref(self, ref, cursheet):
        if "!" in ref:
            sh, rr = ref.rsplit("!", 1)
            sh = sh.strip("'").replace("''", "'")
        else:
            sh, rr = cursheet, ref
        rr = rr.replace("$", "")
        if (sh, rr.lower()) in self.local_names:
            return self.ref(self.local_names[(sh, rr.lower())], sh)
        if rr.lower() in self.names:
            return self.ref(self.names[rr.lower()], cursheet)
        if ":" not in rr:
            col = "".join(ch for ch in rr if ch.isalpha())
            row = "".join(ch for ch in rr if ch.isdigit())
            if not col or not row:
                raise XLErr(f"referência não suportada {ref}")
            return self.value(sh, int(row), column_index_from_string(col))
        c1, r1, c2, r2 = range_boundaries(rr)
        return RangeVal([[self.value(sh, r, c) for c in range(c1, c2 + 1)] for r in range(r1, r2 + 1)])


class RangeVal(list):
    pass


def scalar(v):
    if isinstance(v, RangeVal):
        if len(v) == 1 and len(v[0]) == 1:
            return v[0][0]
        raise XLErr("range usado como escalar")
    return v


def num(v):
    v = scalar(v)
    if isinstance(v, tuple):
        raise XLErr(v[1])
    if v is None or v == "":
        return 0.0
    if isinstance(v, bool):
        return float(v)
    if isinstance(v, str):
        return float(v)
    return float(v)


def flat(args):
    out = []
    for a in args:
        if isinstance(a, RangeVal):
            for row in a:
                out.extend(x for x in row if isinstance(x, (int, float)) and not isinstance(x, bool))
        else:
            out.append(num(a))
    return out


def _index(rng, i, j=None):
    i = int(num(i))
    j = None if j is None else int(num(j))
    if j is None:
        if len(rng) == 1:
            return rng[0][i - 1]
        return rng[i - 1][0]
    if i == 0:
        return RangeVal([[row[j - 1]] for row in rng])
    if j == 0:
        return RangeVal([rng[i - 1]])
    return rng[i - 1][j - 1]


def _match(v, rng, typ=1):
    vals = [x for row in rng for x in row]
    v = scalar(v)
    typ = num(typ)
    if typ == 0:
        for k, x in enumerate(vals):
            if x == v or (isinstance(x, str) and isinstance(v, str) and x.lower() == v.lower()):
                return k + 1
        raise XLErr("#N/A")
    best = None
    for k, x in enumerate(vals):
        if isinstance(x, (int, float)) and x <= num(v):
            best = k + 1
    if best is None:
        raise XLErr("#N/A")
    return best


XLFUNCS = {
    "MAX": lambda *a: max(flat(a)),
    "MIN": lambda *a: min(flat(a)),
    "SUM": lambda *a: sum(flat(a)),
    "AVERAGE": lambda *a: sum(flat(a)) / len(flat(a)),
    "ABS": lambda x: abs(num(x)),
    "EXP": lambda x: math.exp(num(x)),
    "LN": lambda x: math.log(num(x)),
    "LOG": lambda x, b=10: math.log(num(x), num(b)),
    "LOG10": lambda x: math.log10(num(x)),
    "SQRT": lambda x: math.sqrt(num(x)),
    "POWER": lambda a, b: num(a) ** num(b),
    "PI": lambda: math.pi,
    "INT": lambda x: math.floor(num(x)),
    "ROUND": lambda x, n=0: _vba._WorksheetFunction.Round(num(x), num(n)),
    "NORMSDIST": lambda x: float(stats.norm.cdf(num(x))),
    "NORMSINV": lambda p: float(stats.norm.ppf(num(p))),
    "NORMDIST": lambda x, m, s, c: float(stats.norm.cdf(num(x), num(m), num(s)) if num(c) else stats.norm.pdf(num(x), num(m), num(s))),
    "NORMINV": lambda p, m, s: float(stats.norm.ppf(num(p), num(m), num(s))),
    "INDEX": _index,
    "MATCH": _match,
    "AND": lambda *a: all(bool(num(x)) for x in a),
    "OR": lambda *a: any(bool(num(x)) for x in a),
    "NOT": lambda x: not bool(num(x)),
    "COUNT": lambda *a: len(flat(a)),
    "ISNUMBER": lambda x: isinstance(scalar(x), (int, float)) and not isinstance(scalar(x), bool),
    "ISERROR": lambda x: isinstance(scalar(x), tuple),
    "CHIINV": lambda p, df: float(stats.chi2.isf(num(p), num(df))),
    "SIGN": lambda x: float((num(x) > 0) - (num(x) < 0)),
    "MOD": lambda a, b: num(a) - num(b) * math.floor(num(a) / num(b)),
    "TRUE": lambda: True,
    "FALSE": lambda: False,
    "CONCATENATE": lambda *a: "".join(_vba._str(scalar(x)) for x in a),
    "TEXT": lambda x, f: _vba._str(scalar(x)),
    "COS": lambda x: math.cos(num(x)),
    "SIN": lambda x: math.sin(num(x)),
    "FACT": lambda x: float(math.factorial(int(num(x)))),
    "COMBIN": lambda n, k: float(math.comb(int(num(n)), int(num(k)))),
    "TRANSPOSE": lambda x: x,
}


class Unsupported(Exception):
    pass


def ev(node, book: Book, sheet, used):
    k = node[0]
    if k == "num":
        return node[1]
    if k == "str":
        return node[1]
    if k == "err":
        raise XLErr(node[1])
    if k == "ref":
        v = book.ref(node[1], sheet)
        return v
    if k == "pct":
        return num(ev(node[1], book, sheet, used)) / 100
    if k == "un":
        v = num(ev(node[2], book, sheet, used))
        return -v if node[1] == "-" else v
    if k == "bin":
        op = node[1]
        a = ev(node[2], book, sheet, used)
        b = ev(node[3], book, sheet, used)
        if op == "&":
            return _vba._str(scalar(a)) + _vba._str(scalar(b))
        if op in ("=", "<>", "<", ">", "<=", ">="):
            a, b = scalar(a), scalar(b)
            if isinstance(a, str) or isinstance(b, str):
                a, b = _vba._str(a).lower(), _vba._str(b).lower()
            else:
                a, b = num(a), num(b)
            return {"=": a == b, "<>": a != b, "<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b}[op]
        a, b = num(a), num(b)
        try:
            return {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b, "/": lambda: a / b, "^": lambda: a ** b}[op]()
        except ZeroDivisionError:
            raise XLErr("#DIV/0!")
    if k == "call":
        name = node[1].upper().replace("_XLFN.", "")
        args = node[2]
        if name == "IF":
            c = ev(args[0], book, sheet, used)
            if isinstance(scalar(c), str):
                raise XLErr("#VALUE!")
            if bool(num(c)):
                return ev(args[1], book, sheet, used) if len(args) > 1 else True
            return ev(args[2], book, sheet, used) if len(args) > 2 and args[2] is not None else False
        if name == "IFERROR":
            try:
                return ev(args[0], book, sheet, used)
            except XLErr:
                return ev(args[1], book, sheet, used)
        vals = [ev(a, book, sheet, used) if a is not None else _vba.MISSING for a in args]
        if name.lower() in book.udf:
            used.add(name.lower())
            fn = book.udf[name.lower()]
            pv = []
            for v in vals:
                if isinstance(v, RangeVal):
                    v = scalar(v) if (len(v) == 1 and len(v[0]) == 1) else _vba.as_range([list(r) for r in v])
                if isinstance(v, tuple):
                    raise XLErr(v[1])
                pv.append(v)
            try:
                r = fn(*pv)
            except (_vba.VBAError, ZeroDivisionError, ValueError, OverflowError, TypeError, IndexError, NotImplementedError, RecursionError) as e:
                raise XLErr(f"#VALUE! ({type(e).__name__}: {e})")
            if isinstance(r, _vba.VArray) and not _ARRAY_MODE[0]:
                r = r.data[0]
            return r
        if name in XLFUNCS:
            for v in vals:
                if isinstance(scalar(v) if not isinstance(v, RangeVal) or (len(v) == 1 and len(v[0]) == 1) else None, tuple):
                    raise XLErr(scalar(v)[1])
            try:
                return XLFUNCS[name](*vals)
            except (ValueError, ZeroDivisionError, OverflowError) as e:
                raise XLErr(f"#NUM! ({e})")
        raise Unsupported(name)
    raise Unsupported(k)


def compare(got, exp, rtol=1e-7, atol=1e-10):
    if isinstance(exp, tuple):  # erro no Excel
        return isinstance(got, XLErr), math.nan
    if isinstance(got, XLErr):
        return False, math.nan
    if isinstance(exp, str):
        g = _vba._str(got)
        return g == exp or (exp == "" and got in (None, "")), math.nan
    if isinstance(exp, bool):
        return bool(got) == exp, math.nan
    if got is None:
        got = 0.0
    if isinstance(got, str):
        return False, math.nan
    got = float(got)
    if math.isnan(got):
        return False, math.nan
    err = abs(got - exp)
    rel = err / max(abs(exp), 1e-300)
    return err <= atol + rtol * abs(exp), rel


def run(book_name, sheet_filter=None, rtol=1e-7):
    book = Book(book_name)
    results = []
    for ws in book.xlsx.worksheets:
        if sheet_filter and ws.title != sheet_filter:
            continue
        for row in ws.iter_rows():
            for c in row:
                f = c.value
                if type(f).__name__ == "ArrayFormula":
                    results.extend(_run_array(book, ws, c, f))
                    continue
                if not (isinstance(f, str) and f.startswith("=")):
                    continue
                low = f.lower()
                if not any(u + "(" in low for u in book.udf):
                    continue
                try:
                    toks = Tokenizer(f).items
                    tree = parse(P(toks))
                except Exception as e:
                    results.append(dict(sheet=ws.title, cell=c.coordinate, f=f, status="parse", msg=str(e)))
                    continue
                exp = book.value(ws.title, c.row, c.column)
                used = set()
                try:
                    got = scalar(ev(tree, book, ws.title, used))
                except XLErr as e:
                    got = e
                except Unsupported as e:
                    results.append(dict(sheet=ws.title, cell=c.coordinate, f=f, status="unsupported", msg=str(e)))
                    continue
                ok, rel = compare(got, exp, rtol)
                results.append(dict(sheet=ws.title, cell=c.coordinate, f=f, status="ok" if ok else "diff",
                                    got=got if not isinstance(got, XLErr) else f"ERR {got}", exp=exp, rel=rel, udfs=sorted(used)))
    return results


_ARRAY_MODE = [False]


def _grid(v):
    """Resultado de fórmula matricial como lista de linhas."""
    from openpyxl.utils import range_boundaries  # noqa: F401

    if isinstance(v, _vba.VArray):
        if len(v.lb) == 1:
            return [[v(i)] for i in range(v.lb[0], v.ub[0] + 1)]
        return [[v(i, j) for j in range(v.lb[1], v.ub[1] + 1)] for i in range(v.lb[0], v.ub[0] + 1)]
    if isinstance(v, (list, tuple)):
        return [list(r) if isinstance(r, (list, tuple)) else [r] for r in v]
    return [[v]]


def _run_array(book, ws, c, af):
    from openpyxl.utils import range_boundaries

    f = af.text if af.text.startswith("=") else "=" + af.text
    low = f.lower()
    if not any(u + "(" in low for u in book.udf):
        return []
    c0, r0, c1, r1 = range_boundaries(af.ref)
    try:
        tree = parse(P(Tokenizer(f).items))
        used = set()
        _ARRAY_MODE[0] = True
        try:
            g = _grid(ev(tree, book, ws.title, used))
        finally:
            _ARRAY_MODE[0] = False
    except XLErr as e:
        g, used = None, set()
        err = e
    except Unsupported as e:
        return [dict(sheet=ws.title, cell=af.ref, f=f, status="unsupported", msg=str(e))]
    out = []
    for rr in range(r0, r1 + 1):
        for cc in range(c0, c1 + 1):
            exp = book.value(ws.title, rr, cc)
            i, j = rr - r0, cc - c0
            if g is None:
                got = err
            elif i < len(g) and j < len(g[i]):
                got = g[i][j]
            elif len(g) == 1 and len(g[0]) == 1:
                got = g[0][0]
            else:
                got = XLErr("#N/A")
            ok, rel = compare(got, exp, 1e-7)
            out.append(dict(sheet=ws.title, cell=f"{af.ref}[{i},{j}]", f=f, status="ok" if ok else "diff",
                            got=got if not isinstance(got, XLErr) else f"ERR {got}", exp=exp, rel=rel, udfs=sorted(used)))
    return out


def summarize(name, res, show=10):
    by = defaultdict(lambda: defaultdict(int))
    for r in res:
        for u in r.get("udfs", ["?"]) or ["?"]:
            by[u][r["status"]] += 1
    st = defaultdict(int)
    for r in res:
        st[r["status"]] += 1
    print(f"== {name}: {len(res)} células com UDF  " + "  ".join(f"{k}={v}" for k, v in sorted(st.items())))
    bad = [r for r in res if r["status"] != "ok"]
    for r in bad[:show]:
        print(f"  [{r['status']}] {r['sheet']}!{r['cell']}  {r['f'][:110]}")
        if r["status"] == "diff":
            print(f"        python={r['got']!r}  excel={r['exp']!r}  rel={r['rel']:.3e}")
        else:
            print(f"        {r.get('msg')}")
    return by


SRC_INDEX = {}
for dp, _, fs in os.walk(SRC):
    for fn in fs:
        if fn.endswith(".xls"):
            SRC_INDEX[fn[:-4]] = os.path.join(dp, fn)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("books", nargs="+")
    ap.add_argument("--sheet")
    ap.add_argument("--show", type=int, default=15)
    ap.add_argument("--rtol", type=float, default=1e-7)
    ap.add_argument("--json")
    a = ap.parse_args()
    allres = {}
    for b in a.books:
        res = run(b, a.sheet, a.rtol)
        summarize(b, res, a.show)
        allres[b] = res
    if a.json:
        json.dump(allres, open(a.json, "w"), default=str, indent=1)
