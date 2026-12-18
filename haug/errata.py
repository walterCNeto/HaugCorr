"""Correções aos erros encontrados no VBA do CD do Haug (2006).

Cada correção é uma função com o mesmo nome e assinatura da original.
`haug.load(nome, corrigido=True)` devolve o módulo da planilha com estas
funções substituídas, de modo que toda função que as chama internamente
passa a usar a versão corrigida. A descrição de cada erro está em
ERRATA.md, com o teste que o demonstra.
"""
from __future__ import annotations

import math

from haug._vba import MISSING, _num

# --------------------------------------------------------------------- E1
_A = (2.50662823884, -18.61500062529, 41.39119773534, -25.44106049637)
_B = (-8.4735109309, 23.08336743743, -21.06224101826, 3.13082909833)
_C = (0.337475482272615, 0.976169019091719, 0.160797971491821, 0.0276438810333863, 0.0038405729373609,
      0.0003951896511919, 3.21767881767818e-05, 2.888167364e-07, 3.960315187e-07)


def CNDEV(U):
    """E1. Inversa da normal acumulada (Beasley-Springer-Moro, 1995), corrigida.

    O VBA original tem dois defeitos encadeados. O ramo central é escolhido
    com `Abs(x) < 0.92`, mas x = U - 0,5 nunca passa de 0,5 em módulo, então
    o ramo da cauda de Moro nunca roda e a aproximação central é usada na
    reta toda (erro de 0,34 em U = 0,001). E o polinômio da cauda tem
    `r * (c(3) + r + (c(4) + ...` em vez de `r * (c(3) + r * (c(4) + ...`,
    que também daria resultado errado se fosse alcançado. Aqui o limiar é
    0,42, como em Moro, e o polinômio está corrigido.
    """
    U = _num(U)
    x = U - 0.5
    if abs(x) < 0.42:
        r = x * x
        return x * (((_A[3] * r + _A[2]) * r + _A[1]) * r + _A[0]) / ((((_B[3] * r + _B[2]) * r + _B[1]) * r + _B[0]) * r + 1)
    r = U if x < 0 else 1 - U
    r = math.log(-math.log(r))
    c = _C
    r = c[0] + r * (c[1] + r * (c[2] + r * (c[3] + r * (c[4] + r * (c[5] + r * (c[6] + r * (c[7] + r * c[8])))))))
    return -r if x < 0 else r


def _d1d2(S, X, T, b, v):
    d1 = (math.log(S / X) + (b + v * v / 2) * T) / (v * math.sqrt(T))
    return d1, d1 - v * math.sqrt(T)


# --------------------------------------------------------------------- E2
def _GVarianceDelta(mod):
    def GVarianceDelta(S, X, T, r, b, v):
        """E2. DdeltaDvar (vanna de variância), eq. (2.38) sem o fator S.

        Livro e VBA dão -S e^{(b-r)T} n(d1) d2 / (2 sigma^2). A derivada
        d^2c/dS dV é a vanna dividida por 2 sigma:
        -e^{(b-r)T} n(d1) d2 / (2 sigma^2), sem o S.
        """
        S, X, T, r, b, v = map(_num, (S, X, T, r, b, v))
        d1, d2 = _d1d2(S, X, T, b, v)
        return -math.exp((b - r) * T) * mod.ND(d1) * d2 / (2 * v * v)

    return GVarianceDelta


# --------------------------------------------------------------------- E3
def _GDeltaFromInTheMoneyProb(mod):
    def GDeltaFromInTheMoneyProb(CallPutFlag, S, T, r, b, v, InTheMoneyProb):
        """E3. Delta a partir da probabilidade de exercício (só no CD).

        O VBA copia a fórmula inversa (InTheMoneyProbFromDelta): multiplica
        a probabilidade por e^{(b-r)T} dentro de N^{-1} e soma/subtrai
        sigma*sqrt(T) com o sinal trocado. Com zeta_c = N(d2) e
        zeta_p = N(-d2): delta_c = e^{(b-r)T} N(N^{-1}(zeta) + sigma sqrt T),
        delta_p = -e^{(b-r)T} N(N^{-1}(zeta) - sigma sqrt T).
        """
        S, T, r, b, v, p = map(_num, (S, T, r, b, v, InTheMoneyProb))
        q = mod.CNDEV(p)
        if str(CallPutFlag).lower() == "c":
            return math.exp((b - r) * T) * mod.CND(q + v * math.sqrt(T))
        return -math.exp((b - r) * T) * mod.CND(q - v * math.sqrt(T))

    return GDeltaFromInTheMoneyProb


