"""Coleta, para cada função usada nas planilhas, os argumentos da primeira
célula que a chama. Vira os valores padrão do app (haug/exemplos.json)."""
import json
import math
import sys
import warnings

sys.path.insert(0, __file__.rsplit("/tools", 1)[0])
warnings.filterwarnings("ignore")
from haug import PLANILHAS, _vba  # noqa: E402
from tools import xlcheck  # noqa: E402


def plain(v):
    if isinstance(v, _vba.VArray):
        if len(v.lb) == 1:
            return [[plain(v(i))] for i in range(v.lb[0], v.ub[0] + 1)]
        return [[plain(v(i, j)) for j in range(v.lb[1], v.ub[1] + 1)] for i in range(v.lb[0], v.ub[0] + 1)]
    if v is _vba.MISSING:
        return None
    if isinstance(v, _vba._EmptyCell):
        return None
    if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
        return None
    return v


saida = {}
orig_init = xlcheck.Book.__init__


def init(self, name):
    orig_init(self, name)
    for k, fn in list(self.udf.items()):
        def wrap(*a, _fn=fn, _k=k, _name=name):
            r = _fn(*a)
            key = f"{_name}.{_fn.__name__}"
            if key not in saida:
                saida[key] = {"args": [plain(x) for x in a], "valor": plain(r) if not isinstance(r, _vba.VArray) else None}
            return r
        self.udf[k] = wrap


xlcheck.Book.__init__ = init
for p in PLANILHAS:
    xlcheck.run(p)
    print(p, sum(1 for k in saida if k.startswith(p + ".")), flush=True)
json.dump(saida, open("haug/exemplos.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("total", len(saida))
