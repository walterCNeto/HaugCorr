"""Gera haug/catalogo.json: para cada função de cada planilha, entradas que
funcionam, a origem dessas entradas e a situação em relação à errata.

situação
  corrigida  a função foi substituída pela errata e o resultado muda
  indireta   não foi substituída, mas chama uma função corrigida e o resultado muda
  ok         as duas versões coincidem
  sem_exemplo não se achou entrada válida automaticamente
"""
import inspect
import json
import math
import re
import signal
import sys
import warnings

sys.path.insert(0, __file__.rsplit("/tools", 1)[0])
warnings.filterwarnings("ignore")
import haug  # noqa: E402
from haug import _vba, errata  # noqa: E402

EXEMPLOS = json.load(open("haug/exemplos.json", encoding="utf-8"))
_P = [[100.0], [101.5], [99.8], [102.3], [101.0], [103.4], [102.8]]
_H = [[101.0], [102.5], [101.2], [103.0], [102.4], [104.0], [103.5]]
_L = [[99.0], [100.4], [98.9], [100.8], [100.1], [102.0], [101.9]]
MANUAL = {
    "MonteCarlo.Halton": [10, 2],
    "AmericanMC.BroadieGlassermanOriginal": ["c", 100.0, 100.0, 0.5, 0.08, 0.04, 0.3, 3, 5, 100],
    "VolatiltyCorrelation.LogChange": [_P],
    "VolatiltyCorrelation.LogHighLow": [_H, _L],
    "Interpolation.CubicInterpolation": [[[1.0], [2.0], [3.0], [4.0], [5.0], [7.0], [10.0]],
                                         [[0.05], [0.056], [0.063], [0.072], [0.075], [0.078], [0.08]], 3.5],
}

NUM = {
    "s": 100.0, "x": 100.0, "f": 100.0, "h": 90.0, "k": 100.0, "l": 80.0, "u": 120.0, "x1": 95.0, "x2": 105.0,
    "s1": 100.0, "s2": 100.0, "s3": 100.0, "smin": 90.0, "smax": 110.0, "sa": 100.0, "xl": 90.0, "xh": 110.0,
    "t": 0.5, "t1": 0.25, "t2": 0.5, "tau": 1.0, "tf": 0.75, "tb": 0.6, "tm": 0.7, "tc": 0.5, "tp": 0.5,
    "r": 0.08, "b": 0.04, "b1": 0.04, "b2": 0.04, "b3": 0.04, "rf": 0.04, "q": 0.03, "q1": 0.02, "q2": 0.02,
    "v": 0.3, "v1": 0.3, "v2": 0.25, "v3": 0.2, "sig": 0.3, "vs": 0.3, "ve": 0.2, "vv": 0.3, "atmvol": 0.3,
    "rho": 0.5, "rho12": 0.5, "rho13": 0.3, "rho23": 0.4, "rho21": 0.5, "rho31": 0.3,
    "n": 50, "nsteps": 50, "m": 3, "branches": 5, "nsimulations": 500, "nhedges": 20,
    "ds": 0.01, "delta": 0.5, "inthemoneyprob": 0.5, "probability": 0.5, "a": 0.5, "y": 0.5,
    "kappa": 0.5, "theta": 0.05, "lambda_": 0.94, "alpha": 0.3, "beta": 0.5, "gamma": 0.5,
    "volvol": 0.3, "vvol": 0.3, "sig0": 0.3, "siglr": 0.3, "skew": -0.5, "kurt": 4.0,
    "thetadays": 1, "compoundings": 4, "i": 1, "alfa": 0.05, "volatilityestimate": 0.3,
    "dt": 0.1, "dv": 0.01, "dataperyear": 252, "epsilon": 1e-6, "cm": 5.0, "e": 0.5,
}
TXT = {"callputflag": "c", "outputflag": "p", "ameeurflag": "a", "eurameflag": "e", "upperlowerflag": "u",
       "upperlower": "U", "returnflag": "r"}
