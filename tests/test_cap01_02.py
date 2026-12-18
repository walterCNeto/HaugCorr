"""Caps. 1-2: BSM generalizado, gregas e modelos pré-Black-Scholes.

Validação independente do port (além do cache do Excel em tools/xlcheck.py):
gregas analíticas contra diferenças finitas do próprio preço, paridade,
distribuições contra referências exatas, inversas (strike a partir do delta
etc.) por ida e volta e os exemplos numéricos impressos no livro.
"""
import itertools
import math

import numpy as np
import pytest
from scipy import integrate, optimize, special, stats

import haug

pv = haug.load("PlainVanilla")
pvc = haug.load("PlainVanilla", corrigido=True)

# grade de parâmetros: (S, X, T, r, b, v)
GRID = [
    (100, 100, 0.5, 0.05, 0.05, 0.25),  # ação sem dividendo
    (102, 100, 0.25, 0.10, 0.05, 0.20),  # dividendo contínuo (aba 1 da planilha)
    (60, 65, 0.25, 0.08, 0.08, 0.30),  # exemplo do livro
    (19, 19, 0.75, 0.10, 0.0, 0.28),  # futuro (b = 0)
    (1.56, 1.60, 0.5, 0.06, -0.02, 0.12),  # câmbio (b = r - rf)
    (90, 110, 2.0, 0.03, 0.01, 0.45),
    (150, 100, 0.1, 0.02, -0.03, 0.6),
]
CP = ["c", "p"]


def fd(f, x, h, order=1):
    if order == 1:
        return (f(x + h) - f(x - h)) / (2 * h)
    if order == 2:
        return (f(x + h) - 2 * f(x) + f(x - h)) / h**2
    if order == 3:
        return (f(x + 2 * h) - 2 * f(x + h) + 2 * f(x - h) - f(x - 2 * h)) / (2 * h**3)


def bs(cp, S, X, T, r, b, v):
    return pv.GBlackScholes(cp, S, X, T, r, b, v)


def close(a, b, rtol=1e-5, atol=1e-7):
    return abs(a - b) <= atol + rtol * abs(b)


# ------------------------------------------------------------ distribuições
def test_CND_contra_scipy():
    x = np.linspace(-38, 38, 4001)
    err = max(abs(pv.CND(t) - stats.norm.cdf(t)) for t in x)
    assert err < 1e-14


def test_CND2_polinomio_de_Abramowitz_Stegun():
    # aproximação de 5 termos (26.2.17): erro absoluto < 7,5e-8
    x = np.linspace(-8, 8, 2001)
    err = max(abs(pv.CND2(t) - stats.norm.cdf(t)) for t in x)
    assert err < 7.5e-8


def bvn_ref(h, k, rho):
    """Normal bivariada acumulada exata via integral de Owen-Sheppard em ρ."""
    if rho == 0:
        return stats.norm.cdf(h) * stats.norm.cdf(k)
    f = lambda t: np.exp(-(h * h + k * k - 2 * t * h * k) / (2 * (1 - t * t))) / (2 * np.pi * np.sqrt(1 - t * t))
    val, _ = integrate.quad(f, 0, rho, epsabs=1e-14, epsrel=1e-13, limit=200)
    return stats.norm.cdf(h) * stats.norm.cdf(k) + val


BVN_PTS = [(a, b, r) for a in (-2.0, -0.5, 0.0, 0.7, 1.8) for b in (-1.2, 0.0, 0.4, 2.2)
           for r in (-0.95, -0.7, -0.3, 0.0, 0.2, 0.5, 0.8, 0.95)]


def test_CBND_Genz_precisao_dupla():
    err = max(abs(pv.CBND(a, b, r) - bvn_ref(a, b, r)) for a, b, r in BVN_PTS)
    assert err < 1e-13


@pytest.mark.parametrize("fn,tol", [("CBND2", 2e-6), ("CBND4", 2e-6), ("CBND3", 2e-6)])
def test_CBND_aproximacoes_Drezner(fn, tol):
    f = getattr(pv, fn)
    errs = []
    for a, b, r in BVN_PTS:
        if fn == "CBND2" and abs(r) > 0.8:
            continue  # Drezner-Wesolowsky simples não é preciso para |ρ| alto
        errs.append(abs(f(a, b, r) - bvn_ref(a, b, r)))
    assert max(errs) < tol


