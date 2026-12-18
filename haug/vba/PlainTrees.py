"""Tradução literal do VBA de PlainTrees.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def Max(x, y):
    """VBA StandardTrees.bas: Max (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Max(x, y)
    return _ret


def TrinomialTree(outputflag, ameeurflag, callputflag, s, x, t, r, b, v, n):
    """VBA StandardTrees.bas: TrinomialTree (tradução literal)."""
    outputflag = _str(outputflag)
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    _ret = None
    optionvalue = None
    optionvalue = VArray([(0, ((n * 2) + 1))], 0.0)
    returnvalue = VArray([(0, 3)], 0.0)
    dt = 0.0
    u = 0.0
    d = 0.0
    pu = 0.0
    pd = 0.0
    pm = 0.0
    df = 0.0
    i = 0
    j = 0
    z = 0
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    dt = _cdbl((t / n))
    u = _cdbl(Exp((v * Sqr((2 * dt)))))
    d = _cdbl(Exp(((-v) * Sqr((2 * dt)))))
    pu = _cdbl((((((Exp(((b * dt) / 2)) - Exp(((-v) * Sqr((dt / 2)))))) / ((Exp((v * Sqr((dt / 2)))) - Exp(((-v) * Sqr((dt / 2)))))))) ** 2))
    pd = _cdbl((((((Exp((v * Sqr((dt / 2)))) - Exp(((b * dt) / 2)))) / ((Exp((v * Sqr((dt / 2)))) - Exp(((-v) * Sqr((dt / 2)))))))) ** 2))
    pm = _cdbl(((1 - pu) - pd))
    df = _cdbl(Exp(((-r) * dt)))
    for i in _vrange(_cint(0), _cint(((2 * n))), 1):
        optionvalue[i] = Max(0, (z * ((((s * _pow(u, Max((i - n), 0))) * _pow(d, Max((n - i), 0))) - x))))
    for j in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for i in _vrange(_cint(0), _cint(((j * 2))), 1):
            optionvalue[i] = (((((pu * optionvalue((i + 2))) + (pm * optionvalue((i + 1)))) + (pd * optionvalue(i)))) * df)
            if _bool(_streq(ameeurflag, 'a', True)):
                optionvalue[i] = Max((z * ((((s * _pow(u, Max((i - j), 0))) * _pow(d, Max((j - i), 0))) - x))), optionvalue(i))
        if _bool((j == 1)):
            returnvalue[1] = (((optionvalue(2) - optionvalue(0))) / (((s * u) - (s * d))))
            returnvalue[2] = ((((((optionvalue(2) - optionvalue(1))) / (((s * u) - s))) - (((optionvalue(1) - optionvalue(0))) / ((s - (s * d)))))) / ((0.5 * (((s * u) - (s * d))))))
            returnvalue[3] = optionvalue(1)
    returnvalue[3] = ((((returnvalue(3) - optionvalue(0))) / dt) / 365)
    returnvalue[0] = optionvalue(0)
    if _bool(_streq(outputflag, 'p', True)):
        _ret = returnvalue(0)
    elif _bool(_streq(outputflag, 'd', True)):
        _ret = returnvalue(1)
    elif _bool(_streq(outputflag, 'g', True)):
        _ret = returnvalue(2)
    elif _bool(_streq(outputflag, 't', True)):
        _ret = returnvalue(3)
    elif _bool(_streq(outputflag, 'a', True)):
        _ret = Application.Transpose(returnvalue())
    return _ret


def EuropeanBinomialPlainVanilla(callputflag, s, x, t, r, b, v, n):
    """VBA StandardTrees.bas: EuropeanBinomialPlainVanilla (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    _ret = 0.0
    u = 0.0
    d = 0.0
    p = 0.0
    sum = 0.0
    dt = 0.0
    a = 0.0
    j = 0
    dt = _cdbl((t / n))
    u = _cdbl(Exp((v * Sqr(dt))))
    d = _cdbl((1 / u))
    p = _cdbl((((Exp((b * dt)) - d)) / ((u - d))))
    a = _cdbl((Int((Log((x / ((s * _pow(d, n))))) / Log((u / d)))) + 1))
    sum = _cdbl(0)
    if _bool(_streq(callputflag, 'c', True)):
        for j in _vrange(_cint(a), _cint(n), 1):
            sum = _cdbl((sum + (((Application.Combin(n, j) * _pow(p, j)) * _pow(((1 - p)), ((n - j)))) * ((((s * _pow(u, j)) * _pow(d, ((n - j)))) - x)))))
    elif _bool(_streq(callputflag, 'p', True)):
        for j in _vrange(_cint(0), _cint((a - 1)), 1):
            sum = _cdbl((sum + (((Application.Combin(n, j) * _pow(p, j)) * _pow(((1 - p)), ((n - j)))) * ((x - ((s * _pow(u, j)) * _pow(d, ((n - j)))))))))
    _ret = _cdbl((Exp(((-r) * t)) * sum))
    return _ret


def CRRBinomial(outputflag, ameeurflag, callputflag, s, x, t, r, b, v, n):
    """VBA StandardTrees.bas: CRRBinomial (tradução literal)."""
    outputflag = _str(outputflag)
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    _ret = None
    optionvalue = None
    u = 0.0
    d = 0.0
    p = 0.0
    returnvalue = VArray([(0, 4)], 0.0)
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
                optionvalue[i] = Max(((z * ((((s * _pow(u, i)) * _pow(d, ((j - i)))) - x)))), ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df))
        if _bool((j == 2)):
            returnvalue[2] = ((((((optionvalue(2) - optionvalue(1))) / (((s * (u ** 2)) - s))) - (((optionvalue(1) - optionvalue(0))) / ((s - (s * (d ** 2))))))) / ((0.5 * (((s * (u ** 2)) - (s * (d ** 2)))))))
            returnvalue[3] = optionvalue(1)
        if _bool((j == 1)):
            returnvalue[1] = (((optionvalue(1) - optionvalue(0))) / (((s * u) - (s * d))))
    returnvalue[3] = ((((returnvalue(3) - optionvalue(0))) / ((2 * dt))) / 365)
    returnvalue[0] = optionvalue(0)
    if _bool(_streq(outputflag, 'p', True)):
        _ret = returnvalue(0)
    elif _bool(_streq(outputflag, 'd', True)):
        _ret = returnvalue(1)
    elif _bool(_streq(outputflag, 'g', True)):
        _ret = returnvalue(2)
    elif _bool(_streq(outputflag, 't', True)):
        _ret = returnvalue(3)
    elif _bool(_streq(outputflag, 'a', True)):
        _ret = Application.Transpose(returnvalue())
    return _ret


def LeisenReimerBinomial(outputflag, ameeurflag, callputflag, s, x, t, r, b, v, n):
    """VBA StandardTrees.bas: LeisenReimerBinomial (tradução literal)."""
    outputflag = _str(outputflag)
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    _ret = None
    optionvalue = None
    returnvalue = VArray([(0, 3)], 0.0)
    d1 = 0.0
    d2 = 0.0
    hd1 = 0.0
    hd2 = 0.0
    u = 0.0
    d = 0.0
    p = 0.0
    dt = 0.0
    df = 0.0
    i = 0
    j = 0
    z = 0
    n = _cint(Application.Odd(n))
    optionvalue = VArray([(0, n)], 0.0)
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - (v * Sqr(t))))
    hd1 = _cdbl((0.5 + (Sgn(d1) * (((0.25 - (0.25 * Exp(((-(((d1 / (((n + (1 / 3)) + (0.1 / ((n + 1))))))) ** 2)) * ((n + (1 / 6)))))))) ** 0.5))))
    hd2 = _cdbl((0.5 + (Sgn(d2) * (((0.25 - (0.25 * Exp(((-(((d2 / (((n + (1 / 3)) + (0.1 / ((n + 1))))))) ** 2)) * ((n + (1 / 6)))))))) ** 0.5))))
    dt = _cdbl((t / n))
    p = _cdbl(hd2)
    u = _cdbl(((Exp((b * dt)) * hd1) / hd2))
    d = _cdbl((((Exp((b * dt)) - (p * u))) / ((1 - p))))
    df = _cdbl(Exp(((-r) * dt)))
    for i in _vrange(_cint(0), _cint(n), 1):
        optionvalue[i] = Max(0, (z * ((((s * _pow(u, i)) * _pow(d, ((n - i)))) - x))))
    for j in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for i in _vrange(_cint(0), _cint(j), 1):
            if _bool(_streq(ameeurflag, 'e', True)):
                optionvalue[i] = ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df)
            elif _bool(_streq(ameeurflag, 'a', True)):
                optionvalue[i] = Max(((z * ((((s * _pow(u, i)) * _pow(d, ((j - i)))) - x)))), ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df))
        if _bool((j == 2)):
            returnvalue[2] = ((((((optionvalue(2) - optionvalue(1))) / (((s * (u ** 2)) - ((s * u) * d)))) - (((optionvalue(1) - optionvalue(0))) / ((((s * u) * d) - (s * (d ** 2))))))) / ((0.5 * (((s * (u ** 2)) - (s * (d ** 2)))))))
            returnvalue[3] = optionvalue(1)
        if _bool((j == 1)):
            returnvalue[1] = (((optionvalue(1) - optionvalue(0))) / (((s * u) - (s * d))))
    returnvalue[0] = optionvalue(0)
    if _bool(_streq(outputflag, 'p', True)):
        _ret = returnvalue(0)
    elif _bool(_streq(outputflag, 'd', True)):
        _ret = returnvalue(1)
    elif _bool(_streq(outputflag, 'g', True)):
        _ret = returnvalue(2)
    elif _bool(_streq(outputflag, 'a', True)):
        _ret = Application.Transpose(returnvalue())
    return _ret


def JarrowRuddBinomial(outputflag, ameeurflag, callputflag, s, x, t, r, b, v, n):
    """VBA StandardTrees.bas: JarrowRuddBinomial (tradução literal)."""
    outputflag = _str(outputflag)
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    _ret = None
    optionvalue = None
    u = 0.0
    d = 0.0
    p = 0.0
    returnvalue = VArray([(0, 4)], 0.0)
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
    u = _cdbl(Exp(((((b - ((v ** 2) / 2))) * dt) + (v * Sqr(dt)))))
    d = _cdbl(Exp(((((b - ((v ** 2) / 2))) * dt) - (v * Sqr(dt)))))
    p = _cdbl(0.5)
    df = _cdbl(Exp(((-r) * dt)))
    for i in _vrange(_cint(0), _cint(n), 1):
        optionvalue[i] = Max(0, (z * ((((s * _pow(u, i)) * _pow(d, ((n - i)))) - x))))
    for j in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for i in _vrange(_cint(0), _cint(j), 1):
            if _bool(_streq(ameeurflag, 'e', True)):
                optionvalue[i] = ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df)
            elif _bool(_streq(ameeurflag, 'a', True)):
                optionvalue[i] = Max(((z * ((((s * _pow(u, i)) * _pow(d, ((j - i)))) - x)))), ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df))
        if _bool((j == 2)):
            returnvalue[2] = ((((((optionvalue(2) - optionvalue(1))) / (((s * (u ** 2)) - ((s * u) * d)))) - (((optionvalue(1) - optionvalue(0))) / ((((s * u) * d) - (s * (d ** 2))))))) / ((0.5 * (((s * (u ** 2)) - (s * (d ** 2)))))))
        if _bool((j == 1)):
            returnvalue[1] = (((optionvalue(1) - optionvalue(0))) / (((s * u) - (s * d))))
    returnvalue[3] = ((((returnvalue(3) - optionvalue(0))) / ((2 * dt))) / 365)
    returnvalue[0] = optionvalue(0)
    if _bool(_streq(outputflag, 'p', True)):
        _ret = returnvalue(0)
    elif _bool(_streq(outputflag, 'd', True)):
        _ret = returnvalue(1)
    elif _bool(_streq(outputflag, 'g', True)):
        _ret = returnvalue(2)
    elif _bool(_streq(outputflag, 'a', True)):
        _ret = Application.Transpose(returnvalue())
    return _ret


def BinomialBridgeBarrier(callputflag, s, x, h, rebate, t, r, b, v, n):
    """VBA Barriers.bas: BinomialBridgeBarrier (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    h = _num(h)
    rebate = _num(rebate)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    _ret = 0.0
    optionvalue = 0.0
    u = 0.0
    d = 0.0
    p = 0.0
    dt = 0.0
    i = 0
    z = 0
    barrierhitprob = 0.0
    rebatevalue = 0.0
    st = 0.0
    pathprob = 0.0
    if _bool(_streq(callputflag, 'c', False)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', False)):
        z = _cint((-1))
    dt = _cdbl((t / n))
    u = _cdbl(Exp(((((b - ((v ** 2) / 2))) * dt) + (v * Sqr(dt)))))
    d = _cdbl(Exp(((((b - ((v ** 2) / 2))) * dt) - (v * Sqr(dt)))))
    p = _cdbl(0.5)
    optionvalue = _cdbl(0)
    pathprob = _cdbl(0)
    for i in _vrange(_cint(0), _cint(n), 1):
        st = _cdbl(((s * _pow(u, i)) * _pow(d, ((n - i)))))
        if _bool((s > h)):
            if _bool((st <= h)):
                barrierhitprob = _cdbl(1)
            else:
                barrierhitprob = _cdbl(Exp((((-2) / (((v ** 2) * t))) * Abs((Log((h / s)) * Log((h / st)))))))
        elif _bool((s < h)):
            if _bool((st >= h)):
                barrierhitprob = _cdbl(1)
            else:
                barrierhitprob = _cdbl(Exp((((-2) / (((v ** 2) * t))) * Abs((Log((s / h)) * Log((st / h)))))))
        pathprob = _cdbl(((Application.Combin(n, i) * _pow(p, i)) * _pow(((1 - p)), ((n - i)))))
        optionvalue = _cdbl((optionvalue + ((((1 - barrierhitprob)) * pathprob) * Max(0, (z * ((st - x)))))))
        rebatevalue = _cdbl((rebatevalue + ((barrierhitprob * rebate) * pathprob)))
    _ret = _cdbl((((optionvalue + rebatevalue)) * Exp(((-r) * t))))
    return _ret


def BarrierBinomial(ameeurflag, typeflag, s, x, h, t, r, b, v, n):
    """VBA Barriers.bas: BarrierBinomial (tradução literal)."""
    ameeurflag = _str(ameeurflag)
    typeflag = _str(typeflag)
    s = _num(s)
    x = _num(x)
    h = _num(h)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    _ret = 0.0
    assetprice = 0.0
    optionvalue = None
    dt = 0.0
    df = 0.0
    u = 0.0
    d = 0.0
    p = 0.0
    i = 0
    j = 0
    phi = 0
    z = 0
    for i in _vrange(_cint(1), _cint(100), 1):
        if _bool((n < Int((((((i ** 2) * (v ** 2)) * t)) / ((Log((s / h))) ** 2))))):
            n = _cint(Int((((((i ** 2) * (v ** 2)) * t)) / ((Log((s / h))) ** 2))))
            break
    optionvalue = VArray([(0, (n + 1))], 0.0)
    if _bool((_streq(typeflag, 'cuo', False) or _streq(typeflag, 'cdo', False))):
        z = _cint(1)
    elif _bool((_streq(typeflag, 'puo', False) or _streq(typeflag, 'pdo', False))):
        z = _cint((-1))
    if _bool((_streq(typeflag, 'cuo', False) or _streq(typeflag, 'puo', False))):
        phi = _cint(1)
    elif _bool((_streq(typeflag, 'cdo', False) or _streq(typeflag, 'pdo', False))):
        phi = _cint((-1))
    dt = _cdbl((t / n))
    u = _cdbl(Exp((v * Sqr(dt))))
    d = _cdbl((1 / u))
    p = _cdbl((((Exp((b * dt)) - d)) / ((u - d))))
    df = _cdbl(Exp(((-r) * dt)))
    for i in _vrange(_cint(0), _cint(n), 1):
        optionvalue[i] = Max(0, (z * ((((s * _pow(u, i)) * _pow(d, ((n - i)))) - x))))
    for j in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for i in _vrange(_cint(0), _cint(j), 1):
            assetprice = _cdbl(((s * _pow(u, i)) * _pow(d, Abs((i - j)))))
            if _bool((phi == 1)):
                if _bool((_streq(ameeurflag, 'e', False) and (assetprice < h))):
                    optionvalue[i] = ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df)
                elif _bool((_streq(ameeurflag, 'a', False) and (assetprice < h))):
                    optionvalue[i] = Max(((z * ((assetprice - x)))), ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df))
                elif _bool((assetprice >= h)):
                    optionvalue[i] = 0
            else:
                if _bool((_streq(ameeurflag, 'e', False) and (assetprice > h))):
                    optionvalue[i] = ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df)
                elif _bool((_streq(ameeurflag, 'a', False) and (assetprice > h))):
                    optionvalue[i] = Max(((z * ((assetprice - x)))), ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df))
                elif _bool((assetprice <= h)):
                    optionvalue[i] = 0
    _ret = _cdbl(optionvalue(0))
    return _ret


