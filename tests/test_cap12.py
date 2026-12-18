"""Cap. 12 — volatilidade e correlação."""
import math
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy import stats

sys.path.insert(0, str(Path(__file__).parent))
import haug  # noqa: E402
from haug._vba import as_range  # noqa: E402

V = haug.load("VolatiltyCorrelation")
Vc = haug.load("VolatiltyCorrelation", corrigido=True)
PV = haug.load("PlainVanilla")

# Tabela 12-1 (conferida pelas colunas de log-variações impressas)
C = [132.5, 133.5, 135, 133, 133, 137, 135, 135, 142.5, 143, 144.5, 145, 146, 149, 148, 147, 147, 147, 145, 145, 150]
H = [132.5, 134, 136, 137, 136, 137, 136.5, 136, 143.5, 145, 147, 147.5, 147, 150, 149, 149.5, 147.5, 149, 147.5, 145, 150]
L = [131, 131, 134, 133, 133, 133, 135, 135, 137, 142, 142, 145, 143, 148, 146.5, 147, 146, 146.5, 144.5, 144, 143.5]
col = lambda x: as_range([[v] for v in x])
LR = np.diff(np.log(C))
HL = np.log(np.array(H) / np.array(L))


def test_tabela_12_1_colunas_impressas():
    impresso_lr = [0.007519, 0.011173, -0.014926, 0.000000, 0.029632, -0.014706, 0.000000, 0.054067, 0.003503,
                   0.010435, 0.003454, 0.006873, 0.020340, -0.006734, -0.006780, 0, 0, -0.013699, 0, 0.033902]
    impresso_hl = [0.011385, 0.022642, 0.014815, 0.029632, 0.022306, 0.029632, 0.011050, 0.007380, 0.046354,
                   0.020907, 0.034606, 0.017094, 0.027588, 0.013423, 0.016921, 0.016864, 0.010222, 0.016921,
                   0.020549, 0.006920, 0.044300]
    assert LR == pytest.approx(impresso_lr, abs=1.5e-6)
    assert HL == pytest.approx(impresso_hl, abs=1.5e-6)


def test_exemplo_close_vol_p445():
    assert V.CloseVolatility(col(C)) == pytest.approx(LR.std(ddof=1) * math.sqrt(252), rel=1e-12)
    assert V.CloseVolatility(col(C)) == pytest.approx(0.2743, abs=5e-5)


def test_E19_parkinson_linear():
    """Eq. (12.2) aplica o coeficiente 1/(2√ln2) à média dos ranges. Parkinson
    (1980) usa a média dos quadrados: σ² = Σ ln²(H/L)/(4n ln2). Como
    E[range] = √(8/π)σ, a versão do livro subestima σ em 1 − √(8/π)/(2√ln2)
    = 4,2% mesmo com monitoramento contínuo."""
    assert V.HighLowVolatility(col(H), col(L)) == pytest.approx(0.2004, abs=5e-5)
    fator = math.sqrt(8 / math.pi) / (2 * math.sqrt(math.log(2)))
    assert fator == pytest.approx(0.9583, abs=1e-4)
    park = math.sqrt((HL ** 2).sum() / (4 * len(HL) * math.log(2)) * 252)
    assert Vc.HighLowVolatility(col(H), col(L)) == pytest.approx(park, rel=1e-12)
    # MC: média do estimador em dias simulados (2.000 passos por dia)
    rng = np.random.default_rng(7)
    sig, m, n = 0.02, 2000, 3000
    W = np.cumsum(rng.standard_normal((n, m)) * sig / math.sqrt(m), axis=1)
    W = np.concatenate([np.zeros((n, 1)), W], axis=1)
    rg = W.max(1) - W.min(1)
    livro = rg.mean() / (2 * math.sqrt(math.log(2))) / sig
    park = math.sqrt((rg ** 2).mean() / (4 * math.log(2))) / sig
    assert livro < 0.96 and abs(park - 1) < 0.03


def test_E20_high_low_close():
    """O livro (p. 449) usa n = 20: 20 log-variações de fechamento e os 20
    ranges dos mesmos dias (2 a 21), dando 0,2038. O código soma os 21
    ranges e divide por 21, dando 0,2009."""
    k = 2 * math.log(2) - 1
    livro = math.sqrt((0.5 * (HL[1:] ** 2).sum() - k * (LR ** 2).sum()) / 20 * 252)
    assert livro == pytest.approx(0.2038, abs=5e-5)
    assert V.HighLowCloseVolatility(col(H), col(L), col(C)) == pytest.approx(0.2009, abs=5e-5)
    assert Vc.HighLowCloseVolatility(col(H), col(L), col(C)) == pytest.approx(livro, rel=1e-12)