def test_CNDEV_literal_tem_erro_na_cauda():
    # E1: a versão do CD usa a aproximação central em toda a reta
    assert abs(pv.CNDEV(0.001) - stats.norm.ppf(0.001)) > 0.3
    assert abs(pv.CNDEV(0.01) - stats.norm.ppf(0.01)) > 0.01


def test_CNDEV_corrigido():
    u = np.concatenate([np.logspace(-12, -1, 300), np.linspace(0.1, 0.9, 300), 1 - np.logspace(-12, -1, 300)])
    err = max(abs(pvc.CNDEV(x) - stats.norm.ppf(x)) for x in u)
    assert err < 3e-9


# ----------------------------------------------------- preço e paridade
@pytest.mark.parametrize("S,X,T,r,b,v", GRID)
def test_paridade_put_call(S, X, T, r, b, v):
    c, p = bs("c", S, X, T, r, b, v), bs("p", S, X, T, r, b, v)
    assert close(c - p, S * math.exp((b - r) * T) - X * math.exp(-r * T), 1e-12, 1e-12)


@pytest.mark.parametrize("S,X,T,r,b,v", GRID)
@pytest.mark.parametrize("cp", CP)
def test_preco_contra_integral_lognormal(cp, S, X, T, r, b, v):
    mu = math.log(S) + (b - v * v / 2) * T
    sd = v * math.sqrt(T)
    pay = (lambda z: max(math.exp(mu + sd * z) - X, 0)) if cp == "c" else (lambda z: max(X - math.exp(mu + sd * z), 0))
    zk = (math.log(X) - mu) / sd
    lo, hi = (zk, 12) if cp == "c" else (-12, zk)
    val, _ = integrate.quad(lambda z: pay(z) * stats.norm.pdf(z), lo, hi, epsabs=1e-12, epsrel=1e-12)
    assert close(bs(cp, S, X, T, r, b, v), math.exp(-r * T) * val, 1e-9, 1e-10)


@pytest.mark.parametrize("S,X,T,r,b,v", GRID)
@pytest.mark.parametrize("cp", CP)
def test_casos_particulares(cp, S, X, T, r, b, v):
    # Black-76 = GBS com b = 0; Garman-Kohlhagen = GBS com b = r - rf; forma de variância
    assert close(pv.Black76(cp, S, X, T, r, v), bs(cp, S, X, T, r, 0, v), 1e-13)
    rf = r - b
    assert close(pv.GarmanKolhagen(cp, S, X, T, r, rf, v), bs(cp, S, X, T, r, b, v), 1e-13)
    assert close(pv.GBlackScholesVariance(cp, S, X, T, r, b, v * v), bs(cp, S, X, T, r, b, v), 1e-13)


# --------------------------------------------- gregas: analítica vs DF
def greek_cases():
    for (S, X, T, r, b, v), cp in itertools.product(GRID, CP):
        yield cp, S, X, T, r, b, v


