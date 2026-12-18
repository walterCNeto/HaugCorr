"""Referências independentes para o cap. 11."""
import math

import numpy as np
from scipy.optimize import brentq


# ---------------- Vasicek: (r_T, ∫r) bivariada normal, Gauss-Hermite 2D
def vasicek_moments(r0, theta, k, s, T):
    B = (1 - math.exp(-k * T)) / k
    mr = theta + (r0 - theta) * math.exp(-k * T)
    vr = s * s * (1 - math.exp(-2 * k * T)) / (2 * k)
    mI = theta * T + (r0 - theta) * B
    vI = s * s / k ** 2 * (T - 2 * B + (1 - math.exp(-2 * k * T)) / (2 * k))
    cov = s * s / (2 * k * k) * (1 - math.exp(-k * T)) ** 2
    return mr, vr, mI, vI, cov


def vasicek_zcb(r, theta, k, s, tau):
    _, _, mI, vI, _ = vasicek_moments(r, theta, k, s, tau)
    return math.exp(-mI + vI / 2)


def vasicek_option(cp, F, X, tau, T, r0, theta, k, s):
    """E[e^{-∫r} payoff(P(T,τ))]: condicional a r_T, ∫r é normal; integra
    em r_T com quad, quebrando no r* em que P(T,τ) = X."""
    from scipy import integrate
    from scipy.stats import norm as N

    mr, vr, mI, vI, cov = vasicek_moments(r0, theta, k, s, T)
    sr = math.sqrt(vr)

    def f(r):
        mc = mI + cov / vr * (r - mr)
        vc = vI - cov * cov / vr
        P = F * vasicek_zcb(r, theta, k, s, tau - T)
        pay = max(P - X, 0) if cp == "c" else max(X - P, 0)
        return N.pdf(r, mr, sr) * math.exp(-mc + vc / 2) * pay

    rstar = brentq(lambda r: F * vasicek_zcb(r, theta, k, s, tau - T) - X, -2, 2)
    a, b = mr - 12 * sr, mr + 12 * sr
    return (integrate.quad(f, a, rstar, epsabs=1e-13, epsrel=1e-12, limit=200)[0]
            + integrate.quad(f, rstar, b, epsabs=1e-13, epsrel=1e-12, limit=200)[0])


# ---------------- BDT calibrado a taxas e volatilidades (Haug, p. 435-441)
def bdt_completo(zeros, vols):
    """Passo anual, p = 0,5, composição anual. Calibra r_i(j) = a_i e^{2 b_i j}
    (j = 0 base) ao preço do zero e à vol do yield (0,5 ln(y_u/y_d)) por
    resolução direta, sem as aproximações do livro."""
    N = len(zeros)
    P = [100 / (1 + z) ** (i + 1) for i, z in enumerate(zeros)]
    rates = [[zeros[0]]]

    def price_tree(rates, mat):
        """Preços de um zero que vence em `mat` (anos) em cada nó do nível 1."""
        V = [100.0] * (mat + 1)
        for i in range(mat - 1, 0, -1):
            V = [0.5 * (V[j] + V[j + 1]) / (1 + rates[i][j]) for j in range(i + 1)]
        return V  # nível 1: [S_d, S_u]

    for i in range(1, N):
        def resolve(a, b):
            return [a * math.exp(2 * b * j) for j in range(i + 1)]

        def eqs(a, b):
            rr = rates + [resolve(a, b)]
            Sd, Su = price_tree(rr, i + 1)
            p0 = 0.5 * (Sd + Su) / (1 + rates[0][0])
            yu = (100 / Su) ** (1 / i) - 1
            yd = (100 / Sd) ** (1 / i) - 1
            return p0 - P[i], 0.5 * math.log(yu / yd) - vols[i]

        from scipy.optimize import fsolve

        a0 = rates[-1][0]
        sol, info, ier, msg = fsolve(lambda z: eqs(*z), [a0, vols[i]], xtol=1e-12, full_output=True)
        assert max(abs(x) for x in eqs(*sol)) < 1e-9, msg
        rates.append(resolve(*sol))
    return rates


def bdt_americana_call_zero(rates, mat, X, T):
    V = [100.0] * (mat + 1)
    zero_trees = []
    for i in range(mat - 1, -1, -1):
        V = [0.5 * (V[j] + V[j + 1]) / (1 + rates[i][j]) for j in range(i + 1)]
        zero_trees.append(V)
    zero_trees = zero_trees[::-1]  # zero_trees[i][j] = preço no nó (i, j)
    C = [max(zero_trees[T][j] - X, 0) for j in range(T + 1)]
    for i in range(T - 1, -1, -1):
        C = [max(zero_trees[i][j] - X, 0.5 * (C[j] + C[j + 1]) / (1 + rates[i][j])) for j in range(i + 1)]
    return C[0], zero_trees


# ---------------- BDT yield-only: calibração nível a nível por reprecificação
def bdt_yield_only(v, n, T, zeros):
    dt = T / (n + 1)
    Z = [1 / (1 + zeros[i] * dt) ** (i + 1) for i in range(n + 1)]
    rates = [[zeros[0]]]
    for i in range(1, n + 1):
        def tree(u):
            return [u * math.exp(v * (2 * j - i) * math.sqrt(dt)) for j in range(i + 1)]

        def pz(u):
            rr = rates + [tree(u)]
            V = [1.0] * (i + 2)
            for k in range(i, -1, -1):
                V = [0.5 * (V[j] + V[j + 1]) / (1 + rr[k][j] * dt) for j in range(k + 1)]
            return V[0]

        u = brentq(lambda u: pz(u) - Z[i], 1e-6, 5.0, xtol=1e-15)
        rates.append(tree(u))
    return rates
