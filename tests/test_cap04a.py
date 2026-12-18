"""Cap. 4, seções 4.1-4.14: VPO, executive, moneyness, power, log, forward start,
fade-in, reset, chooser, compostas e extensíveis."""
import math

import numpy as np
import pytest

import haug
from tests.helpers import bs, expect_lognormal, expect_lognormal_quad, gbm_paths, mc_stats

ve, pl, mt = haug.load("VariousExotic"), haug.load("PowerLog"), haug.load("MultiTime")
pv = haug.load("PlainVanilla")

# ------------------------------------------------------------- tabelas
T41 = {  # VPO (p. 113): S=100, X=101, T=0,5, r=b=0,05; chave (D, L, U) -> sigma 10/20/30%
    (0.0, 101, 101): [3.6093, 6.3735, 9.1518], (0.0, 95, 105): [1.7415, 4.4071, 7.1166],
    (0.0, 90, 110): [0.5661, 2.6687, 5.1300], (0.0, 85, 115): [0.1447, 1.5471, 3.6483],
    (0.2, 101, 101): [26.4945, 26.7913, 28.0316], (0.2, 95, 105): [26.1568, 26.8766, 27.7651],
    (0.2, 90, 110): [25.2155, 26.2052, 26.9532], (0.2, 85, 115): [24.7956, 25.7473, 26.4874]}

T42 = {  # power option (p. 117): S=10, X=100, T=0,5, r=0,08, b=0,02; sigma 10..30%
    ("c", 1.90): [0.3102, 1.4522, 3.2047, 5.3446, 7.7621], ("c", 1.95): [1.9320, 4.2990, 6.9724, 9.8596, 12.9351],
    ("c", 2.00): [6.7862, 9.8585, 13.0957, 16.5057, 20.1016], ("c", 2.05): [15.8587, 18.6126, 21.8980, 25.5429, 29.4939],
    ("c", 2.10): [28.4341, 30.4628, 33.4555, 37.1126, 41.2849],
    ("p", 1.90): [18.2738, 18.9972, 20.1600, 21.5351, 23.0079], ("p", 1.95): [10.2890, 12.1467, 14.1021, 16.0575, 17.9810],
    ("p", 2.00): [4.3539, 6.8086, 9.1746, 11.4533, 13.6490], ("p", 2.05): [1.3089, 3.3161, 5.5476, 7.8230, 10.0774],
    ("p", 2.10): [0.2745, 1.4031, 3.1247, 5.1286, 7.2508]}

T43 = {  # powered (p. 118): S=X=100, T=0,5, r=0,1, b=0,07; chave (cp, i) -> sigma 10/20/30%
    ("c", 1): [4.7524, 7.3179, 9.9829], ("c", 2): [53.4487, 160.2955, 339.3731], ("c", 3): [758.8427, 4608.7213, 15624.1041],
    ("p", 1): [1.3641, 3.9296, 6.5946], ("p", 2): [9.7580, 57.8677, 142.2726], ("p", 3): [89.6287, 1061.2120, 3745.1853]}

T44 = {  # log option (p. 121): S=100, T=0,75, r=0,08, b=0,04; X = 70..130
    0.2: [0.3510, 0.2306, 0.1369, 0.0724, 0.0341, 0.0145, 0.0056], 0.3: [0.3422, 0.2338, 0.1528, 0.0959, 0.0580, 0.0340, 0.0195],
    0.4: [0.3379, 0.2408, 0.1687, 0.1165, 0.0796, 0.0539, 0.0363], 0.5: [0.3365, 0.2486, 0.1830, 0.1344, 0.0986, 0.0724, 0.0532],
    0.6: [0.3362, 0.2559, 0.1954, 0.1498, 0.1152, 0.0890, 0.0691]}

T45 = {  # fade-in call (p. 123): S=X=100, T=0,5, r=0,1, b=0, n=183; sigma 10..40%
    (95, 105): [1.5427, 1.7228, 1.8353, 1.9118, 1.9663, 2.0064, 2.0364],
    (90, 110): [2.2929, 2.7573, 3.0387, 3.2410, 3.3968, 3.5206, 3.6207],
    (85, 115): [2.5864, 3.4034, 3.8948, 4.2314, 4.4887, 4.6974, 4.8716],
    (80, 120): [2.6649, 3.7549, 4.4901, 4.9887, 5.3564, 5.6489, 5.8931],
    (75, 125): [2.6802, 3.9189, 4.8735, 5.5533, 6.0497, 6.4344, 6.7493],
    (50, 150): [2.6828, 4.0229, 5.3479, 6.5956, 7.6934, 8.6153, 9.3749]}