# --------------------------------------------------------------------- E4
def _GDzetaDtime(mod):
    def GDzetaDtime(CallPutFlag, S, X, T, r, b, v):
        """E4. DzetaDtime, eqs. (2.62)-(2.63) com o sinal corrigido.

        n(d2)(b/(sigma sqrt T) - d1/(2T)) é +d zeta_call/dT, não -d/dT
        como está no livro. Para ficar na convenção das demais gregas de
        tempo do capítulo (theta, charm, color: -d/dT, sensibilidade a
        aproximar-se do vencimento), o sinal é invertido.
        """
        S, X, T, r, b, v = map(_num, (S, X, T, r, b, v))
        d1, d2 = _d1d2(S, X, T, b, v)
        g = mod.ND(d2) * (b / (v * math.sqrt(T)) - d1 / (2 * T))
        return -g if str(CallPutFlag).lower() == "c" else g

    return GDzetaDtime


# --------------------------------------------------------------------- E5
def _GSaddleGamma(mod):
    def GSaddleGamma(X, T, r, b, v):
        """E5. Saddle gamma (seção 2.2.2): sqrt(e/pi) sqrt((2b - r)/sigma^2 + 1)/X.

        A segunda versão que circula em sete planilhas (EnergyOptions,
        FxLinked, JumpDiffusion, SkewnessKurtosis, TwoAssetBarriers, TwoAssets,
        VariousExotic) usa e^{(b-r)T} sqrt(e/pi) sqrt(b/sigma^2 + 1)/X, que só
        coincide com o valor de Gamma no ponto crítico quando b = r.
        """
        X, r, b, v = map(_num, (X, r, b, v))
        return math.sqrt(math.e / math.pi) * math.sqrt((2 * b - r) / v**2 + 1) / X

    return GSaddleGamma


# --------------------------------------------------------------------- E6
def _GBlackScholesVariance(mod):
    def GBlackScholesVariance(CallPutFlag, S, X, T, r, b, v):
        """E6. BSM na forma de variância (v = sigma^2).

        A segunda versão (mesmas sete planilhas de E5) devolve a call com o
        sinal trocado: -S e^{(b-r)T} N(d1) + X e^{-rT} N(d2).
        """
        S, X, T, r, b, v = map(_num, (S, X, T, r, b, v))
        d1 = (math.log(S / X) + (b + v / 2) * T) / math.sqrt(v * T)
        d2 = d1 - math.sqrt(v * T)
        if str(CallPutFlag).lower() == "c":
            return S * math.exp((b - r) * T) * mod.CND(d1) - X * math.exp(-r * T) * mod.CND(d2)
        if str(CallPutFlag).lower() == "p":
            return X * math.exp(-r * T) * mod.CND(-d2) - S * math.exp((b - r) * T) * mod.CND(-d1)
        return 0.0

    return GBlackScholesVariance


