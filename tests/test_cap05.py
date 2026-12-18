"""Cap. 5: opções sobre dois ativos (TwoAssets, TwoAssetBarriers, FxLinked)."""
import math

import numpy as np
import pytest
from scipy import integrate
from scipy.stats import norm

import haug
from tests.helpers import bs, expect_2d

tac = haug.load("TwoAssets", corrigido=True)
ta, tb, fx, am = haug.load("TwoAssets"), haug.load("TwoAssetBarriers"), haug.load("FxLinked"), haug.load("AmericanApprox")
R3 = (-0.5, 0.0, 0.5)


def ok(g, e, tol=1.51e-4):
    return abs(round(g, 4) - e) <= tol


# ------------------------------------------------------------- tabelas
T51 = {0.1: [1.2582, 1.2380, 1.2181, 1.3188, 1.2769, 1.2363], 0.2: [1.1599, 1.1397, 1.1198, 1.2222, 1.1804, 1.1398],
       0.3: [1.0616, 1.0415, 1.0216, 1.1257, 1.0838, 1.0432], 0.4: [0.9634, 0.9432, 0.9233, 1.0292, 0.9873, 0.9467],
       0.5: [0.8651, 0.8449, 0.8250, 0.9332, 0.8908, 0.8501], 0.6: [0.7671, 0.7467, 0.7268, 0.8386, 0.7949, 0.7536],
       0.7: [0.6699, 0.6487, 0.6285, 0.7466, 0.7004, 0.6573], 0.8: [0.5748, 0.5517, 0.5303, 0.6588, 0.6089, 0.5619]}
T52 = {0.2: [0.0028, 0.4289, 3.2956, 32.6132, 154.3380, 319.7141], 0.3: [0.0267, 2.4026, 13.2618, 56.7733, 266.1594, 531.7894],
       0.4: [0.3535, 9.3273, 35.4908, 118.1504, 425.9402, 787.9742]}
T53 = {0.15: [2.1251, 2.0446, 1.9736, 2.7619, 2.4793, 2.1378], 0.20: [2.1986, 2.0913, 1.9891, 2.9881, 2.6496, 2.2306],
       0.25: [2.2827, 2.1520, 2.0189, 3.2272, 2.8472, 2.3736]}
T54 = {0.15: [2.1357, 2.0592, 2.0001, 2.8051, 2.5282, 2.2053], 0.20: [2.2074, 2.1032, 2.0110, 3.0288, 2.6945, 2.2906],
       0.25: [2.2902, 2.1618, 2.0359, 3.2664, 2.8893, 2.4261]}
T56 = {(.2, .2): [4.7530, 3.7970, 2.5537, 10.7517, 8.7020, 6.0257], (.25, .2): [5.4275, 4.3712, 3.0086, 12.1941, 9.9340, 7.0067],
       (.2, .25): [5.4061, 4.3451, 2.9723, 12.1483, 9.8780, 6.9284]}
T58 = {("cdo", .5): [14.9758, 12.3793, 10.9409, 10.2337, 9.8185], ("pdo", .5): [5.4595, 3.5109, 2.3609, 1.7502, 1.3607],
       ("cdo", 0): [14.9758, 11.2067, 8.9828, 7.8016, 7.0480], ("pdo", 0): [5.4595, 4.0855, 3.2747, 2.8441, 2.5694],
       ("cdo", -.5): [14.9758, 9.8818, 6.8660, 5.2576, 4.2271], ("pdo", -.5): [5.4595, 4.5801, 4.1043, 3.8778, 3.7497]}
T511 = {1: [1.45845, 2.03611, 2.49875, 1.73130, 2.37027, 2.94710], 2: [1.11639, 1.69406, 2.15669, 1.04202, 1.68099, 2.25782],
        3: [1.25311, 0.67545, 0.21281, 1.63473, 0.99576, 0.41893], 4: [5.68434, 5.10667, 4.64404, 4.64032, 4.00136, 3.42452]}
T512 = {("bc", 90): [3.1495, 3.2280, 3.3131, 3.4058, 3.5114, 3.6394, 3.8121], ("bc", 100): [1.7329, 1.8770, 2.0175, 2.1652, 2.3291, 2.5244, 2.7939],
        ("bc", 110): [0.7782, 0.8659, 0.9809, 1.1136, 1.2661, 1.4506, 1.7089], ("bp", 90): [1.6544, 1.5759, 1.4908, 1.3981, 1.2925, 1.1645, 0.9919],
        ("bp", 100): [3.0710, 2.9269, 2.7865, 2.6387, 2.4749, 2.2796, 2.0100], ("bp", 110): [4.0258, 3.9380, 3.8231, 3.6904, 3.5379, 3.3534, 3.0950],
        ("wc", 90): [4.7641, 4.6856, 4.6005, 4.5078, 4.4022, 4.2742, 4.1015], ("wc", 100): [4.2226, 4.0785, 3.9381, 3.7903, 3.6265, 3.4312, 3.1616],
        ("wc", 110): [3.1055, 3.0177, 2.9027, 2.7701, 2.6176, 2.4331, 2.1747]}