T45_BSM = [2.6828, 4.0232, 5.3623, 6.6997, 8.0350, 9.3679, 10.6978]

T46 = {  # reset tipo 1 (p. 125): S=X=100, T=1, r=b=0,1; tau = 0,1..0,9
    ("c", 0.1): [0.1095, 0.1102, 0.1100, 0.1095, 0.1089, 0.1082, 0.1073, 0.1064, 0.1053],
    ("c", 0.2): [0.1459, 0.1484, 0.1493, 0.1492, 0.1485, 0.1473, 0.1457, 0.1435, 0.1404],
    ("c", 0.3): [0.1871, 0.1916, 0.1935, 0.1940, 0.1934, 0.1919, 0.1896, 0.1862, 0.1811],
    ("c", 0.4): [0.2300, 0.2365, 0.2395, 0.2405, 0.2400, 0.2382, 0.2352, 0.2306, 0.2235],
    ("p", 0.1): [0.0100, 0.0110, 0.0118, 0.0125, 0.0132, 0.0137, 0.0141, 0.0142, 0.0136],
    ("p", 0.2): [0.0441, 0.0466, 0.0484, 0.0497, 0.0505, 0.0510, 0.0510, 0.0503, 0.0482],
    ("p", 0.3): [0.0830, 0.0867, 0.0891, 0.0907, 0.0916, 0.0920, 0.0916, 0.0901, 0.0868],
    ("p", 0.4): [0.1225, 0.1272, 0.1301, 0.1320, 0.1330, 0.1332, 0.1325, 0.1305, 0.1261]}

T47 = {  # reset tipo 2 (p. 126)
    ("c", 0.1): [10.8771, 10.9340, 10.9248, 10.8870, 10.8332, 10.7690, 10.6960, 10.6132, 10.5135],
    ("c", 0.2): [14.3348, 14.5434, 14.6162, 14.6176, 14.5700, 14.4822, 14.3551, 14.1810, 13.9311],
    ("c", 0.3): [18.1993, 18.5294, 18.6722, 18.7122, 18.6788, 18.5822, 18.4215, 18.1817, 17.8121],
    ("c", 0.4): [22.1289, 22.5615, 22.7635, 22.8372, 22.8175, 22.7159, 22.5294, 22.2364, 21.7663],
    ("p", 0.1): [1.0123, 1.1224, 1.2156, 1.2991, 1.3739, 1.4378, 1.4845, 1.4991, 1.4382],
    ("p", 0.2): [4.5280, 4.8344, 5.0537, 5.2180, 5.3353, 5.4032, 5.4098, 5.3261, 5.0706],
    ("p", 0.3): [8.5981, 9.1012, 9.4388, 9.6728, 9.8202, 9.8801, 9.8367, 9.6484, 9.1981],
    ("p", 0.4): [12.8305, 13.5408, 14.0016, 14.3066, 14.4832, 14.5324, 14.4344, 14.1348, 13.4791]}

TAUS = [k / 10 for k in range(1, 10)]


def approx4(got, exp, tol=1.01e-4):
    return abs(round(got, 4) - exp) <= tol


def test_tabela_4_1_vpo():
    for (D, L, U), row in T41.items():
        for v, e in zip((0.1, 0.2, 0.3), row):
            assert approx4(ve.VPO(100, 101, L, U, D, 0.5, 0.05, 0.05, v), e), (D, L, U, v)


def test_tabela_4_2_power_option():
    for (cp, i), row in T42.items():
        for v, e in zip((0.1, 0.15, 0.2, 0.25, 0.3), row):
            assert approx4(pl.PowerOptionAsymmetric(cp, 10, 100, 0.5, 0.08, 0.02, v, i), e), (cp, i, v)


def test_E8_tabela_4_3_powered_calculada_com_CND_polinomial():
    import importlib.util

    from haug.vba import PowerLog

    spec = importlib.util.spec_from_file_location("pl_cnd2", PowerLog.__file__)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.CND = m.CND2  # Abramowitz-Stegun 26.2.17, erro 7,5e-8
    pior = 0
    for (cp, i), row in T43.items():
        for v, e in zip((0.1, 0.2, 0.3), row):
            assert approx4(m.PoweredOption(cp, 100, 100, 0.5, 0.1, 0.07, v, i), e), (cp, i, v)
            pior = max(pior, abs(pl.PoweredOption(cp, 100, 100, 0.5, 0.1, 0.07, v, i) - e))
    assert 0.1 < pior < 0.2  # com a CND de precisão dupla a tabela erra até 0,14