def AmericanKnockInBarriers(typeflag, s, x, h, t, r, b, v, n):
    """VBA Barriers.bas: AmericanKnockInBarriers (tradução literal)."""
    typeflag = _str(typeflag)
    s = _num(s)
    x = _num(x)
    h = _num(h)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    _ret = None
    callputflag = ""
    callputflag = _str(Left(typeflag, 1))
    if _bool((h <= x)):
        _ret = (_pow(((s / h)), ((1 - ((2 * b) / (v ** 2))))) * TrinomialTree('p', 'a', callputflag, ((h ** 2) / s), x, t, r, b, v, n))
    elif _bool((h <= Max(x, ((r / ((r - b))) * x)))):
        _ret = ((_pow(((s / h)), ((1 - ((2 * b) / (v ** 2))))) * ((TrinomialTree('p', 'a', callputflag, ((h ** 2) / s), x, t, r, b, v, n) - GBlackScholes(callputflag, ((h ** 2) / s), x, t, r, b, v)))) + StandardBarrier(typeflag, s, x, h, 0, t, r, b, v))
    return _ret


def GBlackScholes(callputflag, s, x, t, r, b, v):
    """VBA Analytics.bas: GBlackScholes (tradução literal)."""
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


def StandardBarrier(typeflag, s, x, h, k, t, r, b, v):
    """VBA Analytics.bas: StandardBarrier (tradução literal)."""
    typeflag = _str(typeflag)
    s = _num(s)
    x = _num(x)
    h = _num(h)
    k = _num(k)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = None
    mu = 0.0
    lambda_ = 0.0
    x1 = 0.0
    x2 = 0.0
    y1 = 0.0
    y2 = 0.0
    z = 0.0
    eta = 0
    phi = 0
    f1 = 0.0
    f2 = 0.0
    f3 = 0.0
    f4 = 0.0
    f5 = 0.0
    f6 = 0.0
    mu = _cdbl((((b - ((v ** 2) / 2))) / (v ** 2)))
    lambda_ = _cdbl(Sqr(((mu ** 2) + ((2 * r) / (v ** 2)))))
    x1 = _cdbl(((Log((s / x)) / ((v * Sqr(t)))) + ((((1 + mu)) * v) * Sqr(t))))
    x2 = _cdbl(((Log((s / h)) / ((v * Sqr(t)))) + ((((1 + mu)) * v) * Sqr(t))))
    y1 = _cdbl(((Log(((h ** 2) / ((s * x)))) / ((v * Sqr(t)))) + ((((1 + mu)) * v) * Sqr(t))))
    y2 = _cdbl(((Log((h / s)) / ((v * Sqr(t)))) + ((((1 + mu)) * v) * Sqr(t))))
    z = _cdbl(((Log((h / s)) / ((v * Sqr(t)))) + ((lambda_ * v) * Sqr(t))))
    if _bool((_streq(typeflag, 'cdi', False) or _streq(typeflag, 'cdo', False))):
        eta = _cint(1)
        phi = _cint(1)
    elif _bool((_streq(typeflag, 'cui', False) or _streq(typeflag, 'cuo', False))):
        eta = _cint((-1))
        phi = _cint(1)
    elif _bool((_streq(typeflag, 'pdi', False) or _streq(typeflag, 'pdo', False))):
        eta = _cint(1)
        phi = _cint((-1))
    elif _bool((_streq(typeflag, 'pui', False) or _streq(typeflag, 'puo', False))):
        eta = _cint((-1))
        phi = _cint((-1))
    f1 = _cdbl(((((phi * s) * Exp((((b - r)) * t))) * CND((phi * x1))) - (((phi * x) * Exp(((-r) * t))) * CND(((phi * x1) - ((phi * v) * Sqr(t)))))))
    f2 = _cdbl(((((phi * s) * Exp((((b - r)) * t))) * CND((phi * x2))) - (((phi * x) * Exp(((-r) * t))) * CND(((phi * x2) - ((phi * v) * Sqr(t)))))))
    f3 = _cdbl((((((phi * s) * Exp((((b - r)) * t))) * _pow(((h / s)), ((2 * ((mu + 1)))))) * CND((eta * y1))) - ((((phi * x) * Exp(((-r) * t))) * _pow(((h / s)), ((2 * mu)))) * CND(((eta * y1) - ((eta * v) * Sqr(t)))))))
    f4 = _cdbl((((((phi * s) * Exp((((b - r)) * t))) * _pow(((h / s)), ((2 * ((mu + 1)))))) * CND((eta * y2))) - ((((phi * x) * Exp(((-r) * t))) * _pow(((h / s)), ((2 * mu)))) * CND(((eta * y2) - ((eta * v) * Sqr(t)))))))
    f5 = _cdbl(((k * Exp(((-r) * t))) * ((CND(((eta * x2) - ((eta * v) * Sqr(t)))) - (_pow(((h / s)), ((2 * mu))) * CND(((eta * y2) - ((eta * v) * Sqr(t)))))))))
    f6 = _cdbl((k * (((_pow(((h / s)), ((mu + lambda_))) * CND((eta * z))) + (_pow(((h / s)), ((mu - lambda_))) * CND(((eta * z) - ((((2 * eta) * lambda_) * v) * Sqr(t)))))))))
    if _bool((x > h)):
        _sel1 = typeflag
        if _streq(_sel1, 'cdi', False):
            _ret = (f3 + f5)
        elif _streq(_sel1, 'cui', False):
            _ret = (f1 + f5)
        elif _streq(_sel1, 'pdi', False):
            _ret = (((f2 - f3) + f4) + f5)
        elif _streq(_sel1, 'pui', False):
            _ret = (((f1 - f2) + f4) + f5)
        elif _streq(_sel1, 'cdo', False):
            _ret = ((f1 - f3) + f6)
        elif _streq(_sel1, 'cuo', False):
            _ret = f6
        elif _streq(_sel1, 'pdo', False):
            _ret = ((((f1 - f2) + f3) - f4) + f6)
        elif _streq(_sel1, 'puo', False):
            _ret = ((f2 - f4) + f6)
    elif _bool((x < h)):
        _sel2 = typeflag
        if _streq(_sel2, 'cdi', False):
            _ret = (((f1 - f2) + f4) + f5)
        elif _streq(_sel2, 'cui', False):
            _ret = (((f2 - f3) + f4) + f5)
        elif _streq(_sel2, 'pdi', False):
            _ret = (f1 + f5)
        elif _streq(_sel2, 'pui', False):
            _ret = (f3 + f5)
        elif _streq(_sel2, 'cdo', False):
            _ret = ((f2 + f6) - f4)
        elif _streq(_sel2, 'cuo', False):
            _ret = ((((f1 - f2) + f3) - f4) + f6)
        elif _streq(_sel2, 'pdo', False):
            _ret = f6
        elif _streq(_sel2, 'puo', False):
            _ret = ((f1 - f3) + f6)
    return _ret


