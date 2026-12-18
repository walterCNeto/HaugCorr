"""Cap. 4.19: opções binárias (Digitals.xls)."""
import math

import numpy as np
import pytest

import haug
from tests.helpers import expect_lognormal_quad, gbm_barrier_paths, hit_prob, mc_stats

dg = haug.load("Digitals")
br = haug.load("Barriers")

ETA_PHI = {1: (1, 0), 2: (-1, 0), 3: (1, 0), 4: (-1, 0), 5: (1, -1), 6: (-1, 1), 7: (1, -1), 8: (-1, 1), 9: (1, 1), 10: (-1, -1),
           11: (1, 1), 12: (-1, -1), 13: (1, 1), 14: (-1, 1), 15: (1, 1), 16: (-1, 1), 17: (1, -1), 18: (-1, -1), 19: (1, -1),
           20: (-1, -1), 21: (1, 1), 22: (-1, 1), 23: (1, 1), 24: (-1, 1), 25: (1, -1), 26: (-1, -1), 27: (1, -1), 28: (-1, -1)}

T422 = {1: (9.7264, 9.7264), 2: (11.6553, 11.6553), 3: (68.0848, 68.0848), 4: (11.6553, 11.6553), 5: (9.3604, 9.3604),
        6: (11.2223, 11.2223), 7: (64.8426, 64.8426), 8: (77.7017, 77.7017), 9: (4.9081, 4.9081), 10: (3.0461, 3.0461),
        11: (40.1574, 40.1574), 12: (17.2983, 17.2983), 13: (4.9289, 6.2150), 14: (5.3710, 7.4519), 15: (37.2782, 45.8530),
        16: (44.5294, 54.9262), 17: (4.4314, 3.1454), 18: (5.3297, 3.7704), 19: (27.5644, 18.9896), 20: (38.7533, 22.7755),
        21: (4.8758, 4.9081), 22: (0.0, 0.0407), 23: (39.9391, 40.1574), 24: (0.0, 0.2676), 25: (0.0323, 0.0), 26: (3.0461, 3.0054),
        27: (0.2183, 0.0), 28: (17.2983, 17.0306)}

T423 = {(80, 120): [9.8716, 8.9307, 6.3272, 1.9094], (85, 115): [9.7961, 7.2300, 3.7100, 0.4271],
        (90, 110): [8.9054, 3.6752, 0.7960, 0.0059], (95, 105): [3.6323, 0.0911, 0.0002, 0.0000]}
T424 = {(80, 120): [0.0000, 0.2402, 1.4076, 3.8160], (85, 115): [0.0075, 0.9910, 2.8098, 4.6612],
        (90, 110): [0.2656, 2.7954, 4.4024, 4.9266]}


def bb(t, S, X, H, K, T, r, b, v):
    eta, phi = ETA_PHI[t]
    return dg.BinaryBarrier(t, S, X, H, K, T, r, b, v, eta, phi)


def ok(g, e, tol=1.01e-4):
    return abs(round(g, 4) - e) <= tol


def test_tabela_4_22_binary_barrier():
    for t, vals in T422.items():
        S = 105 if t % 2 else 95
        K = 100 if t in (3, 4) else 15
        for X, e in zip((102, 98), vals):
            if t in (3, 4):
                continue  # ver test_E11
            assert ok(bb(t, S, X, 100, K, 0.5, 0.1, 0.1, 0.2), e), (t, X)


def test_E11_tabela_4_22_tipos_3_e_4():
    # asset-(at-hit)-or-nothing com K = H paga H no toque = (H/K) x cash-(at-hit) com K = 15
    for t, cash in ((3, 1), (4, 2)):
        S = 105 if t % 2 else 95
        got = bb(t, S, 102, 100, 100, 0.5, 0.1, 0.1, 0.2)
        assert got == pytest.approx(bb(cash, S, 102, 100, 15, 0.5, 0.1, 0.1, 0.2) * 100 / 15, rel=1e-12)
        assert not ok(got, T422[t][0])  # impresso: 68,0848 e 11,6553 (o (4) repete o (2))