GREEKS = {
    # nome: (função analítica(args), derivada numérica(args))
    "GDelta": (lambda cp, S, X, T, r, b, v: pv.GDelta(cp, S, X, T, r, b, v),
               lambda cp, S, X, T, r, b, v: fd(lambda s: bs(cp, s, X, T, r, b, v), S, S * 1e-4)),
    "GGamma": (lambda cp, S, X, T, r, b, v: pv.GGamma(S, X, T, r, b, v),
               lambda cp, S, X, T, r, b, v: fd(lambda s: bs(cp, s, X, T, r, b, v), S, S * 1e-3, 2)),
    "GDgammaDspot": (lambda cp, S, X, T, r, b, v: pv.GDgammaDspot(S, X, T, r, b, v),
                     lambda cp, S, X, T, r, b, v: fd(lambda s: pv.GGamma(s, X, T, r, b, v), S, S * 1e-4)),
    "GVega": (lambda cp, S, X, T, r, b, v: pv.GVega(S, X, T, r, b, v),
              lambda cp, S, X, T, r, b, v: fd(lambda s: bs(cp, S, X, T, r, b, s), v, 1e-5)),
    "GDdeltaDvol": (lambda cp, S, X, T, r, b, v: pv.GDdeltaDvol(S, X, T, r, b, v),
                    lambda cp, S, X, T, r, b, v: fd(lambda s: pv.GDelta(cp, S, X, T, r, b, s), v, 1e-5)),
    "GDdeltaDvolDvol": (lambda cp, S, X, T, r, b, v: pv.GDdeltaDvolDvol(S, X, T, r, b, v),
                        lambda cp, S, X, T, r, b, v: fd(lambda s: pv.GDdeltaDvol(S, X, T, r, b, s), v, 1e-5)),
    "GDgammaDvol": (lambda cp, S, X, T, r, b, v: pv.GDgammaDvol(S, X, T, r, b, v),
                    lambda cp, S, X, T, r, b, v: fd(lambda s: pv.GGamma(S, X, T, r, b, s), v, 1e-5)),
    "GDvegaDvol": (lambda cp, S, X, T, r, b, v: pv.GDvegaDvol(S, X, T, r, b, v),
                   lambda cp, S, X, T, r, b, v: fd(lambda s: pv.GVega(S, X, T, r, b, s), v, 1e-5)),
    "GDvommaDvol": (lambda cp, S, X, T, r, b, v: pv.GDvommaDvol(S, X, T, r, b, v),
                    lambda cp, S, X, T, r, b, v: fd(lambda s: pv.GDvegaDvol(S, X, T, r, b, s), v, 1e-5)),
    "GTheta": (lambda cp, S, X, T, r, b, v: pv.GTheta(cp, S, X, T, r, b, v),
               lambda cp, S, X, T, r, b, v: -fd(lambda t: bs(cp, S, X, t, r, b, v), T, T * 1e-4)),
    "GDdeltaDtime": (lambda cp, S, X, T, r, b, v: pv.GDdeltaDtime(cp, S, X, T, r, b, v),
                     lambda cp, S, X, T, r, b, v: -fd(lambda t: pv.GDelta(cp, S, X, t, r, b, v), T, T * 1e-4)),
    "GDgammaDtime": (lambda cp, S, X, T, r, b, v: pv.GDgammaDtime(S, X, T, r, b, v),
                     lambda cp, S, X, T, r, b, v: -fd(lambda t: pv.GGamma(S, X, t, r, b, v), T, T * 1e-4)),
    "GDvegaDtime": (lambda cp, S, X, T, r, b, v: pv.GDvegaDtime(S, X, T, r, b, v),
                    lambda cp, S, X, T, r, b, v: -fd(lambda t: pv.GVega(S, X, t, r, b, v), T, T * 1e-4)),
    "GRho": (lambda cp, S, X, T, r, b, v: pv.GRho(cp, S, X, T, r, b, v),
             lambda cp, S, X, T, r, b, v: fd(lambda x: bs(cp, S, X, T, x, b + (x - r), v), r, 1e-5)),
    "GRhoFO": (lambda cp, S, X, T, r, b, v: pv.GRhoFO(cp, S, X, T, r, b, v),
               lambda cp, S, X, T, r, b, v: fd(lambda x: bs(cp, S, X, T, x, 0, v), r, 1e-5)),
    "GCarry": (lambda cp, S, X, T, r, b, v: pv.GCarry(cp, S, X, T, r, b, v),
               lambda cp, S, X, T, r, b, v: fd(lambda x: bs(cp, S, X, T, r, x, v), b, 1e-5)),
    "GPhi": (lambda cp, S, X, T, r, b, v: pv.GPhi(cp, S, X, T, r, b, v),
             lambda cp, S, X, T, r, b, v: -fd(lambda x: bs(cp, S, X, T, r, x, v), b, 1e-5)),
    "GStrikeDelta": (lambda cp, S, X, T, r, b, v: pv.GStrikeDelta(cp, S, X, T, r, b, v),
                     lambda cp, S, X, T, r, b, v: fd(lambda x: bs(cp, S, x, T, r, b, v), X, X * 1e-4)),
    "GRiskNeutralDensity": (lambda cp, S, X, T, r, b, v: pv.GRiskNeutralDensity(S, X, T, r, b, v),
                            lambda cp, S, X, T, r, b, v: fd(lambda x: bs(cp, S, x, T, r, b, v), X, X * 1e-3, 2)),
    "GForwardDelta": (lambda cp, S, X, T, r, b, v: pv.GForwardDelta(cp, S, X, T, r, b, v),
                      lambda cp, S, X, T, r, b, v: fd(lambda F: bs(cp, F * math.exp(-b * T), X, T, r, b, v), S * math.exp(b * T), S * 1e-4)),
    "GVarianceVega": (lambda cp, S, X, T, r, b, v: pv.GVarianceVega(S, X, T, r, b, v),
                      lambda cp, S, X, T, r, b, v: fd(lambda w: pv.GBlackScholesVariance(cp, S, X, T, r, b, w), v * v, 1e-6)),
    "GVarianceDelta": (lambda cp, S, X, T, r, b, v: pvc.GVarianceDelta(S, X, T, r, b, v),
                       lambda cp, S, X, T, r, b, v: fd(lambda w: pv.GDelta(cp, S, X, T, r, b, math.sqrt(w)), v * v, 1e-6)),
    "GVarianceVomma": (lambda cp, S, X, T, r, b, v: pv.GVarianceVomma(S, X, T, r, b, v),
                       lambda cp, S, X, T, r, b, v: fd(lambda w: pv.GVarianceVega(S, X, T, r, b, math.sqrt(w)), v * v, 1e-6)),
    "GVarianceUltima": (lambda cp, S, X, T, r, b, v: pv.GVarianceUltima(S, X, T, r, b, v),
                        lambda cp, S, X, T, r, b, v: fd(lambda w: pv.GVarianceVomma(S, X, T, r, b, math.sqrt(w)), v * v, 1e-6)),
    "GDzetaDvol": (lambda cp, S, X, T, r, b, v: pv.GDzetaDvol(cp, S, X, T, r, b, v),
                   lambda cp, S, X, T, r, b, v: fd(lambda s: pv.GInTheMoneyProbability(cp, S, X, T, b, s), v, 1e-5)),
    "GDzetaDtime": (lambda cp, S, X, T, r, b, v: pvc.GDzetaDtime(cp, S, X, T, r, b, v),
                    lambda cp, S, X, T, r, b, v: -fd(lambda t: pv.GInTheMoneyProbability(cp, S, X, t, b, v), T, T * 1e-4)),
}


