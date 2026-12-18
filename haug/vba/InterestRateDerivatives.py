"""Tradução literal do VBA de InterestRateDerivatives.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def YieldVolToPriceVol(yieldvol, duration, bondyield):
    """VBA FixedIncome.bas: YieldVolToPriceVol (tradução literal)."""
    yieldvol = _num(yieldvol)
    duration = _num(duration)
    bondyield = _num(bondyield)
    _ret = 0.0
    _ret = _cdbl((((yieldvol * bondyield) * duration) / ((1 + bondyield))))
    return _ret


def PriceVolToYieldVol(pricevol, duration, bondyield):
    """VBA FixedIncome.bas: PriceVolToYieldVol (tradução literal)."""
    pricevol = _num(pricevol)
    duration = _num(duration)
    bondyield = _num(bondyield)
    _ret = 0.0
    _ret = _cdbl((pricevol / (((bondyield * duration) / ((1 + bondyield))))))
    return _ret


def Swaption(callputflag, t1, m, f, x, t, r, v):
    """VBA FixedIncome.bas: Swaption (tradução literal)."""
    callputflag = _str(callputflag)
    t1 = _num(t1)
    m = _num(m)
    f = _num(f)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d2 = 0.0
    d1 = _cdbl((((Log((f / x)) + (((v ** 2) / 2) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - (v * Sqr(t))))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl(((((((1 - (1 / _pow(((1 + (f / m))), ((t1 * m)))))) / f)) * Exp(((-r) * t))) * (((f * CND(d1)) - (x * CND(d2))))))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl(((((((1 - (1 / _pow(((1 + (f / m))), ((t1 * m)))))) / f)) * Exp(((-r) * t))) * (((x * CND((-d2))) - (f * CND((-d1)))))))
    return _ret


def ESwaption(outputflag, callputflag, t1, m, f, x, t, r, v):
    """VBA FixedIncome.bas: ESwaption (tradução literal)."""
    outputflag = _str(outputflag)
    callputflag = _str(callputflag)
    t1 = _num(t1)
    m = _num(m)
    f = _num(f)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    v = _num(v)
    _ret = 0.0
    if _bool(_streq(outputflag, 'p', True)):
        _ret = _cdbl(Swaption(callputflag, t1, m, f, x, t, r, v))
    elif _bool(_streq(outputflag, 'd', True)):
        _ret = _cdbl((((Swaption(callputflag, t1, m, (f + 0.001), x, t, r, v) - Swaption(callputflag, t1, m, (f - 0.001), x, t, r, v))) / (20)))
    elif _bool(_streq(outputflag, 'v', True)):
        _ret = _cdbl((((Swaption(callputflag, t1, m, f, x, t, r, (v + 0.01)) - Swaption(callputflag, t1, m, f, x, t, r, (v - 0.01)))) / ((200 * 0.01))))
    elif _bool(_streq(outputflag, 't', True)):
        _ret = _cdbl((Swaption(callputflag, t1, m, f, x, (t - (1 / 365)), r, v) - Swaption(callputflag, t1, m, f, x, t, r, v)))
    elif _bool(_streq(outputflag, 'r', True)):
        _ret = _cdbl((((Swaption(callputflag, t1, m, f, x, t, (r + 0.01), v) - Swaption(callputflag, t1, m, f, x, t, (r - 0.01), v))) / ((200 * 0.01))))
    return _ret


def MoneyMarketFuturesOption(callputflag, f, x, t, r, v):
    """VBA FixedIncome.bas: MoneyMarketFuturesOption (tradução literal)."""
    callputflag = _str(callputflag)
    f = _num(f)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d2 = 0.0
    f = _cdbl((100 - f))
    x = _cdbl((100 - x))
    d1 = _cdbl((((Log((f / x)) + (((v ** 2) / 2) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - (v * Sqr(t))))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((Exp(((-r) * t)) * (((x * CND((-d2))) - (f * CND((-d1)))))))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl((Exp(((-r) * t)) * (((f * CND(d1)) - (x * CND(d2))))))
    return _ret


def VasicekBondOption(callputflag, f, x, tau, t, r, theta, kappa, v):
    """VBA FixedIncome.bas: VasicekBondOption (tradução literal)."""
    callputflag = _str(callputflag)
    f = _num(f)
    x = _num(x)
    tau = _num(tau)
    t = _num(t)
    r = _num(r)
    theta = _num(theta)
    kappa = _num(kappa)
    v = _num(v)
    _ret = 0.0
    ptt = 0.0
    pt_tau = 0.0
    h = 0.0
    vp = 0.0
    x = _cdbl((x / f))
    ptt = _cdbl(VasicekBondPrice(0, t, r, theta, kappa, v))
    pt_tau = _cdbl(VasicekBondPrice(0, tau, r, theta, kappa, v))
    vp = _cdbl(((Sqr((((v ** 2) * ((1 - Exp((((-2) * kappa) * t))))) / ((2 * kappa)))) * ((1 - Exp(((-kappa) * ((tau - t))))))) / kappa))
    h = _cdbl((((1 / vp) * Log((pt_tau / ((ptt * x))))) + (vp / 2)))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((f * (((pt_tau * CND(h)) - ((x * ptt) * CND((h - vp)))))))
    else:
        _ret = _cdbl((f * ((((x * ptt) * CND(((-h) + vp))) - (pt_tau * CND((-h)))))))
    return _ret


def VasicekBondPrice(t1, t, r, theta, kappa, v):
    """VBA FixedIncome.bas: VasicekBondPrice (tradução literal)."""
    t1 = _num(t1)
    t = _num(t)
    r = _num(r)
    theta = _num(theta)
    kappa = _num(kappa)
    v = _num(v)
    _ret = 0.0
    btt = 0.0
    att = 0.0
    ptt = 0.0
    btt = _cdbl((((1 - Exp(((-kappa) * ((t - t1)))))) / kappa))
    att = _cdbl(Exp(((((((btt - t) + t1)) * ((((kappa ** 2) * theta) - ((v ** 2) / 2)))) / (kappa ** 2)) - (((v ** 2) * (btt ** 2)) / ((4 * kappa))))))
    ptt = _cdbl((att * Exp(((-btt) * r))))
    _ret = _cdbl(ptt)
    return _ret


def MMFutures(f, t1, v, basis, tau, kappa):
    """VBA FixedIncome.bas: MMFutures (tradução literal)."""
    f = _num(f)
    t1 = _num(t1)
    v = _num(v)
    basis = _num(basis)
    tau = _num(tau)
    kappa = _num(kappa)
    _ret = 0.0
    z = 0.0
    t2 = 0.0
    t2 = _cdbl((t1 + (tau / 365)))
    if _bool((kappa == 0)):
        z = _cdbl(((((v ** 2) * t1) * (((t2 - t1)) ** 2)) + ((((v ** 2) / 2) * (t1 ** 2)) * ((t2 - t1)))))
    else:
        z = _cdbl((((((v ** 2) * ((1 - Exp((((-2) * kappa) * t1))))) / ((2 * kappa))) * (((((1 - Exp(((-kappa) * ((t2 - t1)))))) / kappa)) ** 2)) + ((((v ** 2) / ((2 * (kappa ** 3)))) * ((1 - Exp(((-kappa) * ((t2 - t1))))))) * (((1 - Exp(((-kappa) * t1)))) ** 2))))
    _ret = _cdbl((f + (((1 - Exp((-z)))) * (((100 - f) + ((100 * basis) / tau))))))
    return _ret


def BDTYieldOnly(returnflag, v, n, t, inputzerorates, yieldmatu):
    """VBA FixedIncome.bas: BDTYieldOnly (tradução literal)."""
    returnflag = _str(returnflag)
    v = _num(v)
    n = _cint(n)
    t = _num(t)
    if isinstance(inputzerorates, (list, tuple)): inputzerorates = as_range(inputzerorates)
    if isinstance(yieldmatu, (list, tuple)): yieldmatu = as_range(yieldmatu)
    _ret = None
    zeror = None
    zerobond = None
    u = None
    r = None
    lambda_ = None
    df = None
    dt = 0.0
    epsilon = 0.0
    pi = 0.0
    di = 0.0
    i = 0
    j = 0
    m = 0
    zeror = VArray([(0, (n + 1))], 0.0)
    r = VArray([(0, (n * 2)), (0, (n * 2))], 0.0)
    lambda_ = VArray([(0, (n * 2)), (0, (n * 2))], 0.0)
    zerobond = VArray([(0, (n + 1))], 0.0)
    u = VArray([(0, n)], 0.0)
    df = VArray([(0, (n * 2)), (0, (n * 2))], 0.0)
    dt = _cdbl((t / ((n + 1))))
    for i in _vrange(_cint(1), _cint((n + 1)), 1):
        zeror[i] = inputzerorates(i)
        zerobond[i] = (1 / _pow(((1 + (zeror(i) * dt))), (i)))
    lambda_[0, 0] = 1
    u[0] = zeror(1)
    r[0, 0] = zeror(1)
    df[0, 0] = (1 / ((1 + (r(0, 0) * dt))))
    for i in _vrange(_cint(1), _cint(n), 1):
        lambda_[i, 0] = ((0.5 * lambda_((i - 1), 0)) * df((i - 1), 0))
        lambda_[i, i] = ((0.5 * lambda_((i - 1), (i - 1))) * df((i - 1), (i - 1)))
        for j in _vrange(_cint(1), _cint((i - 1)), 1):
            lambda_[i, j] = (((0.5 * lambda_((i - 1), (j - 1))) * df((i - 1), (j - 1))) + ((0.5 * lambda_((i - 1), j)) * df((i - 1), j)))
        u[i] = u((i - 1))
        di = _cdbl(0)
        pi = _cdbl(0)
        for j in _vrange(_cint(0), _cint(i), 1):
            m = _cint(((j * 2) - i))
            pi = _cdbl((pi + (lambda_(i, j) / ((1 + ((u(i) * Exp(((v * m) * Sqr(dt)))) * dt))))))
            di = _cdbl((di - ((lambda_(i, j) * ((Exp(((v * m) * Sqr(dt))) * dt))) / (((1 + ((u(i) * Exp(((v * m) * Sqr(dt)))) * dt))) ** 2))))
        epsilon = _cdbl(1e-09)
        while _bool((Abs((pi - zerobond((i + 1)))) > epsilon)):
            u[i] = (u(i) - (((pi - zerobond((i + 1)))) / di))
            di = _cdbl(0)
            pi = _cdbl(0)
            for j in _vrange(_cint(0), _cint(i), 1):
                m = _cint(((-i) + (j * 2)))
                pi = _cdbl((pi + (lambda_(i, j) / ((1 + ((u(i) * Exp(((v * m) * Sqr(dt)))) * dt))))))
                di = _cdbl((di - ((lambda_(i, j) * ((Exp(((v * m) * Sqr(dt))) * dt))) / (((1 + ((u(i) * Exp(((v * m) * Sqr(dt)))) * dt))) ** 2))))
        for j in _vrange(_cint(0), _cint(i), 1):
            m = _cint((((-i) + (j * 2))))
            r[i, j] = (u(i) * Exp(((v * m) * Sqr(dt))))
            df[i, j] = (1 / ((1 + (r(i, j) * dt))))
    if _bool(_streq(returnflag, 'r', True)):
        _ret = Application.Transpose(r())
    elif _bool(_streq(returnflag, 'd', True)):
        _ret = Application.Transpose(df())
    elif _bool(_streq(returnflag, 'a', True)):
        _ret = Application.Transpose(lambda_())
    return _ret


def ConvertingToCCRate(r, compoundings):
    """VBA Distribution.bas: ConvertingToCCRate (tradução literal)."""
    r = _num(r)
    compoundings = _num(compoundings)
    _ret = 0.0
    if _bool((compoundings == 0)):
        _ret = _cdbl(r)
    else:
        _ret = _cdbl((compoundings * Log((1 + (r / compoundings)))))
    return _ret


def CNDEV(u):
    """VBA Distribution.bas: CNDEV (tradução literal)."""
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
    """VBA Distribution.bas: CBND2 (tradução literal)."""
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
    """VBA Distribution.bas: Max (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Max(x, y)
    return _ret


def Min(x, y):
    """VBA Distribution.bas: Min (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Min(x, y)
    return _ret


def ND(x):
    """VBA Distribution.bas: ND (tradução literal)."""
    x = _num(x)
    _ret = 0.0
    _ret = _cdbl(((1 / Sqr((2 * Pi))) * Exp(((-(x ** 2)) / 2))))
    return _ret


def CND(x):
    """VBA Distribution.bas: CND (tradução literal)."""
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
    """VBA Distribution.bas: CND2 (tradução literal)."""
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
    """VBA Distribution.bas: CBND4 (tradução literal)."""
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
    """VBA Distribution.bas: CBNDGeneral (tradução literal)."""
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
    """VBA Distribution.bas: BND (tradução literal)."""
    x = _num(x)
    y = _num(y)
    rho = _num(rho)
    _ret = 0.0
    _ret = _cdbl(((1 / (((2 * Pi) * Sqr((1 - (rho ** 2)))))) * Exp((((-1) / ((2 * ((1 - (rho ** 2)))))) * ((((x ** 2) + (y ** 2)) - (((2 * x) * y) * rho)))))))
    return _ret


def CBND(x, y, rho):
    """VBA Distribution.bas: CBND (tradução literal)."""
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
    """VBA Distribution.bas: ArcSin (tradução literal)."""
    x = _num(x)
    _ret = 0.0
    if _bool((Abs(x) == 1)):
        _ret = _cdbl(((Sgn(x) * Pi) / 2))
    else:
        _ret = _cdbl(Atn((x / Sqr((1 - (x ** 2))))))
    return _ret


def CBND3(a, b, rho):
    """VBA Distribution.bas: CBND3 (tradução literal)."""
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
