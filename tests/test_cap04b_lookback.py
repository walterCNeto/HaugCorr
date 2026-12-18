"""Cap. 4.15-4.16: lookbacks, extreme-spread e mirror (Lookbacks.xls, VariousExotic.xls)."""
import math

import numpy as np
import pytest

import haug
from tests.helpers import gbm_extremes, mc_stats

lb, lbc = haug.load("Lookbacks"), haug.load("Lookbacks", corrigido=True)
ve = haug.load("VariousExotic")

T48 = {("c", 0.5): [[13.2687, 18.9263, 24.9857], [8.5126, 14.1702, 20.2296], [4.3908, 9.8905, 15.8512]],
       ("p", 0.5): [[0.6899, 4.4448, 8.9213], [3.3917, 8.3177, 13.1579], [8.1478, 13.0739, 17.9140]],
       ("c", 1): [[18.3241, 26.0731, 34.7116], [13.8000, 21.5489, 30.1874], [9.5445, 17.2965, 25.9002]],
       ("p", 1): [[1.0534, 6.2813, 12.2376], [3.8079, 10.1294, 16.3889], [8.3321, 14.6536, 20.9130]]}
T49 = {("c", .1): [8.6524, 9.2128, 9.5567, 10.5751, 11.2601, 11.6804], ("c", .2): [13.3402, 14.5121, 15.3140, 16.3047, 17.7370, 18.7171],
       ("c", .3): [17.9831, 19.6618, 20.8493, 21.9793, 24.0311, 25.4825], ("p", .1): [2.7189, 3.4639, 4.1912, 3.3231, 4.2336, 5.1226],
       ("p", .2): [7.9153, 9.5825, 11.0362, 9.6743, 11.7119, 13.4887], ("p", .3): [13.4719, 16.1495, 18.4071, 16.4657, 19.7383, 22.4976]}
T410 = {("c", .1): [20.2845, 19.6239, 18.6244, 4.0432, 3.9580, 3.7015], ("c", .2): [27.5385, 25.8126, 23.4957, 11.4895, 10.8995, 9.8244],
        ("c", .3): [35.4578, 32.7172, 29.1473, 19.7250, 18.4025, 16.2976], ("p", .1): [0.4973, 0.4632, 0.3863, 12.6978, 10.9492, 9.1555],
        ("p", .2): [4.5863, 4.1925, 3.5831, 19.0255, 16.9433, 14.6505], ("p", .3): [9.9348, 9.1111, 7.9267, 25.2112, 22.8217, 20.0566]}
T411_EXT = {.15: {100: [17.5212, 10.6618, 6.7967, 3.3218], 110: [9.6924, 8.4878, 5.8519, 2.9676], 120: [4.6135, 4.5235, 3.6613, 2.0566]},
            .3: {100: [30.1874, 17.4998, 10.9444, 5.2735], 110: [22.0828, 16.3674, 10.4668, 5.0942], 120: [15.7847, 13.5892, 9.2051, 4.6071]}}
T411_REV = {.15: {100: [0.0, 2.7046, 5.7250, 9.3347], 90: [3.6267, 6.3314, 9.3517, 12.9615], 80: [11.3474, 14.0521, 17.0724, 20.6821]},
            .3: {100: [0.0, 3.6120, 7.8702, 13.3404], 90: [1.4769, 5.0890, 9.3471, 14.8173], 80: [5.7133, 9.3253, 13.5835, 19.0537]}}
T412 = {("l", "c"): [[15.1251, 21.7207, 30.3377], [12.0145, 18.7393, 27.3809], [9.3471, 16.0579, 24.6489], [7.1263, 13.6733, 22.1377], [5.3293, 11.5746, 19.8406]],
        ("l", "p"): [[3.2476, 6.3455, 9.5653], [4.9943, 8.4092, 11.8360], [7.2075, 10.7889, 14.3434], [9.8678, 13.4655, 17.0719], [12.9319, 16.4147, 20.0043]],
        ("s", "c"): [[-12.2959, -15.3939, -18.6137], [-9.5185, -12.9334, -16.3602], [-7.2075, -10.7889, -14.3434], [-5.3436, -8.9413, -12.5477], [-3.8836, -7.3663, -10.9559]],
        ("s", "p"): [[-2.3841, -4.1511, -5.5894], [-3.7976, -5.6939, -7.1568], [-5.6544, -7.5366, -8.9490], [-7.9578, -9.6762, -10.9620], [-10.6849, -12.1017, -13.1891]]}