def test_tabela_4_4_log_option():
    for v, row in T44.items():
        for X, e in zip(range(70, 131, 10), row):
            assert approx4(pl.LogOption(100, X, 0.75, 0.08, 0.04, v), e), (v, X)


def test_tabela_4_5_fade_in():
    for (L, U), row in T45.items():
        for v, e in zip((0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4), row):
            assert approx4(ve.FadeInOption("c", 100, 100, L, U, 0.5, 0.1, 0, v, 183), e), (L, U, v)
    for v, e in zip((0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4), T45_BSM):
        assert approx4(pv.GBlackScholes("c", 100, 100, 0.5, 0.1, 0, v), e)


@pytest.mark.parametrize("tab,fn", [(T46, mt.ResetOptionGrayWhaleyT1), (T47, mt.ResetOptionGrayWhaley)], ids=["tipo1", "tipo2"])
def test_tabelas_4_6_e_4_7_reset(tab, fn):
    for (cp, v), row in tab.items():
        for tau, e in zip(TAUS, row):
            assert approx4(fn(cp, 100, 100, tau, 1, 0.1, 0.1, v), e), (cp, v, tau)


# ------------------------------------------------------------ exemplos
EXEMPLOS = [
    (114, "executive", lambda: ve.Executive("c", 60, 64, 2, 0.07, 0.04, 0.38, 0.15), 9.1244),
    (115, "moneyness", lambda: ve.MoneynessOption(1.2, 0.75, 0.08, 0.3), 0.0380),
    (116, "power contract", lambda: pl.PowerContract(400, 450, 0.5, 0.08, 0.06, 0.25, 2), 0.8317),
    (120, "log contract ln(S/X)", lambda: pl.LogContract_lnSX(90, 80, 0.25, 0.08, 0.08, 0.35), 0.1200),
    (120, "log contract ln(S)", lambda: pl.LogContract_LnS(90, 0.25, 0.08, 0.08, 0.35), 4.4153),
    (122, "forward start", lambda: ve.ForwardStartOption("c", 60, 1.1, 0.25, 1, 0.08, 0.04, 0.3), 4.4064),
    (129, "chooser simples", lambda: mt.SimpleChooser(50, 50, 0.25, 0.5, 0.08, 0.08, 0.25), 6.1071),
    (131, "chooser complexo", lambda: mt.ComplexChooser(50, 55, 48, 0.25, 0.5, 0.5833, 0.1, 0.05, 0.35), 6.0508),
    (134, "put sobre call", lambda: mt.OptionsOnOptions("pc", 500, 520, 50, 0.25, 0.5, 0.08, 0.05, 0.35), 21.1965),
    (137, "put sobre call (aprox.)", lambda: mt.OptionsOnOptionsApprox("pc", 500, 520, 50, 0.25, 0.5, 0.08, 0.05, 0.35), 19.9147),
    (141, "writer-extendible", lambda: mt.ExtendibleWriter("c", 80, 90, 82, 0.5, 0.75, 0.1, 0.1, 0.3), 6.8238),
]


@pytest.mark.parametrize("pag,desc,fn,esperado", EXEMPLOS, ids=[e[1] for e in EXEMPLOS])
def test_exemplos(pag, desc, fn, esperado):
    # forward start, chooser complexo e composta diferem em 1e-4 por arredondamentos intermediários do texto
    assert abs(fn() - esperado) < 1.6e-4, f"p. {pag}: {fn():.6f}"


# ----------------------------------------------- checagens independentes
S0, T, r, b = 100.0, 1.0, 0.07, 0.03