ALT = [0.5, 1.0, 100.0, 0.1, 2.0, 10.0, 0.25, 5.0, 1, 3]


class Tempo(Exception):
    pass


def _alarme(*_):
    raise Tempo()


signal.signal(signal.SIGALRM, _alarme)


def chama(fn, args, seg=4):
    _vba._rng.seed(12345)  # Monte Carlo: mesma sequência nas duas versões
    signal.alarm(seg)
    try:
        return fn(*[_vba.as_range(a) if isinstance(a, list) else a for a in args]), None
    except Tempo:
        return None, "tempo"
    except Exception as e:  # noqa: BLE001
        return None, f"{type(e).__name__}: {e}"
    finally:
        signal.alarm(0)


def valido(r):
    if isinstance(r, bool):
        return True
    if isinstance(r, (int, float)):
        return math.isfinite(r)
    if isinstance(r, _vba.VArray):
        return True
    if isinstance(r, str):
        return r not in ("", "NA")
    return False


def literais(src, pn):
    return list(dict.fromkeys(re.findall(rf"_streq\({pn}, '([^']*)'", src)))


def entradas_auto(fn, src):
    sig = inspect.signature(fn)
    nomes, base, alts = [], [], []
    for pn, p in sig.parameters.items():
        if p.kind == p.VAR_POSITIONAL:
            return None
        if p.default is not inspect.Parameter.empty:
            break  # opcionais ficam de fora
        nomes.append(pn)
        lit = literais(src, pn)
        if pn in TXT or lit:
            cands = ([TXT[pn]] if pn in TXT else []) + lit
            cands = list(dict.fromkeys(cands))
        elif pn in NUM:
            cands = [NUM[pn]] + [a for a in ALT if a != NUM[pn]]
        else:
            cands = list(ALT)
        base.append(cands[0])
        alts.append(cands)
    args = list(base)
    r, e = chama(fn, args)
    if not e and valido(r):
        return args
    if e == "tempo":
        return None
    # busca gulosa: troca um parâmetro por vez
    for _ in range(2):
        for i, cands in enumerate(alts):
            for c in cands[1:]:
                tent = list(args)
                tent[i] = c
                r, e = chama(fn, tent)
                if e == "tempo":
                    return None
                if not e and valido(r):
                    return tent
            # mantém o primeiro candidato e segue
    return None


def difere(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) > 1e-10 * max(1.0, abs(a))
    if isinstance(a, _vba.VArray) and isinstance(b, _vba.VArray):
        da, db = list(a.data), list(b.data)
        return len(da) != len(db) or any(
            isinstance(x, (int, float)) and isinstance(y, (int, float)) and abs(x - y) > 1e-10 * max(1.0, abs(x))
            for x, y in zip(da, db))
    return (a is None) != (b is None) or type(a) is not type(b) or (isinstance(a, str) and a != b)


def perturbar(args, k):
    """Fator diferente por posição, para quebrar igualdades como b = r."""
    out = []
    for i, a in enumerate(args):
        fat = 1 + 0.12 * (((i * 3 + k * 5) % 7) - 3)
        if isinstance(a, float) and 0 < a < 1:
            out.append(min(a ** (1 / fat), 0.99))
        elif isinstance(a, float):
            out.append(a * fat)
        else:
            out.append(a)
    return out


def corpo(fn):
    """Código sem docstring, para comparar a função original com a substituta."""
    import ast
    import textwrap

    try:
        t = ast.parse(textwrap.dedent(inspect.getsource(fn)))
    except (OSError, TypeError, SyntaxError):
        return None
    f = t.body[0]
    if f.body and isinstance(f.body[0], ast.Expr) and isinstance(getattr(f.body[0], "value", None), ast.Constant):
        f.body = f.body[1:]
    f.name = "_"
    return ast.dump(f)


def item_de(fn):
    m = re.search(r"\b([EO]\d+[ab]?)\b", inspect.getdoc(fn) or "")
    return m.group(1) if m else ""


