"""Cap. 4.20: asiáticas (Asians.xls; geométrica em TwoAssets.xls)."""
import math

import numpy as np
import pytest

import haug
from tests.helpers import bs, gbm_paths, mc_stats

a = haug.load("Asians")
ta = haug.load("TwoAssets")

T425 = {(95, .15): [7.0544, 5.6731, 5.0806], (100, .15): [3.7845, 1.9964, 0.6722], (105, .15): [1.6729, 0.3565, 0.0004],
        (95, .35): [10.1213, 6.9705, 5.1411], (100, .35): [7.5038, 4.0687, 1.4222], (105, .35): [5.4071, 2.1359, 0.1552]}
T426 = {(0, 95): [0.2719, 1.4166, 2.8005, 4.2572, 5.7480], (0, 100): [1.9484, 3.4961, 5.0557, 6.6219, 8.1951],
        (0, 105): [5.7150, 6.7212, 8.0874, 9.5713, 11.1094], (10, 95): [0.8805, 2.8800, 5.0164, 7.1874, 9.3708],
        (10, 100): [2.9570, 5.1974, 7.4551, 9.7156, 11.9757], (10, 105): [6.5087, 8.2935, 10.4171, 12.6364, 14.8936],
        (20, 95): [1.4839, 4.0658, 6.7249, 9.3973, 12.0679], (20, 100): [3.7669, 6.4983, 9.2546, 12.0106, 14.7590],
        (20, 105): [7.2363, 9.5520, 12.2008, 14.9356, 17.6981]}
T427 = {(0, 95): [0.2758, 1.4262, 2.8099, 4.2581, 5.7298], (0, 100): [1.9466, 3.4899, 5.0395, 6.5878, 8.1320],
        (0, 105): [5.7110, 6.7024, 8.0489, 9.5053, 11.0051], (10, 95): [0.8819, 2.8814, 5.0139, 7.1753, 9.3417],
        (10, 100): [2.9560, 5.1934, 7.4443, 9.6923, 11.9321], (10, 105): [6.5066, 8.2852, 10.3991, 12.6029, 14.8369],
        (20, 95): [1.4844, 4.0655, 6.7207, 9.3847, 12.0409], (20, 100): [3.7661, 6.4952, 9.2461, 11.9920, 14.7243],
        (20, 105): [7.2348, 9.5466, 12.1885, 14.9116, 17.6564]}


def ok(g, e):
    return abs(round(g, 4) - e) <= 1.01e-4


def test_tabela_4_25_turnbull_wakeman():
    for (X, v), row in T425.items():
        for T, e in zip((.75, .5, .25), row):
            assert ok(a.TurnbullWakemanAsian("c", 100, 100, X, T, 0.75, 0.1, 0.05, v), e)


@pytest.mark.parametrize("tab,fn", [(T426, a.DiscreteAsianHHM), (T427, a.AsianCurranApprox)], ids=["HHM", "Curran"])
def test_tabelas_4_26_e_4_27(tab, fn):
    for (w, S), row in tab.items():
        for v, e in zip((.1, .2, .3, .4, .5), row):
            assert ok(fn("c", S, S, 100, w / 52, w / 52 + 0.5, 27, 0, 0.08, 0.03, v), e)


def test_exemplos():
    assert ok(ta.GeometricAverageRateOption("p", 80, 85, 0.25, 0.05, 0.08, 0.2), 4.6922)
    assert ok(bs("p", 80, 85, 0.25, 0.05, 0.08, 0.2), 5.2186)
    assert ok(a.TurnbullWakemanAsian("p", 90, 88, 95, 0.25, 0.25, 0.07, 0.02, 0.25), 5.6093)
    assert ok(a.DiscreteAsianHHM("c", 100, 110, 105, 0, 0.5, 360, 180, 0.07, 0.02, 0.25), 2.0971)
    assert ok(a.AsianCurranApprox("c", 100, 110, 105, 0, 0.5, 360, 180, 0.07, 0.02, 0.25), 2.0928)


