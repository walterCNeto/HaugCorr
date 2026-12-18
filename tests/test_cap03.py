"""Cap. 3: aproximações analíticas para opções americanas (AmericanApprox.xls)."""
import itertools
import math

import pytest

import haug
from tests.ref_american import american

aa = haug.load("AmericanApprox")
pv = haug.load("PlainVanilla")

F = [90, 100, 110]
TV = [(0.1, 0.15), (0.1, 0.25), (0.1, 0.35), (0.5, 0.15), (0.5, 0.25), (0.5, 0.35)]

# Tabela 3-1 (p. 100) e Tabela 3-2 (p. 107): X = 100, r = 0,1, b = 0
T31_BAW_C = [[0.0206, 1.8771, 10.0089], [0.3159, 3.1280, 10.3919], [0.9495, 4.3777, 11.1679],
             [0.8208, 4.0842, 10.8087], [2.7437, 6.8015, 13.0170], [5.0063, 9.5106, 15.5689]]
T31_B76_C = [[0.0205, 1.8734, 9.9413], [0.3150, 3.1217, 10.3556], [0.9474, 4.3693, 11.1381],
             [0.8069, 4.0232, 10.5769], [2.7026, 6.6997, 12.7857], [4.9329, 9.3679, 15.3080]]
T31_BAW_P = [[10.0000, 1.8770, 0.0410], [10.2533, 3.1277, 0.4562], [10.8787, 4.3777, 1.2402],
             [10.5595, 4.0842, 1.0822], [12.4419, 6.8014, 3.3226], [14.6945, 9.5104, 5.8823]]
T31_B76_P = [[9.9210, 1.8734, 0.0408], [10.2155, 3.1217, 0.4551], [10.8479, 4.3693, 1.2376],
             [10.3192, 4.0232, 1.0646], [12.2149, 6.6997, 3.2734], [14.4452, 9.3679, 5.7963]]
T32_BS02_C = [[0.0205, 1.8757, 10.0000], [0.3151, 3.1256, 10.3725], [0.9479, 4.3746, 11.1578],
              [0.8099, 4.0628, 10.7898], [2.7180, 6.7661, 12.9814], [4.9665, 9.4608, 15.5137]]
T32_BS93_C = [[0.0206, 1.8769, 10.0061], [0.3159, 3.1277, 10.3901], [0.9495, 4.3777, 11.1678],
              [0.8208, 4.0841, 10.8085], [2.7436, 6.8013, 13.0167], [5.0062, 9.5103, 15.5684]]
T32_BS02_P = [[10.0000, 1.8757, 0.0408], [10.2280, 3.1256, 0.4552], [10.8663, 4.3746, 1.2383],
              [10.5406, 4.0628, 1.0689], [12.4097, 6.7661, 3.2932], [14.6445, 9.4608, 5.8374]]
T32_BS93_P = [[10.0000, 1.8769, 0.0410], [10.2530, 3.1277, 0.4562], [10.8785, 4.3777, 1.2402],
              [10.5592, 4.0841, 1.0822], [12.4417, 6.8014, 3.3226], [14.6943, 9.5103, 5.8822]]

TABELAS = [
    ("BAW", "c", T31_BAW_C, aa.BAWAmericanApprox), ("BAW", "p", T31_BAW_P, aa.BAWAmericanApprox),
    ("B76", "c", T31_B76_C, lambda cp, S, X, T, r, b, v: pv.Black76(cp, S, X, T, r, v)),
    ("B76", "p", T31_B76_P, lambda cp, S, X, T, r, b, v: pv.Black76(cp, S, X, T, r, v)),
    ("BS02", "c", T32_BS02_C, aa.BSAmericanApprox2002), ("BS02", "p", T32_BS02_P, aa.BSAmericanApprox2002),
    ("BS93", "c", T32_BS93_C, aa.BSAmericanApprox), ("BS93", "p", T32_BS93_P, aa.BSAmericanApprox),
]


def _grade(fn, cp):
    return [[fn(cp, S, 100, T, 0.1, 0.0, v) for S in F] for T, v in TV]


def _maxdif(a, b):
    return max(abs(round(x, 4) - y) for ra, rb in zip(a, b) for x, y in zip(ra, rb))