# ------------------------------------------------------------- O4 / O6
def _baw_critical(mod, cp):
    """Preço crítico do Barone-Adesi-Whaley (cap. 3.1) com Newton protegido.

    O4: no CD a inclinação do Newton usa N(d1) onde a fórmula (p. 98-99)
    pede n(d1), no chute da call (`Kc`) e no laço da put (`Kp`). O resultado
    final não muda (a iteração para quando LHS = RHS), só a velocidade.
    O6: com vol baixa e dividendo alto (ex.: b = -10%, sigma = 5%, T >= 2)
    a iteração da call sai do domínio e o VBA para com erro em Log. Aqui
    o Newton usa n(d1) e, se sair de (X, inf) na call ou (0, X) na put, ou
    não convergir em 100 passos, a raiz é obtida por bisseção (brentq).
    """
    from scipy.optimize import brentq

    def K(X, T, r, b, v):
        X, T, r, b, v = map(_num, (X, T, r, b, v))
        N = 2 * b / v**2
        m = 2 * r / v**2
        k = 2 * r / (v**2 * (1 - math.exp(-r * T)))
        sq = v * math.sqrt(T)
        eb = math.exp((b - r) * T)
        if cp == "c":
            q = (-(N - 1) + math.sqrt((N - 1) ** 2 + 4 * k)) / 2
            qu = (-(N - 1) + math.sqrt((N - 1) ** 2 + 4 * m)) / 2
            su = X / (1 - 1 / qu)
            Si = X + (su - X) * (1 - math.exp(-(b * T + 2 * sq) * X / (su - X)))

            def g(s):
                d1 = (math.log(s / X) + (b + v * v / 2) * T) / sq
                rhs = mod.GBlackScholes("c", s, X, T, r, b, v) + (1 - eb * mod.CND(d1)) * s / q
                slope = eb * mod.CND(d1) * (1 - 1 / q) + (1 - eb * mod.ND(d1) / sq) / q
                return s - X - rhs, rhs, slope

            ok = lambda s: s > X
        else:
            q = (-(N - 1) - math.sqrt((N - 1) ** 2 + 4 * k)) / 2
            qu = (-(N - 1) - math.sqrt((N - 1) ** 2 + 4 * m)) / 2
            su = X / (1 - 1 / qu)
            Si = su + (X - su) * math.exp((b * T - 2 * sq) * X / (X - su))

            def g(s):
                d1 = (math.log(s / X) + (b + v * v / 2) * T) / sq
                rhs = mod.GBlackScholes("p", s, X, T, r, b, v) - (1 - eb * mod.CND(-d1)) * s / q
                slope = -eb * mod.CND(-d1) * (1 - 1 / q) - (1 + eb * mod.ND(-d1) / sq) / q
                return X - s - rhs, rhs, slope

            ok = lambda s: 0 < s < X
        for _ in range(100):
            if not ok(Si):
                break
            diff, rhs, bi = g(Si)
            if abs(diff) / X <= 1e-6:
                return Si
            Si = (X + rhs - bi * Si) / (1 - bi) if cp == "c" else (X - rhs + bi * Si) / (1 + bi)
        f = lambda s: g(s)[0]
        if cp == "c":
            hi = X * 2
            while f(hi) < 0:
                hi *= 2
            return brentq(f, X * (1 + 1e-12), hi, xtol=1e-12 * X)
        lo = X / 2
        while f(lo) < 0:
            lo /= 2
        return brentq(f, lo, X * (1 - 1e-12), xtol=1e-12 * X)

    K.__name__ = "Kc" if cp == "c" else "Kp"
    K.__doc__ = _baw_critical.__doc__
    return K


# --------------------------------------------------------------------- O5
def _EBSAmericanApprox(mod):
    original = mod.EBSAmericanApprox

    def EBSAmericanApprox(OutPutFlag, CallPutFlag, S, X, T, r, b, v, dS=None):
        """O5. Saída "BSIVol": vol implícita BSM equivalente ao preço americano.

        O VBA escolhe a opção com `If S >= S * Exp(b * T)`, que só depende do
        sinal de b. A intenção é usar a opção fora do dinheiro: call se
        X >= S e^{bT} (forward), senão put.
        """
        if str(OutPutFlag).lower() == "bsivol":
            S, X, T, r, b, v = map(_num, (S, X, T, r, b, v))
            cp = "c" if X >= S * math.exp(b * T) else "p"
            return mod.ImpliedVolGBlackScholes(cp, S, X, T, r, b, mod.BSAmericanApprox(cp, S, X, T, r, b, v))
        return original(OutPutFlag, CallPutFlag, S, X, T, r, b, v, *(() if dS is None else (dS,)))

    return EBSAmericanApprox


