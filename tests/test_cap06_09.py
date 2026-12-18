"""Caps. 6-9: alternativas ao BSM, árvores, diferenças finitas, Monte Carlo e dividendos discretos."""
import math

import numpy as np
import pytest
from scipy.stats import ncx2, norm

import haug
from tests.helpers import bs, mc_stats
from tests.ref_american import american

svc = haug.load("StocasticVol", corrigido=True)
jd, sv, sk, ba = haug.load("JumpDiffusion"), haug.load("StocasticVol"), haug.load("SkewnessKurtosis"), haug.load("BSMAdjustments")
pt, fd, mc, dd = haug.load("PlainTrees"), haug.load("FiniteDifference"), haug.load("MonteCarlo"), haug.load("DiscreteDividend")
td, it, at = haug.load("ThreeDBinomialTrees"), haug.load("ImpliedTrinomial"), haug.load("AmericanAsianTree")
pv, ta, br, mt = haug.load("PlainVanilla"), haug.load("TwoAssets"), haug.load("Barriers"), haug.load("MultiTime")


# ------------------------------------------------------------- cap. 6
@pytest.mark.parametrize("cp", ["c", "p"])
def test_merton_jump_diffusion_mc(cp):
    S, X, T, r, v, lam, gam = 100, 95, 0.5, 0.06, 0.3, 2.0, 0.4
    delta = math.sqrt(gam * v * v / lam)
    z = math.sqrt(v * v - lam * delta * delta)
    rng = np.random.default_rng(1)
    n = 1_000_000
    N = rng.poisson(lam * T, n)
    J = rng.standard_normal(n) * delta * np.sqrt(N) - N * delta * delta / 2  # soma de N log-saltos N(-d^2/2, d^2)
    ST = S * np.exp((r - z * z / 2) * T + z * math.sqrt(T) * rng.standard_normal(n) + J)
    pay = np.maximum(ST - X, 0) if cp == "c" else np.maximum(X - ST, 0)
    m, se = mc_stats(math.exp(-r * T) * pay)
    assert abs(jd.JumpDiffusionMerton(cp, S, X, T, r, v, lam, gam) - m) < 4 * se
    assert jd.JumpDiffusionMerton(cp, S, X, T, r, v, 1e-8, 1e-12) == pytest.approx(bs(cp, S, X, T, r, r, v), rel=1e-6)


@pytest.mark.parametrize("beta", [0.5, 0.8])
@pytest.mark.parametrize("X", [80, 100, 120])
def test_cev_hagan_contra_schroder_exato(beta, X):
    # dF = sigma F^beta dW; a função do CD é a aproximação de Hagan-Woodward
    F, T, r = 100.0, 1.0, 0.05
    sig = 0.25 * F ** (1 - beta)
    k = 1 - beta
    a, bb, c = X ** (2 * k) / (k * k * sig * sig * T), 1 / k, F ** (2 * k) / (k * k * sig * sig * T)
    exato = math.exp(-r * T) * (F * (1 - ncx2.cdf(a, bb + 2, c)) - X * ncx2.cdf(c, bb, a))
    assert ba.CEVmodel("c", F, X, T, r, sig, beta) == pytest.approx(exato, rel=2e-3)


def _hagan_lognormal_vol(F, X, T, alpha, beta, nu, rho):
    if abs(F - X) < 1e-12:
        return alpha / F ** (1 - beta) * (1 + ((1 - beta) ** 2 / 24 * alpha**2 / F ** (2 - 2 * beta) + rho * beta * nu * alpha / (4 * F ** (1 - beta))
                                             + (2 - 3 * rho**2) / 24 * nu**2) * T)
    fx = (F * X) ** ((1 - beta) / 2)
    lfx = math.log(F / X)
    z = nu / alpha * fx * lfx
    xz = math.log((math.sqrt(1 - 2 * rho * z + z * z) + z - rho) / (1 - rho))
    den = fx * (1 + (1 - beta) ** 2 / 24 * lfx**2 + (1 - beta) ** 4 / 1920 * lfx**4)
    return alpha / den * z / xz * (1 + ((1 - beta) ** 2 / 24 * alpha**2 / fx**2 + rho * beta * nu * alpha / (4 * fx) + (2 - 3 * rho**2) / 24 * nu**2) * T)