@pytest.mark.parametrize("cp,tab", [("c", T31_B76_C), ("p", T31_B76_P)])
def test_tabela_3_1_black76(cp, tab):
    g = _grade(lambda c, S, X, T, r, b, v: pv.Black76(c, S, X, T, r, v), cp)
    if cp == "c":
        # E7b: impresso 15,3080; o correto é 15,3086 (paridade: 15,3086 - 5,7963 = e^{-0,05} x 10)
        assert round(g[5][2], 4) == 15.3086
        g[5][2] = 15.3080
    assert _maxdif(g, tab) < 1.01e-4


@pytest.mark.parametrize("cp,tab", [("c", T32_BS02_C), ("p", T32_BS02_P)])
def test_tabela_3_2_bjerksund_stensland_2002(cp, tab):
    g = _grade(aa.BSAmericanApprox2002, cp)
    if cp == "p":
        # única divergência: put T=0,5 sigma=15% F=90, impresso 10,5406, calculado 10,5400
        assert round(g[3][0], 4) == 10.5400
        g[3][0] = 10.5406
    assert _maxdif(g, tab) < 1.01e-4


@pytest.mark.parametrize("cp,tab", [("c", T31_BAW_C), ("p", T31_BAW_P)])
def test_E7a_tabela_3_1_BAW_ligeiramente_diferente(cp, tab):
    # o código converge para a raiz exata do preço crítico; os valores impressos
    # ficam até 2,8e-3 acima (provável versão anterior do cálculo)
    d = _maxdif(_grade(aa.BAWAmericanApprox, cp), tab)
    assert 1e-4 < d < 3e-3


@pytest.mark.parametrize("cp,tab", [("c", T32_BS93_C), ("p", T32_BS93_P)])
def test_E7_tabela_3_2_coluna_BS93_contem_valores_do_BAW(cp, tab):
    assert _maxdif(_grade(aa.BAWAmericanApprox, cp), tab) < 1.01e-4  # a coluna é o BAW
    bs93 = _grade(aa.BSAmericanApprox, cp)
    assert _maxdif(bs93, tab) > 0.05  # o BS-1993 verdadeiro é bem menor


def test_exemplo_bs93_p103():
    assert round(aa.BSAmericanApprox("c", 42, 40, 0.75, 0.04, -0.04, 0.35), 4) == 5.2704
    assert round(pv.GBlackScholes("c", 42, 40, 0.75, 0.04, -0.04, 0.35), 4) == 5.0975


# Tabela 3-3 (p. 110): perpétuas, X = 100, r = 0,1, b = 0,02
T33 = {0.10: [4.3229, 6.6426, 9.7027, 13.6174, 18.5035, 24.4804, 31.6700],
       0.15: [6.8933, 9.7777, 13.3089, 17.5358, 22.5052, 28.2622, 34.8503],
       0.20: [9.6812, 13.0497, 16.9817, 21.4931, 26.5984, 32.3112, 38.6441],
       0.25: [12.5392, 16.3295, 20.6133, 25.3893, 30.6563, 36.4134, 42.6597],
       0.30: [15.3861, 19.5513, 24.1519, 29.1774, 34.6188, 40.4679, 46.7174]}


@pytest.mark.parametrize("v", sorted(T33))
def test_tabela_3_3_perpetuas(v):
    got = [round(aa.PerpetualOption("c", S, 100, 0.1, 0.02, v), 4) for S in range(70, 131, 10)]
    assert got == pytest.approx(T33[v], abs=1.01e-4)


def test_perpetua_e_limite_da_americana_de_prazo_longo():
    # a perpétua é o limite T -> infinito; BS-2002 com T = 200 deve chegar perto
    for cp in ("c", "p"):
        perp = aa.PerpetualOption(cp, 90, 100, 0.1, 0.02, 0.25)
        assert aa.BSAmericanApprox2002(cp, 90, 100, 200, 0.1, 0.02, 0.25) == pytest.approx(perp, rel=2e-3)


def test_perpetua_satisfaz_EDO_e_contato_suave():
    # V'' sigma^2 S^2/2 + b S V' - r V = 0 na região de continuação; V'(S*) = 1 no gatilho
    X, r, b, v = 100, 0.1, 0.02, 0.25
    V = lambda s: aa.PerpetualOption("c", s, X, r, b, v)
    for S in (70, 90, 110):
        h = 1e-3
        d1 = (V(S + h) - V(S - h)) / (2 * h)
        d2 = (V(S + h) - 2 * V(S) + V(S - h)) / h**2
        assert abs(0.5 * v * v * S * S * d2 + b * S * d1 - r * V(S)) < 1e-5


