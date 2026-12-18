"""Cap. 4.17-4.18: barreiras (Barriers.xls)."""
import math

import numpy as np
import pytest

import haug
from tests.helpers import bs, gbm_barrier_paths, hit_prob, mc_stats

br, brc = haug.load("Barriers"), haug.load("Barriers", corrigido=True)

# Tabela 4-13 (p. 154): S=100, K=3, T=0,5, r=0,08, b=0,04 -> (sigma 0,25, sigma 0,30)
T413 = {
    ("cdo", 90, 95): (9.0246, 8.8334), ("cdo", 100, 95): (6.7924, 7.0285), ("cdo", 110, 95): (4.8759, 5.4137),
    ("cdo", 90, 100): (3.0, 3.0), ("cdo", 100, 100): (3.0, 3.0), ("cdo", 110, 100): (3.0, 3.0),
    ("cuo", 90, 105): (2.6789, 2.6341), ("cuo", 100, 105): (2.3580, 2.4389), ("cuo", 110, 105): (2.3453, 2.4315),
    ("cdi", 90, 95): (7.7627, 9.0093), ("cdi", 100, 95): (4.0109, 5.1370), ("cdi", 110, 95): (2.0576, 2.8517),
    ("cdi", 90, 100): (13.8333, 14.8816), ("cdi", 100, 100): (7.8494, 9.2045), ("cdi", 110, 100): (3.9795, 5.3043),
    ("cui", 90, 105): (14.1112, 15.2098), ("cui", 100, 105): (8.4482, 9.7278), ("cui", 110, 105): (4.5910, 5.8350),
    ("pdo", 90, 95): (2.2798, 2.4170), ("pdo", 100, 95): (2.2947, 2.4258), ("pdo", 110, 95): (2.6252, 2.6246),
    ("pdo", 90, 100): (3.0, 3.0), ("pdo", 100, 100): (3.0, 3.0), ("pdo", 110, 100): (3.0, 3.0),
    ("puo", 90, 105): (3.7760, 4.2293), ("puo", 100, 105): (5.4932, 5.8032), ("puo", 110, 105): (7.5187, 7.5649),
    ("pdi", 90, 95): (2.9586, 3.8769), ("pdi", 100, 95): (6.5677, 7.7989), ("pdi", 110, 95): (11.9752, 13.3078),
    ("pdi", 90, 100): (2.2845, 3.3328), ("pdi", 100, 100): (5.9085, 7.2636), ("pdi", 110, 100): (11.6465, 12.9713),
    ("pui", 90, 105): (1.4653, 2.0658), ("pui", 100, 105): (3.3721, 4.4226), ("pui", 110, 105): (7.0846, 8.3686)}

T414 = {95: [2.1023, 4.1636, 5.8274, 7.2314], 99: [4.8961, 7.3529, 9.1900, 10.6908], 100: [5.8488, 8.3314, 10.1777, 11.6823]}

T415 = {  # (L, U, d1, d2) -> T=0,25 (s .15 .25 .35), T=0,5 (s .15 .25 .35)
    (50, 150, 0, 0): [4.3515, 6.1644, 7.0373, 6.9853, 7.9336, 6.5088], (60, 140, 0, 0): [4.3505, 5.8500, 5.7726, 6.8082, 6.3383, 4.3841],
    (70, 130, 0, 0): [4.3139, 4.8293, 3.7765, 5.9697, 4.0004, 2.2563], (80, 120, 0, 0): [3.7516, 2.6387, 1.4903, 3.5805, 1.5098, 0.5635],
    (90, 110, 0, 0): [1.2055, 0.3098, 0.0477, 0.5537, 0.0441, 0.0011],
    (50, 150, -.1, .1): [4.3514, 6.0997, 6.6987, 6.8974, 6.9821, 5.2107], (60, 140, -.1, .1): [4.3478, 5.6351, 5.2463, 6.4094, 5.0199, 3.1503],
    (70, 130, -.1, .1): [4.2558, 4.3291, 3.1540, 4.8182, 2.6259, 1.3424], (80, 120, -.1, .1): [3.2953, 1.9868, 1.0351, 1.9245, 0.6455, 0.1817],
    (90, 110, -.1, .1): [0.5887, 0.1016, 0.0085, 0.0398, 0.0002, 0.0000],
    (50, 150, .1, -.1): [4.3515, 6.2040, 7.3151, 7.0086, 8.6080, 7.7218], (60, 140, .1, -.1): [4.3512, 5.9998, 6.2395, 6.9572, 7.4267, 5.6620],
    (70, 130, .1, -.1): [4.3382, 5.2358, 4.3859, 6.6058, 5.3761, 3.3446], (80, 120, .1, -.1): [4.0428, 3.2872, 2.0048, 5.0718, 2.6591, 1.1871],
    (90, 110, .1, -.1): [1.9229, 0.6451, 0.1441, 1.7079, 0.3038, 0.0255]}