def test_tabelas_4_20_4_23_4_24():
    ik = {(50, 150): [2.9175, 4.8136, 5.9864, 5.1564, 5.1455, 3.4284], (60, 140): [2.9173, 4.6265, 5.0077, 4.6500, 3.5477, 2.0222],
          (70, 130): [2.9055, 3.9425, 3.3685, 3.5014, 1.8739, 0.8131], (80, 120): [2.6495, 2.2807, 1.3757, 1.6735, 0.4754, 0.0778],
          (90, 110): [1.0053, 0.2882, 0.0457, 0.1150, 0.0009, 0.0000]}
    for (L, U), row in ik.items():
        for k, e in enumerate(row):
            assert ok(br.DoubleBarrier("co", 100, 100, L, U, (.25, 1)[k // 3], .1, 0, (.15, .25, .35)[k % 3], 0, 0), e)
    for (L, U), row in T423.items():
        for v, e in zip((.1, .2, .3, .5), row):
            assert ok(dg.DoubleBarrierBinary("o", 100, L, U, 10, 0.25, 0.05, 0.03, v), e)
    for (L, U), row in T424.items():
        for v, e in zip((.1, .2, .3, .5), row):
            assert ok(dg.DoubleBarrierBinaryAsymmetric(1, 100, L, U, 10, 0.25, 0.05, 0.03, v), e)


EXEMPLOS = [(174, "gap call", lambda: dg.GapOption("c", 50, 50, 57, 0.5, 0.09, 0.09, 0.2), -0.0053),
            (175, "cash-or-nothing put", lambda: dg.CashOrNothing("p", 100, 80, 10, 0.75, 0.06, 0, 0.35), 2.6710),
            (175, "asset-or-nothing put", lambda: dg.AssetOrNothing("p", 70, 65, 0.5, 0.07, 0.02, 0.27), 20.2069),
            (176, "supershare", lambda: dg.SuperShare(100, 90, 110, 0.25, 0.1, 0, 0.2), 0.7389)]


@pytest.mark.parametrize("pag,desc,fn,e", EXEMPLOS, ids=[x[1] for x in EXEMPLOS])
def test_exemplos(pag, desc, fn, e):
    assert ok(fn(), e)


def test_binarias_simples_contra_integral():
    S, T, r, b, v = 100, 0.8, 0.06, 0.02, 0.3
    d = math.exp(-r * T)
    for cp in "cp":
        ind = (lambda s, X: s > X) if cp == "c" else (lambda s, X: s < X)
        assert dg.CashOrNothing(cp, S, 95, 7, T, r, b, v) == pytest.approx(d * expect_lognormal_quad(lambda s: 7.0 * ind(s, 95), S, T, b, v, [95]), rel=1e-9)
        assert dg.AssetOrNothing(cp, S, 95, T, r, b, v) == pytest.approx(d * expect_lognormal_quad(lambda s: s * ind(s, 95), S, T, b, v, [95]), rel=1e-9)
        pay = (lambda s: (s - 110) * (s > 95)) if cp == "c" else (lambda s: (110 - s) * (s < 95))
        assert dg.GapOption(cp, S, 95, 110, T, r, b, v) == pytest.approx(d * expect_lognormal_quad(pay, S, T, b, v, [95]), rel=1e-9)
    ss = d * expect_lognormal_quad(lambda s: s / 90 * (90 <= s < 115), S, T, b, v, [90, 115])
    assert dg.SuperShare(S, 90, 115, T, r, b, v) == pytest.approx(ss, rel=1e-9)


# --------------------------------------------------------- Monte Carlo
S0, T0, r0, b0, v0, H0, NS, NP = 100.0, 0.6, 0.07, 0.03, 0.25, None, 300, 200_000


@pytest.fixture(scope="module")
def caminhos():
    return gbm_barrier_paths(1.0, T0, b0, v0, NS, NP, seed=13)  # S = 1; escala depois


def _hits(grid, x, S, H, up):
    dt = grid[1] - grid[0]
    xs = x + math.log(S)
    h = math.log(H)
    surv = np.ones(x.shape[0])
    hit_val = np.zeros(x.shape[0])  # E[e^{-r tau} 1{tau <= T}] condicional à grade
    for k in range(len(grid) - 1):
        p = hit_prob(xs[:, k], xs[:, k + 1], h, h, v0, dt, up)
        hit_val += surv * p * math.exp(-r0 * (grid[k] + dt / 2))
        surv *= 1 - p
    return np.exp(xs[:, -1]), surv, hit_val


@pytest.mark.parametrize("t", list(range(1, 29)))
def test_binary_barrier_mc(caminhos, t):
    grid, x = caminhos
    down = t % 2 == 1
    H = 95.0 if down else 105.0
    S, X, K = 100.0, (98.0 if t % 4 in (1, 2) else 103.0), 12.0
    if t in (3, 4):
        K = H
    ST, surv, hitv = _hits(grid, x, S, H, up=not down)
    disc = math.exp(-r0 * T0)
    cash = t in (5, 6, 9, 10, 13, 14, 17, 18, 21, 22, 25, 26)
    pay_amt = K if cash else ST
    cond = np.ones_like(ST, dtype=bool)
    if 13 <= t <= 16 or 21 <= t <= 24:
        cond = ST > X
    elif 17 <= t <= 20 or 25 <= t <= 28:
        cond = ST < X
    if t <= 4:
        pay = K * hitv
    elif t <= 8 or 13 <= t <= 20:  # knock-in, pago no vencimento
        pay = disc * pay_amt * cond * (1 - surv)
    else:  # knock-out, pago no vencimento
        pay = disc * pay_amt * cond * surv
    m, se = mc_stats(pay)
    got = bb(t, S, X, H, K, T0, r0, b0, v0)
    assert abs(got - m) < 4.5 * se + 2e-3 * max(1, abs(m)) * (t <= 4), f"tipo {t}: {got:.5f} vs MC {m:.5f} ± {se:.5f}"


@pytest.mark.parametrize("L,U", [(85, 115), (90, 112)])
def test_double_barrier_binary_mc(caminhos, L, U):
    grid, x = caminhos
    S, K = 100.0, 10.0
    ST, s_up, hit_up = _hits(grid, x, S, U, True)
    _, s_dn, hit_dn = _hits(grid, x, S, L, False)
    m, se = mc_stats(math.exp(-r0 * T0) * K * s_up * s_dn)
    assert abs(dg.DoubleBarrierBinary("o", S, L, U, K, T0, r0, b0, v0) - m) < 4.5 * se
    m, se = mc_stats(math.exp(-r0 * T0) * K * (1 - s_up * s_dn))
    assert abs(dg.DoubleBarrierBinary("i", S, L, U, K, T0, r0, b0, v0) - m) < 4.5 * se


@pytest.mark.parametrize("tipo", [1, 2])
def test_double_barrier_binary_assimetrica_mc(caminhos, tipo):
    # tipo 1: paga no toque da barreira inferior, desativa na superior (tipo 2: o inverso)
    grid, x = caminhos
    S, L, U, K = 100.0, 88.0, 113.0, 10.0
    dt = grid[1] - grid[0]
    xs = x + math.log(S)
    surv = np.ones(x.shape[0])
    val = np.zeros(x.shape[0])
    for k in range(len(grid) - 1):
        pu = hit_prob(xs[:, k], xs[:, k + 1], math.log(U), math.log(U), v0, dt, True)
        pd = hit_prob(xs[:, k], xs[:, k + 1], math.log(L), math.log(L), v0, dt, False)
        pay_p = pd if tipo == 1 else pu
        val += surv * pay_p * math.exp(-r0 * (grid[k] + dt / 2))
        surv *= (1 - pu) * (1 - pd)
    m, se = mc_stats(K * val)
    assert abs(dg.DoubleBarrierBinaryAsymmetric(tipo, S, L, U, K, T0, r0, b0, v0) - m) < 4.5 * se + 2e-3 * m
