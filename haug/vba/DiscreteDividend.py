"""Tradução literal do VBA de DiscreteDividend.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def RollGeskeWhaley(s, x, t1, t2, r, d, v):
    """VBA ClosedForm.bas: RollGeskeWhaley (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t1 = _num(t1)
    t2 = _num(t2)
    r = _num(r)
    d = _num(d)
    v = _num(v)
    _ret = 0.0
    sx = 0.0
    i = 0.0
    a1 = 0.0
    a2 = 0.0
    b1 = 0.0
    b2 = 0.0
    highs = 0.0
    lows = 0.0
    epsilon = 0.0
    ci = 0.0
    infinity = 0.0
    infinity = _cdbl(1000000000)
    epsilon = _cdbl(1e-08)
    sx = _cdbl((s - (d * Exp(((-r) * t1)))))
    if _bool((d <= (x * ((1 - Exp(((-r) * ((t2 - t1))))))))):
        _ret = _cdbl(GBlackScholes('c', sx, x, t2, r, r, v))
        return _ret
    ci = _cdbl(GBlackScholes('c', s, x, (t2 - t1), r, r, v))
    highs = _cdbl(s)
    while _bool(((((((ci - highs) - d) + x)) > 0) and (highs < infinity))):
        highs = _cdbl((highs * 2))
        ci = _cdbl(GBlackScholes('c', highs, x, (t2 - t1), r, r, v))
    if _bool((highs > infinity)):
        _ret = _cdbl(GBlackScholes('c', sx, x, t2, r, r, v))
        return _ret
    lows = _cdbl(0)
    i = _cdbl((highs * 0.5))
    ci = _cdbl(GBlackScholes('c', i, x, (t2 - t1), r, r, v))
    while _bool(((Abs((((ci - i) - d) + x)) > epsilon) and ((highs - lows) > epsilon))):
        if _bool((((((ci - i) - d) + x)) < 0)):
            highs = _cdbl(i)
        else:
            lows = _cdbl(i)
        i = _cdbl((((highs + lows)) / 2))
        ci = _cdbl(GBlackScholes('c', i, x, (t2 - t1), r, r, v))
    a1 = _cdbl((((Log((sx / x)) + (((r + ((v ** 2) / 2))) * t2))) / ((v * Sqr(t2)))))
    a2 = _cdbl((a1 - (v * Sqr(t2))))
    b1 = _cdbl((((Log((sx / i)) + (((r + ((v ** 2) / 2))) * t1))) / ((v * Sqr(t1)))))
    b2 = _cdbl((b1 - (v * Sqr(t1))))
    _ret = _cdbl(((((sx * CND(b1)) + (sx * CBND(a1, (-b1), (-Sqr((t1 / t2)))))) - ((x * Exp(((-r) * t2))) * CBND(a2, (-b2), (-Sqr((t1 / t2)))))) - ((((x - d)) * Exp(((-r) * t1))) * CND(b2))))
    return _ret


def EEuropeanDiscreteDividendYield(outputflag, callputflag, s, x, t, r, dy, n, v, ds=MISSING):
    """VBA ClosedForm.bas: EEuropeanDiscreteDividendYield (tradução literal)."""
    outputflag = _str(outputflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    dy = _num(dy)
    n = _cint(n)
    v = _num(v)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    s = _cdbl((s * _pow(((1 - dy)), n)))
    if _bool(_streq(outputflag, 'p', False)):
        _ret = GBlackScholes(callputflag, s, x, t, r, r, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((GBlackScholes(callputflag, (s + ds), x, t, r, r, v) - GBlackScholes(callputflag, (s - ds), x, t, r, r, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((GBlackScholes(callputflag, (s + ds), x, t, r, r, v) - GBlackScholes(callputflag, (s - ds), x, t, r, r, v))) / ((2 * ds))) * s) / GBlackScholes(callputflag, s, x, t, r, r, v))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((GBlackScholes(callputflag, (s + ds), x, t, r, r, v) - (2 * GBlackScholes(callputflag, s, x, t, r, r, v))) + GBlackScholes(callputflag, (s - ds), x, t, r, r, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((GBlackScholes(callputflag, (s + ds), x, t, r, r, (v + 0.01)) - (2 * GBlackScholes(callputflag, s, x, t, r, r, (v + 0.01)))) + GBlackScholes(callputflag, (s - ds), x, t, r, r, (v + 0.01))) - GBlackScholes(callputflag, (s + ds), x, t, r, r, (v - 0.01))) + (2 * GBlackScholes(callputflag, s, x, t, r, r, (v - 0.01)))) - GBlackScholes(callputflag, (s - ds), x, t, r, r, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((GBlackScholes(callputflag, (s + ds), x, t, r, r, v) - (2 * GBlackScholes(callputflag, s, x, t, r, r, v))) + GBlackScholes(callputflag, (s - ds), x, t, r, r, v)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((GBlackScholes(callputflag, (s + ds), x, t, r, r, (v + 0.01)) - GBlackScholes(callputflag, (s + ds), x, t, r, r, (v - 0.01))) - GBlackScholes(callputflag, (s - ds), x, t, r, r, (v + 0.01))) + GBlackScholes(callputflag, (s - ds), x, t, r, r, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((GBlackScholes(callputflag, s, x, t, r, r, (v + 0.01)) - GBlackScholes(callputflag, s, x, t, r, r, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((GBlackScholes(callputflag, s, x, t, r, r, (v + 0.01)) - (2 * GBlackScholes(callputflag, s, x, t, r, r, v))) + GBlackScholes(callputflag, s, x, t, r, r, (v - 0.01)))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((GBlackScholes(callputflag, s, x, t, r, r, (v + 0.01)) - GBlackScholes(callputflag, s, x, t, r, r, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((GBlackScholes(callputflag, s, x, t, r, r, (v + 0.01)) - (2 * GBlackScholes(callputflag, s, x, t, r, r, v))) + GBlackScholes(callputflag, s, x, t, r, r, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (GBlackScholes(callputflag, s, x, 1e-05, r, r, v) - GBlackScholes(callputflag, s, x, t, r, r, v))
        else:
            _ret = (GBlackScholes(callputflag, s, x, (t - (1 / 365)), r, r, v) - GBlackScholes(callputflag, s, x, t, r, r, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((GBlackScholes(callputflag, s, x, t, (r + 0.01), (r + 0.01), v) - GBlackScholes(callputflag, s, x, t, (r - 0.01), (r - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((GBlackScholes(callputflag, s, x, t, (r + 0.01), (r + 0.01), v) - GBlackScholes(callputflag, s, x, t, (r - 0.01), (r - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((GBlackScholes(callputflag, (s + (2 * ds)), x, t, r, r, v) - (3 * GBlackScholes(callputflag, (s + ds), x, t, r, r, v))) + (3 * GBlackScholes(callputflag, s, x, t, r, r, v))) - GBlackScholes(callputflag, (s - ds), x, t, r, r, v))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((GBlackScholes(callputflag, s, (x + ds), t, r, r, v) - GBlackScholes(callputflag, s, (x - ds), t, r, r, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((GBlackScholes(callputflag, s, (x + ds), t, r, r, v) - (2 * GBlackScholes(callputflag, s, x, t, r, r, v))) + GBlackScholes(callputflag, s, (x - ds), t, r, r, v))) / (ds ** 2))
    return _ret


def DiscreteDividenYieldAnalytic(eurameflag, s, x, t1, t2, r, dy, v):
    """VBA ClosedForm.bas: DiscreteDividenYieldAnalytic (tradução literal)."""
    eurameflag = _str(eurameflag)
    s = _num(s)
    x = _num(x)
    t1 = _num(t1)
    t2 = _num(t2)
    r = _num(r)
    dy = _num(dy)
    v = _num(v)
    _ret = 0.0
    sx = 0.0
    i = 0.0
    a1 = 0.0
    a2 = 0.0
    b1 = 0.0
    b2 = 0.0
    highs = 0.0
    lows = 0.0
    epsilon = 0.0
    ci = 0.0
    infinity = 0.0
    infinity = _cdbl(1000000000)
    epsilon = _cdbl(1e-08)
    sx = _cdbl((s * ((1 - dy))))
    if _bool((_streq(eurameflag, 'e', False) or ((s * ((1 - dy))) <= (x * ((1 - Exp(((-r) * ((t2 - t1)))))))))):
        _ret = _cdbl(GBlackScholes('c', sx, x, t2, r, r, v))
        return _ret
    ci = _cdbl(GBlackScholes('c', s, x, (t2 - t1), r, r, v))
    highs = _cdbl(s)
    while _bool((((((ci - highs) + x)) > 0) and (highs < infinity))):
        highs = _cdbl((highs * 2))
        ci = _cdbl(GBlackScholes('c', (highs * ((1 - dy))), x, (t2 - t1), r, r, v))
    if _bool((highs > infinity)):
        _ret = _cdbl(GBlackScholes('c', sx, x, t2, r, r, v))
        return _ret
    lows = _cdbl(0)
    i = _cdbl((highs * 0.5))
    ci = _cdbl(GBlackScholes('c', (i * ((1 - dy))), x, (t2 - t1), r, r, v))
    while _bool(((Abs(((ci - i) + x)) > epsilon) and ((highs - lows) > epsilon))):
        if _bool(((((ci - i) + x)) < 0)):
            highs = _cdbl(i)
        else:
            lows = _cdbl(i)
        i = _cdbl((((highs + lows)) / 2))
        ci = _cdbl(GBlackScholes('c', (i * ((1 - dy))), x, (t2 - t1), r, r, v))
    a1 = _cdbl((((Log((sx / x)) + (((r + ((v ** 2) / 2))) * t2))) / ((v * Sqr(t2)))))
    a2 = _cdbl((a1 - (v * Sqr(t2))))
    b1 = _cdbl((((Log((s / i)) + (((r + ((v ** 2) / 2))) * t1))) / ((v * Sqr(t1)))))
    b2 = _cdbl((b1 - (v * Sqr(t1))))
    _ret = _cdbl(((((s * CND(b1)) + (sx * CBND(a1, (-b1), (-Sqr((t1 / t2)))))) - ((x * Exp(((-r) * t2))) * CBND(a2, (-b2), (-Sqr((t1 / t2)))))) - ((x * Exp(((-r) * t1))) * CND(b2))))
    return _ret


def BosVandermarkCashDividend(callputflag, s, x, t, r, b, v, dividends=None, dividendtimes=None):
    """VBA ClosedForm.bas: BosVandermarkCashDividend (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    i = 0
    n = 0
    xn = 0.0
    xf = 0.0
    n = _cint(Application.Count(dividends))
    xn = _cdbl(0)
    xf = _cdbl(0)
    for i in _vrange(_cint(1), _cint(n), 1):
        xn = _cdbl((xn + (((((t - dividendtimes(i))) / t) * dividends(i)) * Exp(((-r) * dividendtimes(i))))))
        xf = _cdbl((xf + ((((dividendtimes(i)) / t) * dividends(i)) * Exp(((-r) * dividendtimes(i))))))
    _ret = _cdbl(GBlackScholes(callputflag, (s - xn), (x + (xf * Exp((r * t)))), t, r, b, v))
    return _ret


def BosGaiShepVol(s, x, t, r, v, dividendtimes=None, dividends=None):
    """VBA ClosedForm.bas: BosGaiShepVol (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    v = _num(v)
    _ret = None
    n = 0
    i = 0
    j = 0
    sum1 = 0.0
    sum2 = 0.0
    z1 = 0.0
    z2 = 0.0
    ti = 0.0
    tj = 0.0
    dt = 0.0
    n = _cint(Application.Count(dividends))
    dt = _cdbl(0)
    for i in _vrange(_cint(1), _cint(n), 1):
        dt = _cdbl((dt + (dividends(i) * Exp(((-r) * dividendtimes(i))))))
    s = _cdbl(Log(s))
    x = _cdbl(Log((((x + dt)) * Exp(((-r) * t)))))
    z1 = _cdbl(((((s - x)) / ((v * Sqr(t)))) + ((v * Sqr(t)) / 2)))
    z2 = _cdbl(((((s - x)) / ((v * Sqr(t)))) + (v * Sqr(t))))
    sum1 = _cdbl(0)
    sum2 = _cdbl(0)
    for i in _vrange(_cint(1), _cint(n), 1):
        ti = _cdbl(dividendtimes(i))
        sum1 = _cdbl((sum1 + ((dividends(i) * Exp(((-r) * ti))) * ((CND(z1) - CND((z1 - ((v * ti) / Sqr(t)))))))))
        for j in _vrange(_cint(1), _cint(n), 1):
            tj = _cdbl(dividendtimes(j))
            sum2 = _cdbl((sum2 + (((dividends(i) * dividends(j)) * Exp(((-r) * ((ti + tj))))) * ((CND(z2) - CND((z2 - (((2 * v) * Min(ti, tj)) / Sqr(t)))))))))
    _ret = Sqr(((v ** 2) + ((v * Sqr((Pi / ((2 * t))))) * ((((4 * Exp((((z1 ** 2) / 2) - s))) * sum1) + (Exp((((z2 ** 2) / 2) - (2 * s))) * sum2))))))
    return _ret


def EquityForwardPrice(tradedate, forwarddate, s, r, dividenddates, dividends, rdividenddates=MISSING):
    """VBA ClosedForm.bas: EquityForwardPrice (tradução literal)."""
    tradedate = _num(tradedate)
    forwarddate = _num(forwarddate)
    s = _num(s)
    r = _num(r)
    if isinstance(rdividenddates, (list, tuple)): rdividenddates = as_range(rdividenddates)
    _ret = 0.0
    noofdividends = 0
    noofdividendtimes = 0
    i = 0
    noofdividendtimes = _cint(Application.Count(dividenddates))
    noofdividends = _cint(Application.Count(dividends))
    for i in _vrange(_cint(1), _cint(noofdividendtimes), 1):
        if _bool((dividenddates(i) <= forwarddate)):
            if _bool((rdividenddates is MISSING)):
                s = _cdbl((s - (dividends(i) * Exp((((-r) * ((dividenddates(i) - tradedate))) / 365)))))
            else:
                s = _cdbl((s - (dividends(i) * Exp((((-rdividenddates(i)) * ((dividenddates(i) - tradedate))) / 365)))))
        else:
            break
    _ret = _cdbl((s * Exp(((r * ((forwarddate - tradedate))) / 365))))
    return _ret


def StockMinusNPVDividend(tradedate, expirydate, s, r, dividenddates, dividends, rdividenddates=MISSING):
    """VBA ClosedForm.bas: StockMinusNPVDividend (tradução literal)."""
    tradedate = _num(tradedate)
    expirydate = _num(expirydate)
    s = _num(s)
    r = _num(r)
    if isinstance(rdividenddates, (list, tuple)): rdividenddates = as_range(rdividenddates)
    _ret = 0.0
    noofdividends = 0
    noofdividendtimes = 0
    i = 0
    noofdividendtimes = _cint(Application.Count(dividenddates))
    noofdividends = _cint(Application.Count(dividends))
    for i in _vrange(_cint(1), _cint(noofdividendtimes), 1):
        if _bool((dividenddates(i) <= expirydate)):
            if _bool((rdividenddates is MISSING)):
                s = _cdbl((s - (dividends(i) * Exp((((-r) * ((dividenddates(i) - tradedate))) / 365)))))
            else:
                s = _cdbl((s - (dividends(i) * Exp((((-rdividenddates(i)) * ((dividenddates(i) - tradedate))) / 365)))))
        else:
            break
    _ret = _cdbl(s)
    return _ret


def StockMinusNPVDividend2(expirydate, s, r, dividenddates, dividends, rdividenddates=MISSING):
    """VBA ClosedForm.bas: StockMinusNPVDividend2 (tradução literal)."""
    expirydate = _num(expirydate)
    s = _num(s)
    r = _num(r)
    if isinstance(rdividenddates, (list, tuple)): rdividenddates = as_range(rdividenddates)
    _ret = 0.0
    noofdividends = 0
    noofdividendtimes = 0
    i = 0
    noofdividendtimes = _cint(Application.Count(dividenddates))
    noofdividends = _cint(Application.Count(dividends))
    for i in _vrange(_cint(1), _cint(noofdividendtimes), 1):
        if _bool((dividenddates(i) <= expirydate)):
            if _bool((rdividenddates is MISSING)):
                s = _cdbl((s - (dividends(i) * Exp(((-r) * dividenddates(i))))))
            else:
                s = _cdbl((s - (dividends(i) * Exp(((-rdividenddates(i)) * dividenddates(i))))))
        else:
            break
    _ret = _cdbl(s)
    return _ret


def HaugHaugVol(s, t, r, dividends, dividendtimes, v):
    """VBA ClosedForm.bas: HaugHaugVol (tradução literal)."""
    s = _num(s)
    t = _num(t)
    r = _num(r)
    if isinstance(dividends, (list, tuple)): dividends = as_range(dividends)
    if isinstance(dividendtimes, (list, tuple)): dividendtimes = as_range(dividendtimes)
    v = _num(v)
    _ret = 0.0
    sumdividends = 0.0
    sumvolatilities = 0.0
    n = 0
    j = 0
    i = 0
    n = _cint(Application.Count(dividends))
    sumvolatilities = _cdbl(0)
    for j in _vrange(_cint(1), _cint((n + 1)), 1):
        sumdividends = _cdbl(0)
        for i in _vrange(_cint(j), _cint(n), 1):
            sumdividends = _cdbl((sumdividends + (dividends(i) * Exp(((-r) * dividendtimes(i))))))
        if _bool((j == 1)):
            sumvolatilities = _cdbl((sumvolatilities + (((((s * v) / ((s - sumdividends)))) ** 2) * dividendtimes(j))))
        elif _bool((j < (n + 1))):
            sumvolatilities = _cdbl((sumvolatilities + (((((s * v) / ((s - sumdividends)))) ** 2) * ((dividendtimes(j) - dividendtimes((j - 1)))))))
        else:
            sumvolatilities = _cdbl((sumvolatilities + ((v ** 2) * ((t - dividendtimes((j - 1)))))))
    _ret = _cdbl(Sqr((sumvolatilities / t)))
    return _ret


def GBlackScholes(callputflag, s, x, t, r, b, v):
    """VBA ClosedForm.bas: GBlackScholes (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d2 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - (v * Sqr(t))))
    if _bool(_streq(callputflag, 'c', False)):
        _ret = _cdbl((((s * Exp((((b - r)) * t))) * CND(d1)) - ((x * Exp(((-r) * t))) * CND(d2))))
    elif _bool(_streq(callputflag, 'p', False)):
        _ret = _cdbl((((x * Exp(((-r) * t))) * CND((-d2))) - ((s * Exp((((b - r)) * t))) * CND((-d1)))))
    return _ret


def ConvertingToCCRate(r, compoundings):
    """VBA Distributions.bas: ConvertingToCCRate (tradução literal)."""
    r = _num(r)
    compoundings = _num(compoundings)
    _ret = 0.0
    if _bool((compoundings == 0)):
        _ret = _cdbl(r)
    else:
        _ret = _cdbl((compoundings * Log((1 + (r / compoundings)))))
    return _ret


def CNDEV(u):
    """VBA Distributions.bas: CNDEV (tradução literal)."""
    u = _num(u)
    _ret = 0.0
    x = 0.0
    r = 0.0
    a = None
    b = None
    c = None
    a = Array(2.50662823884, (-18.61500062529), 41.39119773534, (-25.44106049637), base=0)
    b = Array((-8.4735109309), 23.08336743743, (-21.06224101826), 3.13082909833, base=0)
    c = Array(0.337475482272615, 0.976169019091719, 0.160797971491821, 0.0276438810333863, 0.0038405729373609, 0.0003951896511919, 3.21767881767818e-05, 2.888167364e-07, 3.960315187e-07, base=0)
    x = _cdbl((u - 0.5))
    if _bool((Abs(x) < 0.92)):
        r = _cdbl((x * x))
        r = _cdbl(((x * (((((((((a(3) * r) + a(2))) * r) + a(1))) * r) + a(0)))) / ((((((((((((b(3) * r) + b(2))) * r) + b(1))) * r) + b(0))) * r) + 1))))
        _ret = _cdbl(r)
        return _ret
    r = _cdbl(u)
    if _bool((x >= 0)):
        r = _cdbl((1 - u))
    r = _cdbl(Log((-Log(r))))
    r = _cdbl((c(0) + (r * ((c(1) + (r * ((c(2) + (r * (((c(3) + r) + ((c(4) + (r * ((c(5) + (r * ((c(6) + (r * ((c(7) + (r * c(8))))))))))))))))))))))))
    if _bool((x < 0)):
        r = _cdbl((-r))
    _ret = _cdbl(r)
    return _ret


def CBND2(a, b, rho):
    """VBA Distributions.bas: CBND2 (tradução literal)."""
    a = _num(a)
    b = _num(b)
    rho = _num(rho)
    _ret = 0.0
    g = 0.0
    p = 0.0
    x = None
    y = None
    sum = 0.0
    i = 0
    x = Array(0.018854042, 0.038088059, 0.0452707394, 0.038088059, 0.018854042, base=0)
    y = Array(0.04691008, 0.23076534, 0.5, 0.76923466, 0.95308992, base=0)
    sum = _cdbl(0)
    for i in _vrange(_cint(0), _cint(4), 1):
        p = _cdbl((y(i) * rho))
        g = _cdbl((1 - (p ** 2)))
        sum = _cdbl((sum + ((x(i) * Exp(((((((((2 * a) * b) * p) - (a ** 2)) - (b ** 2))) / g) / 2))) / Sqr(g))))
    _ret = _cdbl(((rho * sum) + (CND(a) * CND(b))))
    return _ret


def Max(x, y):
    """VBA Distributions.bas: Max (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Max(x, y)
    return _ret


def Min(x, y):
    """VBA Distributions.bas: Min (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Min(x, y)
    return _ret


def ND(x):
    """VBA Distributions.bas: ND (tradução literal)."""
    x = _num(x)
    _ret = 0.0
    _ret = _cdbl(((1 / Sqr((2 * Pi))) * Exp(((-(x ** 2)) / 2))))
    return _ret


def CND(x):
    """VBA Distributions.bas: CND (tradução literal)."""
    x = _num(x)
    _ret = 0.0
    y = 0.0
    exponential = 0.0
    suma = 0.0
    sumb = 0.0
    y = _cdbl(Abs(x))
    if _bool((y > 37)):
        _ret = _cdbl(0)
    else:
        exponential = _cdbl(Exp(((-(y ** 2)) / 2)))
        if _bool((y < 7.07106781186547)):
            suma = _cdbl(((0.0352624965998911 * y) + 0.700383064443688))
            suma = _cdbl(((suma * y) + 6.37396220353165))
            suma = _cdbl(((suma * y) + 33.912866078383))
            suma = _cdbl(((suma * y) + 112.079291497871))
            suma = _cdbl(((suma * y) + 221.213596169931))
            suma = _cdbl(((suma * y) + 220.206867912376))
            sumb = _cdbl(((0.0883883476483184 * y) + 1.75566716318264))
            sumb = _cdbl(((sumb * y) + 16.064177579207))
            sumb = _cdbl(((sumb * y) + 86.7807322029461))
            sumb = _cdbl(((sumb * y) + 296.564248779674))
            sumb = _cdbl(((sumb * y) + 637.333633378831))
            sumb = _cdbl(((sumb * y) + 793.826512519948))
            sumb = _cdbl(((sumb * y) + 440.413735824752))
            _ret = _cdbl(((exponential * suma) / sumb))
        else:
            suma = _cdbl((y + 0.65))
            suma = _cdbl((y + (4 / suma)))
            suma = _cdbl((y + (3 / suma)))
            suma = _cdbl((y + (2 / suma)))
            suma = _cdbl((y + (1 / suma)))
            _ret = _cdbl((exponential / ((suma * 2.506628274631))))
    if _bool((x > 0)):
        _ret = _cdbl((1 - _ret))
    return _ret


def CND2(x):
    """VBA Distributions.bas: CND2 (tradução literal)."""
    x = _num(x)
    _ret = 0.0
    if _bool((x == 0)):
        _ret = _cdbl(0.5)
    else:
        l = 0.0
        k = 0.0
        a1 = 0.31938153
        a2 = (-0.356563782)
        a3 = 1.781477937
        a4 = (-1.821255978)
        a5 = 1.330274429
        l = _cdbl(Abs(x))
        k = _cdbl((1 / ((1 + (0.2316419 * l)))))
        _ret = _cdbl((1 - (((1 / Sqr((2 * Pi))) * Exp(((-(l ** 2)) / 2))) * ((((((a1 * k) + (a2 * (k ** 2))) + (a3 * (k ** 3))) + (a4 * (k ** 4))) + (a5 * (k ** 5)))))))
        if _bool((x < 0)):
            _ret = _cdbl((1 - _ret))
    return _ret


def CBND4(a, b, rho):
    """VBA Distributions.bas: CBND4 (tradução literal)."""
    a = _num(a)
    b = _num(b)
    rho = _num(rho)
    _ret = 0.0
    i = 0
    x = None
    w = None
    h1 = 0.0
    h2 = 0.0
    lh = 0.0
    h12 = 0.0
    h3 = 0.0
    h5 = 0.0
    h6 = 0.0
    h7 = 0.0
    h8 = 0.0
    r1 = 0.0
    r2 = 0.0
    r3 = 0.0
    rr = 0.0
    aa = 0.0
    ab = 0.0
    x = Array(0.04691008, 0.23076534, 0.5, 0.76923466, 0.95308992, base=0)
    w = Array(0.018854042, 0.038088059, 0.0452707394, 0.038088059, 0.018854042, base=0)
    h1 = _cdbl(a)
    h2 = _cdbl(b)
    h12 = _cdbl(((((h1 * h1) + (h2 * h2))) / 2))
    if _bool((Abs(rho) >= 0.7)):
        r2 = _cdbl((1 - (rho * rho)))
        r3 = _cdbl(Sqr(r2))
        if _bool((rho < 0)):
            h2 = _cdbl((-h2))
        h3 = _cdbl((h1 * h2))
        h7 = _cdbl(Exp(((-h3) / 2)))
        if _bool((Abs(rho) < 1)):
            h6 = _cdbl(Abs((h1 - h2)))
            h5 = _cdbl(((h6 * h6) / 2))
            h6 = _cdbl((h6 / r3))
            aa = _cdbl((0.5 - (h3 / 8)))
            ab = _cdbl((3 - ((2 * aa) * h5)))
            lh = _cdbl(((((0.13298076 * h6) * ab) * ((1 - CND(h6)))) - ((Exp(((-h5) / r2)) * ((ab + (aa * r2)))) * 0.053051647)))
            for i in _vrange(_cint(0), _cint(4), 1):
                r1 = _cdbl((r3 * x(i)))
                rr = _cdbl((r1 * r1))
                r2 = _cdbl(Sqr((1 - rr)))
                if _bool((h7 == 0)):
                    h8 = _cdbl(0)
                else:
                    h8 = _cdbl(((Exp(((-h3) / ((1 + r2)))) / r2) / h7))
                lh = _cdbl((lh - ((w(i) * Exp(((-h5) / rr))) * (((h8 - 1) - (aa * rr))))))
        _ret = _cdbl((((lh * r3) * h7) + CND(Min(h1, h2))))
        if _bool((rho < 0)):
            _ret = _cdbl((CND(h1) - _ret))
    else:
        h3 = _cdbl((h1 * h2))
        if _bool((rho != 0)):
            for i in _vrange(_cint(0), _cint(4), 1):
                r1 = _cdbl((rho * x(i)))
                r2 = _cdbl((1 - (r1 * r1)))
                lh = _cdbl((lh + ((w(i) * Exp(((((r1 * h3) - h12)) / r2))) / Sqr(r2))))
        _ret = _cdbl(((CND(h1) * CND(h2)) + (rho * lh)))
    return _ret


def CBNDGeneral(typeflag, x, y, rho):
    """VBA Distributions.bas: CBNDGeneral (tradução literal)."""
    typeflag = _cint(typeflag)
    x = _num(x)
    y = _num(y)
    rho = _num(rho)
    _ret = 0.0
    if _bool((typeflag == 1)):
        _ret = _cdbl(CBND2(x, y, rho))
    elif _bool((typeflag == 2)):
        _ret = _cdbl(CBND3(x, y, rho))
    elif _bool((typeflag == 3)):
        _ret = _cdbl(CBND4(x, y, rho))
    elif _bool((typeflag == 4)):
        _ret = _cdbl(CBND(x, y, rho))
    return _ret


def BND(x, y, rho):
    """VBA Distributions.bas: BND (tradução literal)."""
    x = _num(x)
    y = _num(y)
    rho = _num(rho)
    _ret = 0.0
    _ret = _cdbl(((1 / (((2 * Pi) * Sqr((1 - (rho ** 2)))))) * Exp((((-1) / ((2 * ((1 - (rho ** 2)))))) * ((((x ** 2) + (y ** 2)) - (((2 * x) * y) * rho)))))))
    return _ret


def CBND(x, y, rho):
    """VBA Distributions.bas: CBND (tradução literal)."""
    x = _num(x)
    y = _num(y)
    rho = _num(rho)
    _ret = 0.0
    i = 0
    iss = 0
    lg = 0
    ng = 0
    xx = VArray([(0, 10), (0, 3)], 0.0)
    w = VArray([(0, 10), (0, 3)], 0.0)
    h = 0.0
    k = 0.0
    hk = 0.0
    hs = 0.0
    bvn = 0.0
    ass = 0.0
    asr = 0.0
    sn = 0.0
    a = 0.0
    b = 0.0
    bs = 0.0
    c = 0.0
    d = 0.0
    xs = 0.0
    rs = 0.0
    w[1, 1] = 0.17132449237917
    xx[1, 1] = (-0.932469514203152)
    w[2, 1] = 0.360761573048138
    xx[2, 1] = (-0.661209386466265)
    w[3, 1] = 0.46791393457269
    xx[3, 1] = (-0.238619186083197)
    w[1, 2] = 0.0471753363865118
    xx[1, 2] = (-0.981560634246719)
    w[2, 2] = 0.106939325995318
    xx[2, 2] = (-0.904117256370475)
    w[3, 2] = 0.160078328543346
    xx[3, 2] = (-0.769902674194305)
    w[4, 2] = 0.203167426723066
    xx[4, 2] = (-0.587317954286617)
    w[5, 2] = 0.233492536538355
    xx[5, 2] = (-0.36783149899818)
    w[6, 2] = 0.249147045813403
    xx[6, 2] = (-0.125233408511469)
    w[1, 3] = 0.0176140071391521
    xx[1, 3] = (-0.993128599185095)
    w[2, 3] = 0.0406014298003869
    xx[2, 3] = (-0.963971927277914)
    w[3, 3] = 0.0626720483341091
    xx[3, 3] = (-0.912234428251326)
    w[4, 3] = 0.0832767415767048
    xx[4, 3] = (-0.839116971822219)
    w[5, 3] = 0.10193011981724
    xx[5, 3] = (-0.746331906460151)
    w[6, 3] = 0.118194531961518
    xx[6, 3] = (-0.636053680726515)
    w[7, 3] = 0.131688638449177
    xx[7, 3] = (-0.510867001950827)
    w[8, 3] = 0.142096109318382
    xx[8, 3] = (-0.37370608871542)
    w[9, 3] = 0.149172986472604
    xx[9, 3] = (-0.227785851141645)
    w[10, 3] = 0.152753387130726
    xx[10, 3] = (-0.0765265211334973)
    if _bool((Abs(rho) < 0.3)):
        ng = _cint(1)
        lg = _cint(3)
    elif _bool((Abs(rho) < 0.75)):
        ng = _cint(2)
        lg = _cint(6)
    else:
        ng = _cint(3)
        lg = _cint(10)
    h = _cdbl((-x))
    k = _cdbl((-y))
    hk = _cdbl((h * k))
    bvn = _cdbl(0)
    if _bool((Abs(rho) < 0.925)):
        if _bool((Abs(rho) > 0)):
            hs = _cdbl(((((h * h) + (k * k))) / 2))
            asr = _cdbl(ArcSin(rho))
            for i in _vrange(_cint(1), _cint(lg), 1):
                for iss in _vrange(_cint((-1)), _cint(1), _cint(2)):
                    sn = _cdbl(Sin(((asr * (((iss * xx(i, ng)) + 1))) / 2)))
                    bvn = _cdbl((bvn + (w(i, ng) * Exp(((((sn * hk) - hs)) / ((1 - (sn * sn))))))))
            bvn = _cdbl(((bvn * asr) / ((4 * Pi))))
        bvn = _cdbl((bvn + (CND((-h)) * CND((-k)))))
    else:
        if _bool((rho < 0)):
            k = _cdbl((-k))
            hk = _cdbl((-hk))
        if _bool((Abs(rho) < 1)):
            ass = _cdbl((((1 - rho)) * ((1 + rho))))
            a = _cdbl(Sqr(ass))
            bs = _cdbl((((h - k)) ** 2))
            c = _cdbl((((4 - hk)) / 8))
            d = _cdbl((((12 - hk)) / 16))
            asr = _cdbl(((-(((bs / ass) + hk))) / 2))
            if _bool((asr > (-100))):
                bvn = _cdbl(((a * Exp(asr)) * (((1 - (((c * ((bs - ass))) * ((1 - ((d * bs) / 5)))) / 3)) + ((((c * d) * ass) * ass) / 5)))))
            if _bool(((-hk) < 100)):
                b = _cdbl(Sqr(bs))
                bvn = _cdbl((bvn - ((((Exp(((-hk) / 2)) * Sqr((2 * Pi))) * CND(((-b) / a))) * b) * ((1 - (((c * bs) * ((1 - ((d * bs) / 5)))) / 3))))))
            a = _cdbl((a / 2))
            for i in _vrange(_cint(1), _cint(lg), 1):
                for iss in _vrange(_cint((-1)), _cint(1), _cint(2)):
                    xs = _cdbl((((a * (((iss * xx(i, ng)) + 1)))) ** 2))
                    rs = _cdbl(Sqr((1 - xs)))
                    asr = _cdbl(((-(((bs / xs) + hk))) / 2))
                    if _bool((asr > (-100))):
                        bvn = _cdbl((bvn + (((a * w(i, ng)) * Exp(asr)) * (((Exp((((-hk) * ((1 - rs))) / ((2 * ((1 + rs)))))) / rs) - ((1 + ((c * xs) * ((1 + (d * xs)))))))))))
            bvn = _cdbl(((-bvn) / ((2 * Pi))))
        if _bool((rho > 0)):
            bvn = _cdbl((bvn + CND((-Max(h, k)))))
        else:
            bvn = _cdbl((-bvn))
            if _bool((k > h)):
                bvn = _cdbl(((bvn + CND(k)) - CND(h)))
    _ret = _cdbl(bvn)
    return _ret


def ArcSin(x):
    """VBA Distributions.bas: ArcSin (tradução literal)."""
    x = _num(x)
    _ret = 0.0
    if _bool((Abs(x) == 1)):
        _ret = _cdbl(((Sgn(x) * Pi) / 2))
    else:
        _ret = _cdbl(Atn((x / Sqr((1 - (x ** 2))))))
    return _ret


def CBND3(a, b, rho):
    """VBA Distributions.bas: CBND3 (tradução literal)."""
    a = _num(a)
    b = _num(b)
    rho = _num(rho)
    _ret = 0.0
    x = None
    y = None
    rho1 = 0.0
    rho2 = 0.0
    delta = 0.0
    a1 = 0.0
    b1 = 0.0
    sum = 0.0
    i = 0
    j = 0
    x = Array(0.24840615, 0.39233107, 0.21141819, 0.03324666, 0.00082485334, base=0)
    y = Array(0.10024215, 0.48281397, 1.0609498, 1.7797294, 2.6697604, base=0)
    a1 = _cdbl((a / Sqr((2 * ((1 - (rho ** 2)))))))
    b1 = _cdbl((b / Sqr((2 * ((1 - (rho ** 2)))))))
    if _bool((((a <= 0) and (b <= 0)) and (rho <= 0))):
        sum = _cdbl(0)
        for i in _vrange(_cint(0), _cint(4), 1):
            for j in _vrange(_cint(0), _cint(4), 1):
                sum = _cdbl((sum + ((x(i) * x(j)) * Exp((((a1 * (((2 * y(i)) - a1))) + (b1 * (((2 * y(j)) - b1)))) + (((2 * rho) * ((y(i) - a1))) * ((y(j) - b1))))))))
        _ret = _cdbl(((Sqr((1 - (rho ** 2))) / Pi) * sum))
    elif _bool((((a <= 0) and (b >= 0)) and (rho >= 0))):
        _ret = _cdbl((CND(a) - CBND3(a, (-b), (-rho))))
    elif _bool((((a >= 0) and (b <= 0)) and (rho >= 0))):
        _ret = _cdbl((CND(b) - CBND3((-a), b, (-rho))))
    elif _bool((((a >= 0) and (b >= 0)) and (rho <= 0))):
        _ret = _cdbl((((CND(a) + CND(b)) - 1) + CBND3((-a), (-b), rho)))
    elif _bool((((a * b) * rho) > 0)):
        rho1 = _cdbl((((((rho * a) - b)) * Sgn(a)) / Sqr((((a ** 2) - (((2 * rho) * a) * b)) + (b ** 2)))))
        rho2 = _cdbl((((((rho * b) - a)) * Sgn(b)) / Sqr((((a ** 2) - (((2 * rho) * a) * b)) + (b ** 2)))))
        delta = _cdbl((((1 - (Sgn(a) * Sgn(b)))) / 4))
        _ret = _cdbl(((CBND3(a, 0, rho1) + CBND3(b, 0, rho2)) - delta))
    return _ret


def CRRBinomial(ameeurflag, callputflag, s, x, t, r, b, v, n):
    """VBA TreeModels.bas: CRRBinomial (tradução literal)."""
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    _ret = 0.0
    optionvalue = None
    u = 0.0
    d = 0.0
    p = 0.0
    dt = 0.0
    df = 0.0
    i = 0
    j = 0
    z = 0
    optionvalue = VArray([(0, (n + 1))], 0.0)
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    dt = _cdbl((t / n))
    u = _cdbl(Exp((v * Sqr(dt))))
    d = _cdbl((1 / u))
    p = _cdbl((((Exp((b * dt)) - d)) / ((u - d))))
    df = _cdbl(Exp(((-r) * dt)))
    for i in _vrange(_cint(0), _cint(n), 1):
        optionvalue[i] = Max(0, (z * ((((s * _pow(u, i)) * _pow(d, ((n - i)))) - x))))
    for j in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for i in _vrange(_cint(0), _cint(j), 1):
            if _bool(_streq(ameeurflag, 'e', True)):
                optionvalue[i] = ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df)
            elif _bool(_streq(ameeurflag, 'a', True)):
                optionvalue[i] = Max(((z * ((((s * _pow(u, i)) * _pow(d, (Abs((i - j))))) - x)))), ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df))
    _ret = _cdbl(optionvalue(0))
    return _ret


def DiscreteDividendYield(ameeurflag, callputflag, s, x, t, r, v, n, dividendtimes, dividends):
    """VBA TreeModels.bas: DiscreteDividendYield (tradução literal)."""
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    v = _num(v)
    n = _cint(n)
    _ret = None
    returnvalue = None
    stepsdividend = None
    st = None
    optionvalue = None
    i = 0
    j = 0
    m = 0
    z = 0
    ndividends = 0
    df = 0.0
    dt = 0.0
    p = 0.0
    u = 0.0
    uu = 0.0
    d = 0.0
    sumdividends = 0.0
    ndividends = _cint(Application.Count(dividendtimes))
    if _bool((ndividends == 0)):
        _ret = CRRBinomial(ameeurflag, callputflag, s, x, t, r, r, v, n)
        return _ret
    returnvalue = VArray([(0, 3)], 0.0)
    stepsdividend = VArray([(0, ndividends)], 0.0)
    st = VArray([(0, (n + 2))], 0.0)
    optionvalue = VArray([(0, (n + 2))], 0.0)
    dt = _cdbl((t / n))
    df = _cdbl(Exp(((-r) * ((t / n)))))
    u = _cdbl(Exp((v * Sqr((t / n)))))
    d = _cdbl((1 / u))
    uu = _cdbl((u ** 2))
    p = _cdbl((((Exp((r * dt)) - d)) / ((u - d))))
    z = _cint(1)
    if _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    sumdividends = _cdbl(1)
    for i in _vrange(_cint(0), _cint((ndividends - 1)), 1):
        stepsdividend[i] = Int(((dividendtimes((i + 1)) / t) * n))
        sumdividends = _cdbl((sumdividends * ((1 - dividends((i + 1))))))
    for i in _vrange(_cint(0), _cint(n), 1):
        st[i] = (((s * _pow(u, i)) * _pow(d, ((n - i)))) * sumdividends)
        optionvalue[i] = Max((z * ((st(i) - x))), 0)
    for j in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for m in _vrange(_cint(0), _cint(ndividends), 1):
            if _bool((j == stepsdividend(m))):
                for i in _vrange(_cint(0), _cint(j), 1):
                    st[i] = (st(i) / ((1 - dividends((m + 1)))))
        for i in _vrange(_cint(0), _cint(j), 1):
            st[i] = (d * st((i + 1)))
            optionvalue[i] = ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df)
            if _bool(_streq(ameeurflag, 'a', True)):
                optionvalue[i] = Max(optionvalue(i), (z * ((st(i) - x))))
        if _bool((j == 2)):
            returnvalue[2] = ((((((optionvalue(2) - optionvalue(1))) / (((s * (u ** 2)) - s))) - (((optionvalue(1) - optionvalue(0))) / ((s - (s * (d ** 2))))))) / ((0.5 * (((s * (u ** 2)) - (s * (d ** 2)))))))
            returnvalue[3] = optionvalue(1)
        if _bool((j == 1)):
            returnvalue[1] = (((optionvalue(1) - optionvalue(0))) / (((s * u) - (s * d))))
    returnvalue[0] = optionvalue(0)
    returnvalue[3] = ((((returnvalue(3) - optionvalue(0))) / ((2 * dt))) / 365)
    _ret = Application.Transpose(returnvalue())
    return _ret


def BinomialDiscreteDividends(callputflag, ameeurflag, s, x, t, r, v, n, cashdividends=MISSING, dividendtimes=MISSING):
    """VBA TreeModels.bas: BinomialDiscreteDividends (tradução literal)."""
    callputflag = _str(callputflag)
    ameeurflag = _str(ameeurflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    v = _num(v)
    n = _cint(n)
    if isinstance(cashdividends, (list, tuple)): cashdividends = as_range(cashdividends)
    if isinstance(dividendtimes, (list, tuple)): dividendtimes = as_range(dividendtimes)
    _ret = None
    tmpdividendtimes = None
    tmpcashdividends = None
    stockpricenode = None
    optionvaluenode = None
    noofdividends = 0
    binary = 0
    df = 0.0
    dt = 0.0
    u = 0.0
    d = 0.0
    uu = 0.0
    p = 0.0
    z = 0.0
    i = 0
    j = 0
    stepsbeforedividend = 0
    dividendamount = 0.0
    valuenotexercising = 0.0
    if _bool(_vor((dividendtimes is MISSING), IsEmpty(dividendtimes))):
        noofdividends = _cint(0)
    else:
        noofdividends = _cint(Application.Count(dividendtimes))
    if _bool((noofdividends == 0)):
        _ret = CRRBinomial(ameeurflag, callputflag, s, x, t, r, r, v, n)
        return _ret
    tmpdividendtimes = VArray([(1, noofdividends)], None)
    tmpcashdividends = VArray([(1, noofdividends)], None)
    if _bool(_streq(callputflag, 'c', True)):
        binary = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        binary = _cint((-1))
    dt = _cdbl((t / n))
    df = _cdbl(Exp(((-r) * dt)))
    u = _cdbl(Exp((v * Sqr(dt))))
    d = _cdbl((1 / u))
    uu = _cdbl((u ** 2))
    p = _cdbl((((Exp((r * dt)) - d)) / ((u - d))))
    dividendamount = _cdbl(cashdividends(1))
    for i in _vrange(_cint(1), _cint((noofdividends - 1)), _cint(1)):
        tmpcashdividends[i] = cashdividends((i + 1))
        tmpdividendtimes[i] = (dividendtimes((i + 1)) - dividendtimes(1))
    stepsbeforedividend = _cint(Int(((dividendtimes(1) / t) * n)))
    stockpricenode = VArray([(1, (stepsbeforedividend + 2))], 0.0)
    optionvaluenode = VArray([(1, (stepsbeforedividend + 2))], 0.0)
    stockpricenode[1] = (s * _pow(d, stepsbeforedividend))
    for i in _vrange(_cint(2), _cint((stepsbeforedividend + 1)), _cint(1)):
        stockpricenode[i] = (stockpricenode((i - 1)) * uu)
    for i in _vrange(_cint(1), _cint((stepsbeforedividend + 1)), _cint(1)):
        valuenotexercising = _cdbl(BinomialDiscreteDividends(callputflag, ameeurflag, (stockpricenode(i) - dividendamount), x, (t - dividendtimes(1)), r, v, (n - stepsbeforedividend), tmpcashdividends, tmpdividendtimes))
        if _bool(_streq(ameeurflag, 'a', True)):
            optionvaluenode[i] = Max(valuenotexercising, (binary * ((stockpricenode(i) - x))))
        elif _bool(_streq(ameeurflag, 'e', True)):
            optionvaluenode[i] = valuenotexercising
    for j in _vrange(_cint(stepsbeforedividend), _cint(1), _cint((-1))):
        for i in _vrange(_cint(1), _cint((j + 1)), _cint(1)):
            stockpricenode[i] = (d * stockpricenode((i + 1)))
            if _bool(_streq(ameeurflag, 'a', True)):
                optionvaluenode[i] = Max(((((p * optionvaluenode((i + 1))) + (((1 - p)) * optionvaluenode(i)))) * df), (binary * ((stockpricenode(i) - x))))
            elif _bool(_streq(ameeurflag, 'e', True)):
                optionvaluenode[i] = ((((p * optionvaluenode((i + 1))) + (((1 - p)) * optionvaluenode(i)))) * df)
    _ret = optionvaluenode(1)
    return _ret