@pytest.mark.parametrize("cp", ["c", "p"])
@pytest.mark.parametrize("v", [0.15, 0.35])
def test_log_option_e_power_contra_integral(cp, v):
    X = 95
    got = pl.LogOption(S0, X, T, r, b, v)
    ref = math.exp(-r * T) * expect_lognormal_quad(lambda s: max(math.log(s / X), 0), S0, T, b, v, [X])
    assert got == pytest.approx(ref, rel=1e-8)
    for i in (0.5, 1.5, 2.2):
        Xi = X ** i
        pay = (lambda s: max(s**i - Xi, 0)) if cp == "c" else (lambda s: max(Xi - s**i, 0))
        ref = math.exp(-r * T) * expect_lognormal_quad(pay, S0, T, b, v, [X])
        assert pl.PowerOptionAsymmetric(cp, S0, Xi, T, r, b, v, i) == pytest.approx(ref, rel=1e-8)
        pay = (lambda s: max(s - X, 0) ** i) if cp == "c" else (lambda s: max(X - s, 0) ** i)
        if float(i).is_integer():
            ref = math.exp(-r * T) * expect_lognormal_quad(pay, S0, T, b, v, [X])
            assert pl.PoweredOption(cp, S0, X, T, r, b, v, i) == pytest.approx(ref, rel=1e-8)
    ref = math.exp(-r * T) * expect_lognormal_quad(lambda s: (s / X) ** 2, S0, T, b, v)
    assert pl.PowerContract(S0, X, T, r, b, v, 2) == pytest.approx(ref, rel=1e-9)


@pytest.mark.parametrize("cp", ["c", "p"])
def test_powered_i2_e_capped_power_contra_integral(cp):
    v, X = 0.3, 95.0
    assert pl.PoweredOptioni2(cp, S0, X, T, r, b, v) == pytest.approx(pl.PoweredOption(cp, S0, X, T, r, b, v, 2), rel=1e-12)
    i, Xi = 2.0, 95.0**2
    C = 4000.0 if cp == "c" else 3000.0
    pay = (lambda s: min(max(s**i - Xi, 0), C)) if cp == "c" else (lambda s: min(max(Xi - s**i, 0), C))
    kinks = [X, (Xi + C) ** 0.5] if cp == "c" else [X, max(Xi - C, 1) ** 0.5]
    ref = math.exp(-r * T) * expect_lognormal_quad(pay, S0, T, b, v, kinks)
    assert pl.CappedPowerOption(cp, S0, Xi, T, r, b, v, i, C) == pytest.approx(ref, rel=1e-8)


def test_moneyness_e_forward_start():
    # moneyness: call sobre o forward normalizado (S=1, X=L, b=0)
    for L in (0.8, 1.0, 1.2):
        assert ve.MoneynessOption(L, 0.75, 0.08, 0.3) == pytest.approx(bs("c", 1, L, 0.75, 0.08, 0, 0.3), rel=1e-12)
    # forward start: S e^{(b-r)t1} BS(1, alpha, T-t1)
    for cp in ("c", "p"):
        got = ve.ForwardStartOption(cp, 60, 1.1, 0.25, 1, 0.08, 0.04, 0.3)
        ref = 60 * math.exp((0.04 - 0.08) * 0.25) * bs(cp, 1, 1.1, 0.75, 0.08, 0.04, 0.3)
        assert got == pytest.approx(ref, rel=1e-12)


def test_simple_chooser_identidade_de_Rubinstein():
    S, X, t1, T2, r_, b_, v = 50, 50, 0.25, 0.5, 0.08, 0.05, 0.25
    ref = bs("c", S, X, T2, r_, b_, v) + bs("p", S, X * math.exp(-b_ * (T2 - t1)), t1, r_, b_, v) * math.exp(-(r_ - b_) * (T2 - t1))
    assert mt.SimpleChooser(S, X, t1, T2, r_, b_, v) == pytest.approx(ref, rel=1e-10)


def test_complex_chooser_contra_integral():
    S, Xc, Xp, t, Tc, Tp, r_, b_, v = 50, 55, 48, 0.25, 0.5, 0.5833, 0.1, 0.05, 0.35
    f = lambda s: max(bs("c", s, Xc, Tc - t, r_, b_, v), bs("p", s, Xp, Tp - t, r_, b_, v))
    ref = math.exp(-r_ * t) * expect_lognormal_quad(f, S, t, b_, v, [51.1158])
    assert mt.ComplexChooser(S, Xc, Xp, t, Tc, Tp, r_, b_, v) == pytest.approx(ref, rel=1e-7)


@pytest.mark.parametrize("tipo", ["cc", "pc", "cp", "pp"])
def test_compostas_contra_integral(tipo):
    S, X1, X2, t1, T2, r_, b_, v = 500, 520, 50, 0.25, 0.5, 0.08, 0.05, 0.35
    inner = tipo[1]
    if inner == "p":
        X2 = 30
    f = (lambda s: max(bs(inner, s, X1, T2 - t1, r_, b_, v) - X2, 0)) if tipo[0] == "c" else \
        (lambda s: max(X2 - bs(inner, s, X1, T2 - t1, r_, b_, v), 0))
    ref = math.exp(-r_ * t1) * expect_lognormal_quad(f, S, t1, b_, v, [538.3165, 480])
    assert mt.OptionsOnOptions(tipo, S, X1, X2, t1, T2, r_, b_, v) == pytest.approx(ref, rel=1e-7)