# --------------------------------------------------------------------- E9
def _FloatingStrikeLookback(mod):
    def FloatingStrikeLookback(CallPutFlag, S, SMin, SMax, T, r, b, v):
        """E9. Lookback de strike flutuante (Goldman-Sosin-Gatto), seção 4.15.1.

        O VBA usa o máximo observado na call e o mínimo na put. A call paga
        S_T - min e a put max - S_T (eqs. do livro, p. 142-143): a call usa
        Smin e a put Smax. Com S = Smin = Smax (caso da planilha e do teste
        do CD) as duas versões coincidem.
        """
        S, SMin, SMax, T, r, b, v = map(_num, (S, SMin, SMax, T, r, b, v))
        call = str(CallPutFlag).lower() == "c"
        m = min(SMin, S) if call else max(SMax, S)
        a1 = (math.log(S / m) + (b + v * v / 2) * T) / (v * math.sqrt(T))
        a2 = a1 - v * math.sqrt(T)
        N, n = mod.CND, mod.ND
        if call:
            if b == 0:
                return S * math.exp(-r * T) * N(a1) - m * math.exp(-r * T) * N(a2) + \
                    S * math.exp(-r * T) * v * math.sqrt(T) * (n(a1) + a1 * (N(a1) - 1))
            return S * math.exp((b - r) * T) * N(a1) - m * math.exp(-r * T) * N(a2) + \
                math.exp(-r * T) * v * v / (2 * b) * S * ((S / m) ** (-2 * b / v**2) * N(-a1 + 2 * b / v * math.sqrt(T)) - math.exp(b * T) * N(-a1))
        if b == 0:
            return m * math.exp(-r * T) * N(-a2) - S * math.exp(-r * T) * N(-a1) + \
                S * math.exp(-r * T) * v * math.sqrt(T) * (n(a1) + N(a1) * a1)
        return m * math.exp(-r * T) * N(-a2) - S * math.exp((b - r) * T) * N(-a1) + \
            math.exp(-r * T) * v * v / (2 * b) * S * (-(S / m) ** (-2 * b / v**2) * N(a1 - 2 * b / v * math.sqrt(T)) + math.exp(b * T) * N(a1))

    return FloatingStrikeLookback


# -------------------------------------------------------------------- E10
def _ExtremeSpreadOption(mod):
    def ExtremeSpreadOption(TypeFlag, S, SMin, SMax, t1, T, r, b, v):
        """E10. Extreme-spread e reverse extreme-spread (Bermin), eq. (4.49).

        O livro tem e^{-b(T-t1)} S e^{(b-r)T} = S e^{(b-r)t1} e^{-r(T-t1)} no
        termo do primeiro período; o VBA escreve e^{-r(T-t1)} S e^{(b-r)T}
        (r no lugar de b), nas duas variantes. Só coincide quando b = r, que
        é o caso da Tabela 4-11. TypeFlag: 1 extreme call, 2 extreme put,
        3 reverse call, 4 reverse put.
        """
        S, SMin, SMax, t1, T, r, b, v = map(_num, (S, SMin, SMax, t1, T, r, b, v))
        tf = int(TypeFlag)
        eta = 1 if tf in (1, 3) else -1
        kappa = 1 if tf in (1, 2) else -1
        Mo = max(SMax, S) if kappa * eta == 1 else min(SMin, S)
        mu1 = b - v * v / 2
        mu = mu1 + v * v
        m = math.log(Mo / S)
        N = mod.CND
        k = v * v / (2 * b)
        e1 = math.exp(-b * (T - t1)) * S * math.exp((b - r) * T)
        sq, sq1 = v * math.sqrt(T), v * math.sqrt(t1) if t1 > 0 else 0.0
        refl = math.exp(2 * mu1 * m / v**2)
        if kappa == 1:
            return eta * (S * math.exp((b - r) * T) * (1 + k) * N(eta * (-m + mu * T) / sq) - e1 * (1 + k) * N(eta * (-m + mu * t1) / sq1)
                          + math.exp(-r * T) * Mo * N(eta * (m - mu1 * T) / sq) - math.exp(-r * T) * Mo * k * refl * N(eta * (-m - mu1 * T) / sq)
                          - math.exp(-r * T) * Mo * N(eta * (m - mu1 * t1) / sq1) + math.exp(-r * T) * Mo * k * refl * N(eta * (-m - mu1 * t1) / sq1))
        sq2 = v * math.sqrt(T - t1)
        return -eta * (S * math.exp((b - r) * T) * (1 + k) * N(eta * (m - mu * T) / sq) + math.exp(-r * T) * Mo * N(eta * (-m + mu1 * T) / sq)
                       - math.exp(-r * T) * Mo * k * refl * N(eta * (m + mu1 * T) / sq) - S * math.exp((b - r) * T) * (1 + k) * N(eta * (-mu * (T - t1)) / sq2)
                       - e1 * (1 - k) * N(eta * (mu1 * (T - t1)) / sq2))

    return ExtremeSpreadOption