@pytest.mark.parametrize("greek", sorted(GREEKS))
def test_grega_analitica_vs_diferenca_finita(greek):
    an, nu = GREEKS[greek]
    falhas = []
    for args in greek_cases():
        a, n = an(*args), nu(*args)
        if not close(a, n, rtol=2e-4, atol=1e-6 * max(1.0, abs(args[1]))):
            falhas.append((args, a, n))
    assert not falhas, f"{greek}: {len(falhas)} casos divergem, ex.: {falhas[:2]}"


@pytest.mark.parametrize("S,X,T,r,b,v", GRID)
def test_versoes_P_e_elasticidade(S, X, T, r, b, v):
    for cp in CP:
        V = bs(cp, S, X, T, r, b, v)
        assert close(pv.GGammaP(S, X, T, r, b, v), S / 100 * pv.GGamma(S, X, T, r, b, v), 1e-13)
        assert close(pv.GVegaP(S, X, T, r, b, v), v / 10 * pv.GVega(S, X, T, r, b, v), 1e-13)
        assert close(pv.GElasticity(cp, S, X, T, r, b, v), pv.GDelta(cp, S, X, T, r, b, v) * S / V, 1e-13)
        assert close(pv.GVegaLeverage(cp, S, X, T, r, b, v), pv.GVega(S, X, T, r, b, v) * v / V, 1e-13)
        # theta sem drift = parcela de theta que vem só da passagem do tempo na vol
        d1 = (math.log(S / X) + (b + v * v / 2) * T) / (v * math.sqrt(T))
        assert close(pv.GThetaDriftLess(S, X, T, r, b, v),
                     -S * math.exp((b - r) * T) * stats.norm.pdf(d1) * v / (2 * math.sqrt(T)), 1e-12)
        # probabilidade de exercício = -e^{rT} dV/dX (call) e e^{rT} dV/dX (put)
        z = pv.GInTheMoneyProbability(cp, S, X, T, b, v)
        dvdx = pv.GStrikeDelta(cp, S, X, T, r, b, v)
        assert close(z, (-1 if cp == "c" else 1) * math.exp(r * T) * dvdx, 1e-12)


