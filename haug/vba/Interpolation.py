"""Tradução literal do VBA de Interpolation.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def CubicInterpolation(xvector, yvector, x):
    """VBA Interpolation.bas: CubicInterpolation (tradução literal)."""
    x = _num(x)
    _ret = 0.0
    k = 0.0
    ytmp = 0.0
    y = 0.0
    i = 0
    j = 0
    k = _cdbl(Application.Match(x, xvector))
    if _bool((k < 2)):
        k = _cdbl(2)
    elif _bool((k > (_nrows(xvector) - 2))):
        k = _cdbl((_nrows(xvector) - 2))
    y = _cdbl(0)
    for i in _vrange(_cint((k - 1)), _cint((k + 2)), 1):
        ytmp = _cdbl(1)
        for j in _vrange(_cint((k - 1)), _cint((k + 2)), 1):
            if _bool((i != j)):
                ytmp = _cdbl(((ytmp * ((x - Application.Index(xvector, j)))) / ((Application.Index(xvector, i) - Application.Index(xvector, j)))))
        y = _cdbl((y + (ytmp * Application.Index(yvector, i))))
    _ret = _cdbl(y)
    return _ret


def EInterpolation(xvector, yvector, x, interpolationmethod):
    """VBA Interpolation.bas: EInterpolation (tradução literal)."""
    x = _num(x)
    interpolationmethod = _cint(interpolationmethod)
    _ret = 0.0
    x1 = 0.0
    x2 = 0.0
    r1 = 0.0
    r2 = 0.0
    t1 = 0.0
    t2 = 0.0
    x1 = _cdbl(Application.Match(x, xvector))
    x2 = _cdbl((x1 + 1))
    t1 = _cdbl(Application.Index(xvector, x1))
    t2 = _cdbl(Application.Index(xvector, x2))
    r1 = _cdbl(Application.Index(yvector, x1))
    r2 = _cdbl(Application.Index(yvector, x2))
    if _bool((interpolationmethod == 1)):
        _ret = _cdbl((((((r2 - r1)) * ((x - t1))) / ((t2 - t1))) + r1))
    elif _bool((interpolationmethod == 2)):
        _ret = _cdbl((_pow(((r2 / r1)), ((((x - t1)) / ((t2 - t1))))) * r1))
    elif _bool((interpolationmethod == 3)):
        _ret = _cdbl(CubicInterpolation(xvector, yvector, x))
    return _ret


def CubicSpline(xarray, yarray, x):
    """VBA Interpolation.bas: CubicSpline (tradução literal)."""
    if isinstance(xarray, (list, tuple)): xarray = as_range(xarray)
    if isinstance(yarray, (list, tuple)): yarray = as_range(yarray)
    if isinstance(x, (list, tuple)): x = as_range(x)
    _ret = None
    nrates = 0
    nn = 0
    i = 0
    j = 0
    arrayno = 0
    ti = 0.0
    y1 = 0.0
    ai = 0.0
    bi = 0.0
    ci = 0.0
    nrates = _cint((Application.Count(xarray) - 1))
    m = None
    n = None
    alfa = None
    beta = None
    delta = None
    q = None
    a = None
    b = None
    c = None
    m = VArray([(0, (nrates + 1))], None)
    n = VArray([(0, (nrates + 1))], None)
    alfa = VArray([(0, (nrates + 1))], None)
    beta = VArray([(0, (nrates + 1))], None)
    delta = VArray([(0, (nrates + 1))], None)
    q = VArray([(0, (nrates + 1))], None)
    a = VArray([(0, (nrates + 1))], None)
    b = VArray([(0, (nrates + 1))], None)
    c = VArray([(0, (nrates + 1))], None)
    for i in _vrange(_cint(0), _cint((nrates - 1)), 1):
        m[i] = (xarray((i + 2)) - xarray((i + 1)))
        n[i] = (yarray((i + 2)) - yarray((i + 1)))
    for i in _vrange(_cint(1), _cint((nrates - 1)), 1):
        q[i] = (3 * (((n(i) / m(i)) - (n((i - 1)) / m((i - 1))))))
    alfa[0] = 1
    beta[0] = 0
    delta[0] = 0
    for i in _vrange(_cint(1), _cint((nrates - 1)), 1):
        alfa[i] = ((2 * ((m((i - 1)) + m(i)))) - (m((i - 1)) * beta((i - 1))))
        beta[i] = (m(i) / alfa(i))
        delta[i] = (((q(i) - (m((i - 1)) * delta((i - 1))))) / alfa(i))
    alfa[nrates] = 0
    b[nrates] = 0
    delta[nrates] = 0
    for j in _vrange(_cint(((nrates - 1))), _cint(0), _cint((-1))):
        b[j] = (delta(j) - (beta(j) * b((j + 1))))
        a[j] = ((n(j) / m(j)) - ((m(j) / 3) * ((b((j + 1)) + (2 * b(j))))))
        c[j] = (((b((j + 1)) - b(j))) / ((3 * m(j))))
    nn = _cint(Application.Count(x))
    z = None
    z = VArray([(0, (nn + 1))], 0.0)
    for i in _vrange(_cint(1), _cint(nn), 1):
        arrayno = _cint(Application.Match(x(i), xarray))
        ti = _cdbl(Application.Index(xarray, arrayno))
        y1 = _cdbl(Application.Index(yarray, arrayno))
        ai = _cdbl(Application.Index(a(), arrayno))
        bi = _cdbl(Application.Index(b(), arrayno))
        ci = _cdbl(Application.Index(c(), arrayno))
        z[(i - 1)] = (((y1 + (ai * ((x(i) - ti)))) + (bi * (((x(i) - ti)) ** 2))) + (ci * (((x(i) - ti)) ** 3)))
    _ret = Application.Transpose(z())
    return _ret


def TwoDimensionalInterpolation(strike, maturity, strikes, expieries, volatilitymatrix):
    """VBA TwoDInterpolation.bas: TwoDimensionalInterpolation (tradução literal)."""
    strike = _num(strike)
    maturity = _num(maturity)
    _ret = 0.0
    bond1 = 0.0
    bond2 = 0.0
    option1 = 0.0
    option2 = 0.0
    tb1 = 0.0
    tb2 = 0.0
    to1 = 0.0
    to2 = 0.0
    vb1o1 = 0.0
    vb1o2 = 0.0
    vb2o1 = 0.0
    vb2o2 = 0.0
    bond1 = _cdbl(Application.Index(strikes, 1, Application.Match(strike, strikes, 1)))
    bond2 = _cdbl(Application.Index(strikes, 1, (Application.Match(strike, strikes, 1) + 1)))
    option1 = _cdbl(Application.Index(expieries, Application.Match(maturity, expieries, 1), 1))
    option2 = _cdbl(Application.Index(expieries, (Application.Match(maturity, expieries, 1) + 1), 1))
    tb1 = _cdbl(Application.Match(bond1, strikes, 1))
    tb2 = _cdbl(Application.Match(bond2, strikes, 1))
    to1 = _cdbl(Application.Match(maturity, expieries, 1))
    to2 = _cdbl((Application.Match(maturity, expieries, 1) + 1))
    vb1o1 = _cdbl(Application.Index(volatilitymatrix, to1, tb1))
    vb1o2 = _cdbl(Application.Index(volatilitymatrix, to2, tb1))
    vb2o1 = _cdbl(Application.Index(volatilitymatrix, to1, tb2))
    vb2o2 = _cdbl(Application.Index(volatilitymatrix, to2, tb2))
    _ret = _cdbl(((vb1o1 + ((((strike - bond1)) * ((vb2o1 - vb1o1))) / ((bond2 - bond1)))) + (((maturity - option1)) * (((((((bond2 - strike)) / ((bond2 - bond1))) * ((vb1o2 - vb1o1))) / ((option2 - option1))) + (((((strike - bond1)) / ((bond2 - bond1))) * ((vb2o2 - vb2o1))) / ((option2 - option1))))))))
    return _ret