# -------------------------------------------------------------------- E13
def _MinMaxTwoAverges(mod):
    def MinMaxTwoAverges(TypeFlag, S1, S2, X, T, r, b1, b2, v1, v2, rho):
        """E13. Call/put sobre o mínimo/máximo de duas médias geométricas (5.15).

        Livro (eq. 5.32) e VBA usam (b_i + sigma_i^2/2)T em a1 e a3, mas
        S_i-chapéu = S_i e^{(mu_i - r)T} já é o forward descontado da média;
        o termo correto é (r + sigma_i^2/2)T. Só coincide quando b_i = r
        (caso da Tabela 5-13). Conferido contra integração 2D exata.
        """
        S1, S2, X, T, r, b1, b2, v1, v2, rho = map(_num, (S1, S2, X, T, r, b1, b2, v1, v2, rho))
        tf = str(TypeFlag).lower()
        cp = "c" if tf in ("cmin", "cmax") else "p"
        M = mod.CBND
        v1s, v2s = v1 / math.sqrt(3), v2 / math.sqrt(3)
        vS = math.sqrt(v1 * v1 + v2 * v2 - 2 * rho * v1 * v2) / math.sqrt(3)
        mu1 = 0.5 * (b1 - v1 * v1 / 2) + v1 * v1 / 6
        mu2 = 0.5 * (b2 - v2 * v2 / 2) + v2 * v2 / 6
        S1s, S2s = S1 * math.exp((mu1 - r) * T), S2 * math.exp((mu2 - r) * T)
        sq = math.sqrt(T)
        a1 = (math.log(S1s / X) + (r + v1s**2 / 2) * T) / (v1s * sq)
        a3 = (math.log(S2s / X) + (r + v2s**2 / 2) * T) / (v2s * sq)
        a2, a4 = a1 - v1s * sq, a3 - v2s * sq
        a5 = (math.log(S1s / S2s) - vS**2 / 2 * T) / (vS * sq)
        a6 = (math.log(S2s / S1s) - vS**2 / 2 * T) / (vS * sq)
        cmin = S1s * M(a1, a6, (rho * v2s - v1s) / vS) + S2s * M(a3, a5, (rho * v1s - v2s) / vS) - X * math.exp(-r * T) * M(a2, a4, rho)
        geo = lambda S, b, v: mod.GeometricAverageRateOption("c", S, X, T, r, b, v)
        if tf == "cmin":
            return cmin
        if tf == "cmax":
            return geo(S1, b1, v1) + geo(S2, b2, v2) - cmin
        # puts por paridade: p = c - E[desc. extremo] + X e^{-rT}
        # E[min(G1, G2)] descontado = S1s + S2s - E[max]; usa max(G1,G2) = G1 + G2 - min
        Emin = S1s * mod.CND(-(math.log(S1s / S2s) + vS**2 / 2 * T) / (vS * sq)) + S2s * mod.CND(-(math.log(S2s / S1s) + vS**2 / 2 * T) / (vS * sq))
        if tf == "pmin":
            return cmin - Emin + X * math.exp(-r * T)
        cmax = geo(S1, b1, v1) + geo(S2, b2, v2) - cmin
        Emax = S1s + S2s - Emin
        return cmax - Emax + X * math.exp(-r * T)

    return MinMaxTwoAverges