T416 = {(95, 90): [0.0393, 6.2747, 10.3345, 13.4342, 17.1612], (95, 110): [0.0000, 3.7352, 5.8712, 7.1270, 7.5763],
        (105, 90): [9.8751, 15.6324, 19.2896, 22.0753, 25.4213], (105, 110): [6.2303, 9.6812, 11.6055, 12.7342, 13.1376]}

T417 = {(.15, 110): [17.5212, 9.6529, 4.2419, 1.7112, 0.2388], (.15, 120): [17.5212, 16.0504, 11.0593, 6.4404, 2.1866],
        (.15, 130): [17.5212, 17.0597, 14.9975, 11.1547, 5.5255], (.3, 110): [30.1874, 7.4146, 2.7025, 0.8896, 0.0357],
        (.3, 120): [30.1874, 16.4987, 7.5509, 3.1682, 0.4259], (.3, 130): [30.1874, 23.1605, 13.1118, 6.6034, 1.5180]}

T418 = {95: [3.8075, 4.5263, 4.7297, 5.4187, 5.3614, 5.2300], 90: [4.0175, 5.5615, 6.2595, 6.0758, 6.9776, 7.2046],
        85: [4.0529, 6.0394, 7.2496, 6.2641, 7.9662, 8.7092], 80: [4.0648, 6.2594, 7.8567, 6.3336, 8.5432, 9.8118],
        75: [4.0708, 6.3740, 8.2253, 6.3685, 8.8822, 10.5964], 70: [4.0744, 6.4429, 8.4578, 6.3894, 9.0931, 11.1476],
        65: [4.0768, 6.4889, 8.6142, 6.4034, 9.2343, 11.5384], 60: [4.0785, 6.5217, 8.7260, 6.4133, 9.3353, 11.8228],
        55: [4.0798, 6.5463, 8.8099, 6.4208, 9.4110, 12.0369], 50: [4.0808, 6.5654, 8.8751, 6.4266, 9.4698, 12.2036]}

TT = [1e-12, 0.25, 0.5, 0.75, 1 - 1e-12]  # t1 = 0 e t1 = T dividem por zero no código; o livro tabula os limites


def ok(g, e, tol=1.01e-4):
    return abs(round(g, 4) - e) <= tol


def test_tabela_4_13_standard_barrier():
    for (tf, X, H), vals in T413.items():
        for v, e in zip((0.25, 0.3), vals):
            assert ok(brc.StandardBarrier(tf, 100, X, H, 3, 0.5, 0.08, 0.04, v), e), (tf, X, H, v)
            if X != H:
                assert ok(br.StandardBarrier(tf, 100, X, H, 3, 0.5, 0.08, 0.04, v), e)


def test_O7_standard_barrier_com_X_igual_a_H_devolve_vazio():
    assert br.StandardBarrier("cdi", 100, 100, 100, 3, 0.5, 0.08, 0.04, 0.25) is None  # vazio (0 no Excel)
    assert ok(brc.StandardBarrier("cdi", 100, 100, 100, 3, 0.5, 0.08, 0.04, 0.25), 7.8494)


def test_tabela_4_14_knock_in_americana_por_simetria():
    # eq. (4.53): c_di(S, X, H) = (S/H)^{1 - 2b/sigma^2} c_amer(H^2/S, X), H < X
    S, X, r, b, v = 100.5, 100, 0.1, 0.02, 0.3
    for H, row in T414.items():
        for T, e in zip((0.25, 0.5, 0.75, 1), row):
            got = (S / H) ** (1 - 2 * b / v**2) * br.BSAmericanApprox2002("c", H * H / S, X, T, r, b, v)
            assert ok(got, e), (H, T, got)