def DiscreteAdjustedBarrier(s, h, v, dt):
    """VBA Barriers.bas: DiscreteAdjustedBarrier (tradução literal)."""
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


def TrinomialTreeBarrierDerman(ameeurflag, callputflag, s, x, h, t, r, b, v, n):
    """VBA Barriers.bas: TrinomialTreeBarrierDerman (tradução literal)."""
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    h = _num(h)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    _ret = 0.0
    optionvalue = None
    dt = 0.0
    u = 0.0
    d = 0.0
    pu = 0.0
    pd = 0.0
    pm = 0.0
    i = 0
    j = 0
    z = 0
    df = 0.0
    si1 = 0.0
    si2 = 0.0
    optionvalue = VArray([(0, ((n * 2) + 1))], 0.0)
    if _bool(_streq(callputflag, 'c', False)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', False)):
        z = _cint((-1))
    dt = _cdbl((t / n))
    u = _cdbl(Exp((v * Sqr((2 * dt)))))
    d = _cdbl(Exp(((-v) * Sqr((2 * dt)))))
    pu = _cdbl((((((Exp(((b * dt) / 2)) - Exp(((-v) * Sqr((dt / 2)))))) / ((Exp((v * Sqr((dt / 2)))) - Exp(((-v) * Sqr((dt / 2)))))))) ** 2))
    pd = _cdbl((((((Exp((v * Sqr((dt / 2)))) - Exp(((b * dt) / 2)))) / ((Exp((v * Sqr((dt / 2)))) - Exp(((-v) * Sqr((dt / 2)))))))) ** 2))
    pm = _cdbl(((1 - pu) - pd))
    df = _cdbl(Exp(((-r) * dt)))
    for i in _vrange(_cint(0), _cint((2 * n)), 1):
        si1 = _cdbl(((s * _pow(u, Max((i - n), 0))) * _pow(d, Max((((n * 2) - n) - i), 0))))
        si2 = _cdbl((si1 * d))
        optionvalue[i] = Max(0, (z * ((si1 - x))))
        if _bool((si1 <= h)):
            optionvalue[i] = 0
        elif _bool((((si1 > h) and (si2 <= h)) and ((i - 1) > 0))):
            optionvalue[i] = ((((si1 - h)) / ((si1 - si2))) * ((optionvalue(i) - 0)))
    for j in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for i in _vrange(_cint(0), _cint((j * 2)), 1):
            si1 = _cdbl(((s * _pow(u, Max((i - j), 0))) * _pow(d, Max((((j * 2) - j) - i), 0))))
            si2 = _cdbl((si1 * d))
            optionvalue[i] = (((((pu * optionvalue((i + 2))) + (pm * optionvalue((i + 1)))) + (pd * optionvalue(i)))) * df)
            if _bool(_streq(ameeurflag, 'a', False)):
                optionvalue[i] = Max(((z * ((si1 - x)))), optionvalue(i))
            if _bool((si1 <= h)):
                optionvalue[i] = 0
            elif _bool((((si1 > h) and (si2 <= h)) and ((i - 1) > 0))):
                optionvalue[i] = ((((si1 - h)) / ((si1 - si2))) * ((optionvalue(i) - 0)))
    _ret = _cdbl(optionvalue(0))
    return _ret


def BinomialCompoundOption(outputflag, compoundeurameflag, ameeurflag, compoundtypeflag, s, x1, x2, t1, t2, r, b, v, n):
    """VBA VariousExotic.bas: BinomialCompoundOption (tradução literal)."""
    outputflag = _str(outputflag)
    compoundeurameflag = _str(compoundeurameflag)
    ameeurflag = _str(ameeurflag)
    compoundtypeflag = _str(compoundtypeflag)
    s = _num(s)
    x1 = _num(x1)
    x2 = _num(x2)
    t1 = _num(t1)
    t2 = _num(t2)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    _ret = None
    optionvalue = None
    returnvalue = VArray([(0, 3)], 0.0)
    u = 0.0
    d = 0.0
    p = 0.0
    dt = 0.0
    df = 0.0
    i = 0
    j = 0
    z = 0
    y = 0
    w = 0
    optionvalue = VArray([(0, (n + 1))], 0.0)
    if _bool((_streq(compoundtypeflag, 'cc', False) or _streq(compoundtypeflag, 'pc', False))):
        z = _cint(1)
    else:
        z = _cint((-1))
    if _bool((_streq(compoundtypeflag, 'cc', False) or _streq(compoundtypeflag, 'cp', False))):
        y = _cint(1)
    else:
        y = _cint((-1))
    w = _cint(1)
    dt = _cdbl((t2 / n))
    u = _cdbl(Exp((v * Sqr(dt))))
    d = _cdbl((1 / u))
    p = _cdbl((((Exp((b * dt)) - d)) / ((u - d))))
    df = _cdbl(Exp(((-r) * dt)))
    for i in _vrange(_cint(0), _cint(n), 1):
        optionvalue[i] = Max(0, (z * ((((s * _pow(u, i)) * _pow(d, ((n - i)))) - x1))))
    for j in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for i in _vrange(_cint(0), _cint(j), 1):
            optionvalue[i] = ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df)
            if _bool(_streq(ameeurflag, 'a', False)):
                optionvalue[i] = Max(((z * ((((s * _pow(u, i)) * _pow(d, ((j - i)))) - x1)))), optionvalue(i))
            if _bool(((t1 >= (dt * j)) and (w == 1))):
                optionvalue[i] = Max((y * ((optionvalue(i) - x2))), 0)
                if _bool((i == j)):
                    w = _cint((-1))
            if _bool(((w == (-1)) and _streq(compoundeurameflag, 'a', False))):
                optionvalue[i] = Max((y * ((optionvalue(i) - x2))), optionvalue(i))
        if _bool((j == 2)):
            returnvalue[2] = ((((((optionvalue(2) - optionvalue(1))) / (((s * (u ** 2)) - s))) - (((optionvalue(1) - optionvalue(0))) / ((s - (s * (d ** 2))))))) / ((0.5 * (((s * (u ** 2)) - (s * (d ** 2)))))))
            returnvalue[3] = optionvalue(1)
        if _bool((j == 1)):
            returnvalue[1] = (((optionvalue(1) - optionvalue(0))) / (((s * u) - (s * d))))
    returnvalue[3] = ((((returnvalue(3) - optionvalue(0))) / ((2 * dt))) / 365)
    returnvalue[0] = optionvalue(0)
    if _bool(_streq(outputflag, 'p', False)):
        _ret = returnvalue(0)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = returnvalue(1)
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = returnvalue(2)
    elif _bool(_streq(outputflag, 't', False)):
        _ret = returnvalue(3)
    elif _bool(_streq(outputflag, 'a', False)):
        _ret = Application.Transpose(returnvalue())
    return _ret