# ------------------------------------------------------ máximos e espelhos
@pytest.mark.parametrize("S,X,T,r,b,v", GRID)
def test_pontos_de_maximo(S, X, T, r, b, v):
    # strike que maximiza gamma e vega para um S dado
    xg = pv.GMaxGammaVegaatX(S, b, T, v)
    res = optimize.minimize_scalar(lambda x: -pv.GGamma(S, x, T, r, b, v), bounds=(xg * 0.5, xg * 2), method="bounded",
                                   options={"xatol": 1e-10})
    assert close(res.x, xg, 1e-5)
    # spot que maximiza gamma e spot que maximiza vega para um X dado
    sg = pv.GMaxGammaatS(X, b, T, v)
    res = optimize.minimize_scalar(lambda s: -pv.GGamma(s, X, T, r, b, v), bounds=(sg * 0.5, sg * 2), method="bounded",
                                   options={"xatol": 1e-10})
    assert close(res.x, sg, 1e-5)
    sv = pv.GMaxVegaatS(X, b, T, v)
    res = optimize.minimize_scalar(lambda s: -pv.GVega(s, X, T, r, b, v), bounds=(sv * 0.5, sv * 2), method="bounded",
                                   options={"xatol": 1e-10})
    assert close(res.x, sv, 1e-5)
    # vanna (DdeltaDvol) é extrema nos dois pontos dados por Haug (spot e strike)
    for ul in ("l", "u"):
        s_star = pv.MaxDdeltaDvolAsset(ul, X, T, b, v)
        g = fd(lambda s: pv.GDdeltaDvol(s, X, T, r, b, v), s_star, s_star * 1e-5)
        assert abs(g) < 1e-5 * max(1, abs(pv.GDdeltaDvol(s_star, X, T, r, b, v)) / s_star)
        x_star = pv.MaxDdeltaDvolStrike(ul, S, T, b, v)
        g = fd(lambda x: pv.GDdeltaDvol(S, x, T, r, b, v), x_star, x_star * 1e-5)
        assert abs(g) < 1e-5 * max(1, abs(pv.GDdeltaDvol(S, x_star, T, r, b, v)) / x_star)


@pytest.mark.parametrize("S,X,T,r,b,v", GRID)
def test_strikes_espelho(S, X, T, r, b, v):
    xd = pv.GDeltaMirrorStrike(S, T, b, v)  # straddle delta-neutro
    assert abs(pv.GDelta("c", S, xd, T, r, b, v) + pv.GDelta("p", S, xd, T, r, b, v)) < 1e-12
    xp = pv.GProbabilityMirrorStrike(S, T, b, v)  # probabilidades iguais
    assert close(pv.GInTheMoneyProbability("c", S, xp, T, b, v), 0.5, 1e-12)
    xm = pv.GDeltaMirrorCallPutStrike(S, X, T, b, v)  # put com delta espelho da call em X
    assert close(-pv.GDelta("p", S, xm, T, r, b, v), pv.GDelta("c", S, X, T, r, b, v), 1e-10)


@pytest.mark.parametrize("r,b,v", [(0.05, 0.05, 0.25), (0.10, 0.0, 0.35), (0.06, 0.04, 0.20)])
def test_saddle_gamma_e_ponto_critico(r, b, v):
    # Seção 2.2.2: Gamma(S, T) tem ponto crítico em T* = 1/(2(sigma^2 + 2b - r)),
    # S* = X exp((-b - 3 sigma^2/2) T*), com valor sqrt(e/pi) sqrt((2b - r)/sigma^2 + 1)/X
    X = 100
    T = 1 / (2 * (v * v + 2 * b - r))
    S = X * math.exp((-b - 1.5 * v * v) * T)
    gs = fd(lambda q: pv.GGamma(q, X, T, r, b, v), S, S * 1e-5)
    gt = fd(lambda q: pv.GGamma(S, X, q, r, b, v), T, T * 1e-5)
    assert abs(gs) < 1e-9 and abs(gt) < 1e-9
    assert close(pv.GGamma(S, X, T, r, b, v), pv.GSaddleGamma(X, T, r, b, v), 1e-12)


def test_E2_variance_delta_literal_tem_fator_S():
    S, X, T, r, b, v = 100, 100, 0.5, 0.05, 0.05, 0.25
    lit = pv.GVarianceDelta(S, X, T, r, b, v)
    cor = pvc.GVarianceDelta(S, X, T, r, b, v)
    assert close(lit, S * cor, 1e-12)


