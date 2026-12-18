

# ---------------------------------------------------------------------------
# Tradução manual (tools/manual/VolatiltyCorrelation.py): o VBA usa
# DataVec.Range(Cells(j, 1), Cells(j + VolPeriod, 1)), um sub-range relativo
# ao vetor (linhas j..j+VolPeriod da primeira coluna).

def VolatilityCone(datavec, volperiod, dataperyear=MISSING):
    """VBA VariousFormulas.bas: VolatilityCone. Devolve [min, max, média, última]."""
    volperiod = _cint(volperiod)
    if dataperyear is MISSING:
        dataperyear = 252
    if isinstance(datavec, VArray):
        datavec = [[datavec(i)] for i in range(datavec.lb[0], datavec.ub[0] + 1)] if len(datavec.lb) == 1 else [[datavec(i, j) for j in range(datavec.lb[1], datavec.ub[1] + 1)] for i in range(datavec.lb[0], datavec.ub[0] + 1)]
    rows = [list(r) if isinstance(r, (list, tuple)) else [r] for r in datavec]
    nrow, ncol = len(rows), len(rows[0])
    if not ((nrow == 1 and ncol >= 2) or (ncol == 1 and nrow >= 2)):
        raise VBAError("CVErr(xlErrValue)")
    nvec = max(nrow, ncol)
    if volperiod > nvec - 1:
        raise VBAError("CVErr(xlErrValue)")
    col = [r[0] for r in rows]  # Cells(j, 1): só funciona com vetor-coluna
    tmp = []
    for j in range(1, nvec - volperiod + 1):
        sub = [[x] for x in col[j - 1:j + volperiod]]
        tmp.append(CloseVolatility(as_range(sub), dataperyear))
    return [[min(tmp)], [max(tmp)], [sum(tmp) / len(tmp)], [tmp[-1]]]