def ok4(g, e, tol=1.51e-4):
    return abs(round(g, 4) - e) <= tol


def test_tabela_4_8_fixed_strike():
    for (cp, T), rows in T48.items():
        for X, row in zip((95, 100, 105), rows):
            for v, e in zip((.1, .2, .3), row):
                assert ok4(lb.FixedStrikeLookback(cp, 100, 100, 100, X, T, 0.1, 0.1, v), e)


def test_tabela_4_9_partial_floating():
    for (cp, v), row in T49.items():
        for k, e in enumerate(row):
            S = 90 if k < 3 else 110
            assert ok4(lb.PartialFloatLB(cp, S, S, S, (.25, .5, .75)[k % 3], 1, 0.06, 0.06, v, 1), e)


def test_tabela_4_10_partial_fixed():
    for (cp, v), row in T410.items():
        for k, e in enumerate(row):
            assert ok4(lb.PartialFixedLB(cp, 100, 90 if k < 3 else 110, (.25, .5, .75)[k % 3], 1, 0.06, 0.06, v), e)


def test_tabela_4_11_extreme_spread():
    for v, d in T411_EXT.items():
        for M, row in d.items():
            for t1, e in zip((1e-12, .25, .5, .75), row):  # t1 = 0 dá divisão por zero no código; o livro tabula o limite
                assert ok4(lb.ExtremeSpreadOption(1, 100, 100, M, t1, 1, 0.1, 0.1, v), e)
                assert ok4(lbc.ExtremeSpreadOption(1, 100, 100, M, t1, 1, 0.1, 0.1, v), e)
    for v, d in T411_REV.items():
        for m, row in d.items():
            for t1, e in zip((1e-12, .25, .5, .75), row):
                assert ok4(lb.ExtremeSpreadOption(3, 100, m, 100, t1, 1, 0.1, 0.1, v), e)
                assert ok4(lbc.ExtremeSpreadOption(3, 100, m, 100, t1, 1, 0.1, 0.1, v), e)


def test_tabela_4_12_mirror():
    for (ls, cp), rows in T412.items():
        for X, row in zip((90, 95, 100, 105, 110), rows):
            for v, e in zip((.2, .3, .4), row):
                assert ok4(ve.MirrorOption(ls, cp, 100, X, 1, 0.1, 0, v), e)


def test_E9_floating_strike_troca_min_e_max():
    # exemplo da p. 143: S = 120, Smin = 100 -> 25,3533
    assert lb.FloatingStrikeLookback("c", 120, 100, 100, 0.5, 0.1, 0.04, 0.3) == pytest.approx(19.4363, abs=1e-4)  # CD
    assert lbc.FloatingStrikeLookback("c", 120, 100, 100, 0.5, 0.1, 0.04, 0.3) == pytest.approx(25.3533, abs=1.5e-4)
    # com S = Smin = Smax (planilha e Tabela) as duas coincidem
    for cp in ("c", "p"):
        assert lbc.FloatingStrikeLookback(cp, 100, 100, 100, 0.5, 0.1, 0.04, 0.3) == pytest.approx(
            lb.FloatingStrikeLookback(cp, 100, 100, 100, 0.5, 0.1, 0.04, 0.3), rel=1e-14)


# ------------------------------------------------------- Monte Carlo
S, SMIN, SMAX, T, r, b, v = 100.0, 92.0, 107.0, 0.75, 0.07, 0.03, 0.28
N = 400_000


@pytest.fixture(scope="module")
def caminhos():
    grid = np.linspace(T / 6, T, 6)  # inclui t1 = 0,25 e 0,5
    return gbm_extremes(S, T, b, v, grid, N, seed=5), grid