def test_tabela_4_15_double_barrier():
    # diferenças de até 2e-4 em sigma = 15% (série truncada/arredondamento); o resto na 4ª casa
    for (L, U, d1, d2), row in T415.items():
        for k, e in enumerate(row):
            T, v = (0.25, 0.5)[k // 3], (0.15, 0.25, 0.35)[k % 3]
            assert ok(br.DoubleBarrier("co", 100, 100, L, U, T, 0.1, 0.1, v, d1, d2), e, 2.6e-4), (L, U, d1, d2, T, v)


def test_tabela_4_16_partial_time_B1():
    for (S, X), row in T416.items():
        for t1, e in zip(TT, row):
            assert ok(br.PartialTimeBarrier("coB1", S, X, 100, t1, 1, 0.1, 0.1, 0.25), e), (S, X, t1)


def test_tabela_4_17_look_barrier_e_bivariada_de_Drezner():
    import importlib.util

    from haug.vba import Barriers

    spec = importlib.util.spec_from_file_location("b_cbnd3", Barriers.__file__)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.CBND = m.CBND3
    for (v, H), row in T417.items():
        for t1, e in zip(TT, row):
            assert ok(br.LookBarrier("cuo", 100, 100, H, t1, 1, 0.1, 0.1, v), e, 2.6e-4)  # Genz: até 2e-4 acima
            assert ok(m.LookBarrier("cuo", 100, 100, H, t1, 1, 0.1, 0.1, v), e, 1.01e-4)  # Drezner-78 reproduz o livro


def test_tabela_4_18_soft_barrier():
    from haug._vba import VBAError

    for L, row in T418.items():
        for k, e in enumerate(row):
            T, v = (0.5, 1)[k // 3], (0.1, 0.2, 0.3)[k % 3]
            assert ok(brc.SoftBarrier("cdo", 100, 100, L, 95, T, 0.1, 0.05, v), e, 2.1e-4), (L, T, v)
    with pytest.raises((VBAError, ZeroDivisionError)):  # O8
        br.SoftBarrier("cdo", 100, 100, 95, 95, 0.5, 0.1, 0.05, 0.1)


def test_tabela_4_19_coluna_reiner_rubinstein():
    exp = {(50, .1): 2.6828, (50, .3): 8.0350, (80, .1): 2.6828, (80, .3): 7.9065, (90, .1): 2.6801, (90, .3): 6.3385,
           (95, .1): 2.4626, (95, .3): 3.9523}
    for (L, v), e in exp.items():
        assert ok(br.StandardBarrier("cdo", 100, 100, L, 0, 0.5, 0.1, 0, v), e)


@pytest.mark.parametrize("H,X", [(95, 90), (95, 105), (108, 100), (108, 112)])
def test_paridade_in_out(H, X):
    S, T, r, b, v = 100, 0.7, 0.06, 0.02, 0.3
    d = "d" if H < S else "u"
    for cp in "cp":
        tin, tout = brc.StandardBarrier(cp + d + "i", S, X, H, 0, T, r, b, v), brc.StandardBarrier(cp + d + "o", S, X, H, 0, T, r, b, v)
        assert tin + tout == pytest.approx(bs(cp, S, X, T, r, b, v), rel=1e-10)
        sin, sout = brc.SoftBarrier(cp + d + "i", S, X, H - 5 if d == "d" else H, H if d == "d" else H + 5, T, r, b, v), None
        del sin, sout
    for cp in "cp":
        ci = br.DoubleBarrier(cp + "i", S, X, 80, 125, T, r, b, v, 0, 0)
        co = br.DoubleBarrier(cp + "o", S, X, 80, 125, T, r, b, v, 0, 0)
        assert ci + co == pytest.approx(bs(cp, S, X, T, r, b, v), rel=1e-10)


# ----------------------------------------------------------- Monte Carlo
S0, T0, r0, b0, v0 = 100.0, 0.75, 0.06, 0.02, 0.28
NP, NS = 200_000, 300


@pytest.fixture(scope="module")
def caminhos():
    grid, x = gbm_barrier_paths(S0, T0, b0, v0, NS, NP, seed=3)
    return grid, x, np.random.default_rng(99).random((NP, NS))


def _sobrevive(grid, x, U, up, h0, h1=None, lo=0, hi=None):
    """Prob. (por trajetória, condicional à grade) de não tocar a fronteira entre os passos lo..hi."""
    hi = len(grid) - 1 if hi is None else hi
    dt = grid[1] - grid[0]
    h1 = h0 if h1 is None else h1
    hb = lambda t: math.log(h0) + (math.log(h1) - math.log(h0)) * t / T0
    surv = np.ones(x.shape[0])
    for k in range(lo, hi):
        p = hit_prob(x[:, k], x[:, k + 1], hb(grid[k]), hb(grid[k + 1]), v0, dt, up)
        surv *= 1 - p
    return surv


def check(got, payoff, mult=4.5):
    m, se = mc_stats(payoff)
    assert abs(got - m) < mult * se + 2e-4, f"{got:.5f} vs MC {m:.5f} ± {se:.5f}"


@pytest.mark.parametrize("tf,X,H", [("cdo", 95, 90), ("cdo", 100, 92), ("cuo", 100, 120), ("puo", 105, 112),
                                    ("pdo", 100, 88), ("cdi", 100, 90), ("pui", 95, 110), ("cui", 110, 115)])
def test_standard_barrier_mc_com_rebate(caminhos, tf, X, H):
    grid, x, _ = caminhos
    K = 2.5
    up = tf[1] == "u"
    surv = _sobrevive(grid, x, None, up, H)
    ST = np.exp(x[:, -1])
    vanilla = np.maximum(ST - X, 0) if tf[0] == "c" else np.maximum(X - ST, 0)
    disc = math.exp(-r0 * T0)
    if tf[2] == "o":
        # rebate do "out" pago no toque: E[e^{-r tau}] calculado pela própria fórmula (f6) — aqui sem rebate
        pay = disc * vanilla * surv
        check(br.StandardBarrier(tf, S0, X, H, 0, T0, r0, b0, v0), pay)
    else:
        pay = disc * (vanilla * (1 - surv) + K * surv)  # rebate do "in" pago no vencimento se nunca tocar
        check(br.StandardBarrier(tf, S0, X, H, K, T0, r0, b0, v0), pay)


@pytest.mark.parametrize("d1,d2", [(0, 0), (-0.1, 0.1), (0.15, -0.05)])
@pytest.mark.parametrize("cp", ["c", "p"])
def test_double_barrier_mc(caminhos, d1, d2, cp):
    grid, x, _ = caminhos
    L, U, X = 80, 125, 100
    surv = _sobrevive(grid, x, None, True, U, U * math.exp(d1 * T0)) * _sobrevive(grid, x, None, False, L, L * math.exp(d2 * T0))
    ST = np.exp(x[:, -1])
    van = np.maximum(ST - X, 0) if cp == "c" else np.maximum(X - ST, 0)
    check(br.DoubleBarrier(cp + "o", S0, X, L, U, T0, r0, b0, v0, d1, d2), math.exp(-r0 * T0) * van * surv)


@pytest.mark.parametrize("tf,X,H,t1", [("cdoA", 100, 90, 0.25), ("cuoA", 100, 115, 0.5), ("pdoA", 100, 90, 0.5), ("puoA", 95, 112, 0.25),
                                       ("coB1", 100, 92, 0.25), ("coB1", 100, 112, 0.5), ("poB1", 100, 90, 0.25), ("poB1", 95, 110, 0.5),
                                       ("cdoB2", 100, 90, 0.25), ("cuoB2", 95, 120, 0.5), ("pdoB2", 110, 88, 0.25), ("puoB2", 100, 115, 0.5)])
def test_partial_time_barrier_mc(caminhos, tf, X, H, t1):
    grid, x, _ = caminhos
    k1 = int(round(t1 / T0 * NS))
    ST = np.exp(x[:, -1])
    van = np.maximum(ST - X, 0) if tf[0] == "c" else np.maximum(X - ST, 0)
    if tf.endswith("A"):
        surv = _sobrevive(grid, x, None, tf[1] == "u", H, hi=k1)
    elif tf.endswith("B1"):
        # toque em [t1, T] por qualquer lado: fora se o preço em t1 já está do outro lado e cruza de volta, ou cruza
        St1 = x[:, k1]
        up = St1 < math.log(H)
        surv = np.where(up, _sobrevive(grid, x, None, True, H, lo=k1), _sobrevive(grid, x, None, False, H, lo=k1))
    else:  # B2: fora se estiver além da barreira em t1 ou tocá-la depois
        up = tf[1] == "u"
        St1 = x[:, k1]
        alem = (St1 >= math.log(H)) if up else (St1 <= math.log(H))
        surv = np.where(alem, 0.0, _sobrevive(grid, x, None, up, H, lo=k1))
    check(br.PartialTimeBarrier(tf, S0, X, H, t1, T0, r0, b0, v0), math.exp(-r0 * T0) * van * surv)


@pytest.mark.parametrize("tf,X,H,t1", [("cuo", 100, 120, 0.25), ("cuo", 105, 115, 0.5), ("pdo", 100, 85, 0.25), ("pdo", 95, 90, 0.5)])
def test_look_barrier_mc(caminhos, tf, X, H, t1):
    # barreira monitorada em [0, t1]; se sobreviver, lookback de strike fixo em [t1, T]
    grid, x, u = caminhos
    k1 = int(round(t1 / T0 * NS))
    up = tf[1] == "u"
    surv = _sobrevive(grid, x, None, up, H, hi=k1)
    dt = grid[1] - grid[0]
    d = x[:, k1 + 1:] - x[:, k1:-1]
    if up:
        ext = (x[:, k1:-1] + x[:, k1 + 1:] + np.sqrt(d * d - 2 * v0 * v0 * dt * np.log(u[:, k1:]))) / 2
        M = np.exp(ext.max(axis=1))
        pay = np.maximum(M - X, 0)
    else:
        ext = (x[:, k1:-1] + x[:, k1 + 1:] - np.sqrt(d * d - 2 * v0 * v0 * dt * np.log(u[:, k1:]))) / 2
        m = np.exp(ext.min(axis=1))
        pay = np.maximum(X - m, 0)
    check(br.LookBarrier(tf, S0, X, H, t1, T0, r0, b0, v0), math.exp(-r0 * T0) * pay * surv)


@pytest.mark.parametrize("tf,L,U", [("cdo", 80, 95), ("cdi", 85, 92), ("puo", 105, 120), ("pui", 108, 115)])
def test_soft_barrier_mc(caminhos, tf, L, U):
    grid, x, u = caminhos
    dt = grid[1] - grid[0]
    d = x[:, 1:] - x[:, :-1]
    X = 100
    ST = np.exp(x[:, -1])
    van = np.maximum(ST - X, 0) if tf[0] == "c" else np.maximum(X - ST, 0)
    if tf[1] == "d":
        m = np.exp(((x[:, :-1] + x[:, 1:] - np.sqrt(d * d - 2 * v0 * v0 * dt * np.log(u))) / 2).min(axis=1))
        frac_fora = np.clip((U - m) / (U - L), 0, 1)
    else:
        M = np.exp(((x[:, :-1] + x[:, 1:] + np.sqrt(d * d - 2 * v0 * v0 * dt * np.log(u))) / 2).max(axis=1))
        frac_fora = np.clip((M - L) / (U - L), 0, 1)
    peso = 1 - frac_fora if tf[2] == "o" else frac_fora
    check(br.SoftBarrier(tf, S0, X, L, U, T0, r0, b0, v0), math.exp(-r0 * T0) * van * peso)


def test_barreira_discreta_broadie_glasserman_kou():
    # monitoramento diário: barreira ajustada H e^{-0,5826 sigma sqrt(dt)} (H < S) aproxima o MC discreto
    S, X, H, T, r, b, v, n = 100, 100, 95, 0.5, 0.06, 0.02, 0.3, 126
    dt = T / n
    Hd = br.DiscreteAdjustedBarrier(S, H, v, dt)
    assert Hd == pytest.approx(H * math.exp(-0.5826 * v * math.sqrt(dt)), rel=1e-4)
    rng = np.random.default_rng(4)
    Z = rng.standard_normal((200_000, n))
    x = math.log(S) + np.cumsum((b - v * v / 2) * dt + v * math.sqrt(dt) * Z, axis=1)
    alive = (x > math.log(H)).all(axis=1)
    pay = math.exp(-r * T) * np.maximum(np.exp(x[:, -1]) - X, 0) * alive
    m, se = mc_stats(pay)
    assert abs(br.StandardBarrier("cdo", S, X, Hd, 0, T, r, b, v) - m) < 4 * se + 0.01
