"""Tradução literal do VBA de AmericanAsianTree.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def Max(x, y):
    """VBA AsianTree.bas: Max (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Max(x, y)
    return _ret


def Min(x, y):
    """VBA AsianTree.bas: Min (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Min(x, y)
    return _ret


def AsianTrinomialTree(ameeurflag, callputflag, s, x, t, r, b, v, alpha, n):
    """VBA AsianTree.bas: AsianTrinomialTree (tradução literal)."""
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    alpha = _cint(alpha)
    n = _cint(n)
    _ret = 0.0
    i = 0
    j = 0
    k = 0
    pu = 0.0
    pm = 0.0
    pd = 0.0
    fu = 0.0
    fm = 0.0
    fd = 0.0
    cu = 0.0
    cm = 0.0
    cd = 0.0
    st = None
    nn = None
    f = None
    c = None
    h = 0.0
    dt = 0.0
    df = 0.0
    u = 0.0
    d = 0.0
    m = 0
    z = 0
    kiu = 0
    kim = 0
    kid = 0
    st = VArray([(0, n), (0, (n * 2))], 0.0)
    nn = VArray([(0, n), (0, (n * 2))], 0.0)
    f = VArray([(0, n), (0, (n * 2)), (0, (1 + (alpha * n)))], 0.0)
    c = VArray([(0, n), (0, (n * 2)), (0, (1 + (alpha * n)))], 0.0)
    if _bool(_streq(callputflag, 'c', True)):
        z = _cint(1)
    else:
        z = _cint((-1))
    nn[0, 0] = 1
    f[0, 0, 1] = s
    dt = _cdbl((t / n))
    u = _cdbl(Exp((v * Sqr((2 * dt)))))
    d = _cdbl((1 / u))
    pu = _cdbl((((((Exp(((b * dt) / 2)) - Exp(((-v) * Sqr((dt / 2)))))) / ((Exp((v * Sqr((dt / 2)))) - Exp(((-v) * Sqr((dt / 2)))))))) ** 2))
    pd = _cdbl((((((Exp((v * Sqr((dt / 2)))) - Exp(((b * dt) / 2)))) / ((Exp((v * Sqr((dt / 2)))) - Exp(((-v) * Sqr((dt / 2)))))))) ** 2))
    pm = _cdbl(((1 - pu) - pd))
    df = _cdbl(Exp(((-r) * dt)))
    st[0, 0] = s
    for j in _vrange(_cint(n), _cint(0), _cint((-1))):
        for i in _vrange(_cint(0), _cint((j * 2)), 1):
            st[j, i] = ((s * _pow(u, Max((i - j), 0))) * _pow(d, Max((((j * 2) - j) - i), 0)))
    for i in _vrange(_cint(1), _cint(n), 1):
        for j in _vrange(_cint(0), _cint((2 * i)), 1):
            if _bool((j == 0)):
                f[i, j, 1] = ((((f((i - 1), 0, 1) * i) + st(i, 0))) / ((i + 1)))
            elif _bool((j == 1)):
                f[i, j, 1] = ((((f((i - 1), 0, 1) * i) + st(i, 1))) / ((i + 1)))
            else:
                f[i, j, 1] = ((((f((i - 1), (j - 2), 1) * i) + st(i, j))) / ((i + 1)))
            m = _cint(((-i) + j))
            nn[i, j] = (1 + (alpha * ((i - Abs(m)))))
            if _bool((j > ((2 * i) - 1))):
                f[i, j, nn(i, j)] = ((((f((i - 1), (j - 2), nn((i - 1), (j - 2))) * i) + st(i, j))) / ((i + 1)))
            elif _bool((j > ((2 * i) - 2))):
                f[i, j, nn(i, j)] = ((((f((i - 1), (j - 1), nn((i - 1), (j - 1))) * i) + st(i, j))) / ((i + 1)))
            else:
                f[i, j, nn(i, j)] = ((((f((i - 1), j, nn((i - 1), j)) * i) + st(i, j))) / ((i + 1)))
            if _bool((nn(i, j) > 2)):
                h = _cdbl((Log((f(i, j, nn(i, j)) / f(i, j, 1))) / ((nn(i, j) - 1))))
            for k in _vrange(_cint(2), _cint((nn(i, j) - 1)), 1):
                f[i, j, k] = (f(i, j, 1) * Exp((((k - 1)) * h)))
    for j in _vrange(_cint(0), _cint((2 * n)), 1):
        for k in _vrange(_cint(1), _cint(nn(n, j)), 1):
            c[n, j, k] = Application.Max(0, (z * ((f(n, j, k) - x))))
    for i in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for j in _vrange(_cint(0), _cint((2 * i)), 1):
            for k in _vrange(_cint(1), _cint(nn(i, j)), 1):
                fu = _cdbl(((((f(i, j, k) * ((i + 1))) + st((i + 1), (j + 2)))) / ((i + 2))))
                fm = _cdbl(((((f(i, j, k) * ((i + 1))) + st((i + 1), (j + 1)))) / ((i + 2))))
                fd = _cdbl(((((f(i, j, k) * ((i + 1))) + st((i + 1), j))) / ((i + 2))))
                if _bool((j == 0)):
                    cu = _cdbl(c((i + 1), (j + 2), 1))
                    cm = _cdbl(c((i + 1), (j + 1), 1))
                    cd = _cdbl(c((i + 1), j, 1))
                elif _bool((j == (2 * i))):
                    cu = _cdbl(c((i + 1), (j + 2), 1))
                    cm = _cdbl(c((i + 1), (j + 1), nn((i + 1), (j + 1))))
                    cd = _cdbl(c((i + 1), j, nn((i + 1), j)))
                else:
                    kiu = _cint(1)
                    while _bool(((fu < f((i + 1), (j + 2), kiu)) or (fu > f((i + 1), (j + 2), (kiu + 1))))):
                        kiu = _cint((kiu + 1))
                    kim = _cint(1)
                    while _bool(((fm < f((i + 1), (j + 1), kim)) or (fm > f((i + 1), (j + 1), (kim + 1))))):
                        kim = _cint((kim + 1))
                    kid = _cint(1)
                    while _bool(((fd < f((i + 1), j, kid)) or (fd > f((i + 1), j, (kid + 1))))):
                        kid = _cint((kid + 1))
                    cu = _cdbl((c((i + 1), (j + 2), kiu) + ((((c((i + 1), (j + 2), (kiu + 1)) - c((i + 1), (j + 2), kiu))) / ((f((i + 1), (j + 2), (kiu + 1)) - f((i + 1), (j + 2), kiu)))) * ((fu - f((i + 1), (j + 2), kiu))))))
                    cm = _cdbl((c((i + 1), (j + 1), kim) + ((((c((i + 1), (j + 1), (kim + 1)) - c((i + 1), (j + 1), kim))) / ((f((i + 1), (j + 1), (kim + 1)) - f((i + 1), (j + 1), kim)))) * ((fm - f((i + 1), (j + 1), kim))))))
                    cd = _cdbl((c((i + 1), j, kid) + ((((c((i + 1), j, (kid + 1)) - c((i + 1), j, kid))) / ((f((i + 1), j, (kid + 1)) - f((i + 1), j, kid)))) * ((fd - f((i + 1), j, kid))))))
                c[i, j, k] = (df * ((((pu * cu) + (pm * cm)) + (pd * cd))))
                if _bool(_streq(ameeurflag, 'a', True)):
                    c[i, j, k] = Application.Max(c(i, j, k), (z * ((f(i, j, k) - x))))
    _ret = _cdbl(c(0, 0, 1))
    return _ret