def _ate(grid, mx, mn, t):
    k = int(np.searchsorted(grid, t + 1e-12))
    return mx[:, :k].max(axis=1), mn[:, :k].min(axis=1)


def _depois(grid, mx, mn, t):
    k = int(np.searchsorted(grid, t + 1e-12))
    return mx[:, k:].max(axis=1), mn[:, k:].min(axis=1)


def check(got, payoff):
    m, se = mc_stats(math.exp(-r * T) * payoff)
    assert abs(got - m) < 4.5 * se + 1e-9, f"{got:.5f} vs MC {m:.5f} ± {se:.5f}"


@pytest.mark.parametrize("cp", ["c", "p"])
def test_floating_strike_mc(caminhos, cp):
    (St, mx, mn), grid = caminhos
    lo, hi = np.minimum(mn.min(axis=1), SMIN), np.maximum(mx.max(axis=1), SMAX)
    pay = St[:, -1] - lo if cp == "c" else hi - St[:, -1]
    check(lbc.FloatingStrikeLookback(cp, S, SMIN, SMAX, T, r, b, v), pay)
    with pytest.raises(AssertionError):
        check(lb.FloatingStrikeLookback(cp, S, SMIN, SMAX, T, r, b, v), pay)


@pytest.mark.parametrize("cp,X", [("c", 95), ("c", 110), ("p", 90), ("p", 105)])
def test_fixed_strike_mc(caminhos, cp, X):
    (St, mx, mn), grid = caminhos
    lo, hi = np.minimum(mn.min(axis=1), SMIN), np.maximum(mx.max(axis=1), SMAX)
    pay = np.maximum(hi - X, 0) if cp == "c" else np.maximum(X - lo, 0)
    check(lb.FixedStrikeLookback(cp, S, SMIN, SMAX, X, T, r, b, v), pay)


@pytest.mark.parametrize("cp,t1,lam", [("c", 0.25, 1.0), ("c", 0.5, 1.1), ("p", 0.25, 1.0), ("p", 0.5, 0.9)])
def test_partial_floating_mc(caminhos, cp, t1, lam):
    # período de lookback [0, t1]; o S atual é o extremo observado (SMIN = SMAX = S)
    (St, mx, mn), grid = caminhos
    hi, lo = _ate(grid, mx, mn, t1)
    pay = np.maximum(St[:, -1] - lam * np.minimum(lo, S), 0) if cp == "c" else np.maximum(lam * np.maximum(hi, S) - St[:, -1], 0)
    check(lb.PartialFloatLB(cp, S, S, S, t1, T, r, b, v, lam), pay)


@pytest.mark.parametrize("cp,t1,X", [("c", 0.25, 95), ("c", 0.5, 110), ("p", 0.25, 105), ("p", 0.5, 90)])
def test_partial_fixed_mc(caminhos, cp, t1, X):
    # período de lookback [t1, T]
    (St, mx, mn), grid = caminhos
    hi, lo = _depois(grid, mx, mn, t1)
    pay = np.maximum(hi - X, 0) if cp == "c" else np.maximum(X - lo, 0)
    check(lb.PartialFixedLB(cp, S, X, t1, T, r, b, v), pay)


@pytest.mark.parametrize("tipo", [1, 2, 3, 4])
@pytest.mark.parametrize("t1", [0.25, 0.5])
def test_extreme_spread_mc(caminhos, tipo, t1):
    (St, mx, mn), grid = caminhos
    M1, m1 = _ate(grid, mx, mn, t1)
    M2, m2 = _depois(grid, mx, mn, t1)
    M1, m1 = np.maximum(M1, SMAX), np.minimum(m1, SMIN)
    pay = {1: np.maximum(M2 - M1, 0), 2: np.maximum(m1 - m2, 0), 3: np.maximum(m2 - m1, 0), 4: np.maximum(M1 - M2, 0)}[tipo]
    check(lbc.ExtremeSpreadOption(tipo, S, SMIN, SMAX, t1, T, r, b, v), pay)
    with pytest.raises(AssertionError):  # E10: o CD erra quando b != r
        check(lb.ExtremeSpreadOption(tipo, S, SMIN, SMAX, t1, T, r, b, v), pay)