@pytest.mark.parametrize("beta,rho", [(0.5, -0.3), (1.0, 0.2), (0.0, -0.5)])
def test_sabr_contra_hagan(beta, rho):
    F, T, atm, nu = 100.0, 1.5, 0.22, 0.5
    if beta == 1.0:
        with pytest.raises(ZeroDivisionError):  # O9
            sv.FindAlpha(F, F, T, atm, beta, nu, rho)
    sv_ = svc
    alpha = sv_.FindAlpha(F, F, T, atm, beta, nu, rho)
    assert _hagan_lognormal_vol(F, F, T, alpha, beta, nu, rho) == pytest.approx(atm, rel=1e-9)
    for X in (70, 90, 110, 140):
        assert sv_.SABRVolatility(F, X, T, atm, beta, nu, rho) == pytest.approx(_hagan_lognormal_vol(F, X, T, alpha, beta, nu, rho), rel=1e-9)


@pytest.mark.parametrize("cp", ["c", "p"])
def test_hull_white_87_mc(cp):
    # variância lognormal sem correlação: preço = E[BS(sigma_media)] (Hull-White 1987)
    S, X, T, r, b, v, xi = 100, 100, 0.5, 0.05, 0.02, 0.25, 0.6
    rng = np.random.default_rng(2)
    n, ns = 200_000, 100
    dt = T / ns
    V = np.full(n, v * v)
    acc = np.zeros(n)
    for _ in range(ns):
        Vn = V * np.exp(-xi * xi / 2 * dt + xi * math.sqrt(dt) * rng.standard_normal(n))
        acc += (V + Vn) / 2 * dt
        V = Vn
    vb = np.sqrt(acc / T)
    m, se = mc_stats(bs(cp, S, X, T, r, b, vb))
    assert abs(sv.HullWhite87SV(cp, S, X, T, r, b, v, xi) - m) < 4 * se + 2e-3 * m


@pytest.mark.parametrize("fn", ["SkewKurtCorradoSu", "SkewKurtCorradoSuModified", "JarrowRuddSkewKurt"])
def test_skew_kurt_reduz_a_bs(fn):
    f = getattr(sk, fn)
    S, X, T, r, b, v = 100, 95, 0.5, 0.06, 0.02, 0.3
    skew0 = 0.0 if fn != "JarrowRuddSkewKurt" else sk.LogNormalSkew(v, T)
    kurt0 = 3.0 if fn != "JarrowRuddSkewKurt" else sk.LogNormalKurt(v, T) + 3  # LogNormalKurt é curtose em excesso
    for cp in "cp":
        assert f(cp, S, X, T, r, b, v, skew0, kurt0) == pytest.approx(bs(cp, S, X, T, r, b, v), rel=1e-9)


def test_lognormal_skew_e_kurt():
    v, T = 0.3, 0.75
    w = math.exp(v * v * T)
    assert sk.LogNormalSkew(v, T) == pytest.approx((w + 2) * math.sqrt(w - 1), rel=1e-12)
    assert sk.LogNormalKurt(v, T) == pytest.approx(w**4 + 2 * w**3 + 3 * w**2 - 6, rel=1e-12)  # excesso


# ------------------------------------------------------------- cap. 7
CASES = [(100, 95, 0.5, 0.06, 0.02, 0.3), (100, 110, 1.0, 0.05, 0.05, 0.2), (40, 40, 0.75, 0.08, -0.04, 0.35)]


@pytest.mark.parametrize("S,X,T,r,b,v", CASES)
def test_arvores_europeias_convergem_para_bs(S, X, T, r, b, v):
    for cp in "cp":
        ref = bs(cp, S, X, T, r, b, v)
        assert pt.CRRBinomial("p", "e", cp, S, X, T, r, b, v, 800) == pytest.approx(ref, abs=0.01)
        assert pt.JarrowRuddBinomial("p", "e", cp, S, X, T, r, b, v, 800) == pytest.approx(ref, abs=0.01)
        assert pt.TrinomialTree("p", "e", cp, S, X, T, r, b, v, 400) == pytest.approx(ref, abs=0.01)
        assert pt.LeisenReimerBinomial("p", "e", cp, S, X, T, r, b, v, 201) == pytest.approx(ref, abs=2e-4)
        assert pt.EuropeanBinomialPlainVanilla(cp, S, X, T, r, b, v, 800) == pytest.approx(ref, abs=0.01)


@pytest.mark.parametrize("S,X,T,r,b,v", CASES)
def test_arvores_americanas_contra_bbsr(S, X, T, r, b, v):
    for cp in "cp":
        ref = american(cp, S, X, T, r, b, v, n=2000)
        assert pt.CRRBinomial("p", "a", cp, S, X, T, r, b, v, 800) == pytest.approx(ref, abs=0.01)
        assert pt.LeisenReimerBinomial("p", "a", cp, S, X, T, r, b, v, 301) == pytest.approx(ref, abs=5e-3)
        assert pt.TrinomialTree("p", "a", cp, S, X, T, r, b, v, 400) == pytest.approx(ref, abs=0.01)