def test_E4_dzeta_dtime_sinal():
    S, X, T, r, b, v = 100, 95, 0.25, 0.08, 0.0, 0.12
    for cp in CP:
        dz = fd(lambda t: pv.GInTheMoneyProbability(cp, S, X, t, b, v), T, 1e-5)
        assert close(pv.GDzetaDtime(cp, S, X, T, r, b, v), dz, 1e-6)  # literal = +dzeta/dT
        assert close(pvc.GDzetaDtime(cp, S, X, T, r, b, v), -dz, 1e-6)  # corrigida = -dzeta/dT


# ------------------------------------------- inversas por ida e volta
DELTAS = [0.01, 0.05, 0.10, 0.25, 0.40, 0.50, 0.60, 0.75, 0.90, 0.95]


def _from_delta_errors(mod):
    S, T, r, b, v = 1.30, 0.5, 0.04, 0.01, 0.12
    out = []
    for cp in CP:
        for d in DELTAS:
            delta = d * math.exp((b - r) * T) * (1 if cp == "c" else -1)
            X = mod.GStrikeFromDelta(cp, S, T, r, b, v, delta)
            out.append(abs(pv.GDelta(cp, S, X, T, r, b, v) - delta))
    return max(out)


def test_strike_a_partir_do_delta_literal_falha_em_deltas_pequenos():
    assert _from_delta_errors(pv) > 1e-4  # consequência de E1


def test_strike_a_partir_do_delta_corrigido():
    assert _from_delta_errors(pvc) < 1e-8


@pytest.mark.parametrize("d", DELTAS)
def test_demais_inversas_corrigidas(d):
    S, T, r, b, v = 100, 0.75, 0.05, 0.02, 0.3
    for cp in CP:
        delta = d * math.exp((b - r) * T) * (1 if cp == "c" else -1)
        X = pvc.GStrikeFromDelta(cp, S, T, r, b, v, delta)
        assert close(pvc.GVegaFromDelta(S, T, r, b, delta), pv.GVega(S, X, T, r, b, v), 1e-7)
        assert close(pvc.GGammaFromDelta(S, T, r, b, v, delta), pv.GGamma(S, X, T, r, b, v), 1e-7)
        z = pv.GInTheMoneyProbability(cp, S, X, T, b, v)
        assert close(pvc.InTheMoneyProbFromDelta(cp, S, T, r, b, v, delta), z, 1e-7)
        Xp = pvc.GStrikeFromInTheMoneyProb(cp, S, v, T, b, z)
        assert close(Xp, X, 1e-7)
        assert close(pvc.GRNDFromInTheMoneyProb(X, T, r, v, z), pv.GRiskNeutralDensity(S, X, T, r, b, v), 1e-7)


def test_E3_delta_a_partir_da_probabilidade_literal_errada():
    assert not close(pv.GDeltaFromInTheMoneyProb("c", 100, 0.75, 0.05, 0.02, 0.3, 0.8),
                     pv.GDelta("c", 100, pvc.GStrikeFromInTheMoneyProb("c", 100, 0.3, 0.75, 0.02, 0.8), 0.75, 0.05, 0.02, 0.3), 1e-2)


def test_delta_a_partir_da_probabilidade():
    S, T, r, b, v = 100, 0.75, 0.05, 0.02, 0.3
    for cp in CP:
        for X in (70, 90, 100, 120, 140):
            z = pv.GInTheMoneyProbability(cp, S, X, T, b, v)
            got = pvc.GDeltaFromInTheMoneyProb(cp, S, T, r, b, v, z)
            assert close(got, pv.GDelta(cp, S, X, T, r, b, v), 1e-6), (cp, X, got)


# ------------------------------------------------------ vol implícita
@pytest.mark.parametrize("S,X,T,r,b,v", GRID)
def test_vol_implicita(S, X, T, r, b, v):
    for cp in CP:
        p = bs(cp, S, X, T, r, b, v)
        iv = pv.GBlackScholesImpVolBisection(cp, S, X, T, r, b, p)
        assert iv == "NA" or abs(iv - v) < 1e-5
        iv2 = pv.GImpliedVolatilityNR(cp, S, X, T, r, b, p, 1e-10)
        assert iv2 == "NA" or abs(iv2 - v) < 1e-7