cat = {}
for nome in haug.PLANILHAS:
    mo, mc = haug.load(nome), haug.load(nome, corrigido=True)
    src_mod = inspect.getsource(mo)
    registrados = {k for k in errata.ERRATA if hasattr(mo, k)}
    registrados |= {k for k in errata.ERRATA_BOUND if hasattr(mo, k)}
    registrados |= set(errata.ERRATA_POR_PLANILHA.get(nome, {}))
    cat[nome] = {}
    for fn_nome, fo in vars(mo).items():
        if not (inspect.isfunction(fo) and fo.__module__ == mo.__name__) or fn_nome.startswith("_"):
            continue
        fc = getattr(mc, fn_nome)
        ex = EXEMPLOS.get(f"{nome}.{fn_nome}")
        try:
            src = inspect.getsource(fo)
        except OSError:
            src = ""
        if fn_nome == "CNDEV":  # entrada de cauda, onde o E1 aparece
            args, fonte = [0.001], "manual"
        elif ex:
            args, fonte = ex["args"], "planilha"
        elif f"{nome}.{fn_nome}" in MANUAL:
            args, fonte = MANUAL[f"{nome}.{fn_nome}"], "manual"
        else:
            args, fonte = entradas_auto(fo, src), "auto"
        info = {"fonte": fonte if args is not None else None, "args": args, "planilha_fn": bool(ex)}
        dif = False
        if args is not None:
            conjuntos = [args] + [perturbar(args, k) for k in range(6)]
            for a in conjuntos:
                r0, e0 = chama(fo, a)
                r1, e1 = chama(fc, a)
                if e0 == "tempo" or e1 == "tempo":
                    continue
                if (e0 is None) != (e1 is None) or (e0 is None and difere(r0, r1)):
                    dif = True
                    break
        maker = errata.ERRATA_POR_PLANILHA.get(nome, {}).get(fn_nome) or errata.ERRATA_BOUND.get(fn_nome)
        docfonte = fc if re.search(r"\b[EO]\d+", inspect.getdoc(fc) or "") or maker is None else maker
        item = item_de(docfonte) if fn_nome in registrados else ""
        if fn_nome in registrados and (dif or (item.startswith("O") and corpo(fo) != corpo(fc))
                                       or fn_nome in errata.ERRATA
                                       or fn_nome in errata.ERRATA_POR_PLANILHA.get(nome, {})):
            st = "corrigida"
        elif fn_nome in registrados:
            st = "ok"  # substituída, mas esta versão já estava certa (ex.: E5/E6 no PlainVanilla)
        elif args is None:
            st = "sem_exemplo"
        else:
            st = "ok"
        info.update(situacao=st, item=item, difere=dif, fonte_src=src,
                    resumo=(inspect.getdoc(docfonte) or "").split("\n\n")[0].replace("\n", " ") if item else "")
        cat[nome][fn_nome] = info
    # grafo de chamadas: quem chama (direta ou indiretamente) uma função corrigida
    corr = {k for k, v in cat[nome].items() if v["situacao"] == "corrigida"}
    chama_de = {k: {o for o in cat[nome] if o != k and re.search(rf"\b{o}\(", v["fonte_src"])}
                for k, v in cat[nome].items()}
    mudou = True
    afet = set()
    while mudou:
        mudou = False
        for k, deps in chama_de.items():
            if k not in afet and k not in corr and deps & (corr | afet):
                afet.add(k)
                mudou = True
    for k in afet:
        cat[nome][k]["situacao"] = "indireta"
        via = sorted(chama_de[k] & corr) or sorted(chama_de[k] & afet)
        cat[nome][k]["via"] = via
    for v in cat[nome].values():
        v.pop("fonte_src")
    c = {}
    for v in cat[nome].values():
        c[v["situacao"]] = c.get(v["situacao"], 0) + 1
    print(nome, len(cat[nome]), c, flush=True)

json.dump(cat, open("haug/catalogo.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0, default=str)
