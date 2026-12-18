"""Tradução literal do VBA de VolatiltyCorrelation.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def BasketVolatility(weights, vols, correlations):
    """VBA VariousFormulas.bas: BasketVolatility (tradução literal)."""
    if isinstance(weights, (list, tuple)): weights = as_range(weights)
    if isinstance(vols, (list, tuple)): vols = as_range(vols)
    if isinstance(correlations, (list, tuple)): correlations = as_range(correlations)
    _ret = 0.0
    n = 0
    i = 0
    j = 0
    sum = 0.0
    n = _cint(Application.Count(weights))
    for i in _vrange(_cint(1), _cint(n), 1):
        sum = _cdbl((sum + ((weights(i) ** 2) * (vols(i) ** 2))))
        for j in _vrange(_cint((i + 1)), _cint(n), 1):
            sum = _cdbl((sum + (((((2 * weights(i)) * weights(j)) * vols(i)) * vols(j)) * correlations(i, j))))
    _ret = _cdbl(Sqr(sum))
    return _ret


def ImpliedCorCurOpt(v1, v2, v3):
    """VBA VariousFormulas.bas: ImpliedCorCurOpt (tradução literal)."""
    v1 = _num(v1)
    v2 = _num(v2)
    v3 = _num(v3)
    _ret = 0.0
    _ret = _cdbl((((((v1 ** 2) + (v2 ** 2)) - (v3 ** 2))) / (((2 * v1) * v2))))
    return _ret


def ImpliedForwardVolatility(v1, v2, t1, t2):
    """VBA VariousFormulas.bas: ImpliedForwardVolatility (tradução literal)."""
    v1 = _num(v1)
    v2 = _num(v2)
    t1 = _num(t1)
    t2 = _num(t2)
    _ret = 0.0
    _ret = _cdbl(Sqr((((((v2 ** 2) * t2) - ((v1 ** 2) * t1))) / ((t2 - t1)))))
    return _ret


def LowerBoundaryVolatility(v1, t1, t2):
    """VBA VariousFormulas.bas: LowerBoundaryVolatility (tradução literal)."""
    v1 = _num(v1)
    t1 = _num(t1)
    t2 = _num(t2)
    _ret = 0.0
    _ret = _cdbl((v1 * Sqr((t1 / t2))))
    return _ret


def HistoricalCorrelation(pricesasset1, pricesasset2):
    """VBA HistoricalVolatility.bas: HistoricalCorrelation (tradução literal)."""
    _ret = 0.0
    _ret = _cdbl(Application.Correl(LogChange(pricesasset1), LogChange(pricesasset2)))
    return _ret


def HistoricalKurtosis(historicaldata):
    """VBA HistoricalVolatility.bas: HistoricalKurtosis (tradução literal)."""
    _ret = 0.0
    _ret = _cdbl((Application.Kurt(LogChange(historicaldata)) + 3))
    return _ret


def HistoricalSkewness(historicaldata):
    """VBA HistoricalVolatility.bas: HistoricalSkewness (tradução literal)."""
    _ret = 0.0
    _ret = _cdbl(Application.Skew(LogChange(historicaldata)))
    return _ret


def CloseVolatility(closeprices, dataperyear=MISSING):
    """VBA HistoricalVolatility.bas: CloseVolatility (tradução literal)."""
    if isinstance(dataperyear, (list, tuple)): dataperyear = as_range(dataperyear)
    _ret = 0.0
    if _bool((dataperyear is MISSING)):
        dataperyear = 252
    _ret = _cdbl((Application.StDev(LogChange(closeprices)) * Sqr(dataperyear)))
    return _ret


def HighLowVolatility(highprices, lowprices, dataperyear=MISSING):
    """VBA HistoricalVolatility.bas: HighLowVolatility (tradução literal)."""
    if isinstance(dataperyear, (list, tuple)): dataperyear = as_range(dataperyear)
    _ret = 0.0
    n = 0
    n = _cint(_nrows(highprices))
    if _bool((dataperyear is MISSING)):
        dataperyear = 252
    _ret = _cdbl((((1 / (((2 * n) * Sqr(Log(2))))) * Application.Sum(LogHighLow(highprices, lowprices))) * Sqr(dataperyear)))
    return _ret


def HighLowCloseVolatility(highprices, lowprices, closeprices, dataperyear=MISSING):
    """VBA HistoricalVolatility.bas: HighLowCloseVolatility (tradução literal)."""
    if isinstance(dataperyear, (list, tuple)): dataperyear = as_range(dataperyear)
    _ret = 0.0
    n = 0
    n = _cint(_nrows(highprices))
    if _bool((dataperyear is MISSING)):
        dataperyear = 252
    _ret = _cdbl((Sqr((((((1 / n) * 1) / 2) * Application.SumSq(LogHighLow(highprices, lowprices))) - (((1 / n) * (((2 * Log(2)) - 1))) * Application.SumSq(LogChange(closeprices))))) * Sqr(dataperyear)))
    return _ret


def ExponentiallyWeightedVol(pricevector, lambda_, dataperyear=MISSING):
    """VBA HistoricalVolatility.bas: ExponentiallyWeightedVol (tradução literal)."""
    lambda_ = _num(lambda_)
    if isinstance(dataperyear, (list, tuple)): dataperyear = as_range(dataperyear)
    _ret = 0.0
    expvol = 0.0
    nrow = 0
    ncol = 0
    nvec = 0
    element = 0
    if _bool((dataperyear is MISSING)):
        dataperyear = 252
    expvol = _cdbl((Log((pricevector(2) / pricevector(1))) ** 2))
    if _bool((1 != 1)):
        _ret = _cdbl(CVErr(xlErrValue))
    else:
        nrow = _cint(_nrows(pricevector))
        ncol = _cint(_ncols(pricevector))
        if _bool(((((nrow == 1) and (ncol >= 2))) or (((ncol == 1) and (nrow >= 2))))):
            nvec = _cint(Application.Max(nrow, ncol))
            for element in _vrange(_cint(2), _cint((nvec - 1)), 1):
                expvol = _cdbl(((lambda_ * expvol) + (((1 - lambda_)) * (Log((pricevector((element + 1)) / pricevector(element))) ** 2))))
            _ret = _cdbl(Sqr((expvol * dataperyear)))
        else:
            _ret = _cdbl(CVErr(xlErrValue))
    return _ret


def LogChange(datavector):
    """VBA HistoricalVolatility.bas: LogChange (tradução literal)."""
    _ret = None
    nrow = 0
    ncol = 0
    nvec = 0
    element = 0
    tmpvec = None
    if _bool((1 != 1)):
        _ret = CVErr(xlErrValue)
    else:
        nrow = _cint(_nrows(datavector))
        ncol = _cint(_ncols(datavector))
        if _bool(((((nrow == 1) and (ncol >= 2))) or (((ncol == 1) and (nrow >= 2))))):
            nvec = _cint(Application.Max(nrow, ncol))
            tmpvec = VArray([(1, (nvec - 1))], 0.0)
            for element in _vrange(_cint(1), _cint((nvec - 1)), 1):
                tmpvec[element] = Log((datavector((element + 1)) / datavector(element)))
            _ret = Application.Transpose(tmpvec)
        else:
            _ret = CVErr(xlErrValue)
    return _ret


def LogHighLow(highprices, lowprices):
    """VBA HistoricalVolatility.bas: LogHighLow (tradução literal)."""
    _ret = None
    nrow = 0
    ncol = 0
    nvec = 0
    element = 0
    tmpvec = None
    if _bool(((1 != 1) or (1 != 1))):
        _ret = CVErr(xlErrValue)
    else:
        nrow = _cint(_nrows(highprices))
        ncol = _cint(_ncols(highprices))
        if _bool(((((nrow == 1) and (ncol >= 2))) or (((ncol == 1) and (nrow >= 2))))):
            nvec = _cint(Application.Max(nrow, ncol))
            tmpvec = VArray([(1, nvec)], 0.0)
            for element in _vrange(_cint(1), _cint(nvec), 1):
                tmpvec[element] = Log((highprices(element) / lowprices(element)))
            _ret = Application.Transpose(tmpvec)
        else:
            _ret = CVErr(xlErrValue)
    return _ret


def VolatilityCone(*args, **kw):
    raise NotImplementedError('referência com ponto não suportada: DataVec.Range')


def ConfidenceIntervalVolatility(alfa, n, volatilityestimate, upperlower):
    """VBA HistoricalVolatility.bas: ConfidenceIntervalVolatility (tradução literal)."""
    alfa = _num(alfa)
    n = _cint(n)
    volatilityestimate = _num(volatilityestimate)
    upperlower = _str(upperlower)
    _ret = None
    if _bool(_streq(upperlower, 'L', True)):
        _ret = (volatilityestimate * Sqr((((n - 1)) / (Application.ChiInv((alfa / 2), (n - 1))))))
    elif _bool(_streq(upperlower, 'U', True)):
        _ret = (volatilityestimate * Sqr((((n - 1)) / (Application.ChiInv((1 - (alfa / 2)), (n - 1))))))
    return _ret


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
