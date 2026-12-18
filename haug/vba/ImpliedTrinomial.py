"""Tradução literal do VBA de ImpliedTrinomial.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def Max(x, y):
    """VBA ImpliedTree.bas: Max (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Max(x, y)
    return _ret


def Min(x, y):
    """VBA ImpliedTree.bas: Min (tradução literal)."""
    if isinstance(x, (list, tuple)): x = as_range(x)
    if isinstance(y, (list, tuple)): y = as_range(y)
    _ret = None
    _ret = Application.Min(x, y)
    return _ret


def TrinomialTree(ameeurflag, callputflag, s, x, t, r, b, v, n):
    """VBA ImpliedTree.bas: TrinomialTree (tradução literal)."""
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
    optionvalue = VArray([(0, ((n * 2) + 1))], 0.0)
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
            if _bool(_streq(ameeurflag, 'e', True)):
                optionvalue[i] = (((((pu * optionvalue((i + 2))) + (pm * optionvalue((i + 1)))) + (pd * optionvalue(i)))) * df)
            elif _bool(_streq(ameeurflag, 'a', True)):
                optionvalue[i] = Max(((z * ((((s * _pow(u, Max((i - j), 0))) * _pow(d, Max((j - i), 0))) - x)))), (((((pu * optionvalue((i + 2))) + (pm * optionvalue((i + 1)))) + (pd * optionvalue(i)))) * df))
    _ret = _cdbl(optionvalue(0))
    return _ret


def ImpliedTrinomialTree(returnflag, stepn, statei, s, x, t, r, b, v, skew, nsteps):
    """VBA ImpliedTree.bas: ImpliedTrinomialTree (tradução literal)."""
    returnflag = _str(returnflag)
    stepn = _cint(stepn)
    statei = _cint(statei)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    skew = _num(skew)
    nsteps = _cint(nsteps)
    _ret = None
    arrowdebreu = None
    localvolatility = None
    upprobability = None
    downprobability = None
    optionvaluenode = None
    dt = 0.0
    u = 0.0
    d = 0.0
    df = 0.0
    pi = 0.0
    qi = 0.0
    si1 = 0.0
    si = 0.0
    si2 = 0.0
    vi = 0.0
    fj = 0.0
    fi = 0.0
    fo = 0.0
    sum = 0.0
    optionvalue = 0.0
    i = 0
    j = 0
    n = 0
    z = 0
    optionvaluenode = VArray([(0, (nsteps * 2))], 0.0)
    arrowdebreu = VArray([(0, nsteps), (0, (nsteps * 2))], 0.0)
    upprobability = VArray([(0, (nsteps - 1)), (0, ((nsteps * 2) - 2))], 0.0)
    downprobability = VArray([(0, (nsteps - 1)), (0, ((nsteps * 2) - 2))], 0.0)
    localvolatility = VArray([(0, (nsteps - 1)), (0, ((nsteps * 2) - 2))], 0.0)
    dt = _cdbl((t / nsteps))
    u = _cdbl(Exp((v * Sqr((2 * dt)))))
    d = _cdbl((1 / u))
    df = _cdbl(Exp(((-r) * dt)))
    arrowdebreu[0, 0] = 1
    for n in _vrange(_cint(0), _cint((nsteps - 1)), 1):
        for i in _vrange(_cint(0), _cint((n * 2)), 1):
            sum = _cdbl(0)
            si1 = _cdbl(((s * _pow(u, Max((i - n), 0))) * _pow(d, Max((((n * 2) - n) - i), 0))))
            si = _cdbl((si1 * d))
            si2 = _cdbl((si1 * u))
            fi = _cdbl((si1 * Exp((b * dt))))
            vi = _cdbl((v + (((s - si1)) * skew)))
            if _bool((i < ((((n * 2)) / 2) + 1))):
                for j in _vrange(_cint(0), _cint((i - 1)), 1):
                    fj = _cdbl((((s * _pow(u, Max((j - n), 0))) * _pow(d, Max((((n * 2) - n) - j), 0))) * Exp((b * dt))))
                    sum = _cdbl((sum + (arrowdebreu(n, j) * ((si1 - fj)))))
                optionvalue = _cdbl(TrinomialTree('e', 'p', s, si1, (((n + 1)) * dt), r, b, vi, (n + 1)))
                qi = _cdbl(((((Exp((r * dt)) * optionvalue) - sum)) / ((arrowdebreu(n, i) * ((si1 - si))))))
                pi = _cdbl(((((fi + (qi * ((si1 - si)))) - si1)) / ((si2 - si1))))
            else:
                optionvalue = _cdbl(TrinomialTree('e', 'c', s, si1, (((n + 1)) * dt), r, b, vi, (n + 1)))
                sum = _cdbl(0)
                for j in _vrange(_cint((i + 1)), _cint((n * 2)), 1):
                    fj = _cdbl((((s * _pow(u, Max((j - n), 0))) * _pow(d, Max((((n * 2) - n) - j), 0))) * Exp((b * dt))))
                    sum = _cdbl((sum + (arrowdebreu(n, j) * ((fj - si1)))))
                pi = _cdbl(((((Exp((r * dt)) * optionvalue) - sum)) / ((arrowdebreu(n, i) * ((si2 - si1))))))
                qi = _cdbl(((((fi - (pi * ((si2 - si1)))) - si1)) / ((si - si1))))
            if _bool(((((pi < 0) or (pi > 1)) or (qi < 0)) or (qi > 1))):
                if _bool(((fi > si1) and (fi < si2))):
                    pi = _cdbl(((1 / 2) * (((((fi - si1)) / ((si2 - si1))) + (((fi - si)) / ((si2 - si)))))))
                    qi = _cdbl(((1 / 2) * ((((si2 - fi)) / ((si2 - si))))))
                elif _bool(((fi > si) and (fi < si1))):
                    pi = _cdbl(((1 / 2) * ((((fi - si)) / ((si2 - si))))))
                    qi = _cdbl(((1 / 2) * (((((si2 - fi)) / ((si2 - si))) + (((si1 - fi)) / ((si1 - si)))))))
            downprobability[n, i] = qi
            upprobability[n, i] = pi
            fo = _cdbl((((pi * si2) + (qi * si)) + ((((1 - pi) - qi)) * si1)))
            localvolatility[n, i] = Sqr((((((pi * (((si2 - fo)) ** 2)) + ((((1 - pi) - qi)) * (((si1 - fo)) ** 2))) + (qi * (((si - fo)) ** 2)))) / (((fo ** 2) * dt))))
            if _bool((n == 0)):
                arrowdebreu[(n + 1), i] = ((qi * arrowdebreu(n, i)) * df)
                arrowdebreu[(n + 1), (i + 1)] = (((((1 - pi) - qi)) * arrowdebreu(n, i)) * df)
                arrowdebreu[(n + 1), (i + 2)] = ((pi * arrowdebreu(n, i)) * df)
            elif _bool(((n > 0) and (i == 0))):
                arrowdebreu[(n + 1), i] = ((qi * arrowdebreu(n, i)) * df)
            elif _bool(((n > 0) and (i == (n * 2)))):
                arrowdebreu[(n + 1), i] = ((((upprobability(n, (i - 2)) * arrowdebreu(n, (i - 2))) * df) + (((((1 - upprobability(n, (i - 1))) - downprobability(n, (i - 1)))) * arrowdebreu(n, (i - 1))) * df)) + ((qi * arrowdebreu(n, i)) * df))
                arrowdebreu[(n + 1), (i + 1)] = (((upprobability(n, (i - 1)) * arrowdebreu(n, (i - 1))) * df) + (((((1 - pi) - qi)) * arrowdebreu(n, i)) * df))
                arrowdebreu[(n + 1), (i + 2)] = ((pi * arrowdebreu(n, i)) * df)
            elif _bool(((n > 0) and (i == 1))):
                arrowdebreu[(n + 1), i] = ((((((1 - upprobability(n, (i - 1))) - downprobability(n, (i - 1)))) * arrowdebreu(n, (i - 1))) * df) + ((qi * arrowdebreu(n, i)) * df))
            else:
                arrowdebreu[(n + 1), i] = ((((upprobability(n, (i - 2)) * arrowdebreu(n, (i - 2))) * df) + (((((1 - upprobability(n, (i - 1))) - downprobability(n, (i - 1)))) * arrowdebreu(n, (i - 1))) * df)) + ((qi * arrowdebreu(n, i)) * df))
    if _bool(_streq(returnflag, 'DPM', True)):
        _ret = Application.Transpose(downprobability)
    elif _bool(_streq(returnflag, 'UPM', True)):
        _ret = Application.Transpose(upprobability)
    elif _bool(_streq(returnflag, 'DPni', True)):
        _ret = (downprobability(stepn, statei))
    elif _bool(_streq(returnflag, 'UPni', True)):
        _ret = (upprobability(stepn, statei))
    elif _bool(_streq(returnflag, 'ADM', True)):
        _ret = Application.Transpose(arrowdebreu)
    elif _bool(_streq(returnflag, 'LVM', True)):
        _ret = Application.Transpose(localvolatility)
    elif _bool(_streq(returnflag, 'LVni', True)):
        _ret = Application.Transpose(localvolatility(stepn, statei))
    elif _bool(_streq(returnflag, 'ADni', True)):
        _ret = (arrowdebreu(stepn, statei))
    else:
        if _bool(_streq(returnflag, 'c', True)):
            z = _cint(1)
        elif _bool(_streq(returnflag, 'p', True)):
            z = _cint((-1))
        for i in _vrange(_cint(0), _cint(((2 * nsteps))), 1):
            optionvaluenode[i] = Max(0, (z * ((((s * _pow(u, Max((i - nsteps), 0))) * _pow(d, Max((nsteps - i), 0))) - x))))
        for n in _vrange(_cint((nsteps - 1)), _cint(0), _cint((-1))):
            for i in _vrange(_cint(0), _cint(((n * 2))), 1):
                optionvaluenode[i] = (((((upprobability(n, i) * optionvaluenode((i + 2))) + ((((1 - upprobability(n, i)) - downprobability(n, i))) * optionvaluenode((i + 1)))) + (downprobability(n, i) * optionvaluenode(i)))) * df)
        _ret = optionvaluenode(0)
    return _ret