T513 = {80: [15.2652, 16.4730, 17.9827, 12.9408, 14.6644, 16.8381], 85: [10.5019, 11.7079, 13.2051, 8.7259, 10.4274, 12.5329],
        90: [6.1880, 7.3733, 8.8061, 5.2044, 6.8204, 8.7668], 95: [2.8580, 3.9291, 5.1737, 2.6449, 4.0492, 5.7199],
        100: [0.9279, 1.7007, 2.6131, 1.1062, 2.1627, 3.4656], 105: [0.1919, 0.5822, 1.1187, 0.3714, 1.0351, 1.9476],
        110: [0.0238, 0.1560, 0.4044, 0.0989, 0.4441, 1.0165], 115: [0.0017, 0.0327, 0.1240, 0.0209, 0.1714, 0.4942],
        120: [0.0001, 0.0054, 0.0325, 0.0035, 0.0598, 0.2249]}
T57 = {("cdo", 90): [3.2941, 4.9485, 6.6592], ("cdo", 100): [1.4173, 2.6150, 3.8906], ("cdo", 110): [0.4737, 1.1482, 1.8949],
       ("cuo", 90): [4.6670, 3.1827, 1.8356], ("cuo", 100): [2.8198, 1.6819, 0.7367]}


def _grid6(tab, fn):
    for k, row in tab.items():
        for j, e in enumerate(row):
            yield k, (0.1, 0.5)[j // 3] if True else None, R3[j % 3], e, fn


def test_tabela_5_1_outperformance():
    for X, row in T51.items():
        for j, e in enumerate(row):
            assert ok(ta.OutPerformance("c", 130, 100, X, (.25, .5)[j // 3], .07, .05, .03, .3, .4, R3[j % 3]), e)


def test_tabela_5_2_product():
    for v1, row in T52.items():
        for j, e in enumerate(row):
            assert ok(ta.ProductOption("c", 100, 105, 15000, (.1, .5)[j // 3], .07, .02, .05, v1, .3, R3[j % 3]), e)


def test_tabelas_5_3_e_5_4_exchange_europeia_e_americana():
    for v2, row in T53.items():
        for j, e in enumerate(row):
            assert ok(ta.EuropeanExchangeOption("c", 22, 20, 1, 1, (.1, .5)[j // 3], .1, .04, .06, .2, v2, R3[j % 3]), e)
    # americana: Bjerksund-Stensland (1993) com r' = r - b2, b' = b1 - b2 (o CD não tem a função)
    for v2, row in T54.items():
        for j, e in enumerate(row):
            rho = R3[j % 3]
            s = math.sqrt(.2**2 + v2**2 - 2 * rho * .2 * v2)
            assert ok(am.BSAmericanApprox("c", 22, 20, (.1, .5)[j // 3], .1 - .06, .04 - .06, s), e)


def test_tabela_5_6_spread_kirk():
    for (v1, v2), row in T56.items():
        for j, e in enumerate(row):
            assert ok(ta.SpreadApproximation("c", 122, 120, 1, 1, 3, (.1, .5)[j // 3], .1, 0, 0, v1, v2, R3[j % 3]), e)


def test_tabela_5_8_partial_two_asset_barrier():
    for (tf, rho), row in T58.items():
        for t1, e in zip((1e-10, .25, .5, .75, 1 - 1e-10), row):
            assert ok(tb.PartialTimeTwoAssetBarrier(tf, 100, 100, 100, 85, t1, 1, .1, .1, .1, .25, .3, rho), e)


def test_tabelas_5_11_5_12_5_13():
    for tf, row in T511.items():
        for j, e in enumerate(row):
            assert abs(round(ta.TwoAssetCashOrNothing(tf, 100, 100, 110, 90, 10, (.5, 1)[j // 3], .1, .05, .06, .2, .25, R3[j % 3]), 5) - e) <= 1.1e-5
    for (ot, X), row in T512.items():
        for rho, e in zip((-.75, -.5, -.25, 0, .25, .5, .75), row):
            assert ok(ta.BestOfTwoAssetsDigital(ot, 105, 100, X, 5, .5, .08, .06, .02, .3, .2, rho), e), (ot, X, rho)
    for X, row in T513.items():
        for j, e in enumerate(row):
            assert ok(ta.MinMaxTwoAverges("cmin", 100, 105, X, (.25, .5)[j // 3], .05, .05, .05, .3, .4, R3[j % 3]), e)


def test_exemplos():
    assert ok(ta.TwoAssetCorrelation("c", 52, 65, 50, 70, 0.5, 0.1, 0.1, 0.1, 0.2, 0.3, 0.75), 4.7073)
    assert ok(fx.ForEquOptInDomCur("c", 1.5, 100, 160, 0.5, 0.08, 0.05, 0.2, 0.12, 0.45), 8.3056)


# ---------------------------------------------- referência exata 2D
S1, S2, T, r, b1, b2, v1, v2 = 105.0, 95.0, 0.7, 0.06, 0.02, 0.04, 0.3, 0.22


@pytest.mark.parametrize("rho", [-0.6, 0.0, 0.7])
def test_payoffs_de_dois_ativos_contra_integral_2d(rho):
    d = math.exp(-r * T)
    E = lambda f: d * expect_2d(f, S1, S2, T, b1, b2, v1, v2, rho)
    X = 1.05
    assert ta.OutPerformance("c", S1, S2, X, T, r, b1, b2, v1, v2, rho) == pytest.approx(E(lambda a, b: np.maximum(a / b - X, 0)), rel=1e-6)
    assert ta.OutPerformance("p", S1, S2, X, T, r, b1, b2, v1, v2, rho) == pytest.approx(E(lambda a, b: np.maximum(X - a / b, 0)), rel=1e-6)
    for cp in "cp":
        sg = 1 if cp == "c" else -1
        assert ta.ProductOption(cp, S1, S2, 10000, T, r, b1, b2, v1, v2, rho) == pytest.approx(E(lambda a, b: np.maximum(sg * (a * b - 10000), 0)), rel=1e-6)
        assert ta.EuropeanExchangeOption(cp, S1, S2, 1.0, 1.1, T, r, b1, b2, v1, v2, rho) == pytest.approx(
            E(lambda a, b: np.maximum(sg * (a - 1.1 * b), 0)), rel=1e-6)
        # correlação: call paga S2 - X2 se S1 > X1 e S2 > X2; put paga X2 - S2 se S1 < X1 e S2 < X2
        ind = (lambda a, b: (a > 100) & (b > 97)) if cp == "c" else (lambda a, b: (a < 100) & (b < 97))
        assert ta.TwoAssetCorrelation(cp, S1, S2, 100, 97, T, b1, b2, r, v1, v2, rho) == pytest.approx(
            E(lambda a, b: sg * (b - 97) * ind(a, b)), rel=3e-4)  # payoff descontínuo: limite da quadratura
    for tf in ("cmax", "cmin", "pmax", "pmin"):
        ext = np.maximum if "max" in tf else np.minimum
        sg = 1 if tf[0] == "c" else -1
        assert ta.OptionsOnTheMaxMin(tf, S1, S2, 100, T, r, b1, b2, v1, v2, rho) == pytest.approx(
            E(lambda a, b: np.maximum(sg * (ext(a, b) - 100), 0)), rel=1e-6)
    # digitais de dois ativos: referência fechada com a CDF bivariada do scipy
    from scipy.stats import multivariate_normal as mvn

    P = lambda a, b, c: float(mvn(mean=[0, 0], cov=[[1, c], [c, 1]]).cdf([a, b]))
    K, X1, X2 = 10.0, 100.0, 98.0
    z1 = (math.log(S1 / X1) + (b1 - v1**2 / 2) * T) / (v1 * math.sqrt(T))
    z2 = (math.log(S2 / X2) + (b2 - v2**2 / 2) * T) / (v2 * math.sqrt(T))
    ex = {1: P(z1, z2, rho), 2: P(-z1, -z2, rho), 3: P(z1, -z2, -rho), 4: P(-z1, z2, -rho)}
    for tf, p in ex.items():
        assert ta.TwoAssetCashOrNothing(tf, S1, S2, X1, X2, K, T, r, b1, b2, v1, v2, rho) == pytest.approx(d * K * p, rel=1e-7)
    w1 = (math.log(S1 / 100) + (b1 - v1**2 / 2) * T) / (v1 * math.sqrt(T))
    w2 = (math.log(S2 / 100) + (b2 - v2**2 / 2) * T) / (v2 * math.sqrt(T))
    ex = {"bc": 1 - P(-w1, -w2, rho), "bp": 1 - P(w1, w2, rho), "wc": P(w1, w2, rho), "wp": P(-w1, -w2, rho)}
    for ot, p in ex.items():
        assert tac.BestOfTwoAssetsDigital(ot, S1, S2, 100, K, T, r, b1, b2, v1, v2, rho) == pytest.approx(d * K * p, rel=1e-7)
        if ot in ("bc", "wc"):
            assert ta.BestOfTwoAssetsDigital(ot, S1, S2, 100, K, T, r, b1, b2, v1, v2, rho) != pytest.approx(d * K * p, rel=1e-3)  # E14


def test_E14_tabela_5_12_viola_best_maior_que_worst():
    for X in (90, 100, 110):
        for rho, bc, wc in zip((-.75, -.5, -.25, 0, .25, .5, .75), T512[("bc", X)], T512[("wc", X)]):
            assert bc < wc  # impossível: P(max > X) >= P(min > X)
            assert tac.BestOfTwoAssetsDigital("bc", 105, 100, X, 5, .5, .08, .06, .02, .3, .2, rho) >= \
                tac.BestOfTwoAssetsDigital("wc", 105, 100, X, 5, .5, .08, .06, .02, .3, .2, rho)


@pytest.mark.parametrize("rho", [-0.5, 0.0, 0.5])
def test_spread_kirk_contra_integral(rho):
    # Kirk é aproximação: erro pequeno para X pequeno
    for X in (0.0, 3.0, 10.0):
        ref = math.exp(-r * T) * expect_2d(lambda a, b: np.maximum(a - b - X, 0), S1, S2, T, 0, 0, v1, v2, rho)
        got = ta.SpreadApproximation("c", S1, S2, 1, 1, X, T, r, 0, 0, v1, v2, rho)
        assert got == pytest.approx(ref, rel=2e-3 if X else 1e-8, abs=2e-3)


@pytest.mark.parametrize("rho", [-0.5, 0.5])
def test_min_max_de_duas_medias_geometricas(rho):
    # médias geométricas contínuas: log-normais com vol v/sqrt(3), carry (b - v^2/6)/2 e correlação rho
    ba, bb = (b1 - v1**2 / 6) / 2, (b2 - v2**2 / 6) / 2
    va, vb = v1 / math.sqrt(3), v2 / math.sqrt(3)
    for tf in ("cmin", "cmax", "pmin", "pmax"):
        ext = np.maximum if "max" in tf else np.minimum
        sg = 1 if tf[0] == "c" else -1
        ref = math.exp(-r * T) * expect_2d(lambda a, b: np.maximum(sg * (ext(a, b) - 100), 0), S1, S2, T, ba, bb, va, vb, rho)
        assert tac.MinMaxTwoAverges(tf, S1, S2, 100, T, r, b1, b2, v1, v2, rho) == pytest.approx(ref, rel=1e-6)
        assert ta.MinMaxTwoAverges(tf, S1, S2, 100, T, r, b1, b2, v1, v2, rho) != pytest.approx(ref, rel=1e-3)  # E13
        # com b1 = b2 = r o CD está certo (Tabela 5-13)
        refr = math.exp(-r * T) * expect_2d(lambda a, b: np.maximum(sg * (ext(a, b) - 100), 0), S1, S2, T, (r - v1**2 / 6) / 2,
                                            (r - v2**2 / 6) / 2, va, vb, rho)
        assert ta.MinMaxTwoAverges(tf, S1, S2, 100, T, r, r, r, v1, v2, rho) == pytest.approx(refr, rel=1e-6)


# --------------------------------------- barreiras de dois ativos (integral 1D exata)
def two_asset_barrier_ref(tf, S1_, S2_, X, H, T_, r_, b1_, b2_, v1_, v2_, rho, t1=None):
    """E[e^{-rT} payoff(S1_T) 1{S2 não toca H em [0, t1]}], condicionando em W2(t1)."""
    t1 = T_ if t1 is None else t1
    mu1, mu2 = b1_ - v1_**2 / 2, b2_ - v2_**2 / 2
    x0, h = math.log(S2_), math.log(H)
    s = v1_ * math.sqrt((1 - rho * rho) * t1 + (T_ - t1))
    up, cp = tf[1] == "u", tf[0]

    def f(w):
        xt = x0 + mu2 * t1 + v2_ * w
        if up:
            surv = 0.0 if xt >= h else 1 - math.exp(-2 * (h - x0) * (h - xt) / (v2_**2 * t1))
        else:
            surv = 0.0 if xt <= h else 1 - math.exp(-2 * (x0 - h) * (xt - h) / (v2_**2 * t1))
        F = math.exp(math.log(S1_) + mu1 * T_ + v1_ * rho * w + s * s / 2)
        d1 = (math.log(F / X) + s * s / 2) / s
        c = F * norm.cdf(d1) - X * norm.cdf(d1 - s) if cp == "c" else X * norm.cdf(s - d1) - F * norm.cdf(-d1)
        return surv * c * norm.pdf(w / math.sqrt(t1)) / math.sqrt(t1)

    wb = (h - x0 - mu2 * t1) / v2_
    return math.exp(-r_ * T_) * integrate.quad(f, -12 * math.sqrt(t1), 12 * math.sqrt(t1), points=[wb], limit=400,
                                               epsabs=1e-12, epsrel=1e-12)[0]


@pytest.mark.parametrize("tf,H", [("cdo", 92), ("cuo", 110), ("pdo", 90), ("puo", 112)])
@pytest.mark.parametrize("rho", [-0.6, 0.0, 0.6])
def test_two_asset_barrier_exata(tf, H, rho):
    args = (S1, S2, 100, H, T, r, b1, b2, v1, v2, rho)
    ref = two_asset_barrier_ref(tf, *args)
    assert tb.TwoAssetBarrier(tf, *args) == pytest.approx(ref, rel=1e-9, abs=1e-12)
    tin = tf[:2] + "i"
    assert tb.TwoAssetBarrier(tin, *args) == pytest.approx(bs(tf[0], S1, 100, T, r, b1, v1) - ref, rel=1e-9, abs=1e-12)


def test_E12_tabela_5_7_imprecisa():
    for (tf, X), row in T57.items():
        H = 95 if tf == "cdo" else 105
        for rho, e in zip(R3, row):
            got = tb.TwoAssetBarrier(tf, 100, 100, X, H, .5, .08, .08, .08, .2, .2, rho)
            assert got == pytest.approx(two_asset_barrier_ref(tf, 100, 100, X, H, .5, .08, .08, .08, .2, .2, rho), rel=1e-9)
            assert 0 <= got - e < 6e-3  # livro sempre abaixo, até 0,0054


@pytest.mark.parametrize("tf,H", [("cdo", 90), ("pdo", 88), ("cuo", 112), ("puo", 115)])
@pytest.mark.parametrize("t1", [0.2, 0.45])
def test_partial_time_two_asset_barrier_exata(tf, H, t1):
    args = (S1, S2, 100, H)
    ref = two_asset_barrier_ref(tf, *args, T, r, b1, b2, v1, v2, 0.4, t1=t1)
    assert tb.PartialTimeTwoAssetBarrier(tf, *args, t1, T, r, b1, b2, v1, v2, 0.4) == pytest.approx(ref, rel=1e-8, abs=1e-12)


# --------------------------------------------------------------- câmbio
@pytest.mark.parametrize("rho", [-0.4, 0.3])
def test_opcoes_ligadas_a_cambio(rho):
    # S: ação em moeda estrangeira (dividendo q), E: câmbio (domést./estrang.), r e rf
    E0, S, T_, r_, rf, q, vs, ve = 1.5, 100.0, 0.6, 0.08, 0.05, 0.04, 0.2, 0.12
    d = math.exp(-r_ * T_)
    # sob a medida doméstica: E com carry r - rf; S com carry rf - q - rho vs ve
    Ed = lambda f: d * expect_2d(f, S, E0, T_, rf - q - rho * vs * ve, r_ - rf, vs, ve, rho)
    for cp in "cp":
        sg = 1 if cp == "c" else -1
        # ação estrangeira com strike em moeda doméstica: max(E S - X, 0)
        assert fx.ForEquOptInDomCur(cp, E0, S, 160, T_, r_, q, vs, ve, rho) == pytest.approx(Ed(lambda s, e: np.maximum(sg * (e * s - 160), 0)), rel=1e-6)
        # quanto (câmbio fixo Ep): Ep max(S - X, 0)
        assert fx.Quanto(cp, 1.5, S, 105, T_, r_, rf, q, vs, ve, rho) == pytest.approx(Ed(lambda s, e: 1.5 * np.maximum(sg * (s - 105), 0)), rel=1e-6)
        # equity-linked FX: S max(E - X, 0)
        ref = d * expect_2d(lambda e, s: s * np.maximum(sg * (e - 1.52), 0), E0, S, T_, r_ - rf, rf - q - rho * vs * ve, ve, vs, rho)
        assert fx.EquityLinkedFXO(cp, E0, S, 1.52, T_, r_, rf, q, vs, ve, rho) == pytest.approx(ref, rel=1e-6)
