"""Cap. 13 — distribuições normais uni, bi e trivariadas."""
import itertools
import math
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.stats import norm

sys.path.insert(0, str(Path(__file__).parent))
import haug  # noqa: E402
from helpers import bvn_exact, tvn_exact  # noqa: E402

D = haug.load("Distributions")
Dc = haug.load("Distributions", corrigido=True)


def test_exemplo_hastings_p468():
    d1 = (math.log(88 / 90) + (0.1 + 0.4 ** 2 / 2) * 0.5) / (0.4 * math.sqrt(0.5))
    assert d1 == pytest.approx(0.2387, abs=5e-5)
    k = 1 / (1 + 0.33267 * d1)
    n = math.exp(-d1 * d1 / 2) / math.sqrt(2 * math.pi)
    v = 1 - n * (0.4361836 * k - 0.1201676 * k * k + 0.9372980 * k ** 3)
    assert v == pytest.approx(0.5943, abs=1e-4)
    assert D.CND(d1) == pytest.approx(norm.cdf(d1), abs=1e-15)


def test_precisao_univariada():
    xs = np.linspace(-8, 8, 321)
    assert max(abs(D.CND(x) - norm.cdf(x)) for x in xs) < 1e-15
    assert max(abs(D.CND2(x) - norm.cdf(x)) for x in xs) < 1e-7  # "seis casas" (p. 468)


def test_moro_dentro_de_7_desvios_so_com_correcao():
    """p. 469: Moro com erro < 3e-9 até 7 desvios. Vale para a versão
    corrigida (E1); a original erra até 2,2 em x."""
    xs = np.linspace(-7, 0, 141)  # cauda de baixo: u com precisão relativa plena
    assert max(abs(Dc.CNDEV(norm.cdf(x)) - x) for x in xs) < 3e-9
    assert max(abs(D.CNDEV(norm.cdf(x)) - x) for x in xs) > 1


PTS = [-3, -1.5, -0.5, 0, 0.5, 1.5, 3]
RHOS = [-0.99, -0.9, -0.5, -0.1, 0, 0.1, 0.5, 0.9, 0.99]
GRADE = list(itertools.product(PTS, PTS, RHOS))


@pytest.fixture(scope="module")
def exatos():
    return {k: bvn_exact(*k) for k in GRADE}


@pytest.mark.parametrize("f,tol", [("CBND", 1e-14), ("CBND4", 1e-8), ("CBND3", 1e-6)])
def test_bivariadas_precisao(exatos, f, tol):
    assert max(abs(getattr(D, f)(*k) - v) for k, v in exatos.items()) < tol


def test_E21_drezner78_nao_tem_seis_casas_com_rho_alto(exatos):
    """p. 471 afirma seis casas para Drezner (1978). Vale até |ρ| ≈ 0,8; o
    erro chega a 4,9e-5 com |ρ| = 0,9 e 3,9e-3 com |ρ| = 0,99. O CD não usa
    CBND2 em nenhuma fórmula de preço."""
    err = lambda r: max(abs(D.CBND2(a, b, r) - exatos[(a, b, r)]) for a in PTS for b in PTS)
    assert err(0.5) < 1e-6 and err(-0.5) < 1e-6
    assert err(0.9) > 1e-5 and err(0.99) > 1e-3 and err(-0.99) > 1e-3


@pytest.mark.parametrize("g", [(0.5, -0.3, 1.2, 0.3, -0.2, 0.6), (0, 0, 0, 0.5, 0.5, 0.5),
                               (-1, 1, 0.5, 0.9, -0.4, -0.3), (2, 2, 2, -0.5, -0.4, 0.3),
                               (-2, 0.3, 1, 0.95, 0.9, 0.9)])
def test_trivariada_genz(g):
    assert D.CTND(*g) == pytest.approx(tvn_exact(*g), abs=1e-12)