@pytest.mark.parametrize("cp", ["c", "p"])
def test_geometrica_continua_exata(cp):
    # ln G ~ N(ln S + (b - s^2/2) T/2, s^2 T/3): BSM com b_A = (b - s^2/6)/2 e s_A = s/sqrt(3)
    S, X, T, r, b, v = 80, 85, 0.6, 0.05, 0.08, 0.2
    ref = bs(cp, S, X, T, r, 0.5 * (b - v * v / 6), v / math.sqrt(3))
    assert ta.GeometricAverageRateOption(cp, S, X, T, r, b, v) == pytest.approx(ref, rel=1e-12)


# --------------------------------------------------------------- Monte Carlo
@pytest.mark.parametrize("cp,X,v", [("c", 95, 0.25), ("c", 105, 0.4), ("p", 100, 0.25), ("p", 110, 0.4)])
@pytest.mark.parametrize("t1", [0.0, 0.25])
def test_discretas_contra_mc(cp, X, v, t1):
    # fixings em t1, t1 + h, ..., T (n fixings); HHM e Curran são aproximações
    S, T, r, b, n = 100.0, t1 + 0.5, 0.06, 0.02, 27
    times = np.linspace(t1, T, n) if t1 > 0 else np.linspace(0, T, n)
    paths, _ = gbm_paths(S, T, b, v, None, 300_000, seed=17, times=times[times > 0])
    A = (paths.sum(axis=1) + (S if t1 == 0 else 0)) / n
    pay = np.maximum(A - X, 0) if cp == "c" else np.maximum(X - A, 0)
    m, se = mc_stats(math.exp(-r * T) * pay)
    for nome, fn, tol in (("Curran", a.AsianCurranApprox, 0.004), ("HHM", a.DiscreteAsianHHM, 0.02)):
        got = fn(cp, S, S, X, t1, T, n, 0, r, b, v)
        assert abs(got - m) < 4 * se + tol * max(m, 0.5), f"{nome}: {got:.4f} vs MC {m:.4f} ± {se:.4f}"


@pytest.mark.parametrize("cp,X", [("c", 100), ("p", 102)])
def test_dentro_do_periodo_de_media(cp, X):
    # m de n fixings já ocorreram com média SA
    S, SA, T, r, b, v, n, m = 100.0, 96.0, 0.3, 0.06, 0.02, 0.3, 30, 12
    h = T / (n - m - 1 + 1)  # próximos fixings: h, 2h, ..., T
    times = np.linspace(h, T, n - m)
    paths, _ = gbm_paths(S, T, b, v, None, 300_000, seed=29, times=times)
    A = (SA * m + paths.sum(axis=1)) / n
    pay = np.maximum(A - X, 0) if cp == "c" else np.maximum(X - A, 0)
    mm, se = mc_stats(math.exp(-r * T) * pay)
    got = a.AsianCurranApprox(cp, S, SA, X, h, T, n, m, r, b, v)
    assert abs(got - mm) < 4 * se + 0.01 * max(mm, 0.5), f"Curran {got:.4f} vs MC {mm:.4f} ± {se:.4f}"
    got = a.DiscreteAsianHHM(cp, S, SA, X, h, T, n, m, r, b, v)
    assert abs(got - mm) < 4 * se + 0.03 * max(mm, 0.5), f"HHM {got:.4f} vs MC {mm:.4f} ± {se:.4f}"


@pytest.mark.parametrize("cp,X,v", [("c", 95, 0.2), ("p", 105, 0.35)])
def test_turnbull_wakeman_contra_mc_continuo(cp, X, v):
    S, T, r, b = 100.0, 0.75, 0.1, 0.05
    paths, _ = gbm_paths(S, T, b, v, 750, 200_000, seed=31)
    A = paths.mean(axis=1)
    pay = np.maximum(A - X, 0) if cp == "c" else np.maximum(X - A, 0)
    m, se = mc_stats(math.exp(-r * T) * pay)
    got = a.TurnbullWakemanAsian(cp, S, S, X, T, T, r, b, v)
    assert abs(got - m) < 4 * se + 0.02 * max(m, 0.5), f"TW {got:.4f} vs MC {m:.4f} ± {se:.4f}"
