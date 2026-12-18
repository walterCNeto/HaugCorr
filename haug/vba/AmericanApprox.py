"""Tradução literal do VBA de AmericanApprox.vb (Haug, 2006).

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


def PerpetualOption(callputflag, s, x, r, b, v):
    """VBA American.bas: PerpetualOption (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    y1 = 0.0
    y2 = 0.0
    h = 0.0
    y1 = _cdbl((((1 / 2) - (b / (v ** 2))) + Sqr((((((b / (v ** 2)) - (1 / 2))) ** 2) + ((2 * r) / (v ** 2))))))
    y2 = _cdbl((((1 / 2) - (b / (v ** 2))) - Sqr((((((b / (v ** 2)) - (1 / 2))) ** 2) + ((2 * r) / (v ** 2))))))
    if _bool(_streq(callputflag, 'c', False)):
        _ret = _cdbl(((x / ((y1 - 1))) * _pow(((((((y1 - 1)) / y1) * s) / x)), y1)))
    elif _bool(_streq(callputflag, 'p', False)):
        _ret = _cdbl(((x / ((1 - y2))) * _pow(((((((y2 - 1)) / y2) * s) / x)), y2)))
    return _ret


def EBSAmericanApprox2002(outputflag, callputflag, s, x, t, r, b, v, ds=MISSING):
    """VBA American.bas: EBSAmericanApprox2002 (tradução literal)."""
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
        _ret = BSAmericanApprox2002(callputflag, s, x, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((BSAmericanApprox2002(callputflag, (s + ds), x, t, r, b, v) - BSAmericanApprox2002(callputflag, (s - ds), x, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((BSAmericanApprox2002(callputflag, (s + ds), x, t, r, b, v) - BSAmericanApprox2002(callputflag, (s - ds), x, t, r, b, v))) / ((2 * ds))) * s) / BSAmericanApprox2002(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((BSAmericanApprox2002(callputflag, (s + ds), x, t, r, b, v) - (2 * BSAmericanApprox2002(callputflag, s, x, t, r, b, v))) + BSAmericanApprox2002(callputflag, (s - ds), x, t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((BSAmericanApprox2002(callputflag, (s + ds), x, t, r, b, (v + 0.01)) - (2 * BSAmericanApprox2002(callputflag, s, x, t, r, b, (v + 0.01)))) + BSAmericanApprox2002(callputflag, (s - ds), x, t, r, b, (v + 0.01))) - BSAmericanApprox2002(callputflag, (s + ds), x, t, r, b, (v - 0.01))) + (2 * BSAmericanApprox2002(callputflag, s, x, t, r, b, (v - 0.01)))) - BSAmericanApprox2002(callputflag, (s - ds), x, t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((BSAmericanApprox2002(callputflag, (s + ds), x, t, r, b, v) - (2 * BSAmericanApprox2002(callputflag, s, x, t, r, b, v))) + BSAmericanApprox2002(callputflag, (s - ds), x, t, r, b, v)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'tg', False)):
        _ret = ((((BSAmericanApprox2002(callputflag, s, x, (t + (1 / 365)), r, b, v) - (2 * BSAmericanApprox2002(callputflag, s, x, t, r, b, v))) + BSAmericanApprox2002(callputflag, s, x, (t - (1 / 365)), r, b, v))) / (((1 / 365)) ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((BSAmericanApprox2002(callputflag, (s + ds), x, t, r, b, (v + 0.01)) - BSAmericanApprox2002(callputflag, (s + ds), x, t, r, b, (v - 0.01))) - BSAmericanApprox2002(callputflag, (s - ds), x, t, r, b, (v + 0.01))) + BSAmericanApprox2002(callputflag, (s - ds), x, t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((BSAmericanApprox2002(callputflag, s, x, t, r, b, (v + 0.01)) - BSAmericanApprox2002(callputflag, s, x, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((BSAmericanApprox2002(callputflag, s, x, t, r, b, (v + 0.01)) - (2 * BSAmericanApprox2002(callputflag, s, x, t, r, b, v))) + BSAmericanApprox2002(callputflag, s, x, t, r, b, (v - 0.01)))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((BSAmericanApprox2002(callputflag, s, x, t, r, b, (v + 0.01)) - BSAmericanApprox2002(callputflag, s, x, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((BSAmericanApprox2002(callputflag, s, x, t, r, b, (v + 0.01)) - (2 * BSAmericanApprox2002(callputflag, s, x, t, r, b, v))) + BSAmericanApprox2002(callputflag, s, x, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (BSAmericanApprox2002(callputflag, s, x, 1e-05, r, b, v) - BSAmericanApprox2002(callputflag, s, x, t, r, b, v))
        else:
            _ret = (BSAmericanApprox2002(callputflag, s, x, (t - (1 / 365)), r, b, v) - BSAmericanApprox2002(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((BSAmericanApprox2002(callputflag, s, x, t, (r + 0.01), (b + 0.01), v) - BSAmericanApprox2002(callputflag, s, x, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((BSAmericanApprox2002(callputflag, s, x, t, (r + 0.01), b, v) - BSAmericanApprox2002(callputflag, s, x, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((BSAmericanApprox2002(callputflag, s, x, t, r, (b - 0.01), v) - BSAmericanApprox2002(callputflag, s, x, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((BSAmericanApprox2002(callputflag, s, x, t, r, (b + 0.01), v) - BSAmericanApprox2002(callputflag, s, x, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((BSAmericanApprox2002(callputflag, (s + (2 * ds)), x, t, r, b, v) - (3 * BSAmericanApprox2002(callputflag, (s + ds), x, t, r, b, v))) + (3 * BSAmericanApprox2002(callputflag, s, x, t, r, b, v))) - BSAmericanApprox2002(callputflag, (s - ds), x, t, r, b, v))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((BSAmericanApprox2002(callputflag, s, (x + ds), t, r, b, v) - BSAmericanApprox2002(callputflag, s, (x - ds), t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((BSAmericanApprox2002(callputflag, s, (x + ds), t, r, b, v) - (2 * BSAmericanApprox2002(callputflag, s, x, t, r, b, v))) + BSAmericanApprox2002(callputflag, s, (x - ds), t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'di', False)):
        _ret = (BSAmericanApprox2002(callputflag, s, x, t, r, b, v) - GBlackScholes(callputflag, s, x, t, r, b, v))
    return _ret


def BSAmericanApprox2002(callputflag, s, x, t, r, b, v):
    """VBA American.bas: BSAmericanApprox2002 (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    if _bool(_streq(callputflag, 'c', False)):
        _ret = _cdbl(BSAmericanCallApprox2002(s, x, t, r, b, v))
    elif _bool(_streq(callputflag, 'p', False)):
        _ret = _cdbl(BSAmericanCallApprox2002(x, s, t, (r - b), (-b), v))
    return _ret


def BSAmericanApprox(callputflag, s, x, t, r, b, v):
    """VBA American.bas: BSAmericanApprox (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    if _bool(_streq(callputflag, 'c', False)):
        _ret = _cdbl(BSAmericanCallApprox(s, x, t, r, b, v))
    elif _bool(_streq(callputflag, 'p', False)):
        _ret = _cdbl(BSAmericanCallApprox(x, s, t, (r - b), (-b), v))
    return _ret


def BSAmericanCallApprox(s, x, t, r, b, v):
    """VBA American.bas: BSAmericanCallApprox (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    binfinity = 0.0
    b0 = 0.0
    ht = 0.0
    i = 0.0
    alpha = 0.0
    beta = 0.0
    if _bool((b >= r)):
        _ret = _cdbl(GBlackScholes('c', s, x, t, r, b, v))
    else:
        beta = _cdbl(((((1 / 2) - (b / (v ** 2)))) + Sqr((((((b / (v ** 2)) - (1 / 2))) ** 2) + ((2 * r) / (v ** 2))))))
        binfinity = _cdbl(((beta / ((beta - 1))) * x))
        b0 = _cdbl(Max(x, ((r / ((r - b))) * x)))
        ht = _cdbl((((-(((b * t) + ((2 * v) * Sqr(t))))) * b0) / ((binfinity - b0))))
        i = _cdbl((b0 + (((binfinity - b0)) * ((1 - Exp(ht))))))
        alpha = _cdbl((((i - x)) * _pow(i, ((-beta)))))
        if _bool((s >= i)):
            _ret = _cdbl((s - x))
        else:
            _ret = _cdbl(((((((alpha * _pow(s, beta)) - (alpha * phi(s, t, beta, i, i, r, b, v))) + phi(s, t, 1, i, i, r, b, v)) - phi(s, t, 1, x, i, r, b, v)) - (x * phi(s, t, 0, i, i, r, b, v))) + (x * phi(s, t, 0, x, i, r, b, v))))
    return _ret


def BSAmericanCallApprox2002(s, x, t, r, b, v):
    """VBA American.bas: BSAmericanCallApprox2002 (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    binfinity = 0.0
    b0 = 0.0
    ht1 = 0.0
    ht2 = 0.0
    i1 = 0.0
    i2 = 0.0
    alfa1 = 0.0
    alfa2 = 0.0
    beta = 0.0
    t1 = 0.0
    t1 = _cdbl((((1 / 2) * ((Sqr(5) - 1))) * t))
    if _bool((b >= r)):
        _ret = _cdbl(GBlackScholes('c', s, x, t, r, b, v))
    else:
        beta = _cdbl(((((1 / 2) - (b / (v ** 2)))) + Sqr((((((b / (v ** 2)) - (1 / 2))) ** 2) + ((2 * r) / (v ** 2))))))
        binfinity = _cdbl(((beta / ((beta - 1))) * x))
        b0 = _cdbl(Max(x, ((r / ((r - b))) * x)))
        ht1 = _cdbl((((-(((b * t1) + ((2 * v) * Sqr(t1))))) * (x ** 2)) / ((((binfinity - b0)) * b0))))
        ht2 = _cdbl((((-(((b * t) + ((2 * v) * Sqr(t))))) * (x ** 2)) / ((((binfinity - b0)) * b0))))
        i1 = _cdbl((b0 + (((binfinity - b0)) * ((1 - Exp(ht1))))))
        i2 = _cdbl((b0 + (((binfinity - b0)) * ((1 - Exp(ht2))))))
        alfa1 = _cdbl((((i1 - x)) * _pow(i1, ((-beta)))))
        alfa2 = _cdbl((((i2 - x)) * _pow(i2, ((-beta)))))
        if _bool((s >= i2)):
            _ret = _cdbl((s - x))
        else:
            _ret = _cdbl(((((((((((((alfa2 * _pow(s, beta)) - (alfa2 * phi(s, t1, beta, i2, i2, r, b, v))) + phi(s, t1, 1, i2, i2, r, b, v)) - phi(s, t1, 1, i1, i2, r, b, v)) - (x * phi(s, t1, 0, i2, i2, r, b, v))) + (x * phi(s, t1, 0, i1, i2, r, b, v))) + (alfa1 * phi(s, t1, beta, i1, i2, r, b, v))) - (alfa1 * ksi(s, t, beta, i1, i2, i1, t1, r, b, v))) + ksi(s, t, 1, i1, i2, i1, t1, r, b, v)) - ksi(s, t, 1, x, i2, i1, t1, r, b, v)) - (x * ksi(s, t, 0, i1, i2, i1, t1, r, b, v))) + (x * ksi(s, t, 0, x, i2, i1, t1, r, b, v))))
    return _ret


def phi(s, t, gamma, h, i, r, b, v):
    """VBA American.bas: phi (tradução literal)."""
    s = _num(s)
    t = _num(t)
    gamma = _num(gamma)
    h = _num(h)
    i = _num(i)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    lambda_ = 0.0
    kappa = 0.0
    d = 0.0
    lambda_ = _cdbl((((((-r) + (gamma * b)) + (((0.5 * gamma) * ((gamma - 1))) * (v ** 2)))) * t))
    d = _cdbl(((-((Log((s / h)) + (((b + (((gamma - 0.5)) * (v ** 2)))) * t)))) / ((v * Sqr(t)))))
    kappa = _cdbl(((((2 * b) / (v ** 2)) + (2 * gamma)) - 1))
    _ret = _cdbl(((Exp(lambda_) * _pow(s, gamma)) * ((CND(d) - (_pow(((i / s)), kappa) * CND((d - ((2 * Log((i / s))) / ((v * Sqr(t)))))))))))
    return _ret


def phi2(s, t2, gamma, h, i, r, b, v):
    """VBA American.bas: phi2 (tradução literal)."""
    s = _num(s)
    t2 = _num(t2)
    gamma = _num(gamma)
    h = _num(h)
    i = _num(i)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    lambda_ = 0.0
    kappa = 0.0
    d = 0.0
    d2 = 0.0
    lambda_ = _cdbl((((-r) + (gamma * b)) + (((0.5 * gamma) * ((gamma - 1))) * (v ** 2))))
    kappa = _cdbl(((((2 * b) / (v ** 2)) + (2 * gamma)) - 1))
    d = _cdbl((((Log((s / h)) + (((b + (((gamma - 0.5)) * (v ** 2)))) * t2))) / ((v * Sqr(t2)))))
    d2 = _cdbl((((Log(((i ** 2) / ((s * h)))) + (((b + (((gamma - 0.5)) * (v ** 2)))) * t2))) / ((v * Sqr(t2)))))
    _ret = _cdbl(((Exp((lambda_ * t2)) * _pow(s, gamma)) * ((CND((-d)) - (_pow(((i / s)), kappa) * CND((-d2)))))))
    return _ret


def ksi(s, t2, gamma, h, i2, i1, t1, r, b, v):
    """VBA American.bas: ksi (tradução literal)."""
    s = _num(s)
    t2 = _num(t2)
    gamma = _num(gamma)
    h = _num(h)
    i2 = _num(i2)
    i1 = _num(i1)
    t1 = _num(t1)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    e1 = 0.0
    e2 = 0.0
    e3 = 0.0
    e4 = 0.0
    f1 = 0.0
    f2 = 0.0
    f3 = 0.0
    f4 = 0.0
    rho = 0.0
    kappa = 0.0
    lambda_ = 0.0
    e1 = _cdbl((((Log((s / i1)) + (((b + (((gamma - 0.5)) * (v ** 2)))) * t1))) / ((v * Sqr(t1)))))
    e2 = _cdbl((((Log(((i2 ** 2) / ((s * i1)))) + (((b + (((gamma - 0.5)) * (v ** 2)))) * t1))) / ((v * Sqr(t1)))))
    e3 = _cdbl((((Log((s / i1)) - (((b + (((gamma - 0.5)) * (v ** 2)))) * t1))) / ((v * Sqr(t1)))))
    e4 = _cdbl((((Log(((i2 ** 2) / ((s * i1)))) - (((b + (((gamma - 0.5)) * (v ** 2)))) * t1))) / ((v * Sqr(t1)))))
    f1 = _cdbl((((Log((s / h)) + (((b + (((gamma - 0.5)) * (v ** 2)))) * t2))) / ((v * Sqr(t2)))))
    f2 = _cdbl((((Log(((i2 ** 2) / ((s * h)))) + (((b + (((gamma - 0.5)) * (v ** 2)))) * t2))) / ((v * Sqr(t2)))))
    f3 = _cdbl((((Log(((i1 ** 2) / ((s * h)))) + (((b + (((gamma - 0.5)) * (v ** 2)))) * t2))) / ((v * Sqr(t2)))))
    f4 = _cdbl((((Log(((s * (i1 ** 2)) / ((h * (i2 ** 2))))) + (((b + (((gamma - 0.5)) * (v ** 2)))) * t2))) / ((v * Sqr(t2)))))
    rho = _cdbl(Sqr((t1 / t2)))
    lambda_ = _cdbl((((-r) + (gamma * b)) + (((0.5 * gamma) * ((gamma - 1))) * (v ** 2))))
    kappa = _cdbl((((2 * b) / ((v ** 2))) + (((2 * gamma) - 1))))
    _ret = _cdbl(((Exp((lambda_ * t2)) * _pow(s, gamma)) * ((((CBND((-e1), (-f1), rho) - (_pow(((i2 / s)), kappa) * CBND((-e2), (-f2), rho))) - (_pow(((i1 / s)), kappa) * CBND((-e3), (-f3), (-rho)))) + (_pow(((i1 / i2)), kappa) * CBND((-e4), (-f4), (-rho)))))))
    return _ret


def EBSAmericanApprox(outputflag, callputflag, s, x, t, r, b, v, ds=MISSING):
    """VBA American.bas: EBSAmericanApprox (tradução literal)."""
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
        _ret = BSAmericanApprox(callputflag, s, x, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((BSAmericanApprox(callputflag, (s + ds), x, t, r, b, v) - BSAmericanApprox(callputflag, (s - ds), x, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((BSAmericanApprox(callputflag, (s + ds), x, t, r, b, v) - BSAmericanApprox(callputflag, (s - ds), x, t, r, b, v))) / ((2 * ds))) * s) / BSAmericanApprox(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((BSAmericanApprox(callputflag, (s + ds), x, t, r, b, v) - (2 * BSAmericanApprox(callputflag, s, x, t, r, b, v))) + BSAmericanApprox(callputflag, (s - ds), x, t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((BSAmericanApprox(callputflag, (s + ds), x, t, r, b, (v + 0.01)) - (2 * BSAmericanApprox(callputflag, s, x, t, r, b, (v + 0.01)))) + BSAmericanApprox(callputflag, (s - ds), x, t, r, b, (v + 0.01))) - BSAmericanApprox(callputflag, (s + ds), x, t, r, b, (v - 0.01))) + (2 * BSAmericanApprox(callputflag, s, x, t, r, b, (v - 0.01)))) - BSAmericanApprox(callputflag, (s - ds), x, t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((BSAmericanApprox(callputflag, (s + ds), x, t, r, b, v) - (2 * BSAmericanApprox(callputflag, s, x, t, r, b, v))) + BSAmericanApprox(callputflag, (s - ds), x, t, r, b, v)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'tg', False)):
        _ret = ((((BSAmericanApprox(callputflag, s, x, (t + (1 / 365)), r, b, v) - (2 * BSAmericanApprox(callputflag, s, x, t, r, b, v))) + BSAmericanApprox(callputflag, s, x, (t - (1 / 365)), r, b, v))) / (((1 / 365)) ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((BSAmericanApprox(callputflag, (s + ds), x, t, r, b, (v + 0.01)) - BSAmericanApprox(callputflag, (s + ds), x, t, r, b, (v - 0.01))) - BSAmericanApprox(callputflag, (s - ds), x, t, r, b, (v + 0.01))) + BSAmericanApprox(callputflag, (s - ds), x, t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((BSAmericanApprox(callputflag, s, x, t, r, b, (v + 0.01)) - BSAmericanApprox(callputflag, s, x, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((BSAmericanApprox(callputflag, s, x, t, r, b, (v + 0.01)) - (2 * BSAmericanApprox(callputflag, s, x, t, r, b, v))) + BSAmericanApprox(callputflag, s, x, t, r, b, (v - 0.01)))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((BSAmericanApprox(callputflag, s, x, t, r, b, (v + 0.01)) - BSAmericanApprox(callputflag, s, x, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((BSAmericanApprox(callputflag, s, x, t, r, b, (v + 0.01)) - (2 * BSAmericanApprox(callputflag, s, x, t, r, b, v))) + BSAmericanApprox(callputflag, s, x, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (BSAmericanApprox(callputflag, s, x, 1e-05, r, b, v) - BSAmericanApprox(callputflag, s, x, t, r, b, v))
        else:
            _ret = (BSAmericanApprox(callputflag, s, x, (t - (1 / 365)), r, b, v) - BSAmericanApprox(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((BSAmericanApprox(callputflag, s, x, t, (r + 0.01), (b + 0.01), v) - BSAmericanApprox(callputflag, s, x, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((BSAmericanApprox(callputflag, s, x, t, (r + 0.01), b, v) - BSAmericanApprox(callputflag, s, x, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((BSAmericanApprox(callputflag, s, x, t, r, (b - 0.01), v) - BSAmericanApprox(callputflag, s, x, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((BSAmericanApprox(callputflag, s, x, t, r, (b + 0.01), v) - BSAmericanApprox(callputflag, s, x, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((BSAmericanApprox(callputflag, (s + (2 * ds)), x, t, r, b, v) - (3 * BSAmericanApprox(callputflag, (s + ds), x, t, r, b, v))) + (3 * BSAmericanApprox(callputflag, s, x, t, r, b, v))) - BSAmericanApprox(callputflag, (s - ds), x, t, r, b, v))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((BSAmericanApprox(callputflag, s, (x + ds), t, r, b, v) - BSAmericanApprox(callputflag, s, (x - ds), t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((BSAmericanApprox(callputflag, s, (x + ds), t, r, b, v) - (2 * BSAmericanApprox(callputflag, s, x, t, r, b, v))) + BSAmericanApprox(callputflag, s, (x - ds), t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'di', False)):
        _ret = (BSAmericanApprox(callputflag, s, x, t, r, b, v) - GBlackScholes(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'BSIVol', False)):
        callputflag = _str('p')
        if _bool((s >= (s * Exp((b * t))))):
            callputflag = _str('c')
        _ret = ImpliedVolGBlackScholes(callputflag, s, x, t, r, b, BSAmericanApprox(callputflag, s, x, t, r, b, v))
    return _ret


def EPerpetualOption(outputflag, callputflag, s, x, r, b, v, ds=MISSING):
    """VBA American.bas: EPerpetualOption (tradução literal)."""
    outputflag = _str(outputflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool(_streq(outputflag, 'p', False)):
        _ret = PerpetualOption(callputflag, s, x, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((PerpetualOption(callputflag, (s + ds), x, r, b, v) - PerpetualOption(callputflag, (s - ds), x, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((PerpetualOption(callputflag, (s + ds), x, r, b, v) - PerpetualOption(callputflag, (s - ds), x, r, b, v))) / ((2 * ds))) * s) / PerpetualOption(callputflag, s, x, r, b, v))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((PerpetualOption(callputflag, (s + ds), x, r, b, v) - (2 * PerpetualOption(callputflag, s, x, r, b, v))) + PerpetualOption(callputflag, (s - ds), x, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((PerpetualOption(callputflag, (s + ds), x, r, b, (v + 0.01)) - (2 * PerpetualOption(callputflag, s, x, r, b, (v + 0.01)))) + PerpetualOption(callputflag, (s - ds), x, r, b, (v + 0.01))) - PerpetualOption(callputflag, (s + ds), x, r, b, (v - 0.01))) + (2 * PerpetualOption(callputflag, s, x, r, b, (v - 0.01)))) - PerpetualOption(callputflag, (s - ds), x, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((PerpetualOption(callputflag, (s + ds), x, r, b, v) - (2 * PerpetualOption(callputflag, s, x, r, b, v))) + PerpetualOption(callputflag, (s - ds), x, r, b, v)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((PerpetualOption(callputflag, (s + ds), x, r, b, (v + 0.01)) - PerpetualOption(callputflag, (s + ds), x, r, b, (v - 0.01))) - PerpetualOption(callputflag, (s - ds), x, r, b, (v + 0.01))) + PerpetualOption(callputflag, (s - ds), x, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((PerpetualOption(callputflag, s, x, r, b, (v + 0.01)) - PerpetualOption(callputflag, s, x, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((PerpetualOption(callputflag, s, x, r, b, (v + 0.01)) - (2 * PerpetualOption(callputflag, s, x, r, b, v))) + PerpetualOption(callputflag, s, x, r, b, (v - 0.01)))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((PerpetualOption(callputflag, s, x, r, b, (v + 0.01)) - PerpetualOption(callputflag, s, x, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((PerpetualOption(callputflag, s, x, r, b, (v + 0.01)) - (2 * PerpetualOption(callputflag, s, x, r, b, v))) + PerpetualOption(callputflag, s, x, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((PerpetualOption(callputflag, s, x, (r + 0.01), (b + 0.01), v) - PerpetualOption(callputflag, s, x, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((PerpetualOption(callputflag, s, x, (r + 0.01), b, v) - PerpetualOption(callputflag, s, x, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((PerpetualOption(callputflag, s, x, r, (b - 0.01), v) - PerpetualOption(callputflag, s, x, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((PerpetualOption(callputflag, s, x, r, (b + 0.01), v) - PerpetualOption(callputflag, s, x, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((PerpetualOption(callputflag, (s + (2 * ds)), x, r, b, v) - (3 * PerpetualOption(callputflag, (s + ds), x, r, b, v))) + (3 * PerpetualOption(callputflag, s, x, r, b, v))) - PerpetualOption(callputflag, (s - ds), x, r, b, v))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((PerpetualOption(callputflag, s, (x + ds), r, b, v) - PerpetualOption(callputflag, s, (x - ds), r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((PerpetualOption(callputflag, s, (x + ds), r, b, v) - (2 * PerpetualOption(callputflag, s, x, r, b, v))) + PerpetualOption(callputflag, s, (x - ds), r, b, v))) / (ds ** 2))
    return _ret


def BAWAmericanApprox(callputflag, s, x, t, r, b, v):
    """VBA American.bas: BAWAmericanApprox (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    if _bool(_streq(callputflag, 'c', False)):
        _ret = _cdbl(BAWAmericanCallApprox(s, x, t, r, b, v))
    elif _bool(_streq(callputflag, 'p', False)):
        _ret = _cdbl(BAWAmericanPutApprox(s, x, t, r, b, v))
    return _ret


def BAWAmericanCallApprox(s, x, t, r, b, v):
    """VBA American.bas: BAWAmericanCallApprox (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    sk = 0.0
    n = 0.0
    k = 0.0
    d1 = 0.0
    q2 = 0.0
    a2 = 0.0
    if _bool((b >= r)):
        _ret = _cdbl(GBlackScholes('c', s, x, t, r, b, v))
    else:
        sk = _cdbl(Kc(x, t, r, b, v))
        n = _cdbl(((2 * b) / (v ** 2)))
        k = _cdbl(((2 * r) / (((v ** 2) * ((1 - Exp(((-r) * t))))))))
        d1 = _cdbl((((Log((sk / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
        q2 = _cdbl(((((-((n - 1))) + Sqr(((((n - 1)) ** 2) + (4 * k))))) / 2))
        a2 = _cdbl((((sk / q2)) * ((1 - (Exp((((b - r)) * t)) * CND(d1))))))
        if _bool((s < sk)):
            _ret = _cdbl((GBlackScholes('c', s, x, t, r, b, v) + (a2 * _pow(((s / sk)), q2))))
        else:
            _ret = _cdbl((s - x))
    return _ret


def Kc(x, t, r, b, v):
    """VBA American.bas: Kc (tradução literal)."""
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    n = 0.0
    m = 0.0
    su = 0.0
    si = 0.0
    h2 = 0.0
    k = 0.0
    d1 = 0.0
    q2 = 0.0
    q2u = 0.0
    lhs = 0.0
    rhs = 0.0
    bi = 0.0
    e = 0.0
    n = _cdbl(((2 * b) / (v ** 2)))
    m = _cdbl(((2 * r) / (v ** 2)))
    q2u = _cdbl(((((-((n - 1))) + Sqr(((((n - 1)) ** 2) + (4 * m))))) / 2))
    su = _cdbl((x / ((1 - (1 / q2u)))))
    h2 = _cdbl((((-(((b * t) + ((2 * v) * Sqr(t))))) * x) / ((su - x))))
    si = _cdbl((x + (((su - x)) * ((1 - Exp(h2))))))
    k = _cdbl(((2 * r) / (((v ** 2) * ((1 - Exp(((-r) * t))))))))
    d1 = _cdbl((((Log((si / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    q2 = _cdbl(((((-((n - 1))) + Sqr(((((n - 1)) ** 2) + (4 * k))))) / 2))
    lhs = _cdbl((si - x))
    rhs = _cdbl((GBlackScholes('c', si, x, t, r, b, v) + ((((1 - (Exp((((b - r)) * t)) * CND(d1)))) * si) / q2)))
    bi = _cdbl((((Exp((((b - r)) * t)) * CND(d1)) * ((1 - (1 / q2)))) + (((1 - ((Exp((((b - r)) * t)) * CND(d1)) / ((v * Sqr(t)))))) / q2)))
    e = _cdbl(1e-06)
    while _bool(((Abs((lhs - rhs)) / x) > e)):
        si = _cdbl(((((x + rhs) - (bi * si))) / ((1 - bi))))
        d1 = _cdbl((((Log((si / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
        lhs = _cdbl((si - x))
        rhs = _cdbl((GBlackScholes('c', si, x, t, r, b, v) + ((((1 - (Exp((((b - r)) * t)) * CND(d1)))) * si) / q2)))
        bi = _cdbl((((Exp((((b - r)) * t)) * CND(d1)) * ((1 - (1 / q2)))) + (((1 - ((Exp((((b - r)) * t)) * ND(d1)) / ((v * Sqr(t)))))) / q2)))
    _ret = _cdbl(si)
    return _ret


def BAWAmericanPutApprox(s, x, t, r, b, v):
    """VBA American.bas: BAWAmericanPutApprox (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    sk = 0.0
    n = 0.0
    k = 0.0
    d1 = 0.0
    q1 = 0.0
    a1 = 0.0
    sk = _cdbl(Kp(x, t, r, b, v))
    n = _cdbl(((2 * b) / (v ** 2)))
    k = _cdbl(((2 * r) / (((v ** 2) * ((1 - Exp(((-r) * t))))))))
    d1 = _cdbl((((Log((sk / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    q1 = _cdbl(((((-((n - 1))) - Sqr(((((n - 1)) ** 2) + (4 * k))))) / 2))
    a1 = _cdbl(((-((sk / q1))) * ((1 - (Exp((((b - r)) * t)) * CND((-d1)))))))
    if _bool((s > sk)):
        _ret = _cdbl((GBlackScholes('p', s, x, t, r, b, v) + (a1 * _pow(((s / sk)), q1))))
    else:
        _ret = _cdbl((x - s))
    return _ret


def Kp(x, t, r, b, v):
    """VBA American.bas: Kp (tradução literal)."""
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    n = 0.0
    m = 0.0
    su = 0.0
    si = 0.0
    h1 = 0.0
    k = 0.0
    d1 = 0.0
    q1u = 0.0
    q1 = 0.0
    lhs = 0.0
    rhs = 0.0
    bi = 0.0
    e = 0.0
    n = _cdbl(((2 * b) / (v ** 2)))
    m = _cdbl(((2 * r) / (v ** 2)))
    q1u = _cdbl(((((-((n - 1))) - Sqr(((((n - 1)) ** 2) + (4 * m))))) / 2))
    su = _cdbl((x / ((1 - (1 / q1u)))))
    h1 = _cdbl((((((b * t) - ((2 * v) * Sqr(t)))) * x) / ((x - su))))
    si = _cdbl((su + (((x - su)) * Exp(h1))))
    k = _cdbl(((2 * r) / (((v ** 2) * ((1 - Exp(((-r) * t))))))))
    d1 = _cdbl((((Log((si / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    q1 = _cdbl(((((-((n - 1))) - Sqr(((((n - 1)) ** 2) + (4 * k))))) / 2))
    lhs = _cdbl((x - si))
    rhs = _cdbl((GBlackScholes('p', si, x, t, r, b, v) - ((((1 - (Exp((((b - r)) * t)) * CND((-d1))))) * si) / q1)))
    bi = _cdbl(((((-Exp((((b - r)) * t))) * CND((-d1))) * ((1 - (1 / q1)))) - (((1 + ((Exp((((b - r)) * t)) * ND((-d1))) / ((v * Sqr(t)))))) / q1)))
    e = _cdbl(1e-06)
    while _bool(((Abs((lhs - rhs)) / x) > e)):
        si = _cdbl(((((x - rhs) + (bi * si))) / ((1 + bi))))
        d1 = _cdbl((((Log((si / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
        lhs = _cdbl((x - si))
        rhs = _cdbl((GBlackScholes('p', si, x, t, r, b, v) - ((((1 - (Exp((((b - r)) * t)) * CND((-d1))))) * si) / q1)))
        bi = _cdbl(((((-Exp((((b - r)) * t))) * CND((-d1))) * ((1 - (1 / q1)))) - (((1 + ((Exp((((b - r)) * t)) * CND((-d1))) / ((v * Sqr(t)))))) / q1)))
    _ret = _cdbl(si)
    return _ret


def EBAWAmericanApprox(outputflag, callputflag, s, x, t, r, b, v, ds=MISSING):
    """VBA American.bas: EBAWAmericanApprox (tradução literal)."""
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
        _ret = BAWAmericanApprox(callputflag, s, x, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((BAWAmericanApprox(callputflag, (s + ds), x, t, r, b, v) - BAWAmericanApprox(callputflag, (s - ds), x, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((BAWAmericanApprox(callputflag, (s + ds), x, t, r, b, v) - BAWAmericanApprox(callputflag, (s - ds), x, t, r, b, v))) / ((2 * ds))) * s) / BAWAmericanApprox(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((BAWAmericanApprox(callputflag, (s + ds), x, t, r, b, v) - (2 * BAWAmericanApprox(callputflag, s, x, t, r, b, v))) + BAWAmericanApprox(callputflag, (s - ds), x, t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((BAWAmericanApprox(callputflag, (s + ds), x, t, r, b, (v + 0.01)) - (2 * BAWAmericanApprox(callputflag, s, x, t, r, b, (v + 0.01)))) + BAWAmericanApprox(callputflag, (s - ds), x, t, r, b, (v + 0.01))) - BAWAmericanApprox(callputflag, (s + ds), x, t, r, b, (v - 0.01))) + (2 * BAWAmericanApprox(callputflag, s, x, t, r, b, (v - 0.01)))) - BAWAmericanApprox(callputflag, (s - ds), x, t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((BAWAmericanApprox(callputflag, (s + ds), x, t, r, b, v) - (2 * BAWAmericanApprox(callputflag, s, x, t, r, b, v))) + BAWAmericanApprox(callputflag, (s - ds), x, t, r, b, v)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'tg', False)):
        _ret = ((((BAWAmericanApprox(callputflag, s, x, (t + (1 / 365)), r, b, v) - (2 * BAWAmericanApprox(callputflag, s, x, t, r, b, v))) + BAWAmericanApprox(callputflag, s, x, (t - (1 / 365)), r, b, v))) / (((1 / 365)) ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((BAWAmericanApprox(callputflag, (s + ds), x, t, r, b, (v + 0.01)) - BAWAmericanApprox(callputflag, (s + ds), x, t, r, b, (v - 0.01))) - BAWAmericanApprox(callputflag, (s - ds), x, t, r, b, (v + 0.01))) + BAWAmericanApprox(callputflag, (s - ds), x, t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((BAWAmericanApprox(callputflag, s, x, t, r, b, (v + 0.01)) - BAWAmericanApprox(callputflag, s, x, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((BAWAmericanApprox(callputflag, s, x, t, r, b, (v + 0.01)) - (2 * BAWAmericanApprox(callputflag, s, x, t, r, b, v))) + BAWAmericanApprox(callputflag, s, x, t, r, b, (v - 0.01)))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((BAWAmericanApprox(callputflag, s, x, t, r, b, (v + 0.01)) - BAWAmericanApprox(callputflag, s, x, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((BAWAmericanApprox(callputflag, s, x, t, r, b, (v + 0.01)) - (2 * BAWAmericanApprox(callputflag, s, x, t, r, b, v))) + BAWAmericanApprox(callputflag, s, x, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (BAWAmericanApprox(callputflag, s, x, 1e-05, r, b, v) - BAWAmericanApprox(callputflag, s, x, t, r, b, v))
        else:
            _ret = (BAWAmericanApprox(callputflag, s, x, (t - (1 / 365)), r, b, v) - BAWAmericanApprox(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((BAWAmericanApprox(callputflag, s, x, t, (r + 0.01), (b + 0.01), v) - BAWAmericanApprox(callputflag, s, x, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((BAWAmericanApprox(callputflag, s, x, t, (r + 0.01), b, v) - BAWAmericanApprox(callputflag, s, x, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((BAWAmericanApprox(callputflag, s, x, t, r, (b - 0.01), v) - BAWAmericanApprox(callputflag, s, x, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((BAWAmericanApprox(callputflag, s, x, t, r, (b + 0.01), v) - BAWAmericanApprox(callputflag, s, x, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((BAWAmericanApprox(callputflag, (s + (2 * ds)), x, t, r, b, v) - (3 * BAWAmericanApprox(callputflag, (s + ds), x, t, r, b, v))) + (3 * BAWAmericanApprox(callputflag, s, x, t, r, b, v))) - BAWAmericanApprox(callputflag, (s - ds), x, t, r, b, v))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((BAWAmericanApprox(callputflag, s, (x + ds), t, r, b, v) - BAWAmericanApprox(callputflag, s, (x - ds), t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((BAWAmericanApprox(callputflag, s, (x + ds), t, r, b, v) - (2 * BAWAmericanApprox(callputflag, s, x, t, r, b, v))) + BAWAmericanApprox(callputflag, s, (x - ds), t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'di', False)):
        _ret = (BAWAmericanApprox(callputflag, s, x, t, r, b, v) - GBlackScholes(callputflag, s, x, t, r, b, v))
    return _ret


def GBlackScholes(callputflag, s, x, t, r, b, v):
    """VBA BlackScholesMerton.bas: GBlackScholes (tradução literal)."""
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


def ImpliedVolGBlackScholes(callputflag, s, x, t, r, b, cm):
    """VBA BlackScholesMerton.bas: ImpliedVolGBlackScholes (tradução literal)."""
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
    n = 0
    vlow = _cdbl(0.005)
    vhigh = _cdbl(4)
    epsilon = _cdbl(1e-08)
    clow = _cdbl(GBlackScholes(callputflag, s, x, t, r, b, vlow))
    chigh = _cdbl(GBlackScholes(callputflag, s, x, t, r, b, vhigh))
    n = _cint(0)
    vi = _cdbl((vlow + ((((cm - clow)) * ((vhigh - vlow))) / ((chigh - clow)))))
    while _bool((Abs((cm - GBlackScholes(callputflag, s, x, t, r, b, vi))) > epsilon)):
        n = _cint((n + 1))
        if _bool((n > 20)):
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