# ---------------------------------------------- contra referência binomial
GRADE = [(S, X, T, r, b, v) for S in (80, 100, 120) for X in (100,) for T in (0.25, 1.0, 3.0)
         for (r, b) in ((0.08, 0.08), (0.08, 0.0), (0.05, -0.03), (0.10, 0.02)) for v in (0.2, 0.4)]


@pytest.fixture(scope="module")
def referencia():
    out = {}
    for cp in ("c", "p"):
        for args in GRADE:
            if cp == "c" and args[4] >= args[3]:
                continue  # call sem exercício antecipado = europeia
            out[(cp, args)] = american(cp, *args, n=2000)
    return out


@pytest.mark.parametrize("nome,fn,tol,tmax", [
    ("BAW", aa.BAWAmericanApprox, 0.07, 1.0), ("BS93", aa.BSAmericanApprox, 0.04, 3.0),
    ("BS02", aa.BSAmericanApprox2002, 0.03, 3.0)])
def test_aproximacoes_contra_binomial(referencia, nome, fn, tol, tmax):
    # precisão do método (não do código): BAW piora em prazos longos, por isso T <= 1
    erros = []
    for (cp, args), ref in referencia.items():
        if args[2] > tmax:
            continue
        got = fn(cp, *args)
        erros.append((abs(got - ref) / max(ref, 0.5), cp, args, got, ref))
    pior = max(erros)
    assert pior[0] < tol, f"{nome}: pior erro relativo {pior[0]:.4f} em {pior[1:]}"


def test_bs_sao_limites_inferiores(referencia):
    # BS-1993 e BS-2002 são estratégias de exercício viáveis: nunca passam do preço verdadeiro
    for (cp, args), ref in referencia.items():
        assert aa.BSAmericanApprox(cp, *args) <= ref + 2e-4
        assert aa.BSAmericanApprox2002(cp, *args) <= ref + 2e-4
        assert aa.BSAmericanApprox2002(cp, *args) >= aa.BSAmericanApprox(cp, *args) - 1e-9


def test_transformacao_put_call():
    for S, X, T, r, b, v in GRADE[:12]:
        for fn in (aa.BSAmericanApprox, aa.BSAmericanApprox2002):
            assert fn("p", S, X, T, r, b, v) == pytest.approx(fn("c", X, S, T, r - b, -b, v), rel=1e-14)


def test_O6_newton_do_BAW_diverge_com_vol_baixa_e_dividendo_alto():
    from haug._vba import VBAError

    ac = haug.load("AmericanApprox", corrigido=True)
    args = (100, 100, 2, 0.05, -0.1, 0.05)
    with pytest.raises(VBAError):
        aa.BAWAmericanApprox("c", *args)
    assert ac.BAWAmericanApprox("c", *args) == pytest.approx(american("c", *args, n=2000), abs=0.03)


def test_BAW_corrigido_igual_ao_CD_onde_converge():
    ac = haug.load("AmericanApprox", corrigido=True)
    for S, T, r, b, v in itertools.product((50, 100, 150), (0.05, 0.5, 2), (0.01, 0.05, 0.15), (0.0, 0.03), (0.2, 0.6)):
        for cp in ("c", "p"):
            if cp == "c" and b >= r:
                continue
            assert ac.BAWAmericanApprox(cp, S, 100, T, r, b, v) == pytest.approx(aa.BAWAmericanApprox(cp, S, 100, T, r, b, v), abs=2e-4)


def test_O5_bsivol_escolhe_pelo_sinal_de_b():
    ac = haug.load("AmericanApprox", corrigido=True)
    S, X, T, r, b, v = 100, 120, 1.0, 0.08, 0.02, 0.3  # call OTM, b > 0
    # CD escolhe put (porque b > 0), embora a call seja a fora do dinheiro
    iv_cd = aa.EBSAmericanApprox("BSIVol", "c", S, X, T, r, b, v)
    iv_put = aa.ImpliedVolGBlackScholes("p", S, X, T, r, b, aa.BSAmericanApprox("p", S, X, T, r, b, v))
    assert iv_cd == pytest.approx(iv_put, rel=1e-12)
    iv_ok = ac.EBSAmericanApprox("BSIVol", "c", S, X, T, r, b, v)
    assert iv_ok == pytest.approx(aa.ImpliedVolGBlackScholes("c", S, X, T, r, b, aa.BSAmericanApprox("c", S, X, T, r, b, v)), rel=1e-12)