def BinomialCompoundExoticOption(outputflag, ameeurflag, typeflag, underlyingoptiontype, s, x1, x2, t1, t2, r, b, v, pow, cap, n):
    """VBA VariousExotic.bas: BinomialCompoundExoticOption (tradução literal)."""
    outputflag = _str(outputflag)
    ameeurflag = _str(ameeurflag)
    typeflag = _str(typeflag)
    underlyingoptiontype = _cint(underlyingoptiontype)
    s = _num(s)
    x1 = _num(x1)
    x2 = _num(x2)
    t1 = _num(t1)
    t2 = _num(t2)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    pow = _num(pow)
    cap = _num(cap)
    n = _cint(n)
    _ret = None
    optionvalue = None
    u = 0.0
    d = 0.0
    p = 0.0
    returnvalue = VArray([(0, 3)], 0.0)
    dt = 0.0
    df = 0.0
    st = 0.0
    i = 0
    j = 0
    z = 0
    y = 0
    w = 0
    optionvalue = VArray([(0, (n + 1))], 0.0)
    if _bool((_streq(typeflag, 'cc', False) or _streq(typeflag, 'pc', False))):
        z = _cint(1)
    else:
        z = _cint((-1))
    if _bool((_streq(typeflag, 'cc', False) or _streq(typeflag, 'cp', False))):
        y = _cint(1)
    else:
        y = _cint((-1))
    w = _cint(1)
    dt = _cdbl((t2 / n))
    u = _cdbl(Exp((v * Sqr(dt))))
    d = _cdbl((1 / u))
    p = _cdbl((((Exp((b * dt)) - d)) / ((u - d))))
    df = _cdbl(Exp(((-r) * dt)))
    for i in _vrange(_cint(0), _cint(n), 1):
        st = _cdbl(((s * _pow(u, i)) * _pow(d, ((n - i)))))
        optionvalue[i] = BinomialPayoff(underlyingoptiontype, z, st, x1, pow, cap)
    for j in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for i in _vrange(_cint(0), _cint(j), 1):
            optionvalue[i] = ((((p * optionvalue((i + 1))) + (((1 - p)) * optionvalue(i)))) * df)
            if _bool(_streq(ameeurflag, 'a', False)):
                st = _cdbl(((s * _pow(u, i)) * _pow(d, ((j - i)))))
                optionvalue[i] = Max(BinomialPayoff(underlyingoptiontype, z, st, x1, pow, cap), optionvalue(i))
            if _bool(((t1 >= (dt * j)) and (w == 1))):
                optionvalue[i] = Max((y * ((optionvalue(i) - x2))), 0)
                if _bool((i == j)):
                    w = _cint((-1))
        if _bool((j == 2)):
            returnvalue[2] = ((((((optionvalue(2) - optionvalue(1))) / (((s * (u ** 2)) - s))) - (((optionvalue(1) - optionvalue(0))) / ((s - (s * (d ** 2))))))) / ((0.5 * (((s * (u ** 2)) - (s * (d ** 2)))))))
            returnvalue[3] = optionvalue(1)
        if _bool((j == 1)):
            returnvalue[1] = (((optionvalue(1) - optionvalue(0))) / (((s * u) - (s * d))))
    returnvalue[3] = ((((returnvalue(3) - optionvalue(0))) / ((2 * dt))) / 365)
    returnvalue[0] = optionvalue(0)
    if _bool(_streq(outputflag, 'p', False)):
        _ret = returnvalue(0)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = returnvalue(1)
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = returnvalue(2)
    elif _bool(_streq(outputflag, 't', False)):
        _ret = returnvalue(3)
    elif _bool(_streq(outputflag, 'a', False)):
        _ret = Application.Transpose(returnvalue())
    return _ret


