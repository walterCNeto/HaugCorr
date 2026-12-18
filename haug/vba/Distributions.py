"""Tradução literal do VBA de Distributions.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def CTND(limit1, limit2, limit3, sigma1, sigma2, sigma3):
    """VBA Trivariat.bas: CTND (tradução literal)."""
    limit1 = _num(limit1)
    limit2 = _num(limit2)
    limit3 = _num(limit3)
    sigma1 = _num(sigma1)
    sigma2 = _num(sigma2)
    sigma3 = _num(sigma3)
    _ret = 0.0
    tail = False
    sq21 = 0.0
    sq31 = 0.0
    rho = 0.0
    b1 = 0.0
    b2 = 0.0
    b3 = 0.0
    b2p = 0.0
    b3p = 0.0
    rho21 = 0.0
    rho31 = 0.0
    rho32 = 0.0
    sqtwpi = 2.506628274631
    xcut = (-8.5)
    eps = 5e-16
    b1 = _cdbl(limit1)
    b2 = _cdbl(limit2)
    b3 = _cdbl(limit3)
    rho21 = _cdbl(sigma1)
    rho31 = _cdbl(sigma2)
    rho32 = _cdbl(sigma3)
    if _bool((Abs(b2) > Max(Abs(b1), Abs(b3)))):
        b1 = _cdbl(b2)
        b2 = _cdbl(limit1)
        rho31 = _cdbl(rho32)
        rho32 = _cdbl(sigma2)
    elif _bool((Abs(b3) > Max(Abs(b1), Abs(b2)))):
        b1 = _cdbl(b3)
        b3 = _cdbl(limit1)
        rho21 = _cdbl(rho32)
        rho32 = _cdbl(sigma1)
    tail = False
    if _bool((b1 > 0)):
        tail = True
        b1 = _cdbl((-b1))
        rho21 = _cdbl((-rho21))
        rho31 = _cdbl((-rho31))
    if _bool((b1 > xcut)):
        if _bool(((2 * Abs(rho21)) < 1)):
            sq21 = _cdbl(Sqr((1 - (rho21 ** 2))))
        else:
            sq21 = _cdbl(Sqr((((1 - rho21)) * ((1 + rho21)))))
        if _bool(((2 * Abs(rho31)) < 1)):
            sq31 = _cdbl(Sqr((1 - (rho31 ** 2))))
        else:
            sq31 = _cdbl(Sqr((((1 - rho31)) * ((1 + rho31)))))
        rho = _cdbl((((rho32 - (rho21 * rho31))) / ((sq21 * sq31))))
        b2p = _cdbl((b2 / sq21))
        rho21 = _cdbl((rho21 / sq21))
        b3p = _cdbl((b3 / sq31))
        rho31 = _cdbl((rho31 / sq31))
        _ret = _cdbl((ADONED(xcut, b1, eps, b2p, b3p, rho21, rho31, rho) / sqtwpi))
    else:
        _ret = _cdbl(0)
    if _bool((tail == True)):
        _ret = _cdbl((CBND(b2, b3, rho32) - _ret))
    return _ret


def Max(x, y):
    """VBA Distributions.bas: Max (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Max(x, y)
    return _ret


def TRVFND(t, b2, b3, rho21, rho31, rho):
    """VBA Trivariat.bas: TRVFND (tradução literal)."""
    t = _num(t)
    b2 = _num(b2)
    b3 = _num(b3)
    rho21 = _num(rho21)
    rho31 = _num(rho31)
    rho = _num(rho)
    _ret = None
    _ret = (Exp((((-t) * t) / 2)) * CBND((((-t) * rho21) + b2), (((-t) * rho31) + b3), rho))
    return _ret


def ADONED(*args, **kw):
    raise NotImplementedError("sobrou ['IM'] em 10 IM")


def KRNRDD(a, b, abserr, b2p, b3p, rho21, rho31, rho):
    """VBA Trivariat.bas: KRNRDD (tradução literal)."""
    a = _num(a)
    b = _num(b)
    abserr = _num(abserr)
    b2p = _num(b2p)
    b3p = _num(b3p)
    rho21 = _num(rho21)
    rho31 = _num(rho31)
    rho = _num(rho)
    _ret = 0.0
    abscis = 0.0
    center = 0.0
    fc = 0.0
    funsum = 0.0
    hflgth = 0.0
    resltg = 0.0
    resltk = 0.0
    j = 0
    n = 11
    wg = VArray([(0, (((n + 1)) / 2))], 0.0)
    wgk = VArray([(0, n)], 0.0)
    xgk = VArray([(0, n)], 0.0)
    wg[1] = 0.0556685671161745
    wg[2] = 0.125580369464905
    wg[3] = 0.186290210927735
    wg[4] = 0.233193764591991
    wg[5] = 0.262804544510248
    wg[0] = 0.272925086777901
    xgk[1] = 0.996369613889543
    xgk[2] = 0.978228658146057
    xgk[3] = 0.941677108578068
    xgk[4] = 0.887062599768095
    xgk[5] = 0.816057456656221
    xgk[6] = 0.730152005574049
    xgk[7] = 0.630599520161965
    xgk[8] = 0.519096129206812
    xgk[9] = 0.397944140952378
    xgk[10] = 0.269543155952345
    xgk[11] = 0.136113000799362
    xgk[0] = 0
    wgk[1] = 0.00976544104596129
    wgk[2] = 0.0271565546821044
    wgk[3] = 0.0458293785644267
    wgk[4] = 0.0630974247503748
    wgk[5] = 0.0786645719322276
    wgk[6] = 0.0929530985969007
    wgk[7] = 0.105872074481389
    wgk[8] = 0.116739502461047
    wgk[9] = 0.125158799100319
    wgk[10] = 0.131280684229806
    wgk[11] = 0.135193572799885
    wgk[0] = 0.136577794711118
    hflgth = _cdbl((((b - a)) / 2))
    center = _cdbl((((b + a)) / 2))
    fc = _cdbl(TRVFND(center, b2p, b3p, rho21, rho31, rho))
    resltg = _cdbl((fc * wg(0)))
    resltk = _cdbl((fc * wgk(0)))
    for j in _vrange(_cint(1), _cint(n), 1):
        abscis = _cdbl((hflgth * xgk(j)))
        funsum = _cdbl((TRVFND((center - abscis), b2p, b3p, rho21, rho31, rho) + TRVFND((center + abscis), b2p, b3p, rho21, rho31, rho)))
        resltk = _cdbl((resltk + (wgk(j) * funsum)))
        if _bool((_mod(j, 2) == 0)):
            resltg = _cdbl((resltg + (wg((j / 2)) * funsum)))
    _ret = _cdbl((resltk * hflgth))
    abserr = _cdbl((3 * Abs((((resltk - resltg)) * hflgth))))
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


# ---------------------------------------------------------------------------
# Traduções manuais (tools/manual/Distributions.py). O VBA original usa
# GoTo para trás (ADONED) e devolve o erro do Kronrod por ByRef (KRNRDD);
# a lógica abaixo é a mesma do VBA, linha a linha.

def KRNRDD(a, b, abserr, b2p, b3p, rho21, rho31, rho):
    """VBA Trivariat.bas: KRNRDD. `abserr` é uma lista de 1 elemento (ByRef)."""
    a, b = _num(a), _num(b)
    wg = [0.272925086777901, 0.0556685671161745, 0.125580369464905,
          0.186290210927735, 0.233193764591991, 0.262804544510248]
    xgk = [0.0, 0.996369613889543, 0.978228658146057, 0.941677108578068,
           0.887062599768095, 0.816057456656221, 0.730152005574049,
           0.630599520161965, 0.519096129206812, 0.397944140952378,
           0.269543155952345, 0.136113000799362]
    wgk = [0.136577794711118, 0.00976544104596129, 0.0271565546821044,
           0.0458293785644267, 0.0630974247503748, 0.0786645719322276,
           0.0929530985969007, 0.105872074481389, 0.116739502461047,
           0.125158799100319, 0.131280684229806, 0.135193572799885]
    hflgth = (b - a) / 2
    center = (b + a) / 2
    fc = TRVFND(center, b2p, b3p, rho21, rho31, rho)
    resltg = fc * wg[0]
    resltk = fc * wgk[0]
    for j in range(1, 12):
        abscis = hflgth * xgk[j]
        funsum = (TRVFND(center - abscis, b2p, b3p, rho21, rho31, rho)
                  + TRVFND(center + abscis, b2p, b3p, rho21, rho31, rho))
        resltk += wgk[j] * funsum
        if j % 2 == 0:
            resltg += wg[j // 2] * funsum
    if isinstance(abserr, list):
        abserr[0] = 3 * abs((resltk - resltg) * hflgth)
    return resltk * hflgth


def ADONED(a, b, tol, b2p, b3p, rho21, rho31, rho):
    """VBA Trivariat.bas: ADONED (integração adaptativa global, GoTo 10 → laço)."""
    nl = 100
    ei = [0.0] * (nl + 1)
    ai = [0.0] * (nl + 1)
    bi = [0.0] * (nl + 1)
    fi = [0.0] * (nl + 1)
    ip = 1
    ai[ip] = _num(a)
    bi[ip] = _num(b)
    e = [ei[ip]]
    fi[ip] = KRNRDD(ai[ip], bi[ip], e, b2p, b3p, rho21, rho31, rho)
    ei[ip] = e[0]
    im = 1
    while True:
        im += 1
        bi[im] = bi[ip]
        ai[im] = (ai[ip] + bi[ip]) / 2
        bi[ip] = ai[im]
        fin = fi[ip]
        e = [ei[ip]]
        fi[ip] = KRNRDD(ai[ip], bi[ip], e, b2p, b3p, rho21, rho31, rho)
        ei[ip] = e[0]
        e = [ei[im]]
        fi[im] = KRNRDD(ai[im], bi[im], e, b2p, b3p, rho21, rho31, rho)
        ei[im] = e[0]
        err = abs(fin - fi[ip] - fi[im]) / 2
        ei[ip] += err
        ei[im] += err
        ip = 1
        err = 0.0
        fin = 0.0
        for i in range(1, im + 1):
            if ei[i] > ei[ip]:
                ip = i
            fin += fi[i]
            err += ei[i]
        if not (err > tol and im < nl):
            break
    return fin
