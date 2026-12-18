"""Tradução literal do VBA de PowerLog.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def CappedPowerOption(callputflag, s, x, t, r, b, v, i, c):
    """VBA PowerDerivatives.bas: CappedPowerOption (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    i = _num(i)
    c = _num(c)
    _ret = 0.0
    e1 = 0.0
    e2 = 0.0
    e3 = 0.0
    e4 = 0.0
    e1 = _cdbl((((Log((s / _pow(x, ((1 / i))))) + (((b + (((i - (1 / 2))) * (v ** 2)))) * t))) / ((v * Sqr(t)))))
    e2 = _cdbl((e1 - ((i * v) * Sqr(t))))
    if _bool(_streq(callputflag, 'c', False)):
        e3 = _cdbl((((Log((s / _pow(((x + c)), ((1 / i))))) + (((b + (((i - (1 / 2))) * (v ** 2)))) * t))) / ((v * Sqr(t)))))
        e4 = _cdbl((e3 - ((i * v) * Sqr(t))))
        _ret = _cdbl((((_pow(s, i) * Exp((((((i - 1)) * ((r + ((i * (v ** 2)) / 2)))) * t) - ((i * ((r - b))) * t)))) * ((CND(e1) - CND(e3)))) - (Exp(((-r) * t)) * (((x * CND(e2)) - (((c + x)) * CND(e4)))))))
    elif _bool(_streq(callputflag, 'p', False)):
        e3 = _cdbl((((Log((s / _pow(((x - c)), ((1 / i))))) + (((b + (((i - (1 / 2))) * (v ** 2)))) * t))) / ((v * Sqr(t)))))
        e4 = _cdbl((e3 - ((i * v) * Sqr(t))))
        _ret = _cdbl(((Exp(((-r) * t)) * (((x * CND((-e2))) - (((x - c)) * CND((-e4)))))) - ((_pow(s, i) * Exp((((((i - 1)) * ((r + ((i * (v ** 2)) / 2)))) * t) - ((i * ((r - b))) * t)))) * ((CND((-e1)) - CND((-e3)))))))
    return _ret


def ECappedPowerOption(outputflag, callputflag, s, x, t, r, b, v, i, c, ds=MISSING):
    """VBA PowerDerivatives.bas: ECappedPowerOption (tradução literal)."""
    outputflag = _str(outputflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    i = _num(i)
    c = _num(c)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool(_streq(outputflag, 'p', False)):
        _ret = CappedPowerOption(callputflag, s, x, t, r, b, v, i, c)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((CappedPowerOption(callputflag, (s + ds), x, t, r, b, v, i, c) - CappedPowerOption(callputflag, (s - ds), x, t, r, b, v, i, c))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((CappedPowerOption(callputflag, (s + ds), x, t, r, b, v, i, c) - CappedPowerOption(callputflag, (s - ds), x, t, r, b, v, i, c))) / ((2 * ds))) * s) / CappedPowerOption(callputflag, s, x, t, r, b, v, i, c))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((CappedPowerOption(callputflag, (s + ds), x, t, r, b, v, i, c) - (2 * CappedPowerOption(callputflag, s, x, t, r, b, v, i, c))) + CappedPowerOption(callputflag, (s - ds), x, t, r, b, v, i, c))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((CappedPowerOption(callputflag, (s + ds), x, t, r, b, (v + 0.01), i, c) - (2 * CappedPowerOption(callputflag, s, x, t, r, b, (v + 0.01), i, c))) + CappedPowerOption(callputflag, (s - ds), x, t, r, b, (v + 0.01), i, c)) - CappedPowerOption(callputflag, (s + ds), x, t, r, b, (v - 0.01), i, c)) + (2 * CappedPowerOption(callputflag, s, x, t, r, b, (v - 0.01), i, c))) - CappedPowerOption(callputflag, (s - ds), x, t, r, b, (v - 0.01), i, c))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((CappedPowerOption(callputflag, (s + ds), x, t, r, b, v, i, c) - (2 * CappedPowerOption(callputflag, s, x, t, r, b, v, i, c))) + CappedPowerOption(callputflag, (s - ds), x, t, r, b, v, i, c)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'tg', False)):
        _ret = ((((CappedPowerOption(callputflag, s, x, (t + (1 / 365)), r, b, v, i, c) - (2 * CappedPowerOption(callputflag, s, x, t, r, b, v, i, c))) + CappedPowerOption(callputflag, s, x, (t - (1 / 365)), r, b, v, i, c))) / (((1 / 365)) ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((CappedPowerOption(callputflag, (s + ds), x, t, r, b, (v + 0.01), i, c) - CappedPowerOption(callputflag, (s + ds), x, t, r, b, (v - 0.01), i, c)) - CappedPowerOption(callputflag, (s - ds), x, t, r, b, (v + 0.01), i, c)) + CappedPowerOption(callputflag, (s - ds), x, t, r, b, (v - 0.01), i, c)))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((CappedPowerOption(callputflag, s, x, t, r, b, (v + 0.01), i, c) - CappedPowerOption(callputflag, s, x, t, r, b, (v - 0.01), i, c))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((CappedPowerOption(callputflag, s, x, t, r, b, (v + 0.01), i, c) - (2 * CappedPowerOption(callputflag, s, x, t, r, b, v, i, c))) + CappedPowerOption(callputflag, s, x, t, r, b, (v - 0.01), i, c))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((CappedPowerOption(callputflag, s, x, t, r, b, (v + 0.01), i, c) - CappedPowerOption(callputflag, s, x, t, r, b, (v - 0.01), i, c)))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((CappedPowerOption(callputflag, s, x, t, r, b, (v + 0.01), i, c) - (2 * CappedPowerOption(callputflag, s, x, t, r, b, v, i, c))) + CappedPowerOption(callputflag, s, x, t, r, b, (v - 0.01), i, c)))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (CappedPowerOption(callputflag, s, x, 1e-05, r, b, v, i, c) - CappedPowerOption(callputflag, s, x, t, r, b, v, i, c))
        else:
            _ret = (CappedPowerOption(callputflag, s, x, (t - (1 / 365)), r, b, v, i, c) - CappedPowerOption(callputflag, s, x, t, r, b, v, i, c))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((CappedPowerOption(callputflag, s, x, t, (r + 0.01), (b + 0.01), v, i, c) - CappedPowerOption(callputflag, s, x, t, (r - 0.01), (b - 0.01), v, i, c))) / 2)
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((CappedPowerOption(callputflag, s, x, t, (r + 0.01), b, v, i, c) - CappedPowerOption(callputflag, s, x, t, (r - 0.01), b, v, i, c))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((CappedPowerOption(callputflag, s, x, t, r, (b - 0.01), v, i, c) - CappedPowerOption(callputflag, s, x, t, r, (b + 0.01), v, i, c))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((CappedPowerOption(callputflag, s, x, t, r, (b + 0.01), v, i, c) - CappedPowerOption(callputflag, s, x, t, r, (b - 0.01), v, i, c))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((CappedPowerOption(callputflag, (s + (2 * ds)), x, t, r, b, v, i, c) - (3 * CappedPowerOption(callputflag, (s + ds), x, t, r, b, v, i, c))) + (3 * CappedPowerOption(callputflag, s, x, t, r, b, v, i, c))) - CappedPowerOption(callputflag, (s - ds), x, t, r, b, v, i, c))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((CappedPowerOption(callputflag, s, (x + ds), t, r, b, v, i, c) - CappedPowerOption(callputflag, s, (x - ds), t, r, b, v, i, c))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((CappedPowerOption(callputflag, s, (x + ds), t, r, b, v, i, c) - (2 * CappedPowerOption(callputflag, s, x, t, r, b, v, i, c))) + CappedPowerOption(callputflag, s, (x - ds), t, r, b, v, i, c))) / (ds ** 2))
    return _ret


def PoweredOptioni2(callputflag, s, x, t, r, b, v):
    """VBA PowerDerivatives.bas: PoweredOptioni2 (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d0 = 0.0
    d1 = 0.0
    d2 = 0.0
    d0 = _cdbl((((Log((s / x)) + (((b + ((3 * (v ** 2)) / 2))) * t))) / ((v * Sqr(t)))))
    d1 = _cdbl((((Log((s / x)) + (((b + ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - (v * Sqr(t))))
    if _bool(_streq(callputflag, 'c', False)):
        _ret = _cdbl((((((s ** 2) * Exp((((((2 * b) - r) + (v ** 2))) * t))) * CND(d0)) - ((((2 * x) * s) * Exp((((b - r)) * t))) * CND(d1))) + (((x ** 2) * Exp(((-r) * t))) * CND(d2))))
    elif _bool(_streq(callputflag, 'p', False)):
        _ret = _cdbl((((((s ** 2) * Exp((((((2 * b) - r) + (v ** 2))) * t))) * CND((-d0))) - ((((2 * x) * s) * Exp((((b - r)) * t))) * CND((-d1)))) + (((x ** 2) * Exp(((-r) * t))) * CND((-d2)))))
    return _ret


def EPoweredOptioni2(outputflag, callputflag, s, x, t, r, b, v, ds=MISSING):
    """VBA PowerDerivatives.bas: EPoweredOptioni2 (tradução literal)."""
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
        _ret = PoweredOptioni2(callputflag, s, x, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((PoweredOptioni2(callputflag, (s + ds), x, t, r, b, v) - PoweredOptioni2(callputflag, (s - ds), x, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((PoweredOptioni2(callputflag, (s + ds), x, t, r, b, v) - PoweredOptioni2(callputflag, (s - ds), x, t, r, b, v))) / ((2 * ds))) * s) / PoweredOptioni2(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((PoweredOptioni2(callputflag, (s + ds), x, t, r, b, v) - (2 * PoweredOptioni2(callputflag, s, x, t, r, b, v))) + PoweredOptioni2(callputflag, (s - ds), x, t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((PoweredOptioni2(callputflag, (s + ds), x, t, r, b, (v + 0.01)) - (2 * PoweredOptioni2(callputflag, s, x, t, r, b, (v + 0.01)))) + PoweredOptioni2(callputflag, (s - ds), x, t, r, b, (v + 0.01))) - PoweredOptioni2(callputflag, (s + ds), x, t, r, b, (v - 0.01))) + (2 * PoweredOptioni2(callputflag, s, x, t, r, b, (v - 0.01)))) - PoweredOptioni2(callputflag, (s - ds), x, t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((PoweredOptioni2(callputflag, (s + ds), x, t, r, b, v) - (2 * PoweredOptioni2(callputflag, s, x, t, r, b, v))) + PoweredOptioni2(callputflag, (s - ds), x, t, r, b, v)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'tg', False)):
        _ret = ((((PoweredOptioni2(callputflag, s, x, (t + (1 / 365)), r, b, v) - (2 * PoweredOptioni2(callputflag, s, x, t, r, b, v))) + PoweredOptioni2(callputflag, s, x, (t - (1 / 365)), r, b, v))) / (((1 / 365)) ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((PoweredOptioni2(callputflag, (s + ds), x, t, r, b, (v + 0.01)) - PoweredOptioni2(callputflag, (s + ds), x, t, r, b, (v - 0.01))) - PoweredOptioni2(callputflag, (s - ds), x, t, r, b, (v + 0.01))) + PoweredOptioni2(callputflag, (s - ds), x, t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((PoweredOptioni2(callputflag, s, x, t, r, b, (v + 0.01)) - PoweredOptioni2(callputflag, s, x, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((PoweredOptioni2(callputflag, s, x, t, r, b, (v + 0.01)) - (2 * PoweredOptioni2(callputflag, s, x, t, r, b, v))) + PoweredOptioni2(callputflag, s, x, t, r, b, (v - 0.01)))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((PoweredOptioni2(callputflag, s, x, t, r, b, (v + 0.01)) - PoweredOptioni2(callputflag, s, x, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((PoweredOptioni2(callputflag, s, x, t, r, b, (v + 0.01)) - (2 * PoweredOptioni2(callputflag, s, x, t, r, b, v))) + PoweredOptioni2(callputflag, s, x, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (PoweredOptioni2(callputflag, s, x, 1e-05, r, b, v) - PoweredOptioni2(callputflag, s, x, t, r, b, v))
        else:
            _ret = (PoweredOptioni2(callputflag, s, x, (t - (1 / 365)), r, b, v) - PoweredOptioni2(callputflag, s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((PoweredOptioni2(callputflag, s, x, t, (r + 0.01), (b + 0.01), v) - PoweredOptioni2(callputflag, s, x, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((PoweredOptioni2(callputflag, s, x, t, (r + 0.01), b, v) - PoweredOptioni2(callputflag, s, x, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((PoweredOptioni2(callputflag, s, x, t, r, (b - 0.01), v) - PoweredOptioni2(callputflag, s, x, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((PoweredOptioni2(callputflag, s, x, t, r, (b + 0.01), v) - PoweredOptioni2(callputflag, s, x, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((PoweredOptioni2(callputflag, (s + (2 * ds)), x, t, r, b, v) - (3 * PoweredOptioni2(callputflag, (s + ds), x, t, r, b, v))) + (3 * PoweredOptioni2(callputflag, s, x, t, r, b, v))) - PoweredOptioni2(callputflag, (s - ds), x, t, r, b, v))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((PoweredOptioni2(callputflag, s, (x + ds), t, r, b, v) - PoweredOptioni2(callputflag, s, (x - ds), t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((PoweredOptioni2(callputflag, s, (x + ds), t, r, b, v) - (2 * PoweredOptioni2(callputflag, s, x, t, r, b, v))) + PoweredOptioni2(callputflag, s, (x - ds), t, r, b, v))) / (ds ** 2))
    return _ret


def PowerContract(s, x, t, r, b, v, i):
    """VBA PowerDerivatives.bas: PowerContract (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    i = _num(i)
    _ret = None
    _ret = (_pow(((s / x)), i) * Exp((((((((b - ((v ** 2) / 2))) * i) - r) + (((i ** 2) * (v ** 2)) / 2))) * t)))
    return _ret


def EPowerContract(outputflag, s, x, t, r, b, v, i, ds=MISSING):
    """VBA PowerDerivatives.bas: EPowerContract (tradução literal)."""
    outputflag = _str(outputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    i = _num(i)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool(_streq(outputflag, 'p', False)):
        _ret = PowerContract(s, x, t, r, b, v, i)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((PowerContract((s + ds), x, t, r, b, v, i) - PowerContract((s - ds), x, t, r, b, v, i))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((PowerContract((s + ds), x, t, r, b, v, i) - PowerContract((s - ds), x, t, r, b, v, i))) / ((2 * ds))) * s) / PowerContract(s, x, t, r, b, v, i))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((PowerContract((s + ds), x, t, r, b, v, i) - (2 * PowerContract(s, x, t, r, b, v, i))) + PowerContract((s - ds), x, t, r, b, v, i))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((PowerContract((s + ds), x, t, r, b, (v + 0.01), i) - (2 * PowerContract(s, x, t, r, b, (v + 0.01), i))) + PowerContract((s - ds), x, t, r, b, (v + 0.01), i)) - PowerContract((s + ds), x, t, r, b, (v - 0.01), i)) + (2 * PowerContract(s, x, t, r, b, (v - 0.01), i))) - PowerContract((s - ds), x, t, r, b, (v - 0.01), i))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((PowerContract((s + ds), x, t, r, b, v, i) - (2 * PowerContract(s, x, t, r, b, v, i))) + PowerContract((s - ds), x, t, r, b, v, i)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'tg', False)):
        _ret = ((((PowerContract(s, x, (t + (1 / 365)), r, b, v, i) - (2 * PowerContract(s, x, t, r, b, v, i))) + PowerContract(s, x, (t - (1 / 365)), r, b, v, i))) / (((1 / 365)) ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((PowerContract((s + ds), x, t, r, b, (v + 0.01), i) - PowerContract((s + ds), x, t, r, b, (v - 0.01), i)) - PowerContract((s - ds), x, t, r, b, (v + 0.01), i)) + PowerContract((s - ds), x, t, r, b, (v - 0.01), i)))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((PowerContract(s, x, t, r, b, (v + 0.01), i) - PowerContract(s, x, t, r, b, (v - 0.01), i))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((PowerContract(s, x, t, r, b, (v + 0.01), i) - (2 * PowerContract(s, x, t, r, b, v, i))) + PowerContract(s, x, t, r, b, (v - 0.01), i))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((PowerContract(s, x, t, r, b, (v + 0.01), i) - PowerContract(s, x, t, r, b, (v - 0.01), i)))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((PowerContract(s, x, t, r, b, (v + 0.01), i) - (2 * PowerContract(s, x, t, r, b, v, i))) + PowerContract(s, x, t, r, b, (v - 0.01), i)))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (PowerContract(s, x, 1e-05, r, b, v, i) - PowerContract(s, x, t, r, b, v, i))
        else:
            _ret = (PowerContract(s, x, (t - (1 / 365)), r, b, v, i) - PowerContract(s, x, t, r, b, v, i))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((PowerContract(s, x, t, (r + 0.01), (b + 0.01), v, i) - PowerContract(s, x, t, (r - 0.01), (b - 0.01), v, i))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((PowerContract(s, x, t, (r + 0.01), b, v, i) - PowerContract(s, x, t, (r - 0.01), b, v, i))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((PowerContract(s, x, t, r, (b - 0.01), v, i) - PowerContract(s, x, t, r, (b + 0.01), v, i))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((PowerContract(s, x, t, r, (b + 0.01), v, i) - PowerContract(s, x, t, r, (b - 0.01), v, i))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((PowerContract((s + (2 * ds)), x, t, r, b, v, i) - (3 * PowerContract((s + ds), x, t, r, b, v, i))) + (3 * PowerContract(s, x, t, r, b, v, i))) - PowerContract((s - ds), x, t, r, b, v, i))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((PowerContract(s, (x + ds), t, r, b, v, i) - PowerContract(s, (x - ds), t, r, b, v, i))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((PowerContract(s, (x + ds), t, r, b, v, i) - (2 * PowerContract(s, x, t, r, b, v, i))) + PowerContract(s, (x - ds), t, r, b, v, i))) / (ds ** 2))
    return _ret


def EPoweredOption(outputflag, callputflag, s, x, t, r, b, v, i, ds=MISSING):
    """VBA PowerDerivatives.bas: EPoweredOption (tradução literal)."""
    outputflag = _str(outputflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    i = _num(i)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool(_streq(outputflag, 'p', False)):
        _ret = PoweredOption(callputflag, s, x, t, r, b, v, i)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((PoweredOption(callputflag, (s + ds), x, t, r, b, v, i) - PoweredOption(callputflag, (s - ds), x, t, r, b, v, i))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((PoweredOption(callputflag, (s + ds), x, t, r, b, v, i) - PoweredOption(callputflag, (s - ds), x, t, r, b, v, i))) / ((2 * ds))) * s) / PoweredOption(callputflag, s, x, t, r, b, v, i))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((PoweredOption(callputflag, (s + ds), x, t, r, b, v, i) - (2 * PoweredOption(callputflag, s, x, t, r, b, v, i))) + PoweredOption(callputflag, (s - ds), x, t, r, b, v, i))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((PoweredOption(callputflag, (s + ds), x, t, r, b, (v + 0.01), i) - (2 * PoweredOption(callputflag, s, x, t, r, b, (v + 0.01), i))) + PoweredOption(callputflag, (s - ds), x, t, r, b, (v + 0.01), i)) - PoweredOption(callputflag, (s + ds), x, t, r, b, (v - 0.01), i)) + (2 * PoweredOption(callputflag, s, x, t, r, b, (v - 0.01), i))) - PoweredOption(callputflag, (s - ds), x, t, r, b, (v - 0.01), i))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((PoweredOption(callputflag, (s + ds), x, t, r, b, v, i) - (2 * PoweredOption(callputflag, s, x, t, r, b, v, i))) + PoweredOption(callputflag, (s - ds), x, t, r, b, v, i)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'tg', False)):
        _ret = ((((PoweredOption(callputflag, s, x, (t + (1 / 365)), r, b, v, i) - (2 * PoweredOption(callputflag, s, x, t, r, b, v, i))) + PoweredOption(callputflag, s, x, (t - (1 / 365)), r, b, v, i))) / (((1 / 365)) ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((PoweredOption(callputflag, (s + ds), x, t, r, b, (v + 0.01), i) - PoweredOption(callputflag, (s + ds), x, t, r, b, (v - 0.01), i)) - PoweredOption(callputflag, (s - ds), x, t, r, b, (v + 0.01), i)) + PoweredOption(callputflag, (s - ds), x, t, r, b, (v - 0.01), i)))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((PoweredOption(callputflag, s, x, t, r, b, (v + 0.01), i) - PoweredOption(callputflag, s, x, t, r, b, (v - 0.01), i))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((PoweredOption(callputflag, s, x, t, r, b, (v + 0.01), i) - (2 * PoweredOption(callputflag, s, x, t, r, b, v, i))) + PoweredOption(callputflag, s, x, t, r, b, (v - 0.01), i))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((PoweredOption(callputflag, s, x, t, r, b, (v + 0.01), i) - PoweredOption(callputflag, s, x, t, r, b, (v - 0.01), i)))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((PoweredOption(callputflag, s, x, t, r, b, (v + 0.01), i) - (2 * PoweredOption(callputflag, s, x, t, r, b, v, i))) + PoweredOption(callputflag, s, x, t, r, b, (v - 0.01), i)))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (PoweredOption(callputflag, s, x, 1e-05, r, b, v, i) - PoweredOption(callputflag, s, x, t, r, b, v, i))
        else:
            _ret = (PoweredOption(callputflag, s, x, (t - (1 / 365)), r, b, v, i) - PoweredOption(callputflag, s, x, t, r, b, v, i))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((PoweredOption(callputflag, s, x, t, (r + 0.01), (b + 0.01), v, i) - PoweredOption(callputflag, s, x, t, (r - 0.01), (b - 0.01), v, i))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((PoweredOption(callputflag, s, x, t, (r + 0.01), b, v, i) - PoweredOption(callputflag, s, x, t, (r - 0.01), b, v, i))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((PoweredOption(callputflag, s, x, t, r, (b - 0.01), v, i) - PoweredOption(callputflag, s, x, t, r, (b + 0.01), v, i))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((PoweredOption(callputflag, s, x, t, r, (b + 0.01), v, i) - PoweredOption(callputflag, s, x, t, r, (b - 0.01), v, i))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((PoweredOption(callputflag, (s + (2 * ds)), x, t, r, b, v, i) - (3 * PoweredOption(callputflag, (s + ds), x, t, r, b, v, i))) + (3 * PoweredOption(callputflag, s, x, t, r, b, v, i))) - PoweredOption(callputflag, (s - ds), x, t, r, b, v, i))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((PoweredOption(callputflag, s, (x + ds), t, r, b, v, i) - PoweredOption(callputflag, s, (x - ds), t, r, b, v, i))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((PoweredOption(callputflag, s, (x + ds), t, r, b, v, i) - (2 * PoweredOption(callputflag, s, x, t, r, b, v, i))) + PoweredOption(callputflag, s, (x - ds), t, r, b, v, i))) / (ds ** 2))
    return _ret


def PoweredOption(callputflag, s, x, t, r, b, v, i):
    """VBA PowerDerivatives.bas: PoweredOption (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    i = _num(i)
    _ret = 0.0
    d1 = 0.0
    sum = 0.0
    j = 0
    if _bool(_streq(callputflag, 'c', False)):
        sum = _cdbl(0)
        for j in _vrange(_cint(0), _cint(i), _cint(1)):
            d1 = _cdbl((((Log((s / x)) + (((b + ((((i - j) - 0.5)) * (v ** 2)))) * t))) / ((v * Sqr(t)))))
            sum = _cdbl((sum + ((((Application.Combin(i, j) * _pow(s, ((i - j)))) * _pow(((-x)), j)) * Exp(((((((i - j) - 1)) * ((r + ((((i - j)) * (v ** 2)) / 2)))) * t) - ((((i - j)) * ((r - b))) * t)))) * CND(d1))))
        _ret = _cdbl(sum)
    elif _bool(_streq(callputflag, 'p', False)):
        sum = _cdbl(0)
        for j in _vrange(_cint(0), _cint(i), _cint(1)):
            d1 = _cdbl((((Log((s / x)) + (((b + ((((i - j) - 0.5)) * (v ** 2)))) * t))) / ((v * Sqr(t)))))
            sum = _cdbl((sum + ((((Application.Combin(i, j) * _pow(((-s)), ((i - j)))) * _pow(x, j)) * Exp(((((((i - j) - 1)) * ((r + ((((i - j)) * (v ** 2)) / 2)))) * t) - ((((i - j)) * ((r - b))) * t)))) * CND((-d1)))))
        _ret = _cdbl(sum)
    return _ret


def PowerOptionAsymmetric(callputflag, s, x, t, r, b, v, i):
    """VBA PowerDerivatives.bas: PowerOptionAsymmetric (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    i = _num(i)
    _ret = 0.0
    d1 = 0.0
    d2 = 0.0
    d1 = _cdbl((((Log((s / _pow(x, ((1 / i))))) + (((b + (((i - (1 / 2))) * (v ** 2)))) * t))) / ((v * Sqr(t)))))
    d2 = _cdbl((d1 - ((i * v) * Sqr(t))))
    if _bool(_streq(callputflag, 'c', False)):
        _ret = _cdbl((((_pow(s, i) * Exp(((((((i - 1)) * ((r + ((i * (v ** 2)) / 2)))) - (i * ((r - b))))) * t))) * CND(d1)) - ((x * Exp(((-r) * t))) * CND(d2))))
    elif _bool(_streq(callputflag, 'p', False)):
        _ret = _cdbl((((x * Exp(((-r) * t))) * CND((-d2))) - ((_pow(s, i) * Exp(((((((i - 1)) * ((r + ((i * (v ** 2)) / 2)))) - (i * ((r - b))))) * t))) * CND((-d1)))))
    return _ret


def EPowerOptionAsymmetric(outputflag, callputflag, s, x, t, r, b, v, i, ds=MISSING):
    """VBA PowerDerivatives.bas: EPowerOptionAsymmetric (tradução literal)."""
    outputflag = _str(outputflag)
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    i = _num(i)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool(_streq(outputflag, 'p', False)):
        _ret = PowerOptionAsymmetric(callputflag, s, x, t, r, b, v, i)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((PowerOptionAsymmetric(callputflag, (s + ds), x, t, r, b, v, i) - PowerOptionAsymmetric(callputflag, (s - ds), x, t, r, b, v, i))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((PowerOptionAsymmetric(callputflag, (s + ds), x, t, r, b, v, i) - PowerOptionAsymmetric(callputflag, (s - ds), x, t, r, b, v, i))) / ((2 * ds))) * s) / PowerOptionAsymmetric(callputflag, s, x, t, r, b, v, i))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((PowerOptionAsymmetric(callputflag, (s + ds), x, t, r, b, v, i) - (2 * PowerOptionAsymmetric(callputflag, s, x, t, r, b, v, i))) + PowerOptionAsymmetric(callputflag, (s - ds), x, t, r, b, v, i))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((PowerOptionAsymmetric(callputflag, (s + ds), x, t, r, b, (v + 0.01), i) - (2 * PowerOptionAsymmetric(callputflag, s, x, t, r, b, (v + 0.01), i))) + PowerOptionAsymmetric(callputflag, (s - ds), x, t, r, b, (v + 0.01), i)) - PowerOptionAsymmetric(callputflag, (s + ds), x, t, r, b, (v - 0.01), i)) + (2 * PowerOptionAsymmetric(callputflag, s, x, t, r, b, (v - 0.01), i))) - PowerOptionAsymmetric(callputflag, (s - ds), x, t, r, b, (v - 0.01), i))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((PowerOptionAsymmetric(callputflag, (s + ds), x, t, r, b, v, i) - (2 * PowerOptionAsymmetric(callputflag, s, x, t, r, b, v, i))) + PowerOptionAsymmetric(callputflag, (s - ds), x, t, r, b, v, i)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'tg', False)):
        _ret = ((((PowerOptionAsymmetric(callputflag, s, x, (t + (1 / 365)), r, b, v, i) - (2 * PowerOptionAsymmetric(callputflag, s, x, t, r, b, v, i))) + PowerOptionAsymmetric(callputflag, s, x, (t - (1 / 365)), r, b, v, i))) / (((1 / 365)) ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((PowerOptionAsymmetric(callputflag, (s + ds), x, t, r, b, (v + 0.01), i) - PowerOptionAsymmetric(callputflag, (s + ds), x, t, r, b, (v - 0.01), i)) - PowerOptionAsymmetric(callputflag, (s - ds), x, t, r, b, (v + 0.01), i)) + PowerOptionAsymmetric(callputflag, (s - ds), x, t, r, b, (v - 0.01), i)))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((PowerOptionAsymmetric(callputflag, s, x, t, r, b, (v + 0.01), i) - PowerOptionAsymmetric(callputflag, s, x, t, r, b, (v - 0.01), i))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((PowerOptionAsymmetric(callputflag, s, x, t, r, b, (v + 0.01), i) - (2 * PowerOptionAsymmetric(callputflag, s, x, t, r, b, v, i))) + PowerOptionAsymmetric(callputflag, s, x, t, r, b, (v - 0.01), i))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((PowerOptionAsymmetric(callputflag, s, x, t, r, b, (v + 0.01), i) - PowerOptionAsymmetric(callputflag, s, x, t, r, b, (v - 0.01), i)))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((PowerOptionAsymmetric(callputflag, s, x, t, r, b, (v + 0.01), i) - (2 * PowerOptionAsymmetric(callputflag, s, x, t, r, b, v, i))) + PowerOptionAsymmetric(callputflag, s, x, t, r, b, (v - 0.01), i)))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (PowerOptionAsymmetric(callputflag, s, x, 1e-05, r, b, v, i) - PowerOptionAsymmetric(callputflag, s, x, t, r, b, v, i))
        else:
            _ret = (PowerOptionAsymmetric(callputflag, s, x, (t - (1 / 365)), r, b, v, i) - PowerOptionAsymmetric(callputflag, s, x, t, r, b, v, i))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((PowerOptionAsymmetric(callputflag, s, x, t, (r + 0.01), (b + 0.01), v, i) - PowerOptionAsymmetric(callputflag, s, x, t, (r - 0.01), (b - 0.01), v, i))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((PowerOptionAsymmetric(callputflag, s, x, t, (r + 0.01), b, v, i) - PowerOptionAsymmetric(callputflag, s, x, t, (r - 0.01), b, v, i))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((PowerOptionAsymmetric(callputflag, s, x, t, r, (b - 0.01), v, i) - PowerOptionAsymmetric(callputflag, s, x, t, r, (b + 0.01), v, i))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((PowerOptionAsymmetric(callputflag, s, x, t, r, (b + 0.01), v, i) - PowerOptionAsymmetric(callputflag, s, x, t, r, (b - 0.01), v, i))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((PowerOptionAsymmetric(callputflag, (s + (2 * ds)), x, t, r, b, v, i) - (3 * PowerOptionAsymmetric(callputflag, (s + ds), x, t, r, b, v, i))) + (3 * PowerOptionAsymmetric(callputflag, s, x, t, r, b, v, i))) - PowerOptionAsymmetric(callputflag, (s - ds), x, t, r, b, v, i))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((PowerOptionAsymmetric(callputflag, s, (x + ds), t, r, b, v, i) - PowerOptionAsymmetric(callputflag, s, (x - ds), t, r, b, v, i))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((PowerOptionAsymmetric(callputflag, s, (x + ds), t, r, b, v, i) - (2 * PowerOptionAsymmetric(callputflag, s, x, t, r, b, v, i))) + PowerOptionAsymmetric(callputflag, s, (x - ds), t, r, b, v, i))) / (ds ** 2))
    return _ret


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


def LogContract_LnS(s, t, r, b, v):
    """VBA LogDerivatives.bas: LogContract_LnS (tradução literal)."""
    s = _num(s)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = None
    _ret = (Exp(((-r) * t)) * ((Log(s) + (((b - ((v ** 2) / 2))) * t))))
    return _ret


def ELogContract_LnS(outputflag, s, t, r, b, v, ds=MISSING):
    """VBA LogDerivatives.bas: ELogContract_LnS (tradução literal)."""
    outputflag = _str(outputflag)
    s = _num(s)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    if isinstance(ds, (list, tuple)): ds = as_range(ds)
    _ret = None
    if _bool((ds is MISSING)):
        ds = 0.01
    if _bool(_streq(outputflag, 'p', False)):
        _ret = LogContract_LnS(s, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((LogContract_LnS((s + ds), t, r, b, v) - LogContract_LnS((s - ds), t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((LogContract_LnS((s + ds), t, r, b, v) - LogContract_LnS((s - ds), t, r, b, v))) / ((2 * ds))) * s) / LogContract_LnS(s, t, r, b, v))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((LogContract_LnS((s + ds), t, r, b, v) - (2 * LogContract_LnS(s, t, r, b, v))) + LogContract_LnS((s - ds), t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((LogContract_LnS((s + ds), t, r, b, (v + 0.01)) - (2 * LogContract_LnS(s, t, r, b, (v + 0.01)))) + LogContract_LnS((s - ds), t, r, b, (v + 0.01))) - LogContract_LnS((s + ds), t, r, b, (v - 0.01))) + (2 * LogContract_LnS(s, t, r, b, (v - 0.01)))) - LogContract_LnS((s - ds), t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((LogContract_LnS((s + ds), t, r, b, v) - (2 * LogContract_LnS(s, t, r, b, v))) + LogContract_LnS((s - ds), t, r, b, v)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'tg', False)):
        _ret = ((((LogContract_LnS(s, (t + (1 / 365)), r, b, v) - (2 * LogContract_LnS(s, t, r, b, v))) + LogContract_LnS(s, (t - (1 / 365)), r, b, v))) / (((1 / 365)) ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((LogContract_LnS((s + ds), t, r, b, (v + 0.01)) - LogContract_LnS((s + ds), t, r, b, (v - 0.01))) - LogContract_LnS((s - ds), t, r, b, (v + 0.01))) + LogContract_LnS((s - ds), t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((LogContract_LnS(s, t, r, b, (v + 0.01)) - LogContract_LnS(s, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((LogContract_LnS(s, t, r, b, (v + 0.01)) - (2 * LogContract_LnS(s, t, r, b, v))) + LogContract_LnS(s, t, r, b, (v - 0.01)))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((LogContract_LnS(s, t, r, b, (v + 0.01)) - LogContract_LnS(s, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((LogContract_LnS(s, t, r, b, (v + 0.01)) - (2 * LogContract_LnS(s, t, r, b, v))) + LogContract_LnS(s, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (LogContract_LnS(s, 1e-05, r, b, v) - LogContract_LnS(s, t, r, b, v))
        else:
            _ret = (LogContract_LnS(s, (t - (1 / 365)), r, b, v) - LogContract_LnS(s, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((LogContract_LnS(s, t, (r + 0.01), (b + 0.01), v) - LogContract_LnS(s, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((LogContract_LnS(s, t, (r + 0.01), b, v) - LogContract_LnS(s, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((LogContract_LnS(s, t, r, (b - 0.01), v) - LogContract_LnS(s, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((LogContract_LnS(s, t, r, (b + 0.01), v) - LogContract_LnS(s, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((LogContract_LnS((s + (2 * ds)), t, r, b, v) - (3 * LogContract_LnS((s + ds), t, r, b, v))) + (3 * LogContract_LnS(s, t, r, b, v))) - LogContract_LnS((s - ds), t, r, b, v))))
    return _ret


def LogContract_lnSX(s, x, t, r, b, v):
    """VBA LogDerivatives.bas: LogContract_lnSX (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = None
    _ret = (Exp(((-r) * t)) * ((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))))
    return _ret


def ELogContract_lnSX(outputflag, s, x, t, r, b, v, ds=MISSING):
    """VBA LogDerivatives.bas: ELogContract_lnSX (tradução literal)."""
    outputflag = _str(outputflag)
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
        _ret = LogContract_lnSX(s, x, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((LogContract_lnSX((s + ds), x, t, r, b, v) - LogContract_lnSX((s - ds), x, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((LogContract_lnSX((s + ds), x, t, r, b, v) - LogContract_lnSX((s - ds), x, t, r, b, v))) / ((2 * ds))) * s) / LogContract_lnSX(s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((LogContract_lnSX((s + ds), x, t, r, b, v) - (2 * LogContract_lnSX(s, x, t, r, b, v))) + LogContract_lnSX((s - ds), x, t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((LogContract_lnSX((s + ds), x, t, r, b, (v + 0.01)) - (2 * LogContract_lnSX(s, x, t, r, b, (v + 0.01)))) + LogContract_lnSX((s - ds), x, t, r, b, (v + 0.01))) - LogContract_lnSX((s + ds), x, t, r, b, (v - 0.01))) + (2 * LogContract_lnSX(s, x, t, r, b, (v - 0.01)))) - LogContract_lnSX((s - ds), x, t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((LogContract_lnSX((s + ds), x, t, r, b, v) - (2 * LogContract_lnSX(s, x, t, r, b, v))) + LogContract_lnSX((s - ds), x, t, r, b, v)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'tg', False)):
        _ret = ((((LogContract_lnSX(s, x, (t + (1 / 365)), r, b, v) - (2 * LogContract_lnSX(s, x, t, r, b, v))) + LogContract_lnSX(s, x, (t - (1 / 365)), r, b, v))) / (((1 / 365)) ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((LogContract_lnSX((s + ds), x, t, r, b, (v + 0.01)) - LogContract_lnSX((s + ds), x, t, r, b, (v - 0.01))) - LogContract_lnSX((s - ds), x, t, r, b, (v + 0.01))) + LogContract_lnSX((s - ds), x, t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((LogContract_lnSX(s, x, t, r, b, (v + 0.01)) - LogContract_lnSX(s, x, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((LogContract_lnSX(s, x, t, r, b, (v + 0.01)) - (2 * LogContract_lnSX(s, x, t, r, b, v))) + LogContract_lnSX(s, x, t, r, b, (v - 0.01)))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((LogContract_lnSX(s, x, t, r, b, (v + 0.01)) - LogContract_lnSX(s, x, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((LogContract_lnSX(s, x, t, r, b, (v + 0.01)) - (2 * LogContract_lnSX(s, x, t, r, b, v))) + LogContract_lnSX(s, x, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (LogContract_lnSX(s, x, 1e-05, r, b, v) - LogContract_lnSX(s, x, t, r, b, v))
        else:
            _ret = (LogContract_lnSX(s, x, (t - (1 / 365)), r, b, v) - LogContract_lnSX(s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((LogContract_lnSX(s, x, t, (r + 0.01), (b + 0.01), v) - LogContract_lnSX(s, x, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((LogContract_lnSX(s, x, t, (r + 0.01), b, v) - LogContract_lnSX(s, x, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((LogContract_lnSX(s, x, t, r, (b - 0.01), v) - LogContract_lnSX(s, x, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((LogContract_lnSX(s, x, t, r, (b + 0.01), v) - LogContract_lnSX(s, x, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((LogContract_lnSX((s + (2 * ds)), x, t, r, b, v) - (3 * LogContract_lnSX((s + ds), x, t, r, b, v))) + (3 * LogContract_lnSX(s, x, t, r, b, v))) - LogContract_lnSX((s - ds), x, t, r, b, v))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((LogContract_lnSX(s, (x + ds), t, r, b, v) - LogContract_lnSX(s, (x - ds), t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((LogContract_lnSX(s, (x + ds), t, r, b, v) - (2 * LogContract_lnSX(s, x, t, r, b, v))) + LogContract_lnSX(s, (x - ds), t, r, b, v))) / (ds ** 2))
    return _ret


def LogOption(s, x, t, r, b, v):
    """VBA LogDerivatives.bas: LogOption (tradução literal)."""
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    v = _num(v)
    _ret = 0.0
    d2 = 0.0
    d2 = _cdbl((((Log((s / x)) + (((b - ((v ** 2) / 2))) * t))) / ((v * Sqr(t)))))
    _ret = _cdbl(((((Exp(((-r) * t)) * ND(d2)) * v) * Sqr(t)) + ((Exp(((-r) * t)) * ((Log((s / x)) + (((b - ((v ** 2) / 2))) * t)))) * CND(d2))))
    return _ret


def ELogOption(outputflag, s, x, t, r, b, v, ds=MISSING):
    """VBA LogDerivatives.bas: ELogOption (tradução literal)."""
    outputflag = _str(outputflag)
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
        _ret = LogOption(s, x, t, r, b, v)
    elif _bool(_streq(outputflag, 'd', False)):
        _ret = (((LogOption((s + ds), x, t, r, b, v) - LogOption((s - ds), x, t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'e', False)):
        _ret = (((((LogOption((s + ds), x, t, r, b, v) - LogOption((s - ds), x, t, r, b, v))) / ((2 * ds))) * s) / LogOption(s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'g', False)):
        _ret = ((((LogOption((s + ds), x, t, r, b, v) - (2 * LogOption(s, x, t, r, b, v))) + LogOption((s - ds), x, t, r, b, v))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'gv', False)):
        _ret = ((((((((LogOption((s + ds), x, t, r, b, (v + 0.01)) - (2 * LogOption(s, x, t, r, b, (v + 0.01)))) + LogOption((s - ds), x, t, r, b, (v + 0.01))) - LogOption((s + ds), x, t, r, b, (v - 0.01))) + (2 * LogOption(s, x, t, r, b, (v - 0.01)))) - LogOption((s - ds), x, t, r, b, (v - 0.01)))) / (((2 * 0.01) * (ds ** 2)))) / 100)
    elif _bool(_streq(outputflag, 'gp', False)):
        _ret = (((s / 100) * (((LogOption((s + ds), x, t, r, b, v) - (2 * LogOption(s, x, t, r, b, v))) + LogOption((s - ds), x, t, r, b, v)))) / (ds ** 2))
    elif _bool(_streq(outputflag, 'tg', False)):
        _ret = ((((LogOption(s, x, (t + (1 / 365)), r, b, v) - (2 * LogOption(s, x, t, r, b, v))) + LogOption(s, x, (t - (1 / 365)), r, b, v))) / (((1 / 365)) ** 2))
    elif _bool(_streq(outputflag, 'dddv', False)):
        _ret = (((1 / (((4 * ds) * 0.01))) * ((((LogOption((s + ds), x, t, r, b, (v + 0.01)) - LogOption((s + ds), x, t, r, b, (v - 0.01))) - LogOption((s - ds), x, t, r, b, (v + 0.01))) + LogOption((s - ds), x, t, r, b, (v - 0.01))))) / 100)
    elif _bool(_streq(outputflag, 'v', False)):
        _ret = (((LogOption(s, x, t, r, b, (v + 0.01)) - LogOption(s, x, t, r, b, (v - 0.01)))) / 2)
    elif _bool(_streq(outputflag, 'vv', False)):
        _ret = (((((LogOption(s, x, t, r, b, (v + 0.01)) - (2 * LogOption(s, x, t, r, b, v))) + LogOption(s, x, t, r, b, (v - 0.01)))) / (0.01 ** 2)) / 10000)
    elif _bool(_streq(outputflag, 'vp', False)):
        _ret = (((v / 0.1) * ((LogOption(s, x, t, r, b, (v + 0.01)) - LogOption(s, x, t, r, b, (v - 0.01))))) / 2)
    elif _bool(_streq(outputflag, 'dvdv', False)):
        _ret = (((LogOption(s, x, t, r, b, (v + 0.01)) - (2 * LogOption(s, x, t, r, b, v))) + LogOption(s, x, t, r, b, (v - 0.01))))
    elif _bool(_streq(outputflag, 't', False)):
        if _bool((t <= (1 / 365))):
            _ret = (LogOption(s, x, 1e-05, r, b, v) - LogOption(s, x, t, r, b, v))
        else:
            _ret = (LogOption(s, x, (t - (1 / 365)), r, b, v) - LogOption(s, x, t, r, b, v))
    elif _bool(_streq(outputflag, 'r', False)):
        _ret = (((LogOption(s, x, t, (r + 0.01), (b + 0.01), v) - LogOption(s, x, t, (r - 0.01), (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'fr', False)):
        _ret = (((LogOption(s, x, t, (r + 0.01), b, v) - LogOption(s, x, t, (r - 0.01), b, v))) / (2))
    elif _bool(_streq(outputflag, 'f', False)):
        _ret = (((LogOption(s, x, t, r, (b - 0.01), v) - LogOption(s, x, t, r, (b + 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 'b', False)):
        _ret = (((LogOption(s, x, t, r, (b + 0.01), v) - LogOption(s, x, t, r, (b - 0.01), v))) / (2))
    elif _bool(_streq(outputflag, 's', False)):
        _ret = ((1 / (ds ** 3)) * ((((LogOption((s + (2 * ds)), x, t, r, b, v) - (3 * LogOption((s + ds), x, t, r, b, v))) + (3 * LogOption(s, x, t, r, b, v))) - LogOption((s - ds), x, t, r, b, v))))
    elif _bool(_streq(outputflag, 'dx', False)):
        _ret = (((LogOption(s, (x + ds), t, r, b, v) - LogOption(s, (x - ds), t, r, b, v))) / ((2 * ds)))
    elif _bool(_streq(outputflag, 'dxdx', False)):
        _ret = ((((LogOption(s, (x + ds), t, r, b, v) - (2 * LogOption(s, x, t, r, b, v))) + LogOption(s, (x - ds), t, r, b, v))) / (ds ** 2))
    return _ret
