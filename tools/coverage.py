"""Cobertura da validação: por UDF, quantas células numéricas foram testadas
e o maior erro relativo; lista as funções do módulo sem nenhum teste."""
import math
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/tools", 1)[0])
from tools.xlcheck import Book, run  # noqa: E402


def cover(name, rtol=1e-7, quiet=False):
    res = run(name, rtol=rtol)
    book = Book(name)
    n_num = defaultdict(int)
    maxrel = defaultdict(float)
    bad = defaultdict(int)
    for r in res:
        if r["status"] == "ok" and isinstance(r.get("exp"), float):
            for u in r["udfs"]:
                n_num[u] += 1
                if not math.isnan(r["rel"]):
                    maxrel[u] = max(maxrel[u], r["rel"])
        elif r["status"] != "ok":
            for u in r.get("udfs", []) or ["?"]:
                bad[u] += 1
    names = {k.lower(): k for k in book.udf}
    tested = sorted(n_num, key=lambda u: -n_num[u])
    untested = sorted(set(names) - set(n_num))
    if not quiet:
        print(f"== {name}: {sum(1 for r in res if r['status']=='ok' and isinstance(r.get('exp'), float))} células numéricas ok, "
              f"{sum(1 for r in res if r['status']!='ok')} problemas; {len(tested)}/{len(names)} funções exercitadas")
        print("  maior erro relativo:", f"{max(maxrel.values(), default=0):.2e}")
        print("  sem teste numérico:", ", ".join(names[u] for u in untested))
    return res, n_num, maxrel, bad, [names[u] for u in untested]


if __name__ == "__main__":
    for b in sys.argv[1:]:
        cover(b)
