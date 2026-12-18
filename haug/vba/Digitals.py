"""Tradução literal do VBA de Digitals.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def ConvertingToCCRate(r, compoundings):
    """VBA Distiributions.bas: ConvertingToCCRate (tradução literal)."""
    r = _num(r)
    compoundings = _num(compoundings)
    _ret = 0.0
    if _bool((compoundings == 0)):
        _ret = _cdbl(r)
    else:
        _ret = _cdbl((compoundings * Log((1 + (r / compoundings)))))
    return _ret


def CNDEV(u):
    """VBA Distiributions.bas: CNDEV (tradução literal)."""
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
    """VBA Distiributions.bas: CBND2 (tradução literal)."""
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
    """VBA Distiributions.bas: Max (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Max(x, y)
    return _ret


def Min(x, y):
    """VBA Distiributions.bas: Min (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Min(x, y)
    return _ret


def ND(x):
    """VBA Distiributions.bas: ND (tradução literal)."""
    x = _num(x)
    _ret = 0.0
    _ret = _cdbl(((1 / Sqr((2 * Pi))) * Exp(((-(x ** 2)) / 2))))
    return _ret


def CND(x):
    """VBA Distiributions.bas: CND (tradução literal)."""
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
    """VBA Distiributions.bas: CND2 (tradução literal)."""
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
    """VBA Distiributions.bas: CBND4 (tradução literal)."""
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
    """VBA Distiributions.bas: CBNDGeneral (tradução literal)."""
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
    """VBA Distiributions.bas: BND (tradução literal)."""
    x = _num(x)
    y = _num(y)
    rho = _num(rho)
    _ret = 0.0
    _ret = _cdbl(((1 / (((2 * Pi) * Sqr((1 - (rho ** 2)))))) * Exp((((-1) / ((2 * ((1 - (rho ** 2)))))) * ((((x ** 2) + (y ** 2)) - (((2 * x) * y) * rho)))))))
    return _ret


def CBND(x, y, rho):
    """VBA Distiributions.bas: CBND (tradução literal)."""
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
    """VBA Distiributions.bas: ArcSin (tradução literal)."""
    x = _num(x)
    _ret = 0.0
    if _bool((Abs(x) == 1)):
        _ret = _cdbl(((Sgn(x) * Pi) / 2))
    else:
        _ret = _cdbl(Atn((x / Sqr((1 - (x ** 2))))))
    return _ret


def CBND3(a, b, rho):
    """VBA Distiributions.bas: CBND3 (tradução literal)."""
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


def BisectionAlgorithm(callputflag, s, x, t, r, b, cm):
    """VBA PlainVanilla.bas: BisectionAlgorithm (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    cm = _num(cm)
    _ret = 0.0
    vlow = 0.0
    vhigh = 0.0
    vi = 0.0
    clow = 0.0
    chigh = 0.0
    epsilon = 0.0
    counter = 0
    vlow = _cdbl(0.01)
    vhigh = _cdbl(2)
    epsilon = _cdbl(1e-08)
    clow = _cdbl(GBlackScholes(callputflag, s, x, t, r, b, vlow))
    chigh = _cdbl(GBlackScholes(callputflag, s, x, t, r, b, vhigh))
    counter = _cint(0)
    vi = _cdbl((vlow + ((((cm - clow)) * ((vhigh - vlow))) / ((chigh - clow)))))
    while _bool((Abs((cm - GBlackScholes(callputflag, s, x, t, r, b, vi))) > epsilon)):
        if _bool((counter > 100)):
            _ret = _cdbl((-1))
            return _ret
        if _bool((GBlackScholes(callputflag, s, x, t, r, b, vi) < cm)):
            vlow = _cdbl(vi)
        else:
            vhigh = _cdbl(vi)
        clow = _cdbl(GBlackScholes(callputflag, s, x, t, r, b, vlow))
        chigh = _cdbl(GBlackScholes(callputflag, s, x, t, r, b, vhigh))
        vi = _cdbl((vlow + ((((cm - clow)) * ((vhigh - vlow))) / ((chigh - clow)))))
    _ret = _cdbl(vi)
    return _ret


def BlackScholes(callputflag, s, x, t, r, v):
    """VBA PlainVanilla.bas: BlackScholes (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d2 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((r + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - (v * Sqr(t))))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl(((s * CND(d1)) - ((x * Exp(((-r) * t))) * CND(d2))))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl((((x * Exp(((-r) * t))) * CND((-d2))) - (s * CND((-d1)))))
    return _ret


def Merton73(callputflag, s, x, t, r, q, v):
    """VBA PlainVanilla.bas: Merton73 (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    q = _num(q)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d2 = 0.0
    d1 = _cdbl((((Log((s / x)) + ((((r - q) + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - (v * Sqr(t))))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((((s * Exp(((-q) * t))) * CND(d1)) - ((x * Exp(((-r) * t))) * CND(d2))))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl((((x * Exp(((-r) * t))) * CND((-d2))) - ((s * Exp(((-q) * t))) * CND((-d1)))))
    return _ret


def Black76(callputflag, f, x, t, r, v):
    """VBA PlainVanilla.bas: Black76 (tradução literal)."""
    callputflag = _str(callputflag)
    f = _num(f)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d2 = 0.0
    d1 = _cdbl((((Log((f / x)) + ((((v ** 2) / 2)) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - (v * Sqr(t))))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((Exp(((-r) * t)) * (((f * CND(d1)) - (x * CND(d2))))))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl((Exp(((-r) * t)) * (((x * CND((-d2))) - (f * CND((-d1)))))))
    return _ret


def GarmanKolhagen(callputflag, s, x, t, r, rf, v):
    """VBA PlainVanilla.bas: GarmanKolhagen (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    rf = _num(rf)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d2 = 0.0
    d1 = _cdbl((((Log((s / x)) + ((((r - rf) + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - (v * Sqr(t))))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((((s * Exp(((-rf) * t))) * CND(d1)) - ((x * Exp(((-r) * t))) * CND(d2))))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl((((x * Exp(((-r) * t))) * CND((-d2))) - ((s * Exp(((-rf) * t))) * CND((-d1)))))
    return _ret


def GBlackScholes(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GBlackScholes (tradução literal)."""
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
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((((s * Exp((((b - r)) * t))) * CND(d1)) - ((x * Exp(((-r) * t))) * CND(d2))))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl((((x * Exp(((-r) * t))) * CND((-d2))) - ((s * Exp((((b - r)) * t))) * CND((-d1)))))
    return _ret


def CGBlackScholes(outputflag, callputflag="", s=0.0, x=0.0, t=0.0, r=0.0, b=0.0, v=0.0, delta=0.0, inthemoneyprob=0.0, thetadays=0.0):
    """VBA PlainVanilla.bas: CGBlackScholes (tradução literal)."""
    outputflag = _str(outputflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    delta = _num(delta)
    inthemoneyprob = _num(inthemoneyprob)
    thetadays = _num(thetadays)
    _ret = 0.0
    output = 0.0
    output = _cdbl(0)
    if _bool(_streq(outputflag, 'p', True)):
        _ret = _cdbl(GBlackScholes(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'd', True)):
        _ret = _cdbl(GDelta(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'df', True)):
        _ret = _cdbl(GForwardDelta(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'dddv', True)):
        _ret = _cdbl((GDdeltaDvol(s, x, t, r, b, v) / 100))
    elif _bool(_streq(outputflag, 'dvv', True)):
        _ret = _cdbl((GDdeltaDvolDvol(s, x, t, r, b, v) / 10000))
    elif _bool(_streq(outputflag, 'dt', True)):
        _ret = _cdbl((GDdeltaDtime(callputflag, s, x, t, r, b, v) / 365))
    elif _bool(_streq(outputflag, 'dmx', True)):
        _ret = _cdbl((((s ** 2) / x) * Exp(((((2 * b) + (v ** 2))) * t))))
    elif _bool(_streq(outputflag, 'e', True)):
        _ret = _cdbl(GElasticity(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'sg', True)):
        _ret = _cdbl(GSaddleGamma(x, t, r, b, v))
    elif _bool(_streq(outputflag, 'g', True)):
        _ret = _cdbl(GGamma(s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 's', True)):
        _ret = _cdbl(GDgammaDspot(s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'gv', True)):
        _ret = _cdbl((GDgammaDvol(s, x, t, r, b, v) / 100))
    elif _bool(_streq(outputflag, 'gt', True)):
        _ret = _cdbl((GDgammaDtime(s, x, t, r, b, v) / 365))
    elif _bool(_streq(outputflag, 'gp', True)):
        _ret = _cdbl(GGammaP(s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'gps', True)):
        _ret = _cdbl(GDgammaPDspot(s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'gpv', True)):
        _ret = _cdbl((GDgammaPDvol(s, x, t, r, b, v) / 100))
    elif _bool(_streq(outputflag, 'gpt', True)):
        _ret = _cdbl((GDgammaPDtime(s, x, t, r, b, v) / 365))
    elif _bool(_streq(outputflag, 'v', True)):
        _ret = _cdbl((GVega(s, x, t, r, b, v) / 100))
    elif _bool(_streq(outputflag, 'vt', True)):
        _ret = _cdbl((GDvegaDtime(s, x, t, r, b, v) / 365))
    elif _bool(_streq(outputflag, 'dvdv', True)):
        _ret = _cdbl((GDvegaDvol(s, x, t, r, b, v) / 10000))
    elif _bool(_streq(outputflag, 'vvv', True)):
        _ret = _cdbl((GDvommaDvol(s, x, t, r, b, v) / 1000000))
    elif _bool(_streq(outputflag, 'vp', True)):
        _ret = _cdbl(GVegaP(s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'vpv', True)):
        _ret = _cdbl((GDvegaPDvol(s, x, t, r, b, v) / 100))
    elif _bool(_streq(outputflag, 'vl', True)):
        _ret = _cdbl(GVegaLeverage(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'varvega', True)):
        _ret = _cdbl((GVarianceVega(s, x, t, r, b, v) / 100))
    elif _bool(_streq(outputflag, 'vardelta', True)):
        _ret = _cdbl((GVarianceDelta(s, x, t, r, b, v) / 100))
    elif _bool(_streq(outputflag, 'varvar', True)):
        _ret = _cdbl((GVarianceVomma(s, x, t, r, b, v) / 10000))
    elif _bool(_streq(outputflag, 't', True)):
        _ret = _cdbl((GTheta(callputflag, s, x, t, r, b, v) / 365))
    elif _bool(_streq(outputflag, 'Dlt', True)):
        _ret = _cdbl((GThetaDriftLess(s, x, t, r, b, v) / 365))
    elif _bool(_streq(outputflag, 'r', True)):
        _ret = _cdbl((GRho(callputflag, s, x, t, r, b, v) / 100))
    elif _bool(_streq(outputflag, 'fr', True)):
        _ret = _cdbl((GRhoFO(callputflag, s, x, t, r, b, v) / 100))
    elif _bool(_streq(outputflag, 'b', True)):
        _ret = _cdbl((GCarry(callputflag, s, x, t, r, b, v) / 100))
    elif _bool(_streq(outputflag, 'f', True)):
        _ret = _cdbl((GPhi(callputflag, s, x, t, r, b, v) / 100))
    elif _bool(_streq(outputflag, 'z', True)):
        _ret = _cdbl(GInTheMoneyProbability(callputflag, s, x, t, b, v))
    elif _bool(_streq(outputflag, 'zv', True)):
        _ret = _cdbl((GDzetaDvol(callputflag, s, x, t, r, b, v) / 100))
    elif _bool(_streq(outputflag, 'zt', True)):
        _ret = _cdbl((GDzetaDtime(callputflag, s, x, t, r, b, v) / 365))
    elif _bool(_streq(outputflag, 'bp', True)):
        _ret = _cdbl(GBreakEvenProbability(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'dx', True)):
        _ret = _cdbl(GStrikeDelta(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'dxdx', True)):
        _ret = _cdbl(GRiskNeutralDensity(s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'gfd', True)):
        _ret = _cdbl(GGammaFromDelta(s, t, r, b, v, delta))
    elif _bool(_streq(outputflag, 'gpfd', True)):
        _ret = _cdbl(GGammaPFromDelta(s, t, r, b, v, delta))
    elif _bool(_streq(outputflag, 'vfd', True)):
        _ret = _cdbl((GVegaFromDelta(s, t, r, b, delta) / 100))
    elif _bool(_streq(outputflag, 'vpfd', True)):
        _ret = _cdbl(GVegaPFromDelta(s, t, r, b, v, delta))
    elif _bool(_streq(outputflag, 'xfd', True)):
        _ret = _cdbl(GStrikeFromDelta(callputflag, s, t, r, b, v, delta))
    elif _bool(_streq(outputflag, 'ipfd', True)):
        _ret = _cdbl(InTheMoneyProbFromDelta(callputflag, s, t, r, b, v, delta))
    elif _bool(_streq(outputflag, 'xfip', True)):
        _ret = _cdbl(GStrikeFromInTheMoneyProb(callputflag, s, v, t, b, inthemoneyprob))
    elif _bool(_streq(outputflag, 'RNDfip', True)):
        _ret = _cdbl(GRNDFromInTheMoneyProb(x, t, r, v, inthemoneyprob))
    elif _bool(_streq(outputflag, 'dfip', True)):
        _ret = _cdbl(GDeltaFromInTheMoneyProb(callputflag, s, t, r, b, v, inthemoneyprob))
    elif _bool(_streq(outputflag, 'd1', True)):
        _ret = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    elif _bool(_streq(outputflag, 'd2', True)):
        _ret = _cdbl((((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    elif _bool(_streq(outputflag, 'nd1', True)):
        _ret = _cdbl(ND((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t))))))
    elif _bool(_streq(outputflag, 'nd2', True)):
        _ret = _cdbl(ND((((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t))))))
    elif _bool(_streq(outputflag, 'CNDd1', True)):
        _ret = _cdbl(CND((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t))))))
    elif _bool(_streq(outputflag, 'CNDd2', True)):
        _ret = _cdbl(CND((((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t))))))
    return _ret


def GDdeltaDvol(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDdeltaDvol (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d2 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v * v) / 2))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - (v * Sqr(t))))
    _ret = _cdbl(((((-Exp((((b - r)) * t))) * d2) / v) * ND(d1)))
    return _ret


def GDdeltaDvolDvol(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDdeltaDvolDvol (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d2 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v * v) / 2))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - (v * Sqr(t))))
    _ret = _cdbl((((GDdeltaDvol(s, x, t, r, b, v) * 1) / v) * ((((d1 * d2) - (d1 / d2)) - 1))))
    return _ret


def GVegaFromDelta(s, t, r, b, delta):
    """VBA PlainVanilla.bas: GVegaFromDelta (tradução literal)."""
    s = _num(s)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    delta = _num(delta)
    _ret = 0.0
    _ret = _cdbl((((s * Exp((((b - r)) * t))) * Sqr(t)) * ND(CNDEV((Exp((((r - b)) * t)) * Abs(delta))))))
    return _ret


def GGammaFromDelta(s, t, r, b, v, delta):
    """VBA PlainVanilla.bas: GGammaFromDelta (tradução literal)."""
    s = _num(s)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    delta = _num(delta)
    _ret = 0.0
    _ret = _cdbl(((Exp((((b - r)) * t)) * ND(CNDEV((Exp((((r - b)) * t)) * Abs(delta))))) / (((s * v) * Sqr(t)))))
    return _ret


def GRNDFromInTheMoneyProb(x, t, r, v, probability):
    """VBA PlainVanilla.bas: GRNDFromInTheMoneyProb (tradução literal)."""
    x = _num(x)
    t = _num(t)
    r = _num(r)
    v = _num(v)
    probability = _num(probability)
    _ret = 0.0
    _ret = _cdbl(((Exp(((-r) * t)) * ND(CNDEV(probability))) / (((x * v) * Sqr(t)))))
    return _ret


def GGammaPFromDelta(s, t, r, b, v, delta):
    """VBA PlainVanilla.bas: GGammaPFromDelta (tradução literal)."""
    s = _num(s)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    delta = _num(delta)
    _ret = 0.0
    _ret = _cdbl(((s / 100) * GGammaFromDelta(s, t, r, b, v, delta)))
    return _ret


def GVegaPFromDelta(s, t, r, b, v, delta):
    """VBA PlainVanilla.bas: GVegaPFromDelta (tradução literal)."""
    s = _num(s)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    delta = _num(delta)
    _ret = 0.0
    _ret = _cdbl(((v / 10) * GVegaFromDelta(s, t, r, b, delta)))
    return _ret


def MaxDdeltaDvolAsset(upperlowerflag, x, t, b, v):
    """VBA PlainVanilla.bas: MaxDdeltaDvolAsset (tradução literal)."""
    upperlowerflag = _str(upperlowerflag)
    x = _num(x)
    t = _num(t)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    if _bool(_streq(upperlowerflag, 'l', True)):
        _ret = _cdbl((x * Exp((((-b) * t) - (((v * Sqr(t)) * Sqr((4 + (t * (v ** 2))))) / 2)))))
    elif _bool(_streq(upperlowerflag, 'u', True)):
        _ret = _cdbl((x * Exp((((-b) * t) + (((v * Sqr(t)) * Sqr((4 + (t * (v ** 2))))) / 2)))))
    return _ret


def MaxDdeltaDvolStrike(upperlowerflag, s, t, b, v):
    """VBA PlainVanilla.bas: MaxDdeltaDvolStrike (tradução literal)."""
    upperlowerflag = _str(upperlowerflag)
    s = _num(s)
    t = _num(t)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    if _bool(_streq(upperlowerflag, 'l', True)):
        _ret = _cdbl((s * Exp(((b * t) - (((v * Sqr(t)) * Sqr((4 + (t * (v ** 2))))) / 2)))))
    elif _bool(_streq(upperlowerflag, 'u', True)):
        _ret = _cdbl((s * Exp(((b * t) + (((v * Sqr(t)) * Sqr((4 + (t * (v ** 2))))) / 2)))))
    return _ret


def GMaxGammaVegaatX(s, b, t, v):
    """VBA PlainVanilla.bas: GMaxGammaVegaatX (tradução literal)."""
    s = _num(s)
    b = _num(b)
    t = _num(t)
    v = _num(v)
    _ret = None
    _ret = (s * Exp((((b + ((v * v) / 2))) * t)))
    return _ret


def GMaxGammaatS(x, b, t, v):
    """VBA PlainVanilla.bas: GMaxGammaatS (tradução literal)."""
    x = _num(x)
    b = _num(b)
    t = _num(t)
    v = _num(v)
    _ret = None
    _ret = (x * Exp(((((-b) - (((3 * v) * v) / 2))) * t)))
    return _ret


def GMaxVegaatS(x, b, t, v):
    """VBA PlainVanilla.bas: GMaxVegaatS (tradução literal)."""
    x = _num(x)
    b = _num(b)
    t = _num(t)
    v = _num(v)
    _ret = None
    _ret = (x * Exp(((((-b) + ((v * v) / 2))) * t)))
    return _ret


def GForwardDelta(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GForwardDelta (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((Exp(((-r) * t)) * CND(d1)))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl((Exp(((-r) * t)) * ((CND(d1) - 1))))
    return _ret


def GDzetaDvol(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDzetaDvol (tradução literal)."""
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
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((((-ND(d2)) * d1) / v))
    else:
        _ret = _cdbl(((ND(d2) * d1) / v))
    return _ret


def GDzetaDtime(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDzetaDtime (tradução literal)."""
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
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((ND(d2) * (((b / ((v * Sqr(t)))) - (d1 / ((2 * t)))))))
    else:
        _ret = _cdbl(((-ND(d2)) * (((b / ((v * Sqr(t)))) - (d1 / ((2 * t)))))))
    return _ret


def GInTheMoneyProbability(callputflag, s, x, t, b, v):
    """VBA PlainVanilla.bas: GInTheMoneyProbability (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d2 = 0.0
    d2 = _cdbl((((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl(CND(d2))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl(CND((-d2)))
    return _ret


def GBreakEvenProbability(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GBreakEvenProbability (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d2 = 0.0
    if _bool(_streq(callputflag, 'c', True)):
        x = _cdbl((x + (GBlackScholes('c', s, x, t, r, b, v) * Exp((r * t)))))
        d2 = _cdbl((((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
        _ret = _cdbl(CND(d2))
    elif _bool(_streq(callputflag, 'p', True)):
        x = _cdbl((x - (GBlackScholes('p', s, x, t, r, b, v) * Exp((r * t)))))
        d2 = _cdbl((((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
        _ret = _cdbl(CND((-d2)))
    return _ret


def GStrikeFromInTheMoneyProb(callputflag, s, v, t, b, inthemoneyprob):
    """VBA PlainVanilla.bas: GStrikeFromInTheMoneyProb (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    v = _num(v)
    t = _num(t)
    b = _num(b)
    inthemoneyprob = _num(inthemoneyprob)
    _ret = 0.0
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((s * Exp(((((-CNDEV(inthemoneyprob)) * v) * Sqr(t)) + (((b - ((v * v) / 2))) * t)))))
    else:
        _ret = _cdbl((s * Exp((((CNDEV(inthemoneyprob) * v) * Sqr(t)) + (((b - ((v * v) / 2))) * t)))))
    return _ret


def GStrikeFromDelta(callputflag, s, t, r, b, v, delta):
    """VBA PlainVanilla.bas: GStrikeFromDelta (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    delta = _num(delta)
    _ret = 0.0
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((s * Exp(((((-CNDEV((delta * Exp((((r - b)) * t))))) * v) * Sqr(t)) + (((b + ((v * v) / 2))) * t)))))
    else:
        _ret = _cdbl((s * Exp((((CNDEV(((-delta) * Exp((((r - b)) * t)))) * v) * Sqr(t)) + (((b + ((v * v) / 2))) * t)))))
    return _ret


def InTheMoneyProbFromDelta(callputflag, s, t, r, b, v, delta):
    """VBA PlainVanilla.bas: InTheMoneyProbFromDelta (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    delta = _num(delta)
    _ret = 0.0
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl(CND((CNDEV((delta / Exp((((b - r)) * t)))) - (v * Sqr(t)))))
    else:
        _ret = _cdbl(CND((CNDEV(((-delta) / Exp((((b - r)) * t)))) + (v * Sqr(t)))))
    return _ret


def GDeltaFromInTheMoneyProb(callputflag, s, t, r, b, v, inthemoneyprob):
    """VBA PlainVanilla.bas: GDeltaFromInTheMoneyProb (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    inthemoneyprob = _num(inthemoneyprob)
    _ret = 0.0
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl(CND((CNDEV((inthemoneyprob * Exp((((b - r)) * t)))) - (v * Sqr(t)))))
    else:
        _ret = _cdbl((-CND((CNDEV((inthemoneyprob * Exp((((b - r)) * t)))) + (v * Sqr(t))))))
    return _ret


def GDeltaMirrorStrike(s, t, b, v):
    """VBA PlainVanilla.bas: GDeltaMirrorStrike (tradução literal)."""
    s = _num(s)
    t = _num(t)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    _ret = _cdbl((s * Exp((((b + ((v ** 2) / 2))) * t))))
    return _ret


def GProbabilityMirrorStrike(s, t, b, v):
    """VBA PlainVanilla.bas: GProbabilityMirrorStrike (tradução literal)."""
    s = _num(s)
    t = _num(t)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    _ret = _cdbl((s * Exp((((b - ((v ** 2) / 2))) * t))))
    return _ret


def GDeltaMirrorCallPutStrike(s, x, t, b, v):
    """VBA PlainVanilla.bas: GDeltaMirrorCallPutStrike (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    _ret = _cdbl((((s ** 2) / x) * Exp(((((2 * b) + (v ** 2))) * t))))
    return _ret


def GGamma(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GGamma (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    _ret = _cdbl(((Exp((((b - r)) * t)) * ND(d1)) / (((s * v) * Sqr(t)))))
    return _ret


def GSaddleGamma(x, t, r, b, v):
    """VBA PlainVanilla.bas: GSaddleGamma (tradução literal)."""
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    _ret = _cdbl(((Sqr((Exp(1) / Application.Pi())) * Sqr((((((2 * b) - r)) / (v ** 2)) + 1))) / x))
    return _ret


def GGammaP(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GGammaP (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    _ret = _cdbl(((s * GGamma(s, x, t, r, b, v)) / 100))
    return _ret


def GDelta(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDelta (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((Exp((((b - r)) * t)) * CND(d1)))
    else:
        _ret = _cdbl(((-Exp((((b - r)) * t))) * CND((-d1))))
    return _ret


def GStrikeDelta(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GStrikeDelta (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d2 = 0.0
    d2 = _cdbl((((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl(((-Exp(((-r) * t))) * CND(d2)))
    else:
        _ret = _cdbl((Exp(((-r) * t)) * CND((-d2))))
    return _ret


def GElasticity(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GElasticity (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    _ret = _cdbl(((GDelta(callputflag, s, x, t, r, b, v) * s) / GBlackScholes(callputflag, s, x, t, r, b, v)))
    return _ret


def GDgammaDvol(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDgammaDvol (tradução literal)."""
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
    _ret = _cdbl((GGamma(s, x, t, r, b, v) * (((((d1 * d2) - 1)) / v))))
    return _ret


def GDgammaPDvol(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDgammaPDvol (tradução literal)."""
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
    _ret = _cdbl((((s / 100) * GGamma(s, x, t, r, b, v)) * (((((d1 * d2) - 1)) / v))))
    return _ret


def GDgammaDspot(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDgammaDspot (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    _ret = _cdbl((((-GGamma(s, x, t, r, b, v)) * ((1 + (d1 / ((v * Sqr(t))))))) / s))
    return _ret


def GDgammaPDspot(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDgammaPDspot (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    _ret = _cdbl((((-GGamma(s, x, t, r, b, v)) * (d1)) / (((100 * v) * Sqr(t)))))
    return _ret


def GRiskNeutralDensity(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GRiskNeutralDensity (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d2 = 0.0
    d2 = _cdbl((((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    _ret = _cdbl(((Exp(((-r) * t)) * ND(d2)) / (((x * v) * Sqr(t)))))
    return _ret


def GConfidenceIntervalVolatility(alfa, n, volatilityestimate, upperlower):
    """VBA PlainVanilla.bas: GConfidenceIntervalVolatility (tradução literal)."""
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


def GTheta(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GTheta (tradução literal)."""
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
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((((((((-s) * Exp((((b - r)) * t))) * ND(d1)) * v) / ((2 * Sqr(t)))) - (((((b - r)) * s) * Exp((((b - r)) * t))) * CND(d1))) - (((r * x) * Exp(((-r) * t))) * CND(d2))))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl((((((((-s) * Exp((((b - r)) * t))) * ND(d1)) * v) / ((2 * Sqr(t)))) + (((((b - r)) * s) * Exp((((b - r)) * t))) * CND((-d1)))) + (((r * x) * Exp(((-r) * t))) * CND((-d2)))))
    return _ret


def GThetaDriftLess(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GThetaDriftLess (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    _ret = _cdbl((((((-s) * Exp((((b - r)) * t))) * ND(d1)) * v) / ((2 * Sqr(t)))))
    return _ret


def GVarianceVega(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GVarianceVega (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    _ret = _cdbl(((((s * Exp((((b - r)) * t))) * ND(d1)) * Sqr(t)) / ((2 * v))))
    return _ret


def GVarianceVomma(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GVarianceVomma (tradução literal)."""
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
    _ret = _cdbl((((((s * Exp((((b - r)) * t))) * Sqr(t)) / ((4 * (v ** 3)))) * ND(d1)) * (((d1 * d2) - 1))))
    return _ret


def GVarianceDelta(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GVarianceDelta (tradução literal)."""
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
    _ret = _cdbl(((((s * Exp((((b - r)) * t))) * ND(d1)) * ((-d2))) / ((2 * (v ** 2)))))
    return _ret


def GVega(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GVega (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    _ret = _cdbl((((s * Exp((((b - r)) * t))) * ND(d1)) * Sqr(t)))
    return _ret


def GVegaP(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GVegaP (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    _ret = _cdbl(((v / 10) * GVega(s, x, t, r, b, v)))
    return _ret


def GDdeltaDtime(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDdeltaDtime (tradução literal)."""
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
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl(((-Exp((((b - r)) * t))) * (((ND(d1) * (((b / ((v * Sqr(t)))) - (d2 / ((2 * t)))))) + (((b - r)) * CND(d1))))))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl(((-Exp((((b - r)) * t))) * (((ND(d1) * (((b / ((v * Sqr(t)))) - (d2 / ((2 * t)))))) - (((b - r)) * CND((-d1)))))))
    return _ret


def GProfitLossSTD(typeflag, callputflag, s, x, t, r, b, v, nhedges):
    """VBA PlainVanilla.bas: GProfitLossSTD (tradução literal)."""
    typeflag = _str(typeflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    nhedges = _cint(nhedges)
    _ret = 0.0
    if _bool(_streq(typeflag, 'a', True)):
        _ret = _cdbl((((Sqr((Application.Pi() / 4)) * GVega(s, x, t, r, b, v)) * v) / Sqr(nhedges)))
    elif _bool(_streq(typeflag, 'p', True)):
        _ret = _cdbl(((((Sqr((Application.Pi() / 4)) * GVega(s, x, t, r, b, v)) * v) / Sqr(nhedges)) / GBlackScholes(callputflag, s, x, t, r, b, v)))
    return _ret


def GDvegaDvol(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDvegaDvol (tradução literal)."""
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
    _ret = _cdbl((((GVega(s, x, t, r, b, v) * d1) * d2) / v))
    return _ret


def GDvegaPDvol(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDvegaPDvol (tradução literal)."""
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
    _ret = _cdbl((((GVegaP(s, x, t, r, b, v) * d1) * d2) / v))
    return _ret


def GDvegaDtime(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDvegaDtime (tradução literal)."""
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
    _ret = _cdbl((GVega(s, x, t, r, b, v) * ((((r - b) + ((b * d1) / ((v * Sqr(t))))) - (((1 + (d1 * d2))) / ((2 * t)))))))
    return _ret


def GDvommaDvol(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDvommaDvol (tradução literal)."""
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
    _ret = _cdbl((((GDvegaDvol(s, x, t, r, b, v) * 1) / v) * (((((d1 * d2) - (d1 / d2)) - (d2 / d1)) - 1))))
    return _ret


def GDgammaDtime(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDgammaDtime (tradução literal)."""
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
    _ret = _cdbl((GGamma(s, x, t, r, b, v) * ((((r - b) + ((b * d1) / ((v * Sqr(t))))) + (((1 - (d1 * d2))) / ((2 * t)))))))
    return _ret


def GDgammaPDtime(s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GDgammaPDtime (tradução literal)."""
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
    _ret = _cdbl((GGammaP(s, x, t, r, b, v) * ((((r - b) + ((b * d1) / ((v * Sqr(t))))) + (((1 - (d1 * d2))) / ((2 * t)))))))
    return _ret


def GVegaLeverage(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GVegaLeverage (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    _ret = _cdbl(((GVega(s, x, t, r, b, v) * v) / GBlackScholes(callputflag, s, x, t, r, b, v)))
    return _ret


def GRho(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GRho (tradução literal)."""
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
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((((t * x) * Exp(((-r) * t))) * CND(d2)))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl(((((-t) * x) * Exp(((-r) * t))) * CND((-d2))))
    return _ret


def GRhoFO(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GRhoFO (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    _ret = _cdbl(((-t) * GBlackScholes(callputflag, s, x, t, r, 0, v)))
    return _ret


def GPhi(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GPhi (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl(((((-t) * s) * Exp((((b - r)) * t))) * CND(d1)))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl((((t * s) * Exp((((b - r)) * t))) * CND((-d1))))
    return _ret


def GCarry(callputflag, s, x, t, r, b, v):
    """VBA PlainVanilla.bas: GCarry (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    if _bool(_streq(callputflag, 'c', True)):
        _ret = _cdbl((((t * s) * Exp((((b - r)) * t))) * CND(d1)))
    elif _bool(_streq(callputflag, 'p', True)):
        _ret = _cdbl(((((-t) * s) * Exp((((b - r)) * t))) * CND((-d1))))
    return _ret


def DiscreteAdjustedBarrier(s, h, v, dt):
    """VBA Digitals.bas: DiscreteAdjustedBarrier (tradução literal)."""
    s = _num(s)
    h = _num(h)
    v = _num(v)
    dt = _num(dt)
    _ret = 0.0
    if _bool((h > s)):
        _ret = _cdbl((h * Exp(((0.5826 * v) * Sqr(dt)))))
    elif _bool((h < s)):
        _ret = _cdbl((h * Exp((((-0.5826) * v) * Sqr(dt)))))
    return _ret


def EBinaryBarrier(outputflag, typeflag, s, x, h, k, t, r, b, v, eta, phi, ds=MISSING):
    """VBA Digitals.bas: EBinaryBarrier (tradução literal)."""
    outputflag = _str(outputflag)
    typeflag = _cint(typeflag)
    s = _num(s)
    x = _num(x)
    h = _num(h)
    k = _num(k)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    eta = _cint(eta)
    phi = _cint(phi)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = 0.0
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool(((s >= h) and (((typeflag / 2) - Int((typeflag / 2))) == 0))):
        if _bool(_streq(outputflag, 'p', False)):
            if _bool((typeflag == 2)):
                _ret = _cdbl(k)
            elif _bool((typeflag == 4)):
                _ret = _cdbl(s)
            elif _bool((typeflag == 6)):
                _ret = _cdbl((Exp(((-r) * t)) * k))
            elif _bool((typeflag == 8)):
                _ret = _cdbl((Exp(((-r) * t)) * s))
            elif _bool((typeflag == 10)):
                _ret = _cdbl(0)
            elif _bool((typeflag == 12)):
                _ret = _cdbl(0)
            elif _bool((typeflag == 14)):
                if _bool((s >= x)):
                    _ret = _cdbl((Exp(((-r) * t)) * k))
                else:
                    _ret = _cdbl(0)
            elif _bool((typeflag == 16)):
                if _bool((s >= x)):
                    _ret = _cdbl((Exp(((-r) * t)) * s))
                else:
                    _ret = _cdbl(0)
            elif _bool((typeflag == 18)):
                if _bool((s <= x)):
                    _ret = _cdbl((Exp(((-r) * t)) * k))
                else:
                    _ret = _cdbl(0)
            elif _bool((typeflag == 20)):
                if _bool((s <= x)):
                    _ret = _cdbl((Exp(((-r) * t)) * s))
                else:
                    _ret = _cdbl(0)
            elif _bool((typeflag == 22)):
                _ret = _cdbl(0)
            elif _bool((typeflag == 24)):
                _ret = _cdbl(0)
            elif _bool((typeflag == 26)):
                _ret = _cdbl(0)
            elif _bool((typeflag == 28)):
                _ret = _cdbl(0)
        elif _bool(_streq(outputflag, 'd', False)):
            if _bool((typeflag == 4)):
                _ret = _cdbl(1)
            elif _bool((((typeflag == 8) or (typeflag == 16)) or (typeflag == 20))):
                _ret = _cdbl((Exp((((b - r)) * t)) * 1))
        else:
            _ret = _cdbl(0)
        return _ret
    if _bool(((s <= h) and (((typeflag / 2) - Int((typeflag / 2))) != 0))):
        if _bool(_streq(outputflag, 'p', False)):
            if _bool((typeflag == 1)):
                _ret = _cdbl(k)
            elif _bool((typeflag == 3)):
                _ret = _cdbl(s)
            elif _bool((typeflag == 5)):
                _ret = _cdbl((Exp(((-r) * t)) * k))
            elif _bool((typeflag == 7)):
                _ret = _cdbl((Exp(((-r) * t)) * s))
            elif _bool((typeflag == 9)):
                _ret = _cdbl(0)
            elif _bool((typeflag == 11)):
                _ret = _cdbl(0)
            elif _bool((typeflag == 13)):
                if _bool((s >= x)):
                    _ret = _cdbl((Exp(((-r) * t)) * k))
                else:
                    _ret = _cdbl(0)
            elif _bool((typeflag == 15)):
                if _bool((s >= x)):
                    _ret = _cdbl((Exp(((-r) * t)) * s))
                else:
                    _ret = _cdbl(0)
            elif _bool((typeflag == 17)):
                if _bool((s <= x)):
                    _ret = _cdbl((Exp(((-r) * t)) * k))
                else:
                    _ret = _cdbl(0)
            elif _bool((typeflag == 19)):
                if _bool((s <= x)):
                    _ret = _cdbl((Exp(((-r) * t)) * s))
                else:
                    _ret = _cdbl(0)
            elif _bool((typeflag == 21)):
                _ret = _cdbl(0)
            elif _bool((typeflag == 23)):
                _ret = _cdbl(0)
            elif _bool((typeflag == 25)):
                _ret = _cdbl(0)
            elif _bool((typeflag == 27)):
                _ret = _cdbl(0)
        elif _bool(_streq(outputflag, 'd', False)):
            if _bool((typeflag == 3)):
                _ret = _cdbl(1)
            elif _bool((((typeflag == 7) or (typeflag == 15)) or (typeflag == 19))):
                _ret = _cdbl((Exp((((b - r)) * t)) * 1))
        else:
            _ret = _cdbl(0)
        return _ret
    if _bool(_streq(outputflag, 'p', False)):
        _ret = _cdbl(BinaryBarrier(typeflag, s, x, h, k, t, r, b, v, eta, phi))
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = _cdbl((((BinaryBarrier(typeflag, (s + ds), x, h, k, t, r, b, v, eta, phi) - BinaryBarrier(typeflag, (s - ds), x, h, k, t, r, b, v, eta, phi))) / ((2 * ds))))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = _cdbl(((((BinaryBarrier(typeflag, (s + ds), x, h, k, t, r, b, v, eta, phi) - (2 * BinaryBarrier(typeflag, s, x, h, k, t, r, b, v, eta, phi))) + BinaryBarrier(typeflag, (s - ds), x, h, k, t, r, b, v, eta, phi))) / (ds ** 2)))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = _cdbl(((((((((BinaryBarrier(typeflag, (s + ds), x, h, k, t, r, b, (v + 0.01), eta, phi) - (2 * BinaryBarrier(typeflag, s, x, h, k, t, r, b, (v + 0.01), eta, phi))) + BinaryBarrier(typeflag, (s - ds), x, h, k, t, r, b, (v + 0.01), eta, phi)) - BinaryBarrier(typeflag, (s + ds), x, h, k, t, r, b, (v - 0.01), eta, phi)) + (2 * BinaryBarrier(typeflag, s, x, h, k, t, r, b, (v - 0.01), eta, phi))) - BinaryBarrier(typeflag, (s - ds), x, h, k, t, r, b, (v - 0.01), eta, phi))) / (((2 * 0.01) * (ds ** 2)))) / 100))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = _cdbl((((1 / (((4 * ds) * 0.01))) * ((((BinaryBarrier(typeflag, (s + ds), x, h, k, t, r, b, (v + 0.01), eta, phi) - BinaryBarrier(typeflag, (s + ds), x, h, k, t, r, b, (v - 0.01), eta, phi)) - BinaryBarrier(typeflag, (s - ds), x, h, k, t, r, b, (v + 0.01), eta, phi)) + BinaryBarrier(typeflag, (s - ds), x, h, k, t, r, b, (v - 0.01), eta, phi)))) / 100))
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = _cdbl((((BinaryBarrier(typeflag, s, x, h, k, t, r, b, (v + 0.01), eta, phi) - BinaryBarrier(typeflag, s, x, h, k, t, r, b, (v - 0.01), eta, phi))) / 2))
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = _cdbl((((v / 0.1) * ((BinaryBarrier(typeflag, s, x, h, k, t, r, b, (v + 0.01), eta, phi) - BinaryBarrier(typeflag, s, x, h, k, t, r, b, (v - 0.01), eta, phi)))) / 2))
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = _cdbl((((BinaryBarrier(typeflag, s, x, h, k, t, r, b, (v + 0.01), eta, phi) - (2 * BinaryBarrier(typeflag, s, x, h, k, t, r, b, v, eta, phi))) + BinaryBarrier(typeflag, s, x, h, k, t, r, b, (v - 0.01), eta, phi))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = _cdbl((BinaryBarrier(typeflag, s, x, h, k, 1e-05, r, b, v, eta, phi) - BinaryBarrier(typeflag, s, x, h, k, t, r, b, v, eta, phi)))
        else:
            _ret = _cdbl((BinaryBarrier(typeflag, s, x, h, k, (t - (1 / 365)), r, b, v, eta, phi) - BinaryBarrier(typeflag, s, x, h, k, t, r, b, v, eta, phi)))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = _cdbl((((BinaryBarrier(typeflag, s, x, h, k, t, (r + 0.01), (b + 0.01), v, eta, phi) - BinaryBarrier(typeflag, s, x, h, k, t, (r - 0.01), (b - 0.01), v, eta, phi))) / (2)))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = _cdbl((((BinaryBarrier(typeflag, s, x, h, k, t, (r + 0.01), b, v, eta, phi) - BinaryBarrier(typeflag, s, x, h, k, t, (r - 0.01), b, v, eta, phi))) / (2)))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = _cdbl((((BinaryBarrier(typeflag, s, x, h, k, t, r, (b - 0.01), v, eta, phi) - BinaryBarrier(typeflag, s, x, h, k, t, r, (b + 0.01), v, eta, phi))) / (2)))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = _cdbl((((BinaryBarrier(typeflag, s, x, h, k, t, r, (b + 0.01), v, eta, phi) - BinaryBarrier(typeflag, s, x, h, k, t, r, (b - 0.01), v, eta, phi))) / (2)))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = _cdbl(((1 / (ds ** 3)) * ((((BinaryBarrier(typeflag, (s + (2 * ds)), x, h, k, t, r, b, v, eta, phi) - (3 * BinaryBarrier(typeflag, (s + ds), x, h, k, t, r, b, v, eta, phi))) + (3 * BinaryBarrier(typeflag, s, x, h, k, t, r, b, v, eta, phi))) - BinaryBarrier(typeflag, (s - ds), x, h, k, t, r, b, v, eta, phi)))))
    return _ret


def BinaryBarrier(typeflag, s, x, h, k, t, r, b, v, eta, phi):
    """VBA Digitals.bas: BinaryBarrier (tradução literal)."""
    typeflag = _cint(typeflag)
    s = _num(s)
    x = _num(x)
    h = _num(h)
    k = _num(k)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    eta = _cint(eta)
    phi = _cint(phi)
    _ret = 0.0
    x1 = 0.0
    x2 = 0.0
    y1 = 0.0
    y2 = 0.0
    z = 0.0
    mu = 0.0
    lambda_ = 0.0
    a1 = 0.0
    a2 = 0.0
    a3 = 0.0
    a4 = 0.0
    a5 = 0.0
    b1 = 0.0
    b2 = 0.0
    b3 = 0.0
    b4 = 0.0
    mu = _cdbl((((b - ((v ** 2) / 2))) / (v ** 2)))
    lambda_ = _cdbl(Sqr(((mu ** 2) + ((2 * r) / (v ** 2)))))
    x1 = _cdbl(((Log((s / x)) / ((v * Sqr(t)))) + ((((mu + 1)) * v) * Sqr(t))))
    x2 = _cdbl(((Log((s / h)) / ((v * Sqr(t)))) + ((((mu + 1)) * v) * Sqr(t))))
    y1 = _cdbl(((Log(((h ** 2) / ((s * x)))) / ((v * Sqr(t)))) + ((((mu + 1)) * v) * Sqr(t))))
    y2 = _cdbl(((Log((h / s)) / ((v * Sqr(t)))) + ((((mu + 1)) * v) * Sqr(t))))
    z = _cdbl(((Log((h / s)) / ((v * Sqr(t)))) + ((lambda_ * v) * Sqr(t))))
    a1 = _cdbl(((s * Exp((((b - r)) * t))) * CND((phi * x1))))
    b1 = _cdbl(((k * Exp(((-r) * t))) * CND(((phi * x1) - ((phi * v) * Sqr(t))))))
    a2 = _cdbl(((s * Exp((((b - r)) * t))) * CND((phi * x2))))
    b2 = _cdbl(((k * Exp(((-r) * t))) * CND(((phi * x2) - ((phi * v) * Sqr(t))))))
    a3 = _cdbl((((s * Exp((((b - r)) * t))) * _pow(((h / s)), ((2 * ((mu + 1)))))) * CND((eta * y1))))
    b3 = _cdbl((((k * Exp(((-r) * t))) * _pow(((h / s)), ((2 * mu)))) * CND(((eta * y1) - ((eta * v) * Sqr(t))))))
    a4 = _cdbl((((s * Exp((((b - r)) * t))) * _pow(((h / s)), ((2 * ((mu + 1)))))) * CND((eta * y2))))
    b4 = _cdbl((((k * Exp(((-r) * t))) * _pow(((h / s)), ((2 * mu)))) * CND(((eta * y2) - ((eta * v) * Sqr(t))))))
    a5 = _cdbl((k * (((_pow(((h / s)), ((mu + lambda_))) * CND((eta * z))) + (_pow(((h / s)), ((mu - lambda_))) * CND(((eta * z) - ((((2 * eta) * lambda_) * v) * Sqr(t)))))))))
    if _bool((x > h)):
        _sel1 = typeflag
        if (_sel1 < 5):
            _ret = _cdbl(a5)
        elif (_sel1 < 7):
            _ret = _cdbl((b2 + b4))
        elif (_sel1 < 9):
            _ret = _cdbl((a2 + a4))
        elif (_sel1 < 11):
            _ret = _cdbl((b2 - b4))
        elif (_sel1 < 13):
            _ret = _cdbl((a2 - a4))
        elif (_sel1 == 13):
            _ret = _cdbl(b3)
        elif (_sel1 == 14):
            _ret = _cdbl(b3)
        elif (_sel1 == 15):
            _ret = _cdbl(a3)
        elif (_sel1 == 16):
            _ret = _cdbl(a1)
        elif (_sel1 == 17):
            _ret = _cdbl(((b2 - b3) + b4))
        elif (_sel1 == 18):
            _ret = _cdbl(((b1 - b2) + b4))
        elif (_sel1 == 19):
            _ret = _cdbl(((a2 - a3) + a4))
        elif (_sel1 == 20):
            _ret = _cdbl(((a1 - a2) + a3))
        elif (_sel1 == 21):
            _ret = _cdbl((b1 - b3))
        elif (_sel1 == 22):
            _ret = _cdbl(0)
        elif (_sel1 == 23):
            _ret = _cdbl((a1 - a3))
        elif (_sel1 == 24):
            _ret = _cdbl(0)
        elif (_sel1 == 25):
            _ret = _cdbl((((b1 - b2) + b3) - b4))
        elif (_sel1 == 26):
            _ret = _cdbl((b2 - b4))
        elif (_sel1 == 27):
            _ret = _cdbl((((a1 - a2) + a3) - a4))
        elif (_sel1 == 28):
            _ret = _cdbl((a2 - a4))
    elif _bool((x < h)):
        _sel2 = typeflag
        if (_sel2 < 5):
            _ret = _cdbl(a5)
        elif (_sel2 < 7):
            _ret = _cdbl((b2 + b4))
        elif (_sel2 < 9):
            _ret = _cdbl((a2 + a4))
        elif (_sel2 < 11):
            _ret = _cdbl((b2 - b4))
        elif (_sel2 < 13):
            _ret = _cdbl((a2 - a4))
        elif (_sel2 == 13):
            _ret = _cdbl(((b1 - b2) + b4))
        elif (_sel2 == 14):
            _ret = _cdbl(((b2 - b3) + b4))
        elif (_sel2 == 15):
            _ret = _cdbl(((a1 - a2) + a4))
        elif (_sel2 == 16):
            _ret = _cdbl(((a2 - a3) + a4))
        elif (_sel2 == 17):
            _ret = _cdbl(b1)
        elif (_sel2 == 18):
            _ret = _cdbl(b3)
        elif (_sel2 == 19):
            _ret = _cdbl(a1)
        elif (_sel2 == 20):
            _ret = _cdbl(a3)
        elif (_sel2 == 21):
            _ret = _cdbl((b2 - b4))
        elif (_sel2 == 22):
            _ret = _cdbl((((b1 - b2) + b3) - b4))
        elif (_sel2 == 23):
            _ret = _cdbl((a2 - a4))
        elif (_sel2 == 24):
            _ret = _cdbl((((a1 - a2) + a3) - a4))
        elif (_sel2 == 25):
            _ret = _cdbl(0)
        elif (_sel2 == 26):
            _ret = _cdbl((b1 - b3))
        elif (_sel2 == 27):
            _ret = _cdbl(0)
        elif (_sel2 == 28):
            _ret = _cdbl((a1 - a3))
    return _ret


def ECashOrNothing(outputflag, callputflag, s, x, k, t, r, b, v, ds=MISSING):
    """VBA Digitals.bas: ECashOrNothing (tradução literal)."""
    outputflag = _str(outputflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    k = _num(k)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool(_streq(outputflag, 'p', False)):
        _ret = CashOrNothing(callputflag, s, x, k, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((CashOrNothing(callputflag, (s + ds), x, k, t, r, b, v) - CashOrNothing(callputflag, (s - ds), x, k, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((CashOrNothing(callputflag, (s + ds), x, k, t, r, b, v) - (2 * CashOrNothing(callputflag, s, x, k, t, r, b, v))) + CashOrNothing(callputflag, (s - ds), x, k, t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((CashOrNothing(callputflag, (s + ds), x, k, t, r, b, (v + 0.01)) - (2 * CashOrNothing(callputflag, s, x, k, t, r, b, (v + 0.01)))) + CashOrNothing(callputflag, (s - ds), x, k, t, r, b, (v + 0.01))) - CashOrNothing(callputflag, (s + ds), x, k, t, r, b, (v - 0.01))) + (2 * CashOrNothing(callputflag, s, x, k, t, r, b, (v - 0.01)))) - CashOrNothing(callputflag, (s - ds), x, k, t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((CashOrNothing(callputflag, (s + ds), x, k, t, r, b, (v + 0.01)) - CashOrNothing(callputflag, (s + ds), x, k, t, r, b, (v - 0.01))) - CashOrNothing(callputflag, (s - ds), x, k, t, r, b, (v + 0.01))) + CashOrNothing(callputflag, (s - ds), x, k, t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((CashOrNothing(callputflag, s, x, k, t, r, b, (v + 0.01)) - CashOrNothing(callputflag, s, x, k, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((CashOrNothing(callputflag, s, x, k, t, r, b, (v + 0.01)) - CashOrNothing(callputflag, s, x, k, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((CashOrNothing(callputflag, s, x, k, t, r, b, (v + 0.01)) - (2 * CashOrNothing(callputflag, s, x, k, t, r, b, v))) + CashOrNothing(callputflag, s, x, k, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (CashOrNothing(callputflag, s, x, k, 1e-05, r, b, v) - CashOrNothing(callputflag, s, x, k, t, r, b, v))
        else:
            _ret = (CashOrNothing(callputflag, s, x, k, (t - (1 / 365)), r, b, v) - CashOrNothing(callputflag, s, x, k, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((CashOrNothing(callputflag, s, x, k, t, (r + 0.01), (b + 0.01), v) - CashOrNothing(callputflag, s, x, k, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((CashOrNothing(callputflag, s, x, k, t, (r + 0.01), b, v) - CashOrNothing(callputflag, s, x, k, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((CashOrNothing(callputflag, s, x, k, t, r, (b - 0.01), v) - CashOrNothing(callputflag, s, x, k, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((CashOrNothing(callputflag, s, x, k, t, r, (b + 0.01), v) - CashOrNothing(callputflag, s, x, k, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((CashOrNothing(callputflag, (s + (2 * ds)), x, k, t, r, b, v) - (3 * CashOrNothing(callputflag, (s + ds), x, k, t, r, b, v))) + (3 * CashOrNothing(callputflag, s, x, k, t, r, b, v))) - CashOrNothing(callputflag, (s - ds), x, k, t, r, b, v))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((CashOrNothing(callputflag, s, (x + ds), k, t, r, b, v) - CashOrNothing(callputflag, s, (x - ds), k, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((CashOrNothing(callputflag, s, (x + ds), k, t, r, b, v) - (2 * CashOrNothing(callputflag, s, x, k, t, r, b, v))) + CashOrNothing(callputflag, s, (x - ds), k, t, r, b, v))) / (ds ** 2))
    return _ret


def EAssetOrNothing(outputflag, callputflag, s, x, t, r, b, v, ds=MISSING):
    """VBA Digitals.bas: EAssetOrNothing (tradução literal)."""
    outputflag = _str(outputflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool(_streq(outputflag, 'p', False)):
        _ret = AssetOrNothing(callputflag, s, x, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((AssetOrNothing(callputflag, (s + ds), x, t, r, b, v) - AssetOrNothing(callputflag, (s - ds), x, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((AssetOrNothing(callputflag, (s + ds), x, t, r, b, v) - (2 * AssetOrNothing(callputflag, s, x, t, r, b, v))) + AssetOrNothing(callputflag, (s - ds), x, t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((AssetOrNothing(callputflag, (s + ds), x, t, r, b, (v + 0.01)) - (2 * AssetOrNothing(callputflag, s, x, t, r, b, (v + 0.01)))) + AssetOrNothing(callputflag, (s - ds), x, t, r, b, (v + 0.01))) - AssetOrNothing(callputflag, (s + ds), x, t, r, b, (v - 0.01))) + (2 * AssetOrNothing(callputflag, s, x, t, r, b, (v - 0.01)))) - AssetOrNothing(callputflag, (s - ds), x, t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((AssetOrNothing(callputflag, (s + ds), x, t, r, b, (v + 0.01)) - AssetOrNothing(callputflag, (s + ds), x, t, r, b, (v - 0.01))) - AssetOrNothing(callputflag, (s - ds), x, t, r, b, (v + 0.01))) + AssetOrNothing(callputflag, (s - ds), x, t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((AssetOrNothing(callputflag, s, x, t, r, b, (v + 0.01)) - AssetOrNothing(callputflag, s, x, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((AssetOrNothing(callputflag, s, x, t, r, b, (v + 0.01)) - AssetOrNothing(callputflag, s, x, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((AssetOrNothing(callputflag, s, x, t, r, b, (v + 0.01)) - (2 * AssetOrNothing(callputflag, s, x, t, r, b, v))) + AssetOrNothing(callputflag, s, x, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (AssetOrNothing(callputflag, s, x, 1e-05, r, b, v) - AssetOrNothing(callputflag, s, x, t, r, b, v))
        else:
            _ret = (AssetOrNothing(callputflag, s, x, (t - (1 / 365)), r, b, v) - AssetOrNothing(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((AssetOrNothing(callputflag, s, x, t, (r + 0.01), (b + 0.01), v) - AssetOrNothing(callputflag, s, x, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((AssetOrNothing(callputflag, s, x, t, (r + 0.01), b, v) - AssetOrNothing(callputflag, s, x, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((AssetOrNothing(callputflag, s, x, t, r, (b - 0.01), v) - AssetOrNothing(callputflag, s, x, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((AssetOrNothing(callputflag, s, x, t, r, (b + 0.01), v) - AssetOrNothing(callputflag, s, x, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((AssetOrNothing(callputflag, (s + (2 * ds)), x, t, r, b, v) - (3 * AssetOrNothing(callputflag, (s + ds), x, t, r, b, v))) + (3 * AssetOrNothing(callputflag, s, x, t, r, b, v))) - AssetOrNothing(callputflag, (s - ds), x, t, r, b, v))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((AssetOrNothing(callputflag, s, (x + ds), t, r, b, v) - AssetOrNothing(callputflag, s, (x - ds), t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((AssetOrNothing(callputflag, s, (x + ds), t, r, b, v) - (2 * AssetOrNothing(callputflag, s, x, t, r, b, v))) + AssetOrNothing(callputflag, s, (x - ds), t, r, b, v))) / (ds ** 2))
    return _ret


def ESuperShare(outputflag, s, xl, xh, t, r, b, v, ds=MISSING):
    """VBA Digitals.bas: ESuperShare (tradução literal)."""
    outputflag = _str(outputflag)
    s = _num(s)
    xl = _num(xl)
    xh = _num(xh)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool(_streq(outputflag, 'p', False)):
        _ret = SuperShare(s, xl, xh, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((SuperShare((s + ds), xl, xh, t, r, b, v) - SuperShare((s - ds), xl, xh, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((SuperShare((s + ds), xl, xh, t, r, b, v) - (2 * SuperShare(s, xl, xh, t, r, b, v))) + SuperShare((s - ds), xl, xh, t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((SuperShare((s + ds), xl, xh, t, r, b, (v + 0.01)) - (2 * SuperShare(s, xl, xh, t, r, b, (v + 0.01)))) + SuperShare((s - ds), xl, xh, t, r, b, (v + 0.01))) - SuperShare((s + ds), xl, xh, t, r, b, (v - 0.01))) + (2 * SuperShare(s, xl, xh, t, r, b, (v - 0.01)))) - SuperShare((s - ds), xl, xh, t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((SuperShare((s + ds), xl, xh, t, r, b, (v + 0.01)) - SuperShare((s + ds), xl, xh, t, r, b, (v - 0.01))) - SuperShare((s - ds), xl, xh, t, r, b, (v + 0.01))) + SuperShare((s - ds), xl, xh, t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((SuperShare(s, xl, xh, t, r, b, (v + 0.01)) - SuperShare(s, xl, xh, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((SuperShare(s, xl, xh, t, r, b, (v + 0.01)) - SuperShare(s, xl, xh, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((SuperShare(s, xl, xh, t, r, b, (v + 0.01)) - (2 * SuperShare(s, xl, xh, t, r, b, v))) + SuperShare(s, xl, xh, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (SuperShare(s, xl, xh, 1e-05, r, b, v) - SuperShare(s, xl, xh, t, r, b, v))
        else:
            _ret = (SuperShare(s, xl, xh, (t - (1 / 365)), r, b, v) - SuperShare(s, xl, xh, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((SuperShare(s, xl, xh, t, (r + 0.01), (b + 0.01), v) - SuperShare(s, xl, xh, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((SuperShare(s, xl, xh, t, (r + 0.01), b, v) - SuperShare(s, xl, xh, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((SuperShare(s, xl, xh, t, r, (b - 0.01), v) - SuperShare(s, xl, xh, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((SuperShare(s, xl, xh, t, r, (b + 0.01), v) - SuperShare(s, xl, xh, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((SuperShare((s + (2 * ds)), xl, xh, t, r, b, v) - (3 * SuperShare((s + ds), xl, xh, t, r, b, v))) + (3 * SuperShare(s, xl, xh, t, r, b, v))) - SuperShare((s - ds), xl, xh, t, r, b, v))))
    return _ret


def EGapOption(outputflag, callputflag, s, x1, x2, t, r, b, v, ds=MISSING):
    """VBA Digitals.bas: EGapOption (tradução literal)."""
    outputflag = _str(outputflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x1 = _num(x1)
    x2 = _num(x2)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool(_streq(outputflag, 'p', False)):
        _ret = GapOption(callputflag, s, x1, x2, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((GapOption(callputflag, (s + ds), x1, x2, t, r, b, v) - GapOption(callputflag, (s - ds), x1, x2, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((GapOption(callputflag, (s + ds), x1, x2, t, r, b, v) - (2 * GapOption(callputflag, s, x1, x2, t, r, b, v))) + GapOption(callputflag, (s - ds), x1, x2, t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((GapOption(callputflag, (s + ds), x1, x2, t, r, b, (v + 0.01)) - (2 * GapOption(callputflag, s, x1, x2, t, r, b, (v + 0.01)))) + GapOption(callputflag, (s - ds), x1, x2, t, r, b, (v + 0.01))) - GapOption(callputflag, (s + ds), x1, x2, t, r, b, (v - 0.01))) + (2 * GapOption(callputflag, s, x1, x2, t, r, b, (v - 0.01)))) - GapOption(callputflag, (s - ds), x1, x2, t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((GapOption(callputflag, (s + ds), x1, x2, t, r, b, (v + 0.01)) - GapOption(callputflag, (s + ds), x1, x2, t, r, b, (v - 0.01))) - GapOption(callputflag, (s - ds), x1, x2, t, r, b, (v + 0.01))) + GapOption(callputflag, (s - ds), x1, x2, t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((GapOption(callputflag, s, x1, x2, t, r, b, (v + 0.01)) - GapOption(callputflag, s, x1, x2, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((GapOption(callputflag, s, x1, x2, t, r, b, (v + 0.01)) - GapOption(callputflag, s, x1, x2, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((GapOption(callputflag, s, x1, x2, t, r, b, (v + 0.01)) - (2 * GapOption(callputflag, s, x1, x2, t, r, b, v))) + GapOption(callputflag, s, x1, x2, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (GapOption(callputflag, s, x1, x2, 1e-05, r, b, v) - GapOption(callputflag, s, x1, x2, t, r, b, v))
        else:
            _ret = (GapOption(callputflag, s, x1, x2, (t - (1 / 365)), r, b, v) - GapOption(callputflag, s, x1, x2, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((GapOption(callputflag, s, x1, x2, t, (r + 0.01), (b + 0.01), v) - GapOption(callputflag, s, x1, x2, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((GapOption(callputflag, s, x1, x2, t, (r + 0.01), b, v) - GapOption(callputflag, s, x1, x2, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((GapOption(callputflag, s, x1, x2, t, r, (b - 0.01), v) - GapOption(callputflag, s, x1, x2, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((GapOption(callputflag, s, x1, x2, t, r, (b + 0.01), v) - GapOption(callputflag, s, x1, x2, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((GapOption(callputflag, (s + (2 * ds)), x1, x2, t, r, b, v) - (3 * GapOption(callputflag, (s + ds), x1, x2, t, r, b, v))) + (3 * GapOption(callputflag, s, x1, x2, t, r, b, v))) - GapOption(callputflag, (s - ds), x1, x2, t, r, b, v))))
    return _ret


def CashOrNothing(callputflag, s, x, k, t, r, b, v):
    """VBA Digitals.bas: CashOrNothing (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    k = _num(k)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d = 0.0
    d = _cdbl((((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    if _bool(_streq(callputflag, 'c', False)):
        _ret = _cdbl(((k * Exp(((-r) * t))) * CND(d)))
    elif _bool(_streq(callputflag, 'p', False)):
        _ret = _cdbl(((k * Exp(((-r) * t))) * CND((-d))))
    return _ret


def AssetOrNothing(callputflag, s, x, t, r, b, v):
    """VBA Digitals.bas: AssetOrNothing (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d = 0.0
    d = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    if _bool(_streq(callputflag, 'c', False)):
        _ret = _cdbl(((s * Exp((((b - r)) * t))) * CND(d)))
    elif _bool(_streq(callputflag, 'p', False)):
        _ret = _cdbl(((s * Exp((((b - r)) * t))) * CND((-d))))
    return _ret


def SuperShare(s, xl, xh, t, r, b, v):
    """VBA Digitals.bas: SuperShare (tradução literal)."""
    s = _num(s)
    xl = _num(xl)
    xh = _num(xh)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d2 = 0.0
    d1 = _cdbl((((Log((s / xl)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((((Log((s / xh)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    _ret = _cdbl((((s * Exp((((b - r)) * t))) / xl) * ((CND(d1) - CND(d2)))))
    return _ret


def GapOption(callputflag, s, x1, x2, t, r, b, v):
    """VBA Digitals.bas: GapOption (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x1 = _num(x1)
    x2 = _num(x2)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d1 = 0.0
    d2 = 0.0
    d1 = _cdbl((((Log((s / x1)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - (v * Sqr(t))))
    if _bool(_streq(callputflag, 'c', False)):
        _ret = _cdbl((((s * Exp((((b - r)) * t))) * CND(d1)) - ((x2 * Exp(((-r) * t))) * CND(d2))))
    elif _bool(_streq(callputflag, 'p', False)):
        _ret = _cdbl((((x2 * Exp(((-r) * t))) * CND((-d2))) - ((s * Exp((((b - r)) * t))) * CND((-d1)))))
    return _ret


def DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, v):
    """VBA Digitals.bas: DoubleBarrierBinary (tradução literal)."""
    typeflag = _str(typeflag)
    s = _num(s)
    l = _num(l)
    u = _num(u)
    k = _num(k)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    alfa = 0.0
    beta = 0.0
    z = 0.0
    sum = 0.0
    i = 0
    alfa = _cdbl(((-0.5) * ((((2 * b) / (v ** 2)) - 1))))
    beta = _cdbl((((-0.25) * (((((2 * b) / (v ** 2)) - 1)) ** 2)) - ((2 * r) / (v ** 2))))
    z = _cdbl(Log((u / l)))
    sum = _cdbl(0)
    for i in _vrange(_cint(1), _cint(50), 1):
        sum = _cdbl((sum + (((((((2 * Pi) * i) * k) / (z ** 2)) * ((((_pow(((s / l)), alfa) - (_pow(((-1)), i) * _pow(((s / u)), alfa)))) / (((alfa ** 2) + ((((i * Pi) / z)) ** 2)))))) * Sin((((i * Pi) / z) * Log((s / l))))) * Exp(((((-0.5) * ((((((i * Pi) / z)) ** 2) - beta))) * (v ** 2)) * t)))))
    if _bool(_streq(typeflag, 'o', False)):
        _ret = _cdbl(sum)
    elif _bool(_streq(typeflag, 'i', False)):
        _ret = _cdbl(((k * Exp(((-r) * t))) - sum))
    return _ret


def EDoubleBarrierBinary(outputflag, typeflag, s, l, u, k, t, r, b, v, ds=MISSING):
    """VBA Digitals.bas: EDoubleBarrierBinary (tradução literal)."""
    outputflag = _str(outputflag)
    typeflag = _str(typeflag)
    s = _num(s)
    l = _num(l)
    u = _num(u)
    k = _num(k)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool(((s >= u) or (s <= l))):
        if _bool((_streq(typeflag, 'i', False) and _streq(outputflag, 'p', False))):
            _ret = (k * Exp(((-r) * t)))
        else:
            _ret = 0
        return _ret
    if _bool(_streq(outputflag, 'p', False)):
        _ret = DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((DoubleBarrierBinary(typeflag, (s + ds), l, u, k, t, r, b, v) - DoubleBarrierBinary(typeflag, (s - ds), l, u, k, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((DoubleBarrierBinary(typeflag, (s + ds), l, u, k, t, r, b, v) - (2 * DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, v))) + DoubleBarrierBinary(typeflag, (s - ds), l, u, k, t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((DoubleBarrierBinary(typeflag, (s + ds), l, u, k, t, r, b, (v + 0.01)) - (2 * DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, (v + 0.01)))) + DoubleBarrierBinary(typeflag, (s - ds), l, u, k, t, r, b, (v + 0.01))) - DoubleBarrierBinary(typeflag, (s + ds), l, u, k, t, r, b, (v - 0.01))) + (2 * DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, (v - 0.01)))) - DoubleBarrierBinary(typeflag, (s - ds), l, u, k, t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((DoubleBarrierBinary(typeflag, (s + ds), l, u, k, t, r, b, (v + 0.01)) - DoubleBarrierBinary(typeflag, (s + ds), l, u, k, t, r, b, (v - 0.01))) - DoubleBarrierBinary(typeflag, (s - ds), l, u, k, t, r, b, (v + 0.01))) + DoubleBarrierBinary(typeflag, (s - ds), l, u, k, t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, (v + 0.01)) - DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, (v + 0.01)) - DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, (v + 0.01)) - (2 * DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, v))) + DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (DoubleBarrierBinary(typeflag, s, l, u, k, 1e-05, r, b, v) - DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, v))
        else:
            _ret = (DoubleBarrierBinary(typeflag, s, l, u, k, (t - (1 / 365)), r, b, v) - DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((DoubleBarrierBinary(typeflag, s, l, u, k, t, (r + 0.01), (b + 0.01), v) - DoubleBarrierBinary(typeflag, s, l, u, k, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((DoubleBarrierBinary(typeflag, s, l, u, k, t, (r + 0.01), b, v) - DoubleBarrierBinary(typeflag, s, l, u, k, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((DoubleBarrierBinary(typeflag, s, l, u, k, t, r, (b - 0.01), v) - DoubleBarrierBinary(typeflag, s, l, u, k, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((DoubleBarrierBinary(typeflag, s, l, u, k, t, r, (b + 0.01), v) - DoubleBarrierBinary(typeflag, s, l, u, k, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((DoubleBarrierBinary(typeflag, (s + (2 * ds)), l, u, k, t, r, b, v) - (3 * DoubleBarrierBinary(typeflag, (s + ds), l, u, k, t, r, b, v))) + (3 * DoubleBarrierBinary(typeflag, s, l, u, k, t, r, b, v))) - DoubleBarrierBinary(typeflag, (s - ds), l, u, k, t, r, b, v))))
    return _ret


def DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, rebate, t, r, b, v):
    """VBA Digitals.bas: DoubleBarrierBinaryAsymmetric (tradução literal)."""
    typeflag = _cint(typeflag)
    s = _num(s)
    l = _num(l)
    u = _num(u)
    rebate = _num(rebate)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    alfa = 0.0
    beta = 0.0
    z = 0.0
    sum = 0.0
    i = 0
    if _bool((typeflag == 2)):
        _ret = _cdbl(DoubleBarrierBinaryAsymmetric(1, s, u, l, rebate, t, r, b, v))
        return _ret
    alfa = _cdbl(((-0.5) * ((((2 * b) / (v ** 2)) - 1))))
    beta = _cdbl((((-0.25) * (((((2 * b) / (v ** 2)) - 1)) ** 2)) - ((2 * r) / (v ** 2))))
    z = _cdbl(Log((u / l)))
    sum = _cdbl(0)
    for i in _vrange(_cint(1), _cint(50), 1):
        sum = _cdbl((sum + (((2 / ((i * Pi))) * ((((beta - (((((i * Pi) / z)) ** 2) * Exp(((((-0.5) * ((((((i * Pi) / z)) ** 2) - beta))) * (v ** 2)) * t))))) / ((((((i * Pi) / z)) ** 2) - beta))))) * Sin((((i * Pi) / z) * Log((s / l)))))))
    _ret = _cdbl(((rebate * _pow(((s / l)), alfa)) * ((sum + ((1 - (Log((s / l)) / z)))))))
    return _ret


def EDoubleBarrierBinaryAsymmetric(outputflag, typeflag, s, l, u, k, t, r, b, v, ds=MISSING):
    """VBA Digitals.bas: EDoubleBarrierBinaryAsymmetric (tradução literal)."""
    outputflag = _str(outputflag)
    typeflag = _cint(typeflag)
    s = _num(s)
    l = _num(l)
    u = _num(u)
    k = _num(k)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool((s >= u)):
        _ret = 0
        return _ret
    elif _bool(((s <= l) and _streq(outputflag, 'p', False))):
        _ret = k
        return _ret
    elif _bool((s <= l)):
        _ret = 0
        return _ret
    if _bool(_streq(outputflag, 'p', False)):
        _ret = DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((DoubleBarrierBinaryAsymmetric(typeflag, (s + ds), l, u, k, t, r, b, v) - DoubleBarrierBinaryAsymmetric(typeflag, (s - ds), l, u, k, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((DoubleBarrierBinaryAsymmetric(typeflag, (s + ds), l, u, k, t, r, b, v) - (2 * DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, v))) + DoubleBarrierBinaryAsymmetric(typeflag, (s - ds), l, u, k, t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((DoubleBarrierBinaryAsymmetric(typeflag, (s + ds), l, u, k, t, r, b, (v + 0.01)) - (2 * DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, (v + 0.01)))) + DoubleBarrierBinaryAsymmetric(typeflag, (s - ds), l, u, k, t, r, b, (v + 0.01))) - DoubleBarrierBinaryAsymmetric(typeflag, (s + ds), l, u, k, t, r, b, (v - 0.01))) + (2 * DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, (v - 0.01)))) - DoubleBarrierBinaryAsymmetric(typeflag, (s - ds), l, u, k, t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((DoubleBarrierBinaryAsymmetric(typeflag, (s + ds), l, u, k, t, r, b, (v + 0.01)) - DoubleBarrierBinaryAsymmetric(typeflag, (s + ds), l, u, k, t, r, b, (v - 0.01))) - DoubleBarrierBinaryAsymmetric(typeflag, (s - ds), l, u, k, t, r, b, (v + 0.01))) + DoubleBarrierBinaryAsymmetric(typeflag, (s - ds), l, u, k, t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, (v + 0.01)) - DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, (v + 0.01)) - DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, (v + 0.01)) - (2 * DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, v))) + DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, 1e-05, r, b, v) - DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, v))
        else:
            _ret = (DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, (t - (1 / 365)), r, b, v) - DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, (r + 0.01), (b + 0.01), v) - DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, (r + 0.01), b, v) - DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, (b - 0.01), v) - DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, (b + 0.01), v) - DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((DoubleBarrierBinaryAsymmetric(typeflag, (s + (2 * ds)), l, u, k, t, r, b, v) - (3 * DoubleBarrierBinaryAsymmetric(typeflag, (s + ds), l, u, k, t, r, b, v))) + (3 * DoubleBarrierBinaryAsymmetric(typeflag, s, l, u, k, t, r, b, v))) - DoubleBarrierBinaryAsymmetric(typeflag, (s - ds), l, u, k, t, r, b, v))))
    return _ret
