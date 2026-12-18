"""Exemplos numéricos impressos nos caps. 1-2 do livro, recalculados pelo port.

Cada caso: (página do livro, descrição, valor calculado, valor impresso, casas).
Os parâmetros são os do texto, inclusive os arredondados (T = 0,0833 etc.).
"""
import math

import pytest

import haug

pv = haug.load("PlainVanilla")
pvc = haug.load("PlainVanilla", corrigido=True)
G = pv.GBlackScholes

CASOS = [
    (3, "BS call", lambda: G("c", 60, 65, 0.25, 0.08, 0.08, 0.30), 2.1334, 4),
    (4, "Merton put índice", lambda: G("p", 100, 95, 0.5, 0.10, 0.05, 0.20), 2.4648, 4),
    (5, "Black-76 call Brent", lambda: pv.Black76("c", 19, 19, 0.75, 0.10, 0.28), 1.7011, 4),
    (5, "Black-76 put Brent", lambda: pv.Black76("p", 19, 19, 0.75, 0.10, 0.28), 1.7011, 4),
    (6, "Asay put margem total", lambda: G("p", 4200, 3800, 0.75, 0, 0, 0.15), 65.6185, 4),
    (7, "Garman-Kohlhagen call", lambda: pv.GarmanKolhagen("c", 1.56, 1.60, 0.5, 0.06, 0.08, 0.12), 0.0291, 4),
    (9, "paridade put-call", lambda: 8.5 - 100 + 105 * math.exp(-0.1 * 0.5), 8.3791, 4),
    (26, "delta call futuro", lambda: pv.GDelta("c", 105, 100, 0.5, 0.10, 0, 0.36), 0.5946, 4),
    (26, "delta put futuro", lambda: pv.GDelta("p", 105, 100, 0.5, 0.10, 0, 0.36), -0.3566, 4),
    (29, "delta call commodity", lambda: pv.GDelta("c", 90, 40, 2, 0.03, 0.09, 0.20), 1.1273, 4),
    (30, "strike straddle delta-neutro", lambda: pv.GDeltaMirrorStrike(100, 0.75, 0.10, 0.60), 123.3678, 4),
    (31, "strike a partir de delta 0,25", lambda: pv.GStrikeFromDelta("c", 1800, 0.25, 0.07, 0.04, 0.50, 0.25), 2217.0587, 4),
    (33, "DdeltaDvol put", lambda: pv.GDdeltaDvol(90, 80, 0.25, 0.05, 0.05, 0.20), -1.0008, 4),
    (36, "charm put futuro", lambda: pv.GDdeltaDtime("p", 105, 90, 0.25, 0.14, 0, 0.24), 0.3700, 4),
    (37, "elasticidade put", lambda: pv.GElasticity("p", 105, 100, 0.5, 0.10, 0, 0.36), -4.8775, 4),
    (39, "gamma", lambda: pv.GGamma(55, 60, 0.75, 0.10, 0.10, 0.30), 0.0278, 4),
    (42, "saddle gamma", lambda: pv.GSaddleGamma(500, 0, 0.08, 0.08, 0.40), 0.0023, 4),
    (44, "gammaP", lambda: pv.GGammaP(50, 50, 8 / 365, 0.12, 0.12, 0.15), 0.1781, 4),
    (47, "zomma put futuro", lambda: pv.GDgammaDvol(100, 80, 0.25, 0.05, 0, 0.26), 0.0463, 4),
    (49, "gamma (exemplo do speed)", lambda: pv.GGamma(50, 48, 0.0833, 0.06, 0.01, 0.20), 0.1039, 4),
    (49, "speed", lambda: pv.GDgammaDspot(50, 48, 0.0833, 0.06, 0.01, 0.20), -0.0291, 4),
    (51, "vega", lambda: pv.GVega(55, 60, 0.75, 0.105, 0.0695, 0.30), 18.5027, 4),
    (55, "vega no máximo global", lambda: pv.GVega(500, 500, 6.25, 0.08, 0.08, 0.40), 302.4634, 4),
    (59, "vega (exemplo do vomma)", lambda: pv.GVega(90, 130, 0.75, 0.05, 0, 0.28), 11.3158, 4),
    (59, "vomma", lambda: pv.GDvegaDvol(90, 130, 0.75, 0.05, 0, 0.28), 92.3444, 4),
    (66, "theta put índice", lambda: pv.GTheta("p", 430, 405, 0.0833, 0.07, 0.02, 0.20), -31.1924, 4),
    # p. 68 usa n(d1) arredondado para 0,2190 no cálculo; diferença de 4e-4
    (68, "theta sem drift", lambda: pv.GThetaDriftLess(430, 405, 0.0833, 0.07, 0.02, 0.20), -32.486, 3),
    (70, "rho call", lambda: pv.GRho("c", 72, 75, 1, 0.09, 0.09, 0.19), 38.7325, 4),
    (73, "phi put índice", lambda: pv.GPhi("p", 733, 453, 0.5, 0.1068, 0.03, 0.28), 1.6180, 4),
    (75, "carry rho put", lambda: pv.GCarry("p", 500, 490, 0.25, 0.08, 0.03, 0.15), -42.2254, 4),
    (78, "prob. exercício put futuro", lambda: pv.GInTheMoneyProbability("p", 100, 95, 0.25, 0, 0.12), 0.2047, 4),
    (84, "Black-76 exato (aprox. ATM)", lambda: G("p", 70, 70, 0.25, 0.05, 0, 0.28), 3.8579, 4),
]


@pytest.mark.parametrize("pag,desc,fn,esperado,casas", CASOS, ids=[f"p{c[0]}-{c[1]}" for c in CASOS])
def test_exemplo_do_livro(pag, desc, fn, esperado, casas):
    got = fn()
    assert round(got, casas) == pytest.approx(esperado, abs=10 ** -casas * 1.01), f"p. {pag} {desc}: {got:.6f}"


def test_saddle_point_coordenadas():
    # p. 41-42: T = 1/(2(sigma^2 + 2b - r)) = 2,0833 e S = 256,7086
    X, r, b, v = 500, 0.08, 0.08, 0.40
    T = 1 / (2 * (v * v + 2 * b - r))
    S = X * math.exp((-b - 1.5 * v * v) * T)
    assert round(T, 4) == 2.0833 and round(S, 4) == 256.7086
    assert round(pv.GGamma(S, X, T, r, b, v), 4) == 0.0023


def test_theta_vega_relacao():
    # p. 68: theta sem drift = -vega sigma / (2T)
    S, X, T, r, b, v = 430, 405, 0.0833, 0.07, 0.02, 0.20
    assert pv.GThetaDriftLess(S, X, T, r, b, v) == pytest.approx(-pv.GVega(S, X, T, r, b, v) * v / (2 * T), rel=1e-12)