def test_intervalo_de_confianca_da_volatilidade():
    v, n, a = 0.25, 60, 0.05
    lo = pv.GConfidenceIntervalVolatility(a, n, v, "L")
    hi = pv.GConfidenceIntervalVolatility(a, n, v, "U")
    assert close(lo, v * math.sqrt((n - 1) / stats.chi2.ppf(1 - a / 2, n - 1)), 1e-12)
    assert close(hi, v * math.sqrt((n - 1) / stats.chi2.ppf(a / 2, n - 1)), 1e-12)


# ----------------------------------------------------- modelos pré-BS
@pytest.mark.parametrize("cp", CP)
def test_Bachelier_contra_integral_normal(cp):
    S, X, T, v = 100, 95, 0.5, 20.0  # vol absoluta
    pay = (lambda s: max(s - X, 0)) if cp == "c" else (lambda s: max(X - s, 0))
    val, _ = integrate.quad(lambda z: pay(S + v * math.sqrt(T) * z) * stats.norm.pdf(z), -12, 12, points=[(X - S) / (v * math.sqrt(T))],
                            epsabs=1e-12)
    assert close(pv.Bachelier(cp, S, X, T, v), val, 1e-9)


@pytest.mark.parametrize("cp", CP)
def test_Bachelier_modificado_reduz_ao_original_com_r_zero(cp):
    S, X, T, v = 100, 95, 0.5, 20.0
    assert close(pv.BachelierModified(cp, S, X, T, 0.0, v), pv.Bachelier(cp, S, X, T, v), 1e-13)


@pytest.mark.parametrize("cp", CP)
def test_Sprenkle_contra_integral(cp):
    # Sprenkle: E[max(S_T - (1-k) X, 0)] sem desconto, S_T lognormal com crescimento rho
    S, X, T, rho, k, v = 100, 105, 1.0, 0.08, 0.1, 0.3
    mu = math.log(S) + (rho - v * v / 2) * T
    sd = v * math.sqrt(T)
    Xk = (1 - k) * X
    if cp == "c":
        val, _ = integrate.quad(lambda z: (math.exp(mu + sd * z) - Xk) * stats.norm.pdf(z), (math.log(X) - mu) / sd, 12, epsabs=1e-12)
    else:
        val, _ = integrate.quad(lambda z: (Xk - math.exp(mu + sd * z)) * stats.norm.pdf(z), -12, (math.log(X) - mu) / sd, epsabs=1e-12)
    # Observação: Sprenkle usa (1-k)X no payoff, mas o exercício em S_T > X (d2 com X, não (1-k)X)
    assert close(pv.Sprenkle(cp, S, X, T, rho, k, v), val, 1e-9)


# -------------------------------------------- gregas numéricas (NGreeks)
@pytest.mark.parametrize("S,X,T,r,b,v", GRID[:3])
def test_NGreeks_coerentes_com_analiticas(S, X, T, r, b, v):
    for cp in CP:
        c = lambda f: pv.CGBlackScholes(f, cp, S, X, T, r, b, v)
        n = lambda f: pv.GBlackScholesNGreeks(f, cp, S, X, T, r, b, v)
        assert close(n("d"), c("d"), 1e-4)
        assert close(n("g"), c("g"), 1e-3)
        assert close(n("v"), c("v"), 1e-3)
        assert close(n("r"), c("r"), 1e-3)
        assert close(n("b"), c("b"), 1e-3)
        assert close(n("f"), c("f"), 1e-3)


# ------------------------------------------------- exemplos do livro
def test_exemplo_livro_probabilidade_put_futuro():
    # p. 77-78: put sobre futuro, S=100, X=95, T=0,25, r=8%, b=0, sigma=12%
    d2 = pv.CGBlackScholes("d2", "p", 100, 95, 0.25, 0.08, 0.0, 0.12)
    assert round(d2, 4) == 0.8249
    assert round(pv.GInTheMoneyProbability("p", 100, 95, 0.25, 0.0, 0.12), 4) == 0.2047
    assert round(pv.GInTheMoneyProbability("c", 100, 95, 0.25, 0.0, 0.12), 4) == 0.7953
