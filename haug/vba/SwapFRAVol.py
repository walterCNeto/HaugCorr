"""Tradução literal do VBA de SwapFRAVol.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def SwaptionVol(swapstart, swaptenor, zeros, vols, correlationmatrix):
    """VBA Module1.bas: SwaptionVol (tradução literal)."""
    swapstart = _cint(swapstart)
    swaptenor = _cint(swaptenor)
    if isinstance(zeros, (list, tuple)): zeros = as_range(zeros)
    if isinstance(vols, (list, tuple)): vols = as_range(vols)
    if isinstance(correlationmatrix, (list, tuple)): correlationmatrix = as_range(correlationmatrix)
    _ret = 0.0
    no_weights = 0  # variável implícita (Empty)
    sumdiscountfactors = 0  # variável implícita (Empty)
    sum = 0  # variável implícita (Empty)
    weight = None
    no_weights = Application.Count(vols)
    weight = VArray([(1, no_weights)], 0.0)
    for i in _vrange((swapstart + 1), (swapstart + swaptenor), 1):
        weight[i] = (1 / _pow(((1 + zeros(i))), i))
        sumdiscountfactors = (sumdiscountfactors + weight(i))
    for i in _vrange((swapstart + 1), (swapstart + swaptenor), 1):
        weight[i] = (weight(i) / sumdiscountfactors)
    for i in _vrange((swapstart + 1), (swapstart + swaptenor), 1):
        sum = (sum + ((weight(i) ** 2) * (vols(i) ** 2)))
        for j in _vrange((i + 1), (swapstart + swaptenor), 1):
            sum = (sum + (((((2 * weight(i)) * weight(j)) * vols(i)) * vols(j)) * correlationmatrix(i, j)))
    _ret = _cdbl(Sqr(sum))
    return _ret