@pytest.mark.parametrize("S,X,T,r,b,v", CASES[:2])
def test_diferencas_finitas(S, X, T, r, b, v):
    fdc = haug.load("FiniteDifference", corrigido=True)
    for cp in "cp":
        for ae in "ea":
            ref = bs(cp, S, X, T, r, b, v) if ae == "e" else american(cp, S, X, T, r, b, v, n=2000)
            assert fd.CrankNickolson(ae, cp, S, X, T, r, b, v, 200, 200) == pytest.approx(ref, abs=0.025)
            assert fd.ImplicitFiniteDifference(ae, cp, S, X, T, r, b, v, 100, 100) == pytest.approx(ref, abs=0.05)
            assert fd.ExplicitFiniteDifferenceLnS(ae, cp, S, X, T, r, b, v, 50, 200) == pytest.approx(ref, abs=0.04)
            assert fdc.ExplicitFiniteDifferenceLnS(ae, cp, S, X, T, r, b, v, 400, 200) == pytest.approx(ref, abs=4e-3)


def test_O10_diferencas_finitas_lnS_exige_N_menor_que_M_sobre_2():
    from haug._vba import VBAError

    with pytest.raises(VBAError):
        fd.ExplicitFiniteDifferenceLnS("e", "c", 100, 100, 0.5, 0.05, 0.05, 0.25, 400, 200)


def test_barreira_binomial_contra_analitica():
    S, X, H, T, r, b, v = 100, 100, 92, 0.5, 0.08, 0.04, 0.25
    ref = br.StandardBarrier("cdo", S, X, H, 0, T, r, b, v)
    assert pt.BinomialBridgeBarrier("c", S, X, H, 0, T, r, b, v, 400) == pytest.approx(ref, abs=0.02)
    # O11: a trinomial com correção de Derman converge devagar e por baixo (3% com n = 400)
    assert pt.TrinomialTreeBarrierDerman("e", "c", S, X, H, T, r, b, v, 400) == pytest.approx(ref, rel=0.05)
    assert pt.BarrierBinomial("e", "cdo", S, X, H, T, r, b, v, 400) == pytest.approx(ref, abs=0.02)


def test_composta_binomial_contra_analitica():
    S, X1, X2, t1, t2, r, b, v = 500, 520, 50, 0.25, 0.5, 0.08, 0.05, 0.35
    for tipo in ("cc", "pc", "cp", "pp"):
        x2 = X2 if tipo[1] == "c" else 30
        ref = mt.OptionsOnOptions(tipo, S, X1, x2, t1, t2, r, b, v)
        got = pt.BinomialCompoundOption("p", "e", "e", tipo, S, X1, x2, t1, t2, r, b, v, 400)
        assert got == pytest.approx(ref, abs=0.05), tipo


def test_arvore_3d_contra_max_min_analitico():
    S1, S2, X, T, r, b1, b2, v1, v2, rho = 100, 105, 100, 0.5, 0.05, 0.03, 0.01, 0.25, 0.3, 0.4
    for tf, flag in ((5, "cmax"), (6, "cmin")):
        pass
    ref = ta.OptionsOnTheMaxMin("cmax", S1, S2, X, T, r, b1, b2, v1, v2, rho)
    vals = [td.ThreeDimensionalBinomiaEuropean(k, "e", "c", S1, S2, 1, 1, X, X, T, r, b1, b2, v1, v2, rho, 150) for k in range(1, 10)]
    assert min(abs(x - ref) for x in vals) < 0.05  # um dos tipos é o "call no máximo"


def test_trinomial_implicita_sem_skew_reproduz_trinomial():
    S, X, T, r, b, v = 100, 100, 0.5, 0.05, 0.02, 0.25
    a = it.ImpliedTrinomialTree("c", 0, 0, S, X, T, r, b, v, 0, 50)
    bref = it.TrinomialTree("e", "c", S, X, T, r, b, v, 50)
    assert a == pytest.approx(bref, rel=2e-3)


def test_asian_tree_europeia_perto_da_curran():
    S, X, T, r, b, v = 100, 100, 0.5, 0.06, 0.02, 0.25
    a = at.AsianTrinomialTree("e", "c", S, X, T, r, b, v, 1.0, 60)
    ref = haug.load("Asians").AsianCurranApprox("c", S, S, X, T / 60, T, 60, 0, r, b, v)
    assert a == pytest.approx(ref, rel=0.03)


