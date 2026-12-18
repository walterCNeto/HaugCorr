"""Tradução literal do VBA de MonteCarlo.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def Max(x, y):
    """VBA Distributions.bas: Max (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Max(x, y)
    return _ret


def MonteCarloStandardBarrier(callputflag, s, x, h, t, r, b, v, nsimulations):
    """VBA MonteCarlo.bas: MonteCarloStandardBarrier (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    h = _num(h)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    st = 0.0
    sum = 0.0
    drift = 0.0
    vsqrdt = 0.0
    barrierhitprob = 0.0
    i = 0
    z = 0
    drift = _cdbl((((b - ((v ** 2) / 2))) * t))
    vsqrdt = _cdbl((v * Sqr(t)))
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    for i in _vrange(_cint(0), _cint(nsimulations), 1):
        st = _cdbl((s * Exp((drift + (vsqrdt * Application.NormInv(Rnd(), 0, 1))))))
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
        sum = _cdbl((sum + (((1 - barrierhitprob)) * Max((z * ((st - x))), 0))))
    _ret = _cdbl((Exp(((-r) * t)) * ((sum / nsimulations))))
    return _ret


def MonteCarloWindowBarrier(callputflag, s, x, h, t1, t2, t, r, b, v, nsimulations):
    """VBA MonteCarlo.bas: MonteCarloWindowBarrier (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    h = _num(h)
    t1 = _num(t1)
    t2 = _num(t2)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    st1 = 0.0
    st2 = 0.0
    st = 0.0
    sum = 0.0
    barrierhitprob = 0.0
    drift1 = 0.0
    drift2 = 0.0
    drift3 = 0.0
    vsqrdt1 = 0.0
    vsqrdt2 = 0.0
    vsqrdt3 = 0.0
    i = 0
    z = 0
    drift1 = _cdbl((((b - ((v ** 2) / 2))) * t1))
    drift2 = _cdbl((((b - ((v ** 2) / 2))) * ((t2 - t1))))
    drift3 = _cdbl((((b - ((v ** 2) / 2))) * ((t - t2))))
    vsqrdt1 = _cdbl((v * Sqr(t1)))
    vsqrdt2 = _cdbl((v * Sqr((t2 - t1))))
    vsqrdt3 = _cdbl((v * Sqr((t - t2))))
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    for i in _vrange(_cint(0), _cint(nsimulations), 1):
        st1 = _cdbl((s * Exp((drift1 + (vsqrdt1 * Application.NormInv(Rnd(), 0, 1))))))
        st2 = _cdbl((st1 * Exp((drift2 + (vsqrdt2 * Application.NormInv(Rnd(), 0, 1))))))
        st = _cdbl((st2 * Exp((drift3 + (vsqrdt3 * Application.NormInv(Rnd(), 0, 1))))))
        if _bool((s > h)):
            if _bool(((st2 <= h) or (st1 <= h))):
                barrierhitprob = _cdbl(1)
            else:
                barrierhitprob = _cdbl(Exp((((-2) / (((v ** 2) * t))) * Abs((Log((h / st1)) * Log((h / st2)))))))
        elif _bool((s < h)):
            if _bool(((st2 >= h) or (st1 >= h))):
                barrierhitprob = _cdbl(1)
            else:
                barrierhitprob = _cdbl(Exp((((-2) / (((v ** 2) * t))) * Abs((Log((st1 / h)) * Log((st2 / h)))))))
        sum = _cdbl((sum + (((1 - barrierhitprob)) * Max((z * ((st - x))), 0))))
    _ret = _cdbl((Exp(((-r) * t)) * ((sum / nsimulations))))
    return _ret


def MonteCarloTripleAsset(callputflag, s1, s2, s3, x, t, r, b1, b2, b3, v1, v2, v3, rho12, rho13, rho23, nsimulations):
    """VBA MonteCarlo.bas: MonteCarloTripleAsset (tradução literal)."""
    callputflag = _str(callputflag)
    s1 = _num(s1)
    s2 = _num(s2)
    s3 = _num(s3)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b1 = _num(b1)
    b2 = _num(b2)
    b3 = _num(b3)
    v1 = _num(v1)
    v2 = _num(v2)
    v3 = _num(v3)
    rho12 = _num(rho12)
    rho13 = _num(rho13)
    rho23 = _num(rho23)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    dt = 0.0
    st1 = 0.0
    st2 = 0.0
    st3 = 0.0
    i = 0
    z = 0
    sum = 0.0
    g = 0.0
    drift1 = 0.0
    drift2 = 0.0
    drift3 = 0.0
    v1sqrdt = 0.0
    v2sqrdt = 0.0
    v3sqrdt = 0.0
    epsilon1 = 0.0
    epsilon2 = 0.0
    epsilon3 = 0.0
    alpha2 = 0.0
    alpha3 = 0.0
    z = _cint(1)
    if _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    drift1 = _cdbl((((b1 - ((v1 * v1) / 2))) * t))
    drift2 = _cdbl((((b2 - ((v2 * v2) / 2))) * t))
    drift3 = _cdbl((((b2 - ((v3 * v3) / 2))) * t))
    v1sqrdt = _cdbl((v1 * Sqr(t)))
    v2sqrdt = _cdbl((v2 * Sqr(t)))
    v3sqrdt = _cdbl((v3 * Sqr(t)))
    g = _cdbl(Sqr((((1 - (rho13 ** 2))) / (((((1 - (rho12 ** 2)) - (rho23 ** 2)) - (rho13 ** 2)) + (((2 * rho12) * rho13) * rho23))))))
    sum = _cdbl(0)
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        st1 = _cdbl(s1)
        st2 = _cdbl(s2)
        st3 = _cdbl(s3)
        epsilon1 = _cdbl(Application.NormInv(Rnd(), 0, 1))
        epsilon2 = _cdbl(Application.NormInv(Rnd(), 0, 1))
        epsilon3 = _cdbl(Application.NormInv(Rnd(), 0, 1))
        alpha2 = _cdbl(((rho12 * epsilon1) + (epsilon2 * Sqr((1 - (rho12 ** 2))))))
        alpha3 = _cdbl((((epsilon3 / g) + (((rho23 - (rho13 * rho12))) * epsilon2)) + ((rho13 * epsilon1) * Sqr((1 / ((1 - (rho12 ** 2))))))))
        st1 = _cdbl((st1 * Exp((drift1 + (v1sqrdt * epsilon1)))))
        st2 = _cdbl((st2 * Exp((drift2 + (v2sqrdt * alpha2)))))
        st3 = _cdbl((st3 * Exp((drift3 + (v3sqrdt * alpha3)))))
        sum = _cdbl((sum + Application.Max((z * (((st1 - st2) - x))), (z * (((st3 - st2) - x))), 0)))
    _ret = _cdbl(((Exp(((-r) * t)) * sum) / nsimulations))
    return _ret


def QuasiMonteCarloTripleAsset(callputflag, s1, s2, s3, x, t, r, b1, b2, b3, v1, v2, v3, rho12, rho13, rho23, nsimulations):
    """VBA MonteCarlo.bas: QuasiMonteCarloTripleAsset (tradução literal)."""
    callputflag = _str(callputflag)
    s1 = _num(s1)
    s2 = _num(s2)
    s3 = _num(s3)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b1 = _num(b1)
    b2 = _num(b2)
    b3 = _num(b3)
    v1 = _num(v1)
    v2 = _num(v2)
    v3 = _num(v3)
    rho12 = _num(rho12)
    rho13 = _num(rho13)
    rho23 = _num(rho23)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    dt = 0.0
    st1 = 0.0
    st2 = 0.0
    st3 = 0.0
    i = 0
    z = 0
    sum = 0.0
    g = 0.0
    drift1 = 0.0
    drift2 = 0.0
    drift3 = 0.0
    v1sqrdt = 0.0
    v2sqrdt = 0.0
    v3sqrdt = 0.0
    epsilon1 = 0.0
    epsilon2 = 0.0
    alpha2 = 0.0
    alpha3 = 0.0
    z = _cint(1)
    if _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    drift1 = _cdbl((((b1 - ((v1 * v1) / 2))) * t))
    drift2 = _cdbl((((b2 - ((v2 * v2) / 2))) * t))
    drift3 = _cdbl((((b2 - ((v3 * v3) / 2))) * t))
    v1sqrdt = _cdbl((v1 * Sqr(t)))
    v2sqrdt = _cdbl((v2 * Sqr(t)))
    v3sqrdt = _cdbl((v3 * Sqr(t)))
    g = _cdbl(Sqr((((1 - (rho13 ** 2))) / (((((1 - (rho12 ** 2)) - (rho23 ** 2)) - (rho13 ** 2)) + (((2 * rho12) * rho13) * rho23))))))
    sum = _cdbl(0)
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        st1 = _cdbl(s1)
        st2 = _cdbl(s2)
        st3 = _cdbl(s3)
        epsilon1 = _cdbl(BoxMuller(Halton(i, 3), Halton(i, 5)))
        epsilon2 = _cdbl(BoxMuller(Halton(i, 7), Halton(i, 11)))
        alpha2 = _cdbl(((rho12 * epsilon1) + (epsilon2 * Sqr((1 - (rho12 ** 2))))))
        alpha3 = _cdbl((((BoxMuller(Halton(i, 13), Halton(i, 15)) / g) + (((rho23 - (rho13 * rho12))) * epsilon2)) + ((rho13 * epsilon1) * Sqr((1 / ((1 - (rho12 ** 2))))))))
        st1 = _cdbl((st1 * Exp((drift1 + (v1sqrdt * epsilon1)))))
        st2 = _cdbl((st2 * Exp((drift2 + (v2sqrdt * alpha2)))))
        st3 = _cdbl((st3 * Exp((drift3 + (v3sqrdt * alpha3)))))
        sum = _cdbl((sum + Application.Max((z * (((st1 - st2) - x))), (z * (((st3 - st2) - x))), 0)))
    _ret = _cdbl(((Exp(((-r) * t)) * sum) / nsimulations))
    return _ret


def CallableWarrantNDays(callputflag, s, x, h, t, r, b, v, daysperyear, nsimulations, movingdaysn):
    """VBA MonteCarlo.bas: CallableWarrantNDays (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    h = _num(h)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    daysperyear = _cint(daysperyear)
    nsimulations = _cint(nsimulations)
    movingdaysn = _cint(movingdaysn)
    _ret = 0.0
    i = 0
    j = 0
    n = 0
    counter = 0
    z = 0
    dt = 0.0
    st = 0.0
    sum = 0.0
    drift = 0.0
    vsqrt = 0.0
    barrierhitprob = 0.0
    z = _cint(1)
    if _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    n = _cint((daysperyear * t))
    dt = _cdbl((t / n))
    drift = _cdbl((((b - ((v * v) * 0.5))) * dt))
    vsqrt = _cdbl((v * Sqr(dt)))
    sum = _cdbl(0)
    for j in _vrange(_cint(1), _cint(nsimulations), 1):
        barrierhitprob = _cdbl(0)
        st = _cdbl(s)
        counter = _cint(0)
        for i in _vrange(_cint(2), _cint(n), 1):
            st = _cdbl((st * Exp((drift + (vsqrt * Application.NormInv(Rnd(), 0, 1))))))
            if _bool((z == 1)):
                if _bool((st > h)):
                    counter = _cint((counter + 1))
                else:
                    counter = _cint(0)
            elif _bool((z == (-1))):
                if _bool((st < h)):
                    counter = _cint((counter + 1))
                else:
                    counter = _cint(0)
            if _bool((counter == movingdaysn)):
                sum = _cdbl((sum + (Exp(((-r) * ((i * dt)))) * Max((z * ((st - x))), 0))))
                barrierhitprob = _cdbl(1)
                break
        sum = _cdbl((sum + ((Exp(((-r) * t)) * ((1 - barrierhitprob))) * Max((z * ((st - x))), 0))))
    _ret = _cdbl((sum / nsimulations))
    return _ret


def MonteCarloStandardOptionAntithetic(callputflag, s, x, t, r, b, v, nsimulations):
    """VBA MonteCarlo.bas: MonteCarloStandardOptionAntithetic (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    st1 = 0.0
    st2 = 0.0
    epsilon = 0.0
    sum = 0.0
    drift = 0.0
    vsqrdt = 0.0
    i = 0
    j = 0
    z = 0
    drift = _cdbl((((b - ((v ** 2) / 2))) * t))
    vsqrdt = _cdbl((v * Sqr(t)))
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        epsilon = _cdbl(Application.NormInv(Rnd(), 0, 1))
        st1 = _cdbl((s * Exp((drift + (vsqrdt * epsilon)))))
        st2 = _cdbl((s * Exp((drift + (vsqrdt * ((-epsilon)))))))
        sum = _cdbl((sum + (((Max((z * ((st1 - x))), 0) + Max((z * ((st2 - x))), 0))) / 2)))
    _ret = _cdbl(((Exp(((-r) * t)) * sum) / nsimulations))
    return _ret


def BoxMuller(x, y):
    """VBA MonteCarlo.bas: BoxMuller (tradução literal)."""
    x = _num(x)
    y = _num(y)
    _ret = 0.0
    _ret = _cdbl((Sqr(((-2) * Log(x))) * Cos(((2 * Application.Pi()) * y))))
    return _ret


def BoxMuller2(x1, x2):
    """VBA MonteCarlo.bas: BoxMuller2 (tradução literal)."""
    x1 = _num(x1)
    x2 = _num(x2)
    _ret = None
    t = 0.0
    l = 0.0
    returnvec = VArray([(1, 2)], None)
    if _bool((x1 == 0)):
        _ret[x1, x2] = BoxMuller(x2, x1)
    else:
        t = _cdbl(Tan((Pi * x2)))
        l = _cdbl(Sqr(((-2) * Log(x1))))
        returnvec[1] = ((l * ((1 - (t * t)))) / ((1 + (t * t))))
        returnvec[2] = (((l * 2) * t) / ((1 + (t * t))))
        _ret = returnvec()
    return _ret


def Halton(n, b):
    """VBA MonteCarlo.bas: Halton (tradução literal)."""
    if isinstance(n, (list, tuple)): n = as_range(n)
    if isinstance(b, (list, tuple)): b = as_range(b)
    _ret = None
    n0 = None
    n1 = None
    r = 0
    h = 0.0
    f = 0.0
    n0 = n
    h = _cdbl(0)
    f = _cdbl((1 / b))
    while _bool(((n0 > 0))):
        n1 = Int((n0 / b))
        r = _cint((n0 - (n1 * b)))
        h = _cdbl((h + (f * r)))
        f = _cdbl((f / b))
        n0 = n1
    _ret = h
    return _ret


def StandardMCUsingBoxMuller(callputflag, s, x, t, r, b, v, nsimulations):
    """VBA MonteCarlo.bas: StandardMCUsingBoxMuller (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    st = 0.0
    sum = 0.0
    drift = 0.0
    vsqrdt = 0.0
    i = 0
    z = 0
    drift = _cdbl((((b - ((v ** 2) / 2))) * t))
    vsqrdt = _cdbl((v * Sqr(t)))
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        st = _cdbl((s * Exp((drift + (vsqrdt * BoxMuller(Halton(i, 3), Halton(i, 5)))))))
        sum = _cdbl((sum + Max((z * ((st - x))), 0)))
    _ret = _cdbl(((Exp(((-r) * t)) * sum) / nsimulations))
    return _ret


def HaltonMonteCarloStandardOption(callputflag, s, x, t, r, b, v, nsimulations):
    """VBA MonteCarlo.bas: HaltonMonteCarloStandardOption (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    st = 0.0
    sum = 0.0
    drift = 0.0
    vsqrdt = 0.0
    i = 0
    z = 0
    drift = _cdbl((((b - ((v ** 2) / 2))) * t))
    vsqrdt = _cdbl((v * Sqr(t)))
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        st = _cdbl((s * Exp((drift + (vsqrdt * BoxMuller(Halton(i, 3), Halton(i, 5)))))))
        sum = _cdbl((sum + Max((z * ((st - x))), 0)))
    _ret = _cdbl(((Exp(((-r) * t)) * sum) / nsimulations))
    return _ret


def StandardMCWithGreeks(outputflag, callputflag, s, x, t, r, b, v, nsimulations):
    """VBA MonteCarlo.bas: StandardMCWithGreeks (tradução literal)."""
    outputflag = _str(outputflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    nsimulations = _cint(nsimulations)
    _ret = None
    st = 0.0
    output = None
    sum = 0.0
    drift = 0.0
    vsqrdt = 0.0
    deltasum = 0.0
    gammasum = 0.0
    i = 0
    z = 0
    output = VArray([(0, 4)], 0.0)
    drift = _cdbl((((b - ((v ** 2) / 2))) * t))
    vsqrdt = _cdbl((v * Sqr(t)))
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        st = _cdbl((s * Exp((drift + (vsqrdt * Application.NormInv(Rnd(), 0, 1))))))
        sum = _cdbl((sum + Max((z * ((st - x))), 0)))
        if _bool(((z == 1) and (st > x))):
            deltasum = _cdbl((deltasum + st))
        if _bool(((z == (-1)) and (st < x))):
            deltasum = _cdbl((deltasum + st))
        if _bool((Abs((st - x)) < 2)):
            gammasum = _cdbl((gammasum + 1))
    output[0] = ((Exp(((-r) * t)) * sum) / nsimulations)
    output[1] = (((z * Exp(((-r) * t))) * deltasum) / ((nsimulations * s)))
    output[2] = (((Exp(((-r) * t)) * (((x / s)) ** 2)) * gammasum) / ((4 * nsimulations)))
    output[3] = (((((r * output(0)) - ((b * s) * output(1))) - (((0.5 * (v ** 2)) * (s ** 2)) * output(2)))) / 365)
    output[4] = ((((output(2) * v) * (s ** 2)) * t) / 100)
    _ret = Application.Transpose(output())
    return _ret


def SuperIQMC(callputflag, s, x, t, r, b, v, nsimulations):
    """VBA MonteCarlo.bas: SuperIQMC (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    st = 0.0
    sum = 0.0
    drift = 0.0
    vsqrdt = 0.0
    i = 0
    z = 0
    d = 0.0
    d2 = 0.0
    epsilon = 0.0
    drift = _cdbl((((b - ((v ** 2) / 2))) * t))
    vsqrdt = _cdbl((v * Sqr(t)))
    d = _cdbl((((Log((x / s)) - (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        if _bool((z == (-1))):
            epsilon = _cdbl((CND(d) * Halton(i, 5)))
        else:
            epsilon = _cdbl(((((1 - CND(d))) * Halton(i, 5)) + CND(d)))
        st = _cdbl((s * Exp((drift + (vsqrdt * Application.NormInv(epsilon, 0, 1))))))
        sum = _cdbl((sum + Max((z * ((st - x))), 0)))
    _ret = _cdbl((((Exp(((-r) * t)) * sum) / nsimulations) * CND((z * d2))))
    return _ret


def IQMC(callputflag, s, x, t, r, b, v, nsimulations):
    """VBA MonteCarlo.bas: IQMC (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    st = 0.0
    sum = 0.0
    drift = 0.0
    vsqrdt = 0.0
    i = 0
    z = 0
    d = 0.0
    d2 = 0.0
    epsilon = 0.0
    drift = _cdbl((((b - ((v ** 2) / 2))) * t))
    vsqrdt = _cdbl((v * Sqr(t)))
    d = _cdbl((((Log((x / s)) - (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        if _bool((z == (-1))):
            epsilon = _cdbl((CND(d) * Rnd()))
        else:
            epsilon = _cdbl(((((1 - CND(d))) * Rnd()) + CND(d)))
        st = _cdbl((s * Exp((drift + (vsqrdt * Application.NormInv(epsilon, 0, 1))))))
        sum = _cdbl((sum + Max((z * ((st - x))), 0)))
    _ret = _cdbl((((Exp(((-r) * t)) * sum) / nsimulations) * CND((z * d2))))
    return _ret


def MonteCarloStandardOption(callputflag, s, x, t, r, b, v, nsimulations):
    """VBA MonteCarlo.bas: MonteCarloStandardOption (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    st = 0.0
    sum = 0.0
    drift = 0.0
    vsqrdt = 0.0
    i = 0
    z = 0
    drift = _cdbl((((b - ((v ** 2) / 2))) * t))
    vsqrdt = _cdbl((v * Sqr(t)))
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        st = _cdbl((s * Exp((drift + (vsqrdt * Application.NormInv(Rnd(), 0, 1))))))
        sum = _cdbl((sum + Max((z * ((st - x))), 0)))
    _ret = _cdbl(((Exp(((-r) * t)) * sum) / nsimulations))
    return _ret


def MonteCarloStandardOptionBoxMuller(callputflag, s, x, t, r, b, v, nsimulations):
    """VBA MonteCarlo.bas: MonteCarloStandardOptionBoxMuller (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    st1 = 0.0
    st2 = 0.0
    sum = 0.0
    drift = 0.0
    vsqrdt = 0.0
    i = 0
    z = 0
    stdrand = None
    drift = _cdbl((((b - ((v ** 2) / 2))) * t))
    vsqrdt = _cdbl((v * Sqr(t)))
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        stdrand = BoxMuller2(Rnd(), Rnd())
        st1 = _cdbl((s * Exp((drift + (vsqrdt * stdrand(1))))))
        st2 = _cdbl((s * Exp((drift + (vsqrdt * stdrand(2))))))
        sum = _cdbl(((sum + Max((z * ((st1 - x))), 0)) + Max((z * ((st2 - x))), 0)))
    _ret = _cdbl((Exp(((-r) * t)) * ((sum / ((2 * nsimulations))))))
    return _ret


def MonteCarloMeanReverting(callputflag, s, x, t, r, b, v, kappa, theta, beta, nsteps, nsimulations):
    """VBA MonteCarlo.bas: MonteCarloMeanReverting (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    kappa = _num(kappa)
    theta = _num(theta)
    beta = _num(beta)
    nsteps = _cint(nsteps)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    dt = 0.0
    st = 0.0
    sum = 0.0
    i = 0
    j = 0
    z = 0
    dt = _cdbl((t / nsteps))
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        st = _cdbl(s)
        for j in _vrange(_cint(0), _cint(nsteps), 1):
            st = _cdbl(((st + ((kappa * ((theta - st))) * dt)) + ((((v * _pow(st, beta)) * v) * Sqr(dt)) * Application.NormInv(Rnd(), 0, 1))))
        sum = _cdbl((sum + Max((z * ((st - x))), 0)))
    _ret = _cdbl(((Exp(((-r) * t)) * sum) / nsimulations))
    return _ret


def MonteCarloAsianSpreadOption(callputflag, s1, s2, x, t, r, b1, b2, v1, v2, rho, nsteps, nsimulations):
    """VBA MonteCarlo.bas: MonteCarloAsianSpreadOption (tradução literal)."""
    callputflag = _str(callputflag)
    s1 = _num(s1)
    s2 = _num(s2)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b1 = _num(b1)
    b2 = _num(b2)
    v1 = _num(v1)
    v2 = _num(v2)
    rho = _num(rho)
    nsteps = _cint(nsteps)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    dt = 0.0
    st1 = 0.0
    st2 = 0.0
    i = 0
    j = 0
    z = 0
    sum = 0.0
    drift1 = 0.0
    drift2 = 0.0
    v1sqrdt = 0.0
    v2sqrdt = 0.0
    epsilon1 = 0.0
    epsilon2 = 0.0
    average1 = 0.0
    average2 = 0.0
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    dt = _cdbl((t / nsteps))
    drift1 = _cdbl((((b1 - ((v1 ** 2) / 2))) * dt))
    drift2 = _cdbl((((b2 - ((v2 ** 2) / 2))) * dt))
    v1sqrdt = _cdbl((v1 * Sqr(dt)))
    v2sqrdt = _cdbl((v2 * Sqr(dt)))
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        average1 = _cdbl(0)
        average2 = _cdbl(0)
        st1 = _cdbl(s1)
        st2 = _cdbl(s2)
        for j in _vrange(_cint(1), _cint(nsteps), 1):
            epsilon1 = _cdbl(Application.NormInv(Rnd(), 0, 1))
            epsilon2 = _cdbl(((rho * epsilon1) + (Application.NormInv(Rnd(), 0, 1) * Sqr((1 - (rho ** 2))))))
            st1 = _cdbl((st1 * Exp((drift1 + (v1sqrdt * epsilon1)))))
            st2 = _cdbl((st2 * Exp((drift2 + (v2sqrdt * epsilon2)))))
            average1 = _cdbl((average1 + st1))
            average2 = _cdbl((average2 + st2))
        average1 = _cdbl((average1 / nsteps))
        average2 = _cdbl((average2 / nsteps))
        sum = _cdbl((sum + Max((z * (((average1 - average2) - x))), 0)))
    _ret = _cdbl(((Exp(((-r) * t)) * sum) / nsimulations))
    return _ret


def MC2Asset(callputflag, s1, s2, x1, x2, t, r, b1, b2, v1, v2, rho, nsimulations):
    """VBA MonteCarlo.bas: MC2Asset (tradução literal)."""
    callputflag = _str(callputflag)
    s1 = _num(s1)
    s2 = _num(s2)
    x1 = _num(x1)
    x2 = _num(x2)
    t = _num(t)
    r = _num(r)
    b1 = _num(b1)
    b2 = _num(b2)
    v1 = _num(v1)
    v2 = _num(v2)
    rho = _num(rho)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    dt = 0.0
    st1 = 0.0
    st2 = 0.0
    i = 0
    j = 0
    z = 0
    sum = 0.0
    drift1 = 0.0
    drift2 = 0.0
    v1sqrdt = 0.0
    v2sqrdt = 0.0
    epsilon1 = 0.0
    epsilon2 = 0.0
    average1 = 0.0
    average2 = 0.0
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    drift1 = _cdbl((((b1 - ((v1 ** 2) / 2))) * t))
    drift2 = _cdbl((((b2 - ((v2 ** 2) / 2))) * t))
    v1sqrdt = _cdbl((v1 * Sqr(t)))
    v2sqrdt = _cdbl((v2 * Sqr(t)))
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        epsilon1 = _cdbl(Application.NormInv(Rnd(), 0, 1))
        epsilon2 = _cdbl(((rho * epsilon1) + (Application.NormInv(Rnd(), 0, 1) * Sqr((1 - (rho ** 2))))))
        st1 = _cdbl((s1 * Exp((drift1 + (v1sqrdt * epsilon1)))))
        st2 = _cdbl((s2 * Exp((drift2 + (v2sqrdt * epsilon2)))))
        if _bool((st1 > x1)):
            sum = _cdbl((sum + Max((z * ((st2 - x2))), 0)))
    _ret = _cdbl(((Exp(((-r) * t)) * sum) / nsimulations))
    return _ret


def IQMC2Asset(callputflag, s1, s2, x1, x2, t, r, b1, b2, v1, v2, rho, nsimulations):
    """VBA MonteCarlo.bas: IQMC2Asset (tradução literal)."""
    callputflag = _str(callputflag)
    s1 = _num(s1)
    s2 = _num(s2)
    x1 = _num(x1)
    x2 = _num(x2)
    t = _num(t)
    r = _num(r)
    b1 = _num(b1)
    b2 = _num(b2)
    v1 = _num(v1)
    v2 = _num(v2)
    rho = _num(rho)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    dt = 0.0
    st1 = 0.0
    st2 = 0.0
    i = 0
    j = 0
    z = 0
    sum = 0.0
    drift1 = 0.0
    drift2 = 0.0
    v1sqrdt = 0.0
    v2sqrdt = 0.0
    y1 = 0.0
    y2 = 0.0
    dd = 0.0
    epsilon1 = 0.0
    epsilon2 = 0.0
    d = 0.0
    d2 = 0.0
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    drift1 = _cdbl((((b1 - ((v1 ** 2) / 2))) * t))
    drift2 = _cdbl((((b2 - ((v2 ** 2) / 2))) * t))
    v1sqrdt = _cdbl((v1 * Sqr(t)))
    v2sqrdt = _cdbl((v2 * Sqr(t)))
    y1 = _cdbl((((Log((s1 / x1)) + (((b1 - ((v1 ** 2) / 2))) * t))) / ((v1 * Sqr(t)))))
    y2 = _cdbl((((Log((s2 / x2)) + (((b2 - ((v2 ** 2) / 2))) * t))) / ((v2 * Sqr(t)))))
    d = _cdbl((((Log((x1 / s1)) - (((b1 - ((v1 ** 2) / 2))) * t))) / ((v1 * Sqr(t)))))
    dd = _cdbl((((Log((x2 / s2)) - (((b2 - ((v2 ** 2) / 2))) * t))) / ((v2 * Sqr(t)))))
    for i in _vrange(_cint(1), _cint(nsimulations), 1):
        if _bool((z == (-1))):
            epsilon1 = _cdbl((CND(d) * Rnd()))
        else:
            epsilon1 = _cdbl(((((1 - CND(d))) * Rnd()) + CND(d)))
        epsilon1 = _cdbl(Application.NormInv(epsilon1, 0, 1))
        epsilon2 = _cdbl(CND((((dd - (rho * epsilon1))) / Sqr((1 - (rho * rho))))))
        if _bool((z == 1)):
            epsilon2 = _cdbl(((((1 - epsilon2)) * Rnd()) + epsilon2))
        else:
            epsilon2 = _cdbl((epsilon2 * Rnd()))
        epsilon2 = _cdbl(((rho * epsilon1) + (Application.NormInv(epsilon2, 0, 1) * Sqr((1 - (rho ** 2))))))
        st1 = _cdbl((s1 * Exp((drift1 + (v1sqrdt * epsilon1)))))
        st2 = _cdbl((s2 * Exp((drift2 + (v2sqrdt * epsilon2)))))
        sum = _cdbl((sum + (z * ((st2 - x2)))))
    _ret = _cdbl((((Exp(((-r) * t)) * sum) / nsimulations) * CBND((z * y1), (z * y2), rho)))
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


def GBlackScholes(callputflag, s, x, t, r, b, v):
    """VBA CloseForm.bas: GBlackScholes (tradução literal)."""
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


def TwoAssetCorrelation(callputflag, s1, s2, x1, x2, t, b1, b2, r, v1, v2, rho):
    """VBA CloseForm.bas: TwoAssetCorrelation (tradução literal)."""
    callputflag = _str(callputflag)
    s1 = _num(s1)
    s2 = _num(s2)
    x1 = _num(x1)
    x2 = _num(x2)
    t = _num(t)
    b1 = _num(b1)
    b2 = _num(b2)
    r = _num(r)
    v1 = _num(v1)
    v2 = _num(v2)
    rho = _num(rho)
    _ret = None
    y1 = 0.0
    y2 = 0.0
    y1 = _cdbl((((Log((s1 / x1)) + (((b1 - ((v1 ** 2) / 2))) * t))) / ((v1 * Sqr(t)))))
    y2 = _cdbl((((Log((s2 / x2)) + (((b2 - ((v2 ** 2) / 2))) * t))) / ((v2 * Sqr(t)))))
    if _bool(_streq(callputflag, 'c', False)):
        _ret = (((s2 * Exp((((b2 - r)) * t))) * CBND((y2 + (v2 * Sqr(t))), (y1 + ((rho * v1) * Sqr(t))), rho)) - ((x2 * Exp(((-r) * t))) * CBND(y2, y1, rho)))
    elif _bool(_streq(callputflag, 'p', False)):
        _ret = (((x2 * Exp(((-r) * t))) * CBND((-y2), (-y1), rho)) - ((s2 * Exp((((b2 - r)) * t))) * CBND(((-y2) - (v2 * Sqr(t))), ((-y1) - ((rho * v2) * Sqr(t))), rho)))
    return _ret