def test_exemplo_ewma_p450():
    lam = 0.94
    s2 = LR[0] ** 2
    for x in LR[1:]:
        s2 = lam * s2 + (1 - lam) * x * x
    assert V.ExponentiallyWeightedVol(col(C), lam) == pytest.approx(math.sqrt(s2 * 252), rel=1e-12)
    assert V.ExponentiallyWeightedVol(col(C), lam) == pytest.approx(0.2456, abs=5e-5)


def test_exemplo_intervalo_confianca_p451():
    s, a, n = 0.2743, 0.05, 20
    lo = s * math.sqrt((n - 1) / stats.chi2.isf(a / 2, n - 1))
    hi = s * math.sqrt((n - 1) / stats.chi2.isf(1 - a / 2, n - 1))
    assert V.ConfidenceIntervalVolatility(a, n, s, "L") == pytest.approx(lo, rel=1e-9)
    assert V.ConfidenceIntervalVolatility(a, n, s, "U") == pytest.approx(hi, rel=1e-9)
    assert (lo, hi) == pytest.approx((0.2086, 0.4006), abs=5e-5)


def test_exemplos_vol_implicita_p456_457():
    c = 2.82
    bs = c * math.sqrt(2 * math.pi) / (59 * math.sqrt(0.25))
    assert bs == pytest.approx(0.2396, abs=5e-5)
    assert PV.GImpliedVolatilityNR("c", 59, 60, 0.25, 0.067, 0.067, c, 1e-10) == pytest.approx(0.2399, abs=5e-5)
    S, X, T, r, p = 108, 100, 0.5, 0.105, 5.08
    A, B = X * math.exp(-r * T), S * math.exp(-r * T)
    cm = math.sqrt(2 * math.pi / T) / (A + B) * (p - (A - B) / 2 + math.sqrt((p - (A - B) / 2) ** 2 - (A - B) ** 2 / math.pi))
    assert cm == pytest.approx(0.2990, abs=5e-5)
    assert PV.GImpliedVolatilityNR("p", S, X, T, r, 0, p, 1e-10) == pytest.approx(0.3000, abs=5e-5)


def test_exemplos_vol_forward_e_limite_p458():
    assert V.ImpliedForwardVolatility(0.15, 0.12, 0.25, 0.5) == pytest.approx(0.0794, abs=5e-5)
    v1, v2 = 0.15, 0.12
    assert V.ImpliedForwardVolatility(v1, v2, 0.25, 0.5) ** 2 * 0.25 == pytest.approx(v2 * v2 * 0.5 - v1 * v1 * 0.25, rel=1e-12)
    assert V.LowerBoundaryVolatility(0.15, 0.25, 0.5) == pytest.approx(0.1061, abs=5e-5)


def test_exemplo_correlacao_implicita_p462():
    assert V.ImpliedCorCurOpt(0.149, 0.153, 0.123) == pytest.approx(0.6685, abs=5e-5)


def test_basket_volatility():
    w = np.array([0.5, 0.3, 0.2])
    v = np.array([0.2, 0.3, 0.25])
    rho = np.array([[1, 0.4, 0.2], [0.4, 1, 0.6], [0.2, 0.6, 1]])
    ref = math.sqrt(w @ (np.outer(v, v) * rho) @ w)
    assert V.BasketVolatility(as_range(w.tolist()), as_range(v.tolist()), as_range(rho.tolist())) == pytest.approx(ref, rel=1e-12)


def test_correlacao_assimetria_curtose_historicas():
    rng = np.random.default_rng(3)
    a = 100 * np.exp(np.cumsum(rng.normal(0, 0.01, 60)))
    b = 50 * np.exp(np.cumsum(rng.normal(0, 0.02, 60)))
    la, lb = np.diff(np.log(a)), np.diff(np.log(b))
    assert V.HistoricalCorrelation(col(a), col(b)) == pytest.approx(np.corrcoef(la, lb)[0, 1], rel=1e-12)
    assert V.HistoricalSkewness(col(a)) == pytest.approx(stats.skew(la, bias=False), rel=1e-10)
    assert V.HistoricalKurtosis(col(a)) == pytest.approx(stats.kurtosis(la, bias=False) + 3, rel=1e-10)


def test_volatility_cone():
    p = 5
    rol = [np.diff(np.log(C[j:j + p + 1])).std(ddof=1) * math.sqrt(252) for j in range(len(C) - p)]
    out = [x[0] for x in V.VolatilityCone(col(C), p)]
    assert out == pytest.approx([min(rol), max(rol), np.mean(rol), rol[-1]], rel=1e-12)
