"""Tradução literal do VBA de ThreeDBinomialTrees.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def Max(x, y):
    """VBA TwoAssetBinomial.bas: Max (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Max(x, y)
    return _ret


def Min(x, y):
    """VBA TwoAssetBinomial.bas: Min (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Min(x, y)
    return _ret


def ThreeDimensionalBinomiaEuropean(typeflag, ameeurflag, callputflag, s1, s2, q1, q2, x1, x2, t, r, b1, b2, v1, v2, rho, n):
    """VBA TwoAssetBinomial.bas: ThreeDimensionalBinomiaEuropean (tradução literal)."""
    typeflag = _cint(typeflag)
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s1 = _num(s1)
    s2 = _num(s2)
    q1 = _num(q1)
    q2 = _num(q2)
    x1 = _num(x1)
    x2 = _num(x2)
    t = _num(t)
    r = _num(r)
    b1 = _num(b1)
    b2 = _num(b2)
    v1 = _num(v1)
    v2 = _num(v2)
    rho = _num(rho)
    n = _cint(n)
    _ret = 0.0
    dt = 0.0
    u = 0.0
    d = 0.0
    my1 = 0.0
    my2 = 0.0
    y1 = 0.0
    y2 = None
    nodevalues1 = 0.0
    nodevalues2 = 0.0
    i = 0
    j = 0
    sum = 0.0
    patheprobability = 0.0
    dt = _cdbl((t / n))
    my1 = _cdbl((b1 - ((v1 ** 2) / 2)))
    my2 = _cdbl((b2 - ((v2 ** 2) / 2)))
    u = _cdbl(Exp(((my1 * dt) + (v1 * Sqr(dt)))))
    d = _cdbl(Exp(((my1 * dt) - (v1 * Sqr(dt)))))
    for j in _vrange(_cint(0), _cint(n), 1):
        nodevalues1 = _cdbl(((s1 * _pow(u, j)) * _pow(d, ((n - j)))))
        for i in _vrange(_cint(0), _cint(n), 1):
            nodevalues2 = _cdbl((s2 * Exp(((my2 * t) + ((v2 * (((rho * (((2 * j) - n))) + (Sqr((1 - (rho ** 2))) * (((2 * i) - n)))))) * Sqr(dt))))))
            patheprobability = _cdbl(((Application.Combin(n, i) * Application.Combin(n, j)) * _pow(0.25, n)))
            sum = _cdbl((sum + (patheprobability * PayoffFunction(typeflag, callputflag, nodevalues1, nodevalues2, q1, q2, x1, x2))))
    _ret = _cdbl((sum * Exp(((-r) * t))))
    return _ret


def ThreeDimensionalBinomial(typeflag, ameeurflag, callputflag, s1, s2, q1, q2, x1, x2, t, r, b1, b2, v1, v2, rho, n):
    """VBA TwoAssetBinomial.bas: ThreeDimensionalBinomial (tradução literal)."""
    typeflag = _cint(typeflag)
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s1 = _num(s1)
    s2 = _num(s2)
    q1 = _num(q1)
    q2 = _num(q2)
    x1 = _num(x1)
    x2 = _num(x2)
    t = _num(t)
    r = _num(r)
    b1 = _num(b1)
    b2 = _num(b2)
    v1 = _num(v1)
    v2 = _num(v2)
    rho = _num(rho)
    n = _cint(n)
    _ret = 0.0
    optionvalue = None
    dt = 0.0
    u = 0.0
    d = 0.0
    mu1 = 0.0
    mu2 = 0.0
    y1 = 0.0
    y2 = 0.0
    nodevalues1 = 0.0
    nodevalues2 = 0.0
    i = 0
    j = 0
    m = 0
    optionvalue = VArray([(0, (n + 1)), (0, (n + 1))], 0.0)
    dt = _cdbl((t / n))
    mu1 = _cdbl((b1 - ((v1 ** 2) / 2)))
    mu2 = _cdbl((b2 - ((v2 ** 2) / 2)))
    u = _cdbl(Exp(((mu1 * dt) + (v1 * Sqr(dt)))))
    d = _cdbl(Exp(((mu1 * dt) - (v1 * Sqr(dt)))))
    for j in _vrange(_cint(0), _cint(n), 1):
        y1 = _cdbl(((((2 * j) - n)) * Sqr(dt)))
        nodevalues1 = _cdbl(((s1 * _pow(u, j)) * _pow(d, ((n - j)))))
        for i in _vrange(_cint(0), _cint(n), 1):
            nodevalues2 = _cdbl(((s2 * Exp(((mu2 * n) * dt))) * Exp((v2 * (((rho * y1) + ((Sqr((1 - (rho ** 2))) * (((2 * i) - n))) * Sqr(dt))))))))
            optionvalue[j, i] = PayoffFunction(typeflag, callputflag, nodevalues1, nodevalues2, q1, q2, x1, x2)
    for m in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for j in _vrange(_cint(0), _cint(m), 1):
            y1 = _cdbl(((((2 * j) - m)) * Sqr(dt)))
            nodevalues1 = _cdbl(((s1 * _pow(u, j)) * _pow(d, ((m - j)))))
            for i in _vrange(_cint(0), _cint(m), 1):
                y2 = _cdbl(((rho * y1) + ((Sqr((1 - (rho ** 2))) * (((2 * i) - m))) * Sqr(dt))))
                nodevalues2 = _cdbl(((s2 * Exp(((mu2 * m) * dt))) * Exp((v2 * y2))))
                optionvalue[j, i] = (((1 / 4) * ((((optionvalue(j, i) + optionvalue((j + 1), i)) + optionvalue(j, (i + 1))) + optionvalue((j + 1), (i + 1))))) * Exp(((-r) * dt)))
                if _bool(_streq(ameeurflag, 'a', True)):
                    optionvalue[j, i] = Max(optionvalue(j, i), PayoffFunction(typeflag, callputflag, nodevalues1, nodevalues2, q1, q2, x1, x2))
    _ret = _cdbl(optionvalue(0, 0))
    return _ret


def PayoffFunction(typeflag, callputflag, s1, s2, q1, q2, x1, x2):
    """VBA TwoAssetBinomial.bas: PayoffFunction (tradução literal)."""
    typeflag = _cint(typeflag)
    callputflag = _str(callputflag)
    s1 = _num(s1)
    s2 = _num(s2)
    q1 = _num(q1)
    q2 = _num(q2)
    x1 = _num(x1)
    x2 = _num(x2)
    _ret = 0.0
    z = 0
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    elif _bool(_streq(callputflag, 'p', True)):
        z = _cint((-1))
    if _bool((typeflag == 1)):
        _ret = _cdbl(Max(0, ((z * (((q1 * s1) - (q2 * s2)))) - (z * x1))))
    elif _bool((typeflag == 2)):
        _ret = _cdbl(Max(0, ((z * Max((q1 * s1), (q2 * s2))) - (z * x1))))
    elif _bool((typeflag == 3)):
        _ret = _cdbl(Max(0, ((z * Min((q1 * s1), (q2 * s2))) - (z * x1))))
    elif _bool((typeflag == 4)):
        _ret = _cdbl(Application.Max(0, (z * (((q1 * s1) - x1))), (z * (((q2 * s2) - x2)))))
    elif _bool((typeflag == 5)):
        _ret = _cdbl(Application.Max(0, (z * (((q1 * s1) - x1))), (z * ((x2 - (q2 * s2))))))
    elif _bool((typeflag == 6)):
        _ret = _cdbl(Max(0, ((z * (((q1 * s1) + (q2 * s2)))) - (z * x1))))
    elif _bool((typeflag == 7)):
        _ret = _cdbl((_ret == Max(0, ((q2 * s2) - (q1 * s1)))))
    elif _bool((typeflag == 8)):
        _ret = _cdbl(Max(0, (z * ((((q1 * s1) / ((q2 * s2))) - x1)))))
    elif _bool((typeflag == 9)):
        _ret = _cdbl(Max(0, (z * (((((q1 * s1) * q2) * s2) - x1)))))
    return _ret