# -------------------------------------------------------------------- E14
def _BestOfTwoAssetsDigital(mod):
    def BestOfTwoAssetsDigital(OptionType, S1, S2, X, k, T, r, b1, b2, v1, v2, rho):
        """E14. Best/worst of two assets cash-or-nothing (seção 5.14).

        Livro (eqs. 5.28-5.31) e VBA usam z_i = [ln(S_i/X) + (b_i + sigma_i^2/2)T]
        /(sigma_i sqrt T) e y com +sigma^2/2, que são argumentos da medida do
        ativo (asset-or-nothing). Uma cash-or-nothing precisa da probabilidade
        neutra ao risco: z_i com (b_i - sigma_i^2/2). Os valores do CD e da
        Tabela 5-12 chegam a violar best >= worst. Forma correta:
        best call = K e^{-rT}[1 - M(-z1, -z2; rho)], worst call = K e^{-rT} M(z1, z2; rho),
        best put = K e^{-rT}[1 - M(z1, z2; rho)], worst put = K e^{-rT} M(-z1, -z2; rho).
        """
        S1, S2, X, k, T, r, b1, b2, v1, v2, rho = map(_num, (S1, S2, X, k, T, r, b1, b2, v1, v2, rho))
        z1 = (math.log(S1 / X) + (b1 - v1 * v1 / 2) * T) / (v1 * math.sqrt(T))
        z2 = (math.log(S2 / X) + (b2 - v2 * v2 / 2) * T) / (v2 * math.sqrt(T))
        M, D = mod.CBND, k * math.exp(-r * T)
        ot = str(OptionType).lower()
        if ot == "bc":
            return D * (1 - M(-z1, -z2, rho))
        if ot == "bp":
            return D * (1 - M(z1, z2, rho))
        if ot == "wc":
            return D * M(z1, z2, rho)
        if ot == "wp":
            return D * M(-z1, -z2, rho)
        return 0.0

    return BestOfTwoAssetsDigital


# --------------------------------------------------------------------- O9
def _FindAlpha(mod):
    original = mod.FindAlpha

    def FindAlpha(F, X, T, ATMvol, Beta, VolVol, rho):
        """O9. SABR: alpha a partir da vol ATM. Com beta = 1 o coeficiente
        cúbico é zero e o `CRoot` do VBA divide por zero; aqui a equação é
        resolvida como quadrática (menor raiz positiva)."""
        F, T, ATMvol, Beta, VolVol, rho = map(_num, (F, T, ATMvol, Beta, VolVol, rho))
        c3 = (1 - Beta) ** 2 * T / (24 * F ** (2 - 2 * Beta))
        if abs(c3) > 1e-14:
            return original(F, X, T, ATMvol, Beta, VolVol, rho)
        c2 = 0.25 * rho * VolVol * Beta * T / F ** (1 - Beta)
        c1 = 1 + (2 - 3 * rho**2) / 24 * VolVol**2 * T
        c0 = -ATMvol * F ** (1 - Beta)
        if abs(c2) < 1e-14:
            return -c0 / c1
        disc = math.sqrt(c1 * c1 - 4 * c2 * c0)
        roots = [x for x in ((-c1 + disc) / (2 * c2), (-c1 - disc) / (2 * c2)) if x > 0]
        return min(roots)

    return FindAlpha


# -------------------------------------------------------------------- O10
def _ExplicitFiniteDifferenceLnS(mod):
    def ExplicitFiniteDifferenceLnS(AmeEurFlag, CallPutFlag, S, X, T, r, b, v, N, M):
        """O10. Diferenças finitas explícitas em ln S (cap. 7).

        O VBA dimensiona `C(0 To M/2, 0 To M+1)` mas indexa o tempo com
        C(N, i): só funciona com N <= M/2 (senão "Subscript out of range").
        As condições de contorno são de call também para a put (delta 1 no
        topo e 0 na base); aqui a put usa delta 0 no topo e -1 na base.
        """
        S, X, T, r, b, v = map(_num, (S, X, T, r, b, v))
        N, M = int(round(_num(N))), int(round(_num(M)))
        z = -1 if str(CallPutFlag).lower() == "p" else 1
        ame = str(AmeEurFlag).lower() == "a"
        dt = T / N
        dx = v * math.sqrt(3 * dt)
        pu = 0.5 * dt * ((v / dx) ** 2 + (b - v * v / 2) / dx)
        pm = 1 - dt * (v / dx) ** 2 - r * dt
        pd = 0.5 * dt * ((v / dx) ** 2 - (b - v * v / 2) / dx)
        mid = int(round(M / 2))
        St = [S * math.exp((i - mid) * dx) for i in range(M + 1)]
        C = [max(0.0, z * (s - X)) for s in St]
        for _ in range(N):
            Cn = C[:]
            for i in range(1, M):
                Cn[i] = pu * C[i + 1] + pm * C[i] + pd * C[i - 1]
                if ame:
                    Cn[i] = max(Cn[i], z * (St[i] - X))
            if z == 1:
                Cn[M] = Cn[M - 1] + St[M] - St[M - 1]
                Cn[0] = Cn[1]
            else:
                Cn[M] = Cn[M - 1]
                Cn[0] = Cn[1] + St[1] - St[0]
            C = Cn
        return C[mid]

    return ExplicitFiniteDifferenceLnS


