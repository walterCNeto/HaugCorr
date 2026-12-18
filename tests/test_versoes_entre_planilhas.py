"""Funções auxiliares repetidas em várias planilhas: as versões divergentes."""
import math

import pytest

import haug

GRUPO2 = ["EnergyOptions", "FxLinked", "JumpDiffusion", "SkewnessKurtosis", "TwoAssetBarriers", "TwoAssets", "VariousExotic"]
pv = haug.load("PlainVanilla")


@pytest.mark.parametrize("wb", GRUPO2)
def test_E5_saddle_gamma_segunda_versao(wb):
    m, mc = haug.load(wb), haug.load(wb, corrigido=True)
    X, T, r, b, v = 100, 1.0, 0.08, 0.02, 0.30
    if hasattr(m, "GSaddleGamma"):
        assert abs(m.GSaddleGamma(X, T, r, b, v) - pv.GSaddleGamma(X, T, r, b, v)) > 1e-4
        assert mc.GSaddleGamma(X, T, r, b, v) == pytest.approx(pv.GSaddleGamma(X, T, r, b, v), rel=1e-14)
        assert m.GSaddleGamma(X, T, 0.05, 0.05, v) == pytest.approx(pv.GSaddleGamma(X, T, 0.05, 0.05, v), rel=1e-12)


@pytest.mark.parametrize("wb", GRUPO2)
def test_E6_bs_variancia_call_com_sinal_trocado(wb):
    m, mc = haug.load(wb), haug.load(wb, corrigido=True)
    args = (100, 95, 0.5, 0.05, 0.02, 0.09)
    ref = pv.GBlackScholes("c", 100, 95, 0.5, 0.05, 0.02, 0.3)
    if hasattr(m, "GBlackScholesVariance"):
        assert m.GBlackScholesVariance("c", *args) == pytest.approx(-ref, rel=1e-12)
        assert mc.GBlackScholesVariance("c", *args) == pytest.approx(ref, rel=1e-12)
        assert m.GBlackScholesVariance("p", *args) == pytest.approx(pv.GBlackScholes("p", 100, 95, 0.5, 0.05, 0.02, 0.3), rel=1e-12)


@pytest.mark.parametrize("wb", GRUPO2)
def test_vanna_reescrita_equivalente(wb):
    m = haug.load(wb)
    for S in (80, 100, 125):
        assert m.GDdeltaDvol(S, 100, 0.7, 0.06, 0.01, 0.25) == pytest.approx(pv.GDdeltaDvol(S, 100, 0.7, 0.06, 0.01, 0.25), rel=1e-13)


def test_rho_futuros_convencoes():
    # PlainVanilla: rho do futuro com b = 0; segunda versão: dV/dr com b fixo (ambas -T V)
    m = haug.load("EnergyOptions")
    S, X, T, r, v = 100, 95, 0.5, 0.05, 0.3
    assert m.GRhoFO("c", S, X, T, r, 0, v) == pytest.approx(pv.GRhoFO("c", S, X, T, r, 0, v), rel=1e-14)
    b = 0.03
    h = 1e-6
    num = (pv.GBlackScholes("c", S, X, T, r + h, b, v) - pv.GBlackScholes("c", S, X, T, r - h, b, v)) / (2 * h)
    assert m.GRhoFO("c", S, X, T, r, b, v) == pytest.approx(num, rel=1e-6)


def test_O3_CBND4_nas_asiaticas_estoura_indice():
    from haug._vba import VBAError

    a, ac = haug.load("Asians"), haug.load("Asians", corrigido=True)
    with pytest.raises(VBAError):
        a.CBND4(-1, 0.5, 0.3)
    for x, y, rho in [(-1, 0.5, 0.3), (0.2, -0.4, -0.8), (1.5, 1.1, 0.9)]:
        assert ac.CBND4(x, y, rho) == pytest.approx(pv.CBND4(x, y, rho), rel=1e-14)
