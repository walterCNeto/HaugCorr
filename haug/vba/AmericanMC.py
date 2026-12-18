"""Tradução literal do VBA de AmericanMC.vb (Haug, 2006).

Gerado por tools/vba2py.py. Não editar à mão: correções ficam em
haug.errata e são documentadas em ERRATA.md."""
# ruff: noqa
from haug._vba import *  # noqa: F401,F403
from haug._vba import _bool, _cat, _cdbl, _cint, _div, _idiv, _mod, _ncols, _nrows, _num, _pow, _str, _streq, _vand, _vnot, _vor, _vrange  # noqa

Pi = 3.14159265358979


def Max(m1, m2):
    """VBA MCModule.bas: Max (tradução literal)."""
    m1 = _num(m1)
    m2 = _num(m2)
    _ret = 0.0
    _ret = _cdbl(Application.Max(m1, m2))
    return _ret


def NormInv(n1, n2, n3):
    """VBA MCModule.bas: NormInv (tradução literal)."""
    n1 = _num(n1)
    n2 = _num(n2)
    n3 = _num(n3)
    _ret = 0.0
    _ret = _cdbl(Application.NormInv(n1, n2, n3))
    return _ret


def BroadieGlasserman(callputflag, s, x, t, r, b, sig, m, branches, nsimulations):
    """VBA MCModule.bas: BroadieGlasserman (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    b = _num(b)
    sig = _num(sig)
    m = _cint(m)
    branches = _cint(branches)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    drift = 0.0
    sigsqrdt = 0.0
    discdt = 0.0
    z = 0
    i = 0
    j = 0
    i1 = 0
    i2 = 0
    estimator = 0
    simulation = 0
    estimatorsum = 0.0
    sum1 = 0.0
    sum2 = 0.0
    w = None
    v = None
    estimators = None
    w = VArray([(1, m)], 0)
    v = VArray([(1, branches), (1, m)], 0.0)
    estimators = VArray([(1, 2)], 0.0)
    z = _cint(1)
    if _bool(_streq(callputflag, 'Put', True)):
        z = _cint((-1))
    drift = _cdbl(((((b - ((sig ** 2) / 2))) * t) / ((m - 1))))
    sigsqrdt = _cdbl((sig * Sqr((t / ((m - 1))))))
    discdt = _cdbl(Exp((((-r) * t) / ((m - 1)))))
    for estimator in _vrange(_cint(1), _cint(2), 1):
        estimatorsum = _cdbl(0)
        for simulation in _vrange(_cint(1), _cint(nsimulations), 1):
            v[1, 1] = s
            w[1] = 1
            for j in _vrange(_cint(2), _cint(m), 1):
                v[1, j] = (v(1, (j - 1)) * Exp((drift + (sigsqrdt * NormInv(Rnd(), 0, 1)))))
                w[j] = 1
            j = _cint(m)
            while _bool((j > 0)):
                if _bool((j == m)):
                    v[w(j), j] = Max((z * ((v(w(j), j) - x))), 0)
                    if _bool((w(j) < branches)):
                        v[(w(j) + 1), j] = (v(w((j - 1)), (j - 1)) * Exp((drift + (sigsqrdt * NormInv(Rnd(), 0, 1)))))
                        w[j] = (w(j) + 1)
                    elif _bool((w(j) == branches)):
                        w[j] = 0
                        j = _cint((j - 1))
                elif _bool((j < m)):
                    if _bool((estimator == 1)):
                        sum1 = _cdbl(0)
                        for i1 in _vrange(_cint(1), _cint(branches), 1):
                            sum1 = _cdbl((sum1 + (discdt * v(i1, (j + 1)))))
                        v[w(j), j] = Max(Max((z * ((v(w(j), j) - x))), 0), (sum1 / branches))
                    elif _bool((estimator == 2)):
                        sum1 = _cdbl(0)
                        for i1 in _vrange(_cint(1), _cint(branches), 1):
                            sum2 = _cdbl(0)
                            for i2 in _vrange(_cint(1), _cint(branches), 1):
                                if _bool((i1 != i2)):
                                    sum2 = _cdbl((sum2 + (discdt * v(i2, (j + 1)))))
                            if _bool((Max((z * ((v(w(j), j) - x))), 0) >= (sum2 / ((branches - 1))))):
                                sum1 = _cdbl((sum1 + Max((z * ((v(w(j), j) - x))), 0)))
                            else:
                                sum1 = _cdbl((sum1 + (discdt * v(i1, (j + 1)))))
                        v[w(j), j] = (sum1 / branches)
                    if _bool((w(j) < branches)):
                        if _bool((j > 1)):
                            v[(w(j) + 1), j] = (v(w((j - 1)), (j - 1)) * Exp((drift + (sigsqrdt * NormInv(Rnd(), 0, 1)))))
                            w[j] = (w(j) + 1)
                            for i in _vrange(_cint((j + 1)), _cint(m), 1):
                                v[1, i] = (v(w(j), j) * Exp((drift + (sigsqrdt * NormInv(Rnd(), 0, 1)))))
                                w[i] = 1
                            j = _cint(m)
                        else:
                            j = _cint(0)
                    elif _bool((w(j) == branches)):
                        w[j] = 0
                        j = _cint((j - 1))
            estimatorsum = _cdbl((estimatorsum + v(1, 1)))
        estimators[estimator] = (estimatorsum / nsimulations)
    _ret = _cdbl(((0.5 * Max(Max((z * ((s - x))), 0), estimators(2))) + (0.5 * estimators(1))))
    return _ret


def BroadieGlassermanOriginal(callputflag, s, x, t, r, del_, sig, d, b, nsimulations):
    """VBA MCModule.bas: BroadieGlassermanOriginal (tradução literal)."""
    callputflag = _str(callputflag)
    s = _num(s)
    x = _num(x)
    t = _num(t)
    r = _num(r)
    del_ = _num(del_)
    sig = _num(sig)
    d = _cint(d)
    b = _cint(b)
    nsimulations = _cint(nsimulations)
    _ret = 0.0
    drift = 0.0
    sigsqrdt = 0.0
    discdt = 0.0
    z = 0
    i = 0
    j = 0
    i1 = 0
    i2 = 0
    estimator = 0
    simulation = 0
    estimatorsum = 0.0
    sum1 = 0.0
    sum2 = 0.0
    w = None
    v = None
    estimators = None
    w = VArray([(1, d)], 0)
    v = VArray([(1, b), (1, d)], 0.0)
    estimators = VArray([(1, 2)], 0.0)
    if _bool(_streq(callputflag, 'Put', True)):
        z = _cint((-1))
    else:
        z = _cint(1)
    drift = _cdbl((((((r - del_) - ((sig ** 2) / 2))) * t) / ((d - 1))))
    sigsqrdt = _cdbl((sig * Sqr((t / ((d - 1))))))
    discdt = _cdbl(Exp((((-r) * t) / ((d - 1)))))
    for estimator in _vrange(_cint(1), _cint(2), 1):
        estimatorsum = _cdbl(0)
        for simulation in _vrange(_cint(1), _cint(nsimulations), 1):
            v[1, 1] = s
            w[1] = 1
            for j in _vrange(_cint(2), _cint(d), 1):
                v[1, j] = (v(1, (j - 1)) * Exp((drift + (sigsqrdt * NormInv(Rnd(), 0, 1)))))
                w[j] = 1
            j = _cint(d)
            while _bool((j > 0)):
                if _bool((j == d)):
                    v[w(j), j] = Max((z * ((v(w(j), j) - x))), 0)
                    if _bool((w(j) < b)):
                        v[(w(j) + 1), j] = (v(w((j - 1)), (j - 1)) * Exp((drift + (sigsqrdt * NormInv(Rnd(), 0, 1)))))
                        w[j] = (w(j) + 1)
                    elif _bool((w(j) == b)):
                        w[j] = 0
                        j = _cint((j - 1))
                elif _bool((j < d)):
                    if _bool((estimator == 1)):
                        sum1 = _cdbl(0)
                        for i1 in _vrange(_cint(1), _cint(b), 1):
                            sum1 = _cdbl((sum1 + (discdt * v(i1, (j + 1)))))
                        v[w(j), j] = Max(Max((z * ((v(w(j), j) - x))), 0), (sum1 / b))
                    elif _bool((estimator == 2)):
                        sum1 = _cdbl(0)
                        for i1 in _vrange(_cint(1), _cint(b), 1):
                            sum2 = _cdbl(0)
                            for i2 in _vrange(_cint(1), _cint(b), 1):
                                if _bool((i1 != i2)):
                                    sum2 = _cdbl((sum2 + (discdt * v(i2, (j + 1)))))
                            if _bool((Max((z * ((v(w(j), j) - x))), 0) >= (sum2 / ((b - 1))))):
                                sum1 = _cdbl((sum1 + Max((z * ((v(w(j), j) - x))), 0)))
                            else:
                                sum1 = _cdbl((sum1 + (discdt * v(i1, (j + 1)))))
                        v[w(j), j] = (sum1 / b)
                    if _bool((w(j) < b)):
                        if _bool((j > 1)):
                            v[(w(j) + 1), j] = (v(w((j - 1)), (j - 1)) * Exp((drift + (sigsqrdt * NormInv(Rnd(), 0, 1)))))
                            w[j] = (w(j) + 1)
                            for i in _vrange(_cint((j + 1)), _cint(d), 1):
                                v[1, i] = (v(w(j), j) * Exp((drift + (sigsqrdt * NormInv(Rnd(), 0, 1)))))
                                w[i] = 1
                            j = _cint(d)
                        else:
                            j = _cint(0)
                    elif _bool((w(j) == b)):
                        w[j] = 0
                        j = _cint((j - 1))
            estimatorsum = _cdbl((estimatorsum + v(1, 1)))
        estimators[estimator] = (estimatorsum / nsimulations)
    _ret = _cdbl(((0.5 * Max(Max((z * ((s - x))), 0), estimators(2))) + (0.5 * estimators(1))))
    return _ret