# -------------------------------------------------------------------- E15
def _TwoAssetCorrelationMC(mod):
    original = mod.TwoAssetCorrelation

    def TwoAssetCorrelation(CallPutFlag, S1, S2, X1, X2, T, b1, b2, r, v1, v2, rho):
        """E15. Cópia da opção de correlação de dois ativos em MonteCarlo.xls:
        a call usa y1 + rho v1 sqrt(T) em vez de y1 + rho v2 sqrt(T) (a versão
        de TwoAssets.xls, que confere com o exemplo da p. 206 e com a
        integral exata, está certa)."""
        if str(CallPutFlag).lower() != "c":
            return original(CallPutFlag, S1, S2, X1, X2, T, b1, b2, r, v1, v2, rho)
        S1, S2, X1, X2, T, b1, b2, r, v1, v2, rho = map(_num, (S1, S2, X1, X2, T, b1, b2, r, v1, v2, rho))
        y1 = (math.log(S1 / X1) + (b1 - v1 * v1 / 2) * T) / (v1 * math.sqrt(T))
        y2 = (math.log(S2 / X2) + (b2 - v2 * v2 / 2) * T) / (v2 * math.sqrt(T))
        return S2 * math.exp((b2 - r) * T) * mod.CBND(y2 + v2 * math.sqrt(T), y1 + rho * v2 * math.sqrt(T), rho) - \
            X2 * math.exp(-r * T) * mod.CBND(y2, y1, rho)

    return TwoAssetCorrelation


# --------------------------------------------------------------------- O7
def _StandardBarrier(mod):
    original = mod.StandardBarrier

    def StandardBarrier(TypeFlag, S, X, H, k, T, r, b, v):
        """O7. Barreiras padrão (Reiner-Rubinstein): o VBA só trata X > H e
        X < H; com X = H nenhum ramo roda e a função devolve vazio (0 na
        planilha). As duas fórmulas coincidem no limite, e o livro tabula
        X = H (Tabela 4-13). Aqui X = H usa o ramo de X > H."""
        if _num(X) == _num(H):
            return original(TypeFlag, S, _num(X) * (1 + 1e-15) + 1e-300, H, k, T, r, b, v)
        return original(TypeFlag, S, X, H, k, T, r, b, v)

    return StandardBarrier


# --------------------------------------------------------------------- O8
def _SoftBarrier(mod):
    original = mod.SoftBarrier

    def SoftBarrier(TypeFlag, S, X, L, U, T, r, b, v):
        """O8. Soft barrier (seção 4.17.7) com L = U: o VBA divide por U - L.
        O limite é a barreira padrão com H = U, que é o que a Tabela 4-18
        mostra na linha L = U = 95."""
        if _num(L) == _num(U):
            return mod.StandardBarrier(str(TypeFlag), S, X, U, 0.0, T, r, b, v)
        return original(TypeFlag, S, X, L, U, T, r, b, v)

    return SoftBarrier


# --------------------------------------------------------------------- O3
def _CBND4(mod):
    """O3. Na planilha Asians, CBND4 fica num módulo com Option Base 0 mas
    percorre `For i = 1 To 5`: no Excel dá "Subscript out of range". Usa a
    versão do PlainVanilla (base 0, laço 0 To 4)."""
    from haug.vba import PlainVanilla

    return PlainVanilla.CBND4


ERRATA = {
    "CNDEV": CNDEV,
}

