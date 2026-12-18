"""Tradução literal do VBA de FiniteDifference.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def Max(x, y):
    """VBA FiniteDifference.bas: Max (tradução literal)."""
    x = _num(x)
    y = _num(y)
    _ret = 0.0
    _ret = _cdbl(Application.Max(x, y))
    return _ret


def ImplicitFiniteDifference(ameeurflag, callputflag, s, x, t, r, b, v, n, m):
    """VBA FiniteDifference.bas: ImplicitFiniteDifference (tradução literal)."""
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    m = _cint(m)
    _ret = 0.0
    p = None
    ct = None
    c = None
    ds = 0.0
    dt = 0.0
    i = 0
    z = 0
    j = 0
    sgridpt = 0
    z = _cint(1)
    if _bool(_streq(callputflag, 'p', False)):
        z = _cint((-1))
    ds = _cdbl(((2 * s) / m))
    sgridpt = _cint((s / ds))
    m = _cint((Int((x / ds)) * 2))
    dt = _cdbl((t / n))
    ct = VArray([(0, m)], None)
    p = VArray([(0, m), (0, m)], None)
    for j in _vrange(_cint(0), _cint(m), 1):
        ct[j] = Max(0, (z * (((j * ds) - x))))
        for i in _vrange(_cint(0), _cint(m), 1):
            p[j, i] = 0
    p[0, 0] = 1
    for i in _vrange(_cint(1), _cint((m - 1)), _cint(1)):
        p[i, (i - 1)] = (((0.5 * i) * ((b - ((v ** 2) * i)))) * dt)
        p[i, i] = (1 + (((r + ((v ** 2) * (i ** 2)))) * dt))
        p[i, (i + 1)] = (((0.5 * i) * (((-b) - ((v ** 2) * i)))) * dt)
    p[m, m] = 1
    c = Application.MMult(Application.MInverse(p()), Application.Transpose(ct()))
    for j in _vrange(_cint((n - 1)), _cint(1), _cint((-1))):
        c = Application.MMult(Application.MInverse(p()), c)
        if _bool(_streq(ameeurflag, 'a', False)):
            for i in _vrange(_cint(1), _cint(m), 1):
                c[i, 1] = Max(CDbl(c(i, 1)), (z * (((((i - 1)) * ds) - x))))
    _ret = _cdbl(c((sgridpt + 1), 1))
    return _ret


def ExplicitFiniteDifferenceLnS(ameeurflag, callputflag, s, x, t, r, b, v, n, m):
    """VBA FiniteDifference.bas: ExplicitFiniteDifferenceLnS (tradução literal)."""
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    m = _cint(m)
    _ret = 0.0
    c = None
    st = None
    dt = 0.0
    dx = 0.0
    pu = 0.0
    pm = 0.0
    pd = 0.0
    i = 0
    j = 0
    z = 0
    c = VArray([(0, (m / 2)), (0, (m + 1))], 0.0)
    st = VArray([(0, (m + 1))], 0.0)
    z = _cint(1)
    if _bool(_streq(callputflag, 'p', False)):
        z = _cint((-1))
    dt = _cdbl((t / n))
    dx = _cdbl((v * Sqr((3 * dt))))
    pu = _cdbl(((0.5 * dt) * (((((v / dx)) ** 2) + (((b - ((v ** 2) / 2))) / dx)))))
    pm = _cdbl(((1 - (dt * (((v / dx)) ** 2))) - (r * dt)))
    pd = _cdbl(((0.5 * dt) * (((((v / dx)) ** 2) - (((b - ((v ** 2) / 2))) / dx)))))
    st[0] = (s * Exp((((-m) / 2) * dx)))
    c[n, 0] = Max(0, (z * ((st(0) - x))))
    for i in _vrange(_cint(1), _cint(m), 1):
        st[i] = (st((i - 1)) * Exp(dx))
        c[n, i] = Max(0, (z * ((st(i) - x))))
    for j in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for i in _vrange(_cint(1), _cint((m - 1)), 1):
            c[j, i] = (((pu * c((j + 1), (i + 1))) + (pm * c((j + 1), i))) + (pd * c((j + 1), (i - 1))))
            if _bool(_streq(ameeurflag, 'a', False)):
                c[j, i] = Max(c(j, i), (z * ((st(i) - x))))
        c[j, m] = ((c(j, (m - 1)) + st(m)) - st((m - 1)))
        c[j, 0] = c(j, 1)
    _ret = _cdbl(c(0, (m / 2)))
    return _ret


def ExplicitFiniteDifference(ameeurflag, callputflag, s, x, t, r, b, v, m):
    """VBA FiniteDifference.bas: ExplicitFiniteDifference (tradução literal)."""
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    m = _cint(m)
    _ret = 0.0
    c = None
    st = None
    dt = 0.0
    ds = 0.0
    pu = 0.0
    pm = 0.0
    pd = 0.0
    df = 0.0
    i = 0
    j = 0
    n = 0
    z = 0
    sgridpt = 0
    z = _cint(1)
    if _bool(_streq(callputflag, 'p', False)):
        z = _cint((-1))
    ds = _cdbl((s / m))
    m = _cint((Int((x / ds)) * 2))
    st = VArray([(0, (m + 1))], 0.0)
    sgridpt = _cint((s / ds))
    dt = _cdbl(((ds ** 2) / ((((v ** 2) * 4) * (x ** 2)))))
    n = _cint((Int((t / dt)) + 1))
    c = VArray([(0, n), (0, (m + 1))], 0.0)
    dt = _cdbl((t / n))
    df = _cdbl((1 / ((1 + (r * dt)))))
    for i in _vrange(_cint(0), _cint(m), 1):
        st[i] = (i * ds)
        c[n, i] = Max(0, (z * ((st(i) - x))))
    for j in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for i in _vrange(_cint(1), _cint((m - 1)), 1):
            pu = _cdbl(((0.5 * ((((v ** 2) * (i ** 2)) + (b * i)))) * dt))
            pm = _cdbl((1 - (((v ** 2) * (i ** 2)) * dt)))
            pd = _cdbl(((0.5 * ((((v ** 2) * (i ** 2)) - (b * i)))) * dt))
            c[j, i] = (df * ((((pu * c((j + 1), (i + 1))) + (pm * c((j + 1), i))) + (pd * c((j + 1), (i - 1))))))
            if _bool(_streq(ameeurflag, 'a', False)):
                c[j, i] = Max((z * ((st(i) - x))), c(j, i))
        if _bool((z == 1)):
            c[j, 0] = 0
            c[j, m] = ((st(i) - x))
        else:
            c[j, 0] = x
            c[j, m] = 0
    _ret = _cdbl(c(0, sgridpt))
    return _ret


def CrankNickolson(ameeurflag, callputflag, s, x, t, r, b, v, n, m):
    """VBA FiniteDifference.bas: CrankNickolson (tradução literal)."""
    ameeurflag = _str(ameeurflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    n = _cint(n)
    m = _cint(m)
    _ret = 0.0
    c = None
    st = None
    p = None
    pmd = None
    dt = 0.0
    dx = 0.0
    i = 0
    j = 0
    z = 0
    pu = 0.0
    pm = 0.0
    pd = 0.0
    pmd = VArray([(0, m)], 0.0)
    p = VArray([(0, m)], 0.0)
    c = VArray([(0, ((m / 2) + 1)), (0, (m + 1))], 0.0)
    st = VArray([(0, (m + 1))], 0.0)
    z = _cint(1)
    if _bool(_streq(callputflag, 'p', False)):
        z = _cint((-1))
    dt = _cdbl((t / n))
    dx = _cdbl((v * Sqr((3 * dt))))
    pu = _cdbl((((-0.25) * dt) * (((((v / dx)) ** 2) + (((b - (0.5 * (v ** 2)))) / dx)))))
    pm = _cdbl(((1 + ((0.5 * dt) * (((v / dx)) ** 2))) + ((0.5 * r) * dt)))
    pd = _cdbl((((-0.25) * dt) * (((((v / dx)) ** 2) - (((b - (0.5 * (v ** 2)))) / dx)))))
    st[0] = (s * Exp((((-m) / 2) * dx)))
    c[0, 0] = Max(0, (z * ((st(0) - x))))
    for i in _vrange(_cint(1), _cint(m), 1):
        st[i] = (st((i - 1)) * Exp(dx))
        c[0, i] = Max(0, (z * ((st(i) - x))))
    pmd[1] = (pm + pd)
    p[1] = (((((-pu) * c(0, 2)) - (((pm - 2)) * c(0, 1))) - (pd * c(0, 0))) - (pd * ((st(1) - st(0)))))
    for j in _vrange(_cint((n - 1)), _cint(0), _cint((-1))):
        for i in _vrange(_cint(2), _cint((m - 1)), 1):
            p[i] = (((((-pu) * c(0, (i + 1))) - (((pm - 2)) * c(0, i))) - (pd * c(0, (i - 1)))) - ((p((i - 1)) * pd) / pmd((i - 1))))
            pmd[i] = (pm - ((pu * pd) / pmd((i - 1))))
        for i in _vrange(_cint((m - 2)), _cint(1), _cint((-1))):
            c[1, i] = (((p(i) - (pu * c(1, (i + 1))))) / pmd(i))
        for i in _vrange(_cint(0), _cint(m), 1):
            c[0, i] = c(1, i)
            if _bool(_streq(ameeurflag, 'a', False)):
                c[0, i] = Max(c(1, i), (z * ((st(i) - x))))
    _ret = _cdbl(c(0, (m / 2)))
    return _ret
