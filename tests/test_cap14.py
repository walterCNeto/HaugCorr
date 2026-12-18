"""Cap. 14 — fórmulas úteis: interpolação, conversão de taxas, risco-retorno."""
import math
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.interpolate import CubicSpline as SciSpline
from scipy.interpolate import lagrange
from scipy.stats import chi2

sys.path.insert(0, str(Path(__file__).parent))
import haug  # noqa: E402
from haug._vba import as_range  # noqa: E402

IP = haug.load("Interpolation")
col = lambda x: as_range([[v] for v in x])

T = [1, 2, 3, 4, 5, 7, 10]
R = [0.05, 0.056, 0.063, 0.072, 0.075, 0.078, 0.08]


def test_exemplos_linear_loglinear_p487():
    assert IP.EInterpolation(col(T), col(R), 3.5, 1) == pytest.approx(0.0675, abs=5e-7)
    assert IP.EInterpolation(col(T), col(R), 3.5, 2) == pytest.approx(0.06735, abs=5e-6)
    assert IP.EInterpolation(col(T), col(R), 3.5, 2) == pytest.approx(math.sqrt(0.063 * 0.072), rel=1e-12)


def test_exemplo_exponencial_fd_p488():
    D1, D2 = 1 / 1.063 ** 3, 1 / 1.072 ** 4
    Di = D1 ** (3.5 / 3 * (4 - 3.5)) * D2 ** (3.5 / 4 * (3.5 - 3))
    assert (round(D1, 4), round(D2, 4), round(Di, 4)) == (0.8325, 0.7572, 0.7957)


@pytest.mark.parametrize("x", [1.2, 2.5, 3.5, 4.2, 6, 8.5, 9.9])
def test_cubica_lagrange(x):
    k = max(2, min(np.searchsorted(T, x, side="right"), len(T) - 2))
    idx = slice(k - 2, k + 2)
    ref = lagrange(np.array(T[idx], float), np.array(R[idx]))(x)
    assert IP.CubicInterpolation(col(T), col(R), x) == pytest.approx(ref, rel=1e-10)
    assert IP.EInterpolation(col(T), col(R), x, 3) == pytest.approx(ref, rel=1e-10)


def test_spline_natural():
    xs = [1.5, 2.2, 3.5, 4.9, 6.1, 9.0]
    ref = SciSpline(T, R, bc_type="natural")(xs)
    out = IP.CubicSpline(col(T), col(R), col(xs))
    vals = [out(i, 1) if hasattr(out, "lb") and len(out.lb) == 2 else v for i, v in enumerate(xs, 1)]
    assert vals == pytest.approx(list(ref), rel=1e-12)


def test_exemplo_2d_p490():
    """O exemplo interpola variâncias e tira a raiz (6,60%). O VBA interpola
    linearmente a matriz que recebe; passando variâncias reproduz o livro,
    passando vols dá 6,50%."""
    vols = [[0.06, 0.08], [0.05, 0.07]]  # linhas: vencimento 0,25 e 0,75; colunas: bond 3 e 5 anos
    var = as_range([[v * v for v in r] for r in vols])
    st, ex = as_range([[3, 5]]), as_range([[0.25], [0.75]])
    assert math.sqrt(IP.TwoDimensionalInterpolation(4, 0.5, st, ex, var)) == pytest.approx(0.0660, abs=5e-5)
    assert IP.TwoDimensionalInterpolation(4, 0.5, st, ex, as_range(vols)) == pytest.approx(0.065, abs=1e-12)


def test_exemplos_conversao_de_taxas_p491_492():
    assert 4 * math.log(1 + 0.08 / 4) == pytest.approx(0.0792, abs=5e-5)
    assert math.exp(0.12) - 1 == pytest.approx(0.1275, abs=5e-5)
    assert (1 + 0.08 / 4) ** 4 - 1 == pytest.approx(0.0824, abs=5e-5)
    assert ((1 + 0.07 / 4) ** (4 / 2) - 1) * 2 == pytest.approx(0.0706, abs=5e-5)
    E = haug.load("EnergyOptions")
    assert E.ConvertingToCCRate(0.08, 4) == pytest.approx(4 * math.log(1.02), rel=1e-12)


def test_exemplo_bootstrap_p493():
    cupons = [0.06, 0.07, 0.075, 0.08, 0.085]
    zeros = []
    for n, c in enumerate(cupons, 1):
        pv = sum(100 * c * math.exp(-zeros[i] * (i + 1)) for i in range(n - 1))
        zeros.append(-math.log((100 - pv) / (100 + 100 * c)) / n)
    assert [round(z, 4) for z in zeros] == [0.0583, 0.0680, 0.0729, 0.0780, 0.0834]


def test_exemplo_sharpe_e_confianca_p494_495():
    """O texto lista r_p = 0,12, mas o retorno do enunciado e da conta é 28%."""
    rp, r, s, n, a = 0.28, 0.05, 0.2743, 20, 0.05
    assert (rp - r) / s == pytest.approx(0.8385, abs=5e-5)
    lo = s * math.sqrt((n - 1) / chi2.isf(a / 2, n - 1))
    hi = s * math.sqrt((n - 1) / chi2.isf(1 - a / 2, n - 1))
    assert ((rp - r) / hi, (rp - r) / lo) == pytest.approx((0.5741, 1.1026), abs=5e-5)