def test_paridade_das_compostas():
    S, X1, X2, t1, T2, r_, b_, v = 500, 520, 50, 0.25, 0.5, 0.08, 0.05, 0.35
    cc, pc = mt.OptionsOnOptions("cc", S, X1, X2, t1, T2, r_, b_, v), mt.OptionsOnOptions("pc", S, X1, X2, t1, T2, r_, b_, v)
    assert cc - pc == pytest.approx(bs("c", S, X1, T2, r_, b_, v) - X2 * math.exp(-r_ * t1), rel=1e-9)


def test_writer_extendible_contra_integral():
    S, X1, X2, t1, T2, r_, b_, v = 80, 90, 82, 0.5, 0.75, 0.1, 0.1, 0.3
    f = lambda s: (s - X1) if s >= X1 else bs("c", s, X2, T2 - t1, r_, b_, v)
    ref = math.exp(-r_ * t1) * expect_lognormal_quad(f, S, t1, b_, v, [X1])
    assert mt.ExtendibleWriter("c", S, X1, X2, t1, T2, r_, b_, v) == pytest.approx(ref, rel=1e-8)
    f = lambda s: (X1 - s) if s <= X1 else bs("p", s, X2, T2 - t1, r_, b_, v)
    ref = math.exp(-r_ * t1) * expect_lognormal_quad(f, S, t1, b_, v, [X1])
    assert mt.ExtendibleWriter("p", S, X1, X2, t1, T2, r_, b_, v) == pytest.approx(ref, rel=1e-8)


@pytest.mark.parametrize("cp", ["c", "p"])
@pytest.mark.parametrize("tau", [0.2, 0.6])
def test_reset_contra_integral(cp, tau):
    # tipo 2: strike passa a S_tau se for melhor para o titular; tipo 1: paga (S_T - K)/K
    S, X, T2, r_, b_, v = 100, 100, 1.0, 0.1, 0.06, 0.3
    K = (lambda s: min(X, s)) if cp == "c" else (lambda s: max(X, s))
    f2 = lambda s: bs(cp, s, K(s), T2 - tau, r_, b_, v)
    ref2 = math.exp(-r_ * tau) * expect_lognormal_quad(f2, S, tau, b_, v, [X])
    assert mt.ResetOptionGrayWhaley(cp, S, X, tau, T2, r_, b_, v) == pytest.approx(ref2, rel=1e-8)
    f1 = lambda s: bs(cp, s, K(s), T2 - tau, r_, b_, v) / K(s)
    ref1 = math.exp(-r_ * tau) * expect_lognormal_quad(f1, S, tau, b_, v, [X])
    assert mt.ResetOptionGrayWhaleyT1(cp, S, X, tau, T2, r_, b_, v) == pytest.approx(ref1, rel=1e-8)


def test_fade_in_monte_carlo():
    S, X, L, U, T2, r_, b_, v, n = 100, 100, 90, 110, 0.5, 0.1, 0.0, 0.25, 50
    paths, _ = gbm_paths(S, T2, b_, v, n, 400_000, seed=7)
    frac = ((paths > L) & (paths < U)).mean(axis=1)
    for cp in ("c", "p"):
        pay = np.maximum(paths[:, -1] - X, 0) if cp == "c" else np.maximum(X - paths[:, -1], 0)
        m, se = mc_stats(math.exp(-r_ * T2) * frac * pay)
        assert abs(ve.FadeInOption(cp, S, X, L, U, T2, r_, b_, v, n) - m) < 4 * se


def test_vpo_contra_integral():
    # paga X por N ações, N = X/(S_T(1-D)) limitado a [X/(U(1-D)), X/(L(1-D))]; payoff max(N S_T - X, 0)
    S, X, L, U, D, T2, r_, b_, v = 100, 101, 90, 110, 0.2, 0.5, 0.05, 0.05, 0.25

    def pay(s):
        n = min(max(X / (s * (1 - D)), X / (U * (1 - D))), X / (L * (1 - D)))
        return max(n * s - X, 0)

    ref = math.exp(-r_ * T2) * expect_lognormal_quad(pay, S, T2, b_, v, [L, U])
    assert ve.VPO(S, X, L, U, D, T2, r_, b_, v) == pytest.approx(ref, rel=1e-9)
