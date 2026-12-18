"""Cap. 11 — derivativos de juros."""
import math
import sys
from pathlib import Path

import pytest
from scipy.optimize import brentq
from scipy.stats import norm

sys.path.insert(0, str(Path(__file__).parent))
import haug  # noqa: E402
from ref_rates import (bdt_americana_call_zero, bdt_completo, bdt_yield_only,  # noqa: E402
                       vasicek_option, vasicek_zcb)

I = haug.load("InterestRateDerivatives")
E = haug.load("EnergyOptions")  # Black76


def test_exemplo_fra_p414():
    r1, r2, t1, t2, B = 0.06, 0.07, 91, 183, 360
    fra = ((1 + r2 * t2 / B) / (1 + r1 * t1 / B) - 1) * B / (t2 - t1)
    assert fra == pytest.approx(0.0787, abs=5e-5)


def test_exemplo_fra_sintetico_p415():
    fraf, spot, swl, t1, t2 = 0.06, 7, 400, 90, 180
    sws = 600  # eq. (11.2): (Spot + ShortFXSwap)/(Spot + LongFXSwap)
    fra = ((spot + sws / 10000) / (spot + swl / 10000) * (1 + fraf * (t2 - t1) / 365) - 1) * 360 / (t2 - t1)
    assert fra == pytest.approx(0.0707, abs=5e-5)


def test_exemplo_convexidade_eurodollar_p416():
    """O livro lista F = 96,50 nos parâmetros, mas usa 95,50 no texto e no
    resultado (95,8437)."""
    assert I.MMFutures(95.5, 6, 0.015, 360, 90, 0.04) == pytest.approx(95.8437, abs=5e-5)


def test_exemplo_put_eurodollar_p420():
    assert I.MoneyMarketFuturesOption("p", 94.52, 94.25, 0.25, 0.05, 0.23) == pytest.approx(0.1428, abs=5e-5)
    y, X = 100 - 94.52, 100 - 94.25
    assert I.MoneyMarketFuturesOption("p", 94.52, 94.25, 0.25, 0.05, 0.23) == pytest.approx(
        E.Black76("c", y, X, 0.25, 0.05, 0.23), rel=1e-12)


def test_exemplo_caplet_p422():
    v = 1e8 * (182 / 360) / (1 + 0.08 * 182 / 360) * E.Black76("c", 0.08, 0.08, 0.5, 0.07, 0.28)
    assert v == pytest.approx(295995, abs=1)


def test_exemplo_swaption_p423():
    assert I.Swaption("c", 4, 2, 0.07, 0.075, 2, 0.06, 0.2) == pytest.approx(0.017964, abs=5e-7)
    assert E.Black76("c", 0.07, 0.075, 2, 0.06, 0.2) == pytest.approx(0.005227, abs=5e-7)


@pytest.mark.parametrize("cp", "cp")
def test_swaption_soma_de_fluxos(cp):
    F, X, T, r, v, t1, m = 0.07, 0.065, 1.5, 0.05, 0.25, 5, 4
    ann = sum((1 + F / m) ** -k for k in range(1, t1 * m + 1)) / m
    assert I.Swaption(cp, t1, m, F, X, T, r, v) == pytest.approx(ann * E.Black76(cp, F, X, T, r, v), rel=1e-12)


def test_exemplo_convexidade_cms_p426():
    y, n, s, T = 0.07, 4, 0.18, 5
    P = lambda yy: sum(y / (1 + yy) ** k for k in range(1, n + 1)) + 1 / (1 + yy) ** n
    h = 1e-4
    d1 = (P(y + h) - P(y - h)) / (2 * h)
    d2 = (P(y + h) - 2 * P(y) + P(y - h)) / h ** 2
    assert -d1 == pytest.approx(3.3872, abs=5e-4)
    assert d2 == pytest.approx(15.2933, abs=5e-3)
    adj = -0.5 * d2 / d1 * y * y * (math.exp(s * s * T) - 1)
    assert adj == pytest.approx(0.0019, abs=5e-5)


def test_exemplo_opcao_bond_p428():
    assert E.Black76("p", 122.5, 122, 0.5, 0.05, 0.04) == pytest.approx(1.1155, abs=1e-4)


def test_exemplo_vol_preco_yield_p428():
    assert I.PriceVolToYieldVol(0.09, 6, 0.08) == pytest.approx(0.2025, abs=5e-5)
    assert I.YieldVolToPriceVol(0.2025, 6, 0.08) == pytest.approx(0.09, rel=1e-12)
    assert 0.015 * 94.53 / 5.47 == pytest.approx(0.2592, abs=5e-5)


@pytest.mark.parametrize("D,mod", [(1, 0.6929), (2, 1.3857), (3, 2.0783), (4, 2.7707),
                                   (5, 3.4628), (6, 4.1545), (7, 4.8457), (8, 5.5364)])
def test_tabela_11_1_schaefer_schwartz(D, mod):
    assert E.Black76("c", 100, 100, 2, 0.1, 0.12) == pytest.approx(5.5364, abs=5e-5)
    assert E.Black76("c", 100, 100, 2, 0.1, 0.015 * D) == pytest.approx(mod, abs=5e-5)