# ------------------------------------------------------------- cap. 8
@pytest.mark.parametrize("fn", ["MonteCarloStandardOption", "MonteCarloStandardOptionAntithetic", "StandardMCUsingBoxMuller",
                                "MonteCarloStandardOptionBoxMuller", "HaltonMonteCarloStandardOption"])
def test_monte_carlo_padrao_sem_vies(fn):
    S, X, T, r, b, v = 100, 100, 0.5, 0.06, 0.02, 0.25
    vals = [getattr(mc, fn)("c", S, X, T, r, b, v, 20000) for _ in range(5)]
    ref = bs("c", S, X, T, r, b, v)
    assert abs(np.mean(vals) - ref) < 0.08


def test_monte_carlo_correlacao_dois_ativos():
    args = ("c", 52, 65, 50, 70, 0.5, 0.1, 0.1, 0.1, 0.2, 0.3, 0.75)
    ref = ta.TwoAssetCorrelation(*args)
    # E15: a cópia em MonteCarlo.xls usa rho*v1*sqrt(T) no lugar de rho*v2*sqrt(T) na call
    assert mc.TwoAssetCorrelation(*args) != pytest.approx(ref, rel=1e-3)
    assert haug.load("MonteCarlo", corrigido=True).TwoAssetCorrelation(*args) == pytest.approx(ref, rel=1e-12)
    vals = [mc.MC2Asset("c", 52, 65, 50, 70, 0.5, 0.1, 0.1, 0.1, 0.2, 0.3, 0.75, 20000) for _ in range(4)]
    assert abs(np.mean(vals) - ref) < 0.08


# ------------------------------------------------------------- cap. 9
def _escrow_tree(S, X, T, r, v, D, tD, n, american=True):
    """CRR no processo escrow S* = S - D e^{-r(tD - t)} (t < tD); exercício usa S* + VP(D)."""
    dt = T / n
    u = math.exp(v * math.sqrt(dt))
    p = (math.exp(r * dt) - 1 / u) / (u - 1 / u)
    disc = math.exp(-r * dt)
    S0 = S - D * math.exp(-r * tD)
    j = np.arange(n + 1)
    V = np.maximum(S0 * u ** (2 * j - n) - X, 0)
    for i in range(n - 1, -1, -1):
        j = np.arange(i + 1)
        V = disc * (p * V[1:] + (1 - p) * V[:-1])
        if american:
            t = i * dt
            St = S0 * u ** (2 * j - i) + (D * math.exp(-r * (tD - t)) if t < tD else 0)
            V = np.maximum(V, St - X)
    return float(V[0])


def test_roll_geske_whaley_exato_no_modelo_escrow():
    S, X, T, r, v, D, tD = 100, 100, 1.0, 0.06, 0.3, 4.0, 0.5
    rgw = dd.RollGeskeWhaley(S, X, tD, T, r, D, v)
    ref = 0.5 * (_escrow_tree(S, X, T, r, v, D, tD, 2000) + _escrow_tree(S, X, T, r, v, D, tD, 2001))
    assert rgw == pytest.approx(ref, abs=0.01)
    assert rgw >= bs("c", S - D * math.exp(-r * tD), X, T, r, r, v) - 1e-9


def test_arvore_de_dividendos_discretos():
    # árvore não recombinante do CD contra a europeia escrow (diferença de modelo pequena)
    S, X, T, r, v = 100, 100, 1.0, 0.06, 0.3
    got = dd.BinomialDiscreteDividends("c", "e", S, X, T, r, v, 300, [4.0], [0.5])
    assert got == pytest.approx(bs("c", S - 4.0 * math.exp(-r * 0.5), X, T, r, r, v), rel=0.03)
    ame = dd.BinomialDiscreteDividends("c", "a", S, X, T, r, v, 300, [4.0], [0.5])
    assert ame >= got - 1e-9


def test_E16_tabela_6_2_cev_coluna_X110():
    def exato(F, X, T, r, sig, beta):
        k = 1 - beta
        a, bb, c = X ** (2 * k) / (k * k * sig * sig * T), 1 / k, F ** (2 * k) / (k * k * sig * sig * T)
        return math.exp(-r * T) * (F * (1 - ncx2.cdf(a, bb + 2, c)) - X * ncx2.cdf(c, bb, a))
    livro = {1: 0.0028, 2: 0.3330, 3: 1.3468}
    for v, e in livro.items():
        got = ba.CEVmodel("c", 100, 110, 0.25, 0.1, v, 0.5)
        assert got == pytest.approx(exato(100, 110, 0.25, 0.1, v, 0.5), abs=1e-4)
        assert abs(got - e) > 0.04
