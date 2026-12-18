"""Cap. 10 — opções de commodities e energia."""
import math
import sys
from pathlib import Path

import pytest
from scipy.stats import norm

sys.path.insert(0, str(Path(__file__).parent))
import haug  # noqa: E402
from ref_miltersen import ms_fechada_livro, ms_option, ms_variancias  # noqa: E402

E = haug.load("EnergyOptions")


def black(cp, F, X, T, v):
    d1 = (math.log(F / X) + v * v * T / 2) / (v * math.sqrt(T))
    d2 = d1 - v * math.sqrt(T)
    if cp == "c":
        return F * norm.cdf(d1) - X * norm.cdf(d2)
    return X * norm.cdf(-d2) - F * norm.cdf(-d1)


def test_exemplo_valor_forward_energia_p399():
    rj, j, n = 0.05, 365, 90
    v = 35 * math.exp(-0.04 * 0.5) * sum((1 + rj / j) ** -k for k in range(1, n + 1)) / n
    assert v == pytest.approx(34.0940, abs=5e-5)


def test_exemplo_black76F_p401():
    for cp in "cp":
        assert E.BlackScholesForward(cp, 19, 19, 0.75, 1, 0.1, 0.28) == pytest.approx(1.6591, abs=5e-5)


def test_exemplo_energy_swaption_p403():
    Tb = 0.5 + 17 / 365
    assert E.EnergySwaption("c", 33, 35, 0.5, Tb, 0.05, 0.05, 365, 92, 0.18) == pytest.approx(0.8761, abs=5e-5)
    Tm = Tb + 46 / 365
    assert E.EnergySwaptionApproximation("c", 33, 35, 0.5, Tm, 0.05, 0.18) == pytest.approx(0.8761, abs=5e-5)


@pytest.mark.parametrize("cp", "cp")
@pytest.mark.parametrize("X", [25, 33, 41])
def test_energy_swaption_soma_descontada(cp, X):
    """Pagamento diário no período de entrega, descontado ponto a ponto."""
    F, T, Tb, rj, rb, j, n, v = 33, 0.5, 0.55, 0.06, 0.05, 365, 92, 0.25
    pv = math.exp(-rb * Tb) * sum((1 + rj / j) ** -k for k in range(1, n + 1)) / n
    assert E.EnergySwaption(cp, F, X, T, Tb, rj, rb, j, n, v) == pytest.approx(pv * black(cp, F, X, T, v), rel=1e-12)


def test_paridade_e_preco_implicito():
    F, X, T, Tb, rj, rb, j, n, v = 33, 35, 0.5, 0.55, 0.05, 0.05, 365, 92, 0.18
    c = E.EnergySwaption("c", F, X, T, Tb, rj, rb, j, n, v)
    p = E.EnergySwaption("p", F, X, T, Tb, rj, rb, j, n, v)
    assert E.ImpliedSwapPrice(c, p, X, Tb, rj, rb, j, n) == pytest.approx(F, rel=1e-12)


PAR = (0.266, 0.249, 0.0096, 0.0964, 0.805, 0.1243, 1.045, 0.2)
TAB10_1 = {
    (0.25, 0.25): [(15.3430, 15.3430, 15.1918), (4.9744, 4.9744, 4.5669), (0.9159, 0.9159, 0.6896)],
    (0.25, 0.3): [(15.3430, 15.3047, 15.1424), (4.9744, 4.9619, 4.4170), (0.9159, 0.9136, 0.6131)],
    (0.25, 0.5): [(15.3430, 15.1524, 15.0049), (4.9744, 4.9126, 3.9251), (0.9159, 0.9045, 0.3903)],
    (0.5, 1.0): [(16.1917, 15.7919, 15.0787), (6.9423, 6.7709, 4.7245), (2.3311, 2.2735, 0.7972)],
}


@pytest.mark.parametrize("tT", list(TAB10_1))
def test_tabela_10_1(tT):
    t, T = tT
    Pt = math.exp(-0.05 * t)
    for X, (b76, b76f, msv) in zip((80, 95, 110), TAB10_1[tT]):
        assert E.Black76("c", 95, X, t, 0.05, 0.266) == pytest.approx(b76, abs=5e-5)
        assert E.BlackScholesForward("c", 95, X, t, T, 0.05, 0.266) == pytest.approx(b76f, abs=5e-5)
        assert ms_option("c", 95, X, t, T, Pt, *PAR) == pytest.approx(msv, abs=5e-5)


@pytest.mark.parametrize("tT", [(0.25, 0.3), (0.5, 1.0), (1.0, 3.0), (2.0, 2.5)])
def test_ms_fechada_igual_integral(tT):
    a = ms_variancias(*tT, *PAR)
    b = ms_fechada_livro(*tT, *PAR)
    assert b[0] == pytest.approx(a[0], rel=1e-10)
    assert b[1] == pytest.approx(a[1], rel=1e-8)


def test_E17_vetor_sigma_f_nao_unitario():
    """Terceira componente de σ_f (p. 408): o livro divide por √(1-ρ²_Sε);
    o certo é (1-ρ²_Sε) para ||σ_f|| = σ_f. Efeito desprezível na Tabela 10-1."""
    rse, rsf, ref = 0.805, 0.0964, 0.1243
    a = (ref - rse * rsf) / math.sqrt(1 - rse ** 2)
    c_livro = math.sqrt(1 - rsf ** 2 - (ref - rse * rsf) ** 2 / math.sqrt(1 - rse ** 2))
    assert rsf ** 2 + a ** 2 + c_livro ** 2 != pytest.approx(1, abs=1e-4)


def test_O12_rho_energy_swaption():
    a = (33, 35, 0.5, 0.5466, 0.05, 0.05, 365, 92, 0.18)
    F, X, T, Tb, rj, rb, j, n, v = a
    h = 1e-5
    par = (E.EnergySwaption("c", F, X, T, Tb, rj + h, rb + h, j, n, v)
           - E.EnergySwaption("c", F, X, T, Tb, rj - h, rb - h, j, n, v)) / (2 * h) / 100
    assert E.EEnergySwaption("fr", "c", *a) == pytest.approx(-0.004783, abs=1e-6)
    assert abs(E.EEnergySwaption("fr", "c", *a) - par) > 1e-3
    Ec = haug.load("EnergyOptions", corrigido=True)
    assert Ec.EEnergySwaption("fr", "c", *a) == pytest.approx(par, rel=1e-3)


@pytest.mark.parametrize("flag", ["d", "g", "v", "t"])
def test_gregas_energy_swaption_coerentes(flag):
    a = (33, 35, 0.5, 0.5466, 0.05, 0.05, 365, 92, 0.18)
    F, X, T, Tb, rj, rb, j, n, v = a
    S = lambda **k: E.EnergySwaption("c", k.get("F", F), X, k.get("T", T), k.get("Tb", Tb), rj, rb, j, n, k.get("v", v))
    h = 1e-3
    ref = {"d": (S(F=F + h) - S(F=F - h)) / (2 * h),
           "g": (S(F=F + h) - 2 * S() + S(F=F - h)) / h ** 2,
           "v": (S(v=v + 1e-4) - S(v=v - 1e-4)) / 2e-4 / 100,
           "t": S(T=T - 1 / 365, Tb=Tb - 1 / 365) - S()}[flag]
    assert E.EEnergySwaption(flag, "c", *a, 0.01) == pytest.approx(ref, rel=2e-3)