@pytest.mark.parametrize("cp", "cp")
@pytest.mark.parametrize("X", [85, 92, 96])
def test_vasicek_contra_esperanca_gaussiana(cp, X):
    ref = vasicek_option(cp, 100, X, 3, 2, 0.08, 0.09, 0.05, 0.03)
    assert I.VasicekBondOption(cp, 100, X, 3, 2, 0.08, 0.09, 0.05, 0.03) == pytest.approx(ref, rel=1e-9)


def test_exemplo_vasicek_p431():
    assert I.VasicekBondOption("c", 100, 92, 3, 2, 0.08, 0.09, 0.05, 0.03) == pytest.approx(1.43, abs=5e-3)
    assert I.VasicekBondPrice(0, 3, 0.08, 0.09, 0.05, 0.03) == pytest.approx(vasicek_zcb(0.08, 0.09, 0.05, 0.03, 3), rel=1e-12)
    assert I.VasicekBondPrice(0, 2, 0.08, 0.09, 0.05, 0.03) == pytest.approx(0.8523, abs=5e-5)
    assert I.VasicekBondPrice(0, 3, 0.08, 0.09, 0.05, 0.03) == pytest.approx(0.7878, abs=5e-5)


def test_exemplo_vasicek_cupom_jamshidian_p432():
    T, th, k, s, r0, X = 4, 0.10, 0.05, 0.03, 0.09, 99.5
    datas = [4.5, 5, 5.5, 6, 6.5, 7]
    fluxos = [4, 4, 4, 4, 4, 104]
    bond = lambda r: sum(c * I.VasicekBondPrice(T, t, r, th, k, s) for c, t in zip(fluxos, datas))
    rstar = brentq(lambda r: bond(r) - X, 0.0, 0.3, xtol=1e-14)
    assert rstar == pytest.approx(0.080050, abs=5e-6)
    Xi = [c * I.VasicekBondPrice(T, t, 0.080050, th, k, s) for c, t in zip(fluxos, datas)]
    assert Xi == pytest.approx([3.8427, 3.6910, 3.5452, 3.4055, 3.2717, 81.7440], abs=2e-4)
    opts = [I.VasicekBondOption("c", c, xi, t, T, r0, th, k, s) for c, xi, t in zip(fluxos, Xi, datas)]
    assert opts == pytest.approx([0.0256, 0.0493, 0.0713, 0.0917, 0.1105, 3.3219], abs=5e-5)
    assert sum(opts) == pytest.approx(3.6703, abs=5e-5)


ZEROS = [0.09, 0.095, 0.10, 0.105, 0.11]
VOLS = [0.24, 0.22, 0.20, 0.18, 0.16]


def test_bdt_tres_primeiros_niveis_p437_440():
    R = bdt_completo(ZEROS, VOLS)
    assert [round(x, 4) for x in R[1]] == [0.0787, 0.1222]
    assert R[2] == pytest.approx([0.0747, 0.1076, 0.1550], abs=1.5e-4)
    assert R[3] == pytest.approx([0.0762, 0.1021, 0.1367, 0.1831], abs=1.5e-4)


def test_E18_bdt_quarto_nivel_calibrado_a_17pct():
    """O nível 4 da árvore do livro (7,12% … 22,99%) reprecifica o zero de
    5 anos (59,35), mas implica vol do yield de 17%, não os 16% da
    Tabela 11-2. Calibrado a 16%, a call americana vale 2,0808 (livro 2,18)."""
    R = bdt_completo(ZEROS, VOLS)
    c, zt = bdt_americana_call_zero(R, 5, 85.5, 4)
    assert zt[0][0] == pytest.approx(59.35, abs=5e-3)
    assert c == pytest.approx(2.0808, abs=1e-4)
    B = [r[:] for r in R]
    B[4] = [0.0712, 0.0954, 0.1279, 0.1715, 0.2299]
    cb, ztb = bdt_americana_call_zero(B, 5, 85.5, 4)
    assert cb == pytest.approx(2.18, abs=5e-3)
    Sd, Su = ztb[1]
    vy = 0.5 * math.log(((100 / Su) ** 0.25 - 1) / ((100 / Sd) ** 0.25 - 1))
    assert vy == pytest.approx(0.17, abs=5e-4)
    R17 = bdt_completo(ZEROS, VOLS[:4] + [0.17])
    assert bdt_americana_call_zero(R17, 5, 85.5, 4)[0] == pytest.approx(2.18, abs=5e-3)


@pytest.mark.parametrize("v,n,T", [(0.2, 5, 3), (0.1, 9, 5), (0.3, 4, 1)])
def test_bdt_yield_only_contra_recalibracao(v, n, T):
    zs = [0.06 + 0.002 * i for i in range(n + 1)]
    ref = bdt_yield_only(v, n, T, zs)
    cd = I.BDTYieldOnly("r", v, n, T, zs, [0] * (n + 1))
    for i in range(n + 1):
        for j in range(i + 1):
            assert cd(j + 1, i + 1) == pytest.approx(ref[i][j], abs=1e-8)