def EuropeanBinomial(typeflag, callputflag, s, x, t, r, b, v, pow, cap, n):
    """VBA VariousExotic.bas: EuropeanBinomial (tradução literal)."""
    typeflag = _cint(typeflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    pow = _num(pow)
    cap = _num(cap)
    n = _cint(n)
    _ret = 0.0
    u = 0.0
    d = 0.0
    p = 0.0
    sum = 0.0
    dt = 0.0
    si = 0.0
    z = 0
    j = 0
    z = _cint(1)
    if _bool(_streq(callputflag, 'p', False)):
        z = _cint((-1))
    dt = _cdbl((t / n))
    u = _cdbl(Exp((v * Sqr(dt))))
    d = _cdbl((1 / u))
    p = _cdbl((((Exp((b * dt)) - d)) / ((u - d))))
    sum = _cdbl(0)
    for j in _vrange(_cint(0), _cint(n), 1):
        si = _cdbl(((s * _pow(u, j)) * _pow(d, ((n - j)))))
        sum = _cdbl((sum + (((Application.Combin(n, j) * _pow(p, j)) * _pow(((1 - p)), ((n - j)))) * BinomialPayoff(typeflag, z, si, x, pow, cap))))
    _ret = _cdbl((Exp(((-r) * t)) * sum))
    return _ret


def BinomialPayoff(typeflag, z, s, x, pow, cap):
    """VBA VariousExotic.bas: BinomialPayoff (tradução literal)."""
    typeflag = _cint(typeflag)
    z = _cint(z)
    s = _num(s)
    x = _num(x)
    pow = _num(pow)
    cap = _num(cap)
    _ret = 0.0
    if _bool((typeflag == 1)):
        _ret = _cdbl(Max((z * ((s - x))), 0))
    elif _bool((typeflag == 2)):
        _ret = _cdbl(_pow(s, pow))
    elif _bool((typeflag == 3)):
        _ret = _cdbl(Application.Min(_pow(s, pow), cap))
    elif _bool((typeflag == 4)):
        _ret = _cdbl(_pow(((s / x)), pow))
    elif _bool((typeflag == 5)):
        _ret = _cdbl((z * _pow(((s - x)), pow)))
    elif _bool((typeflag == 6)):
        _ret = _cdbl(Max((z * ((_pow(s, pow) - x))), 0))
    elif _bool((typeflag == 7)):
        _ret = _cdbl(Application.Min(Max((z * ((_pow(s, pow) - x))), 0), cap))
    elif _bool((typeflag == 8)):
        _ret = _cdbl(_pow(Max(((z * ((s - x)))), 0), pow))
    elif _bool((typeflag == 9)):
        _ret = _cdbl(Application.Min(_pow(Max(((z * ((s - x)))), 0), pow), cap))
    elif _bool((typeflag == 10)):
        _ret = _cdbl(Max((z * ((Sin(s) - x))), 0))
    elif _bool((typeflag == 11)):
        _ret = _cdbl(Max((z * ((Cos(s) - x))), 0))
    elif _bool((typeflag == 12)):
        _ret = _cdbl(Max((z * ((Tan(s) - x))), 0))
    elif _bool((typeflag == 13)):
        _ret = _cdbl(Log(s))
    elif _bool((typeflag == 14)):
        _ret = _cdbl(Log((s / x)))
    elif _bool((typeflag == 15)):
        _ret = _cdbl(Max(Log((s / x)), 0))
    elif _bool((typeflag == 16)):
        _ret = _cdbl(Sqr(s))
    elif _bool((typeflag == 17)):
        _ret = _cdbl(Sqr((s / x)))
    elif _bool((typeflag == 18)):
        _ret = _cdbl(Sqr(Max((z * ((s - x))), 0)))
    return _ret


def CND(x):
    """VBA Analytics.bas: CND (tradução literal)."""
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


def RubinsteinSKB(expansion, outputflag, callputflag, s, x, t, r, b, v, skew, kurt, n):
    """VBA WorkLab.bas: RubinsteinSKB (tradução literal)."""
    expansion = _str(expansion)
    outputflag = _str(outputflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    skew = _num(skew)
    kurt = _num(kurt)
    n = _num(n)
    _ret = None
    u = 0.0
    d = 0.0
    p = None
    sum = 0.0
    psum = 0.0
    dt = 0.0
    a = 0.0
    i = 0
    z = 0
    xi = 0.0
    st = None
    z = _cint(1)
    if _bool(_streq(callputflag, 'p', False)):
        z = _cint((-1))
    p = VArray([(0, n)], 0.0)
    st = VArray([(0, n)], 0.0)
    dt = _cdbl(((t / n)))
    u = _cdbl(Exp(((((b - ((v ** 2) / 2))) * dt) + (v * Sqr(dt)))))
    d = _cdbl(Exp(((((b - ((v ** 2) / 2))) * dt) - (v * Sqr(dt)))))
    sum = _cdbl(0)
    psum = _cdbl(0)
    for i in _vrange(_cint(0), _cint(n), _cint(1)):
        xi = _cdbl(((((2 * i) - n)) / Sqr(n)))
        if _bool(_streq(expansion, 'e', False)):
            p[i] = ((Application.Combin(n, i) * _pow(0.5, n)) * ((((1 + (((1 / 6) * skew) * (((xi ** 3) - (3 * xi))))) + (((1 / 24) * ((kurt - 3))) * ((((xi ** 4) - (6 * (xi ** 2))) + 3)))) + (((skew ** 2) * (((((xi ** 6) - (15 * (xi ** 4))) + (45 * (xi ** 2))) - 15))) / 72))))
        else:
            p[i] = ((Application.Combin(n, i) * _pow(0.5, n)) * (((1 + (((1 / 6) * skew) * (((xi ** 3) - (3 * xi))))) + (((1 / 24) * ((kurt - 3))) * ((((xi ** 4) - (6 * (xi ** 2))) + 3))))))
        psum = _cdbl((psum + p(i)))
        st[i] = ((s * _pow(u, i)) * _pow(d, ((n - i))))
    for i in _vrange(_cint(0), _cint(n), _cint(1)):
        p[i] = (p(i) / psum)
        sum = _cdbl((sum + (p(i) * Max((z * ((((s * _pow(u, i)) * _pow(d, ((n - i)))) - x))), 0))))
    if _bool(_streq(outputflag, 'p', False)):
        _ret = (Exp(((-r) * t)) * sum)
    elif _bool(_streq(outputflag, 'prob', False)):
        _ret = Application.Transpose(p())
    elif _bool(_streq(outputflag, 'St', False)):
        _ret = Application.Transpose(st())
    return _ret