# correções que precisam das funções auxiliares do próprio módulo (CND, ND...)
def _EEnergySwaption(mod):
    original = mod.EEnergySwaption

    def EEnergySwaption(OutputFlag, CallPutFlag, F, X, T, Tb, rj, rb, j, n, v, dS=MISSING):
        """O12. Rô ("fr"): o VBA desloca rj para cima nas duas pernas, mas rb
        para cima e para baixo; o resultado é a sensibilidade só a rb, medida
        em rj + 1%. Corrigido para deslocamento paralelo das duas taxas, que
        é o rô da eq. (10.16)."""
        if str(OutputFlag).lower() == "fr":
            up = mod.EnergySwaption(CallPutFlag, F, X, T, Tb, rj + 0.01, rb + 0.01, j, n, v)
            dn = mod.EnergySwaption(CallPutFlag, F, X, T, Tb, rj - 0.01, rb - 0.01, j, n, v)
            return (up - dn) / 2
        return original(OutputFlag, CallPutFlag, F, X, T, Tb, rj, rb, j, n, v, dS)

    return EEnergySwaption


def _HighLowVolatility(mod):
    def HighLowVolatility(HighPrices, LowPrices, DataPerYear=MISSING):
        """E19. Estimador de Parkinson (1980) com a média dos quadrados,
        σ² = Σ ln²(H/L) / (4 n ln 2). A eq. (12.2) aplica 1/(2√ln2) à média
        dos ranges e subestima σ em 4,2%."""
        if DataPerYear is MISSING:
            DataPerYear = 252
        hl = mod.LogHighLow(HighPrices, LowPrices)
        xs = [float(x) for x in _flat(hl)]
        return math.sqrt(sum(x * x for x in xs) / (4 * len(xs) * math.log(2)) * DataPerYear)

    return HighLowVolatility


def _HighLowCloseVolatility(mod):
    def HighLowCloseVolatility(HighPrices, LowPrices, ClosePrices, DataPerYear=MISSING):
        """E20. Garman-Klass com as log-variações de fechamento: usa os n − 1
        ranges dos mesmos dias das n − 1 variações e divide por n − 1, como
        no exemplo do livro (0,2038). O VBA soma os n ranges e divide por n."""
        if DataPerYear is MISSING:
            DataPerYear = 252
        hl = [float(x) for x in _flat(mod.LogHighLow(HighPrices, LowPrices))][1:]
        lc = [float(x) for x in _flat(mod.LogChange(ClosePrices))]
        k = 2 * math.log(2) - 1
        m = len(lc)
        return math.sqrt((0.5 * sum(x * x for x in hl) - k * sum(x * x for x in lc)) / m * DataPerYear)

    return HighLowCloseVolatility


def _flat(a):
    from haug._vba import VArray

    if isinstance(a, VArray):
        return list(a.data) if hasattr(a, "data") else [a(i) for i in range(a.lb[0], a.ub[0] + 1)]
    out = []
    for x in a:
        out.extend(_flat(x) if isinstance(x, (list, tuple)) else [x])
    return out


ERRATA_POR_PLANILHA = {
    "VolatiltyCorrelation": {"HighLowVolatility": _HighLowVolatility,
                             "HighLowCloseVolatility": _HighLowCloseVolatility},
    "MonteCarlo": {"TwoAssetCorrelation": _TwoAssetCorrelationMC},
    "EnergyOptions": {"EEnergySwaption": _EEnergySwaption},
}

ERRATA_BOUND = {
    "GVarianceDelta": _GVarianceDelta,
    "GDeltaFromInTheMoneyProb": _GDeltaFromInTheMoneyProb,
    "GDzetaDtime": _GDzetaDtime,
    "GSaddleGamma": _GSaddleGamma,
    "GBlackScholesVariance": _GBlackScholesVariance,
    "CBND4": _CBND4,
    "Kc": lambda mod: _baw_critical(mod, "c"),
    "Kp": lambda mod: _baw_critical(mod, "p"),
    "EBSAmericanApprox": _EBSAmericanApprox,
    "FloatingStrikeLookback": _FloatingStrikeLookback,
    "ExtremeSpreadOption": _ExtremeSpreadOption,
    "StandardBarrier": _StandardBarrier,
    "SoftBarrier": _SoftBarrier,
    "MinMaxTwoAverges": _MinMaxTwoAverges,
    "BestOfTwoAssetsDigital": _BestOfTwoAssetsDigital,
    "FindAlpha": _FindAlpha,
    "ExplicitFiniteDifferenceLnS": _ExplicitFiniteDifferenceLnS,
}
