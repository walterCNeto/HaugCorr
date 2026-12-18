"""Utilitários de referência independentes do código do Haug."""
import math

import numpy as np
from scipy import integrate
from scipy.stats import norm


def bs(cp, S, X, T, r, b, v):
    """BSM generalizado (implementação própria, scipy)."""
    S = np.asarray(S, float)
    if T <= 0:
        return np.maximum(S - X, 0) if cp == "c" else np.maximum(X - S, 0)
    d1 = (np.log(S / X) + (b + v * v / 2) * T) / (v * math.sqrt(T))
    d2 = d1 - v * math.sqrt(T)
    if cp == "c":
        return S * math.exp((b - r) * T) * norm.cdf(d1) - X * math.exp(-r * T) * norm.cdf(d2)
    return X * math.exp(-r * T) * norm.cdf(-d2) - S * math.exp((b - r) * T) * norm.cdf(-d1)


def expect_lognormal(f, S, t, b, v, n=4001, zmax=10.0):
    """E[f(S_t)] sob S_t = S exp((b - v^2/2) t + v sqrt(t) Z), por quadratura de Simpson em Z."""
    z = np.linspace(-zmax, zmax, n)
    St = S * np.exp((b - v * v / 2) * t + v * math.sqrt(t) * z)
    w = norm.pdf(z)
    vals = np.asarray(f(St), float) * w
    return float(integrate.simpson(vals, x=z))


def expect_lognormal_quad(f, S, t, b, v, pontos=None):
    """Mesma esperança por quad adaptativa (para integrandos com dobras)."""
    mu = (b - v * v / 2) * t
    sd = v * math.sqrt(t)
    g = lambda z: f(S * math.exp(mu + sd * z)) * norm.pdf(z)
    pts = None if pontos is None else [(math.log(p / S) - mu) / sd for p in pontos if p > 0]
    val, _ = integrate.quad(g, -12, 12, points=pts, limit=400, epsabs=1e-11, epsrel=1e-11)
    return val


def gbm_paths(S, T, b, v, n_steps, n_paths, seed=1, antithetic=True, times=None):
    """Trajetórias exatas de GBM nos instantes dados (sem erro de discretização nos fixings)."""
    rng = np.random.default_rng(seed)
    if times is None:
        times = np.linspace(T / n_steps, T, n_steps)
    dt = np.diff(np.concatenate([[0.0], times]))
    half = n_paths // 2 if antithetic else n_paths
    Z = rng.standard_normal((half, len(times)))
    if antithetic:
        Z = np.concatenate([Z, -Z])
    inc = (b - v * v / 2) * dt + v * np.sqrt(dt) * Z
    return S * np.exp(np.cumsum(inc, axis=1)), times


def mc_stats(x):
    x = np.asarray(x, float)
    return float(x.mean()), float(x.std(ddof=1) / math.sqrt(len(x)))


def gbm_extremes(S, T, b, v, grid, n_paths, seed=11):
    """GBM nos instantes `grid` (o último é T) com máximo e mínimo contínuos
    exatos em cada intervalo, amostrados da ponte browniana condicional.

    Devolve (S_grid, max_int, min_int), cada um (n_paths, len(grid)): o
    máximo/mínimo do intervalo (t_{k-1}, t_k].
    """
    rng = np.random.default_rng(seed)
    grid = np.asarray(grid, float)
    dt = np.diff(np.concatenate([[0.0], grid]))
    Z = rng.standard_normal((n_paths, len(grid)))
    x = np.cumsum((b - v * v / 2) * dt + v * np.sqrt(dt) * Z, axis=1)
    x0 = np.concatenate([np.zeros((n_paths, 1)), x[:, :-1]], axis=1)
    d = x - x0
    u1 = rng.random((n_paths, len(grid)))
    u2 = rng.random((n_paths, len(grid)))
    mx = (x0 + x + np.sqrt(d * d - 2 * v * v * dt * np.log(u1))) / 2
    mn = (x0 + x - np.sqrt(d * d - 2 * v * v * dt * np.log(u2))) / 2
    return S * np.exp(x), S * np.exp(mx), S * np.exp(mn)


def gbm_barrier_paths(S, T, b, v, n_steps, n_paths, seed=21):
    """Log-preço em uma grade uniforme; devolve (grid, x) com x[:, 0] = ln S.
    Usado com `hit_prob` para monitoramento contínuo exato por intervalo."""
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    Z = rng.standard_normal((n_paths, n_steps))
    x = np.empty((n_paths, n_steps + 1))
    x[:, 0] = math.log(S)
    x[:, 1:] = math.log(S) + np.cumsum((b - v * v / 2) * dt + v * math.sqrt(dt) * Z, axis=1)
    return np.linspace(0, T, n_steps + 1), x


def hit_prob(x0, x1, h0, h1, v, dt, up):
    """P(ponte browniana de x0 a x1 cruza a fronteira linear h0 -> h1) (exato)."""
    a0 = (h0 - x0) if up else (x0 - h0)
    a1 = (h1 - x1) if up else (x1 - h1)
    p = np.exp(-2 * a0 * a1 / (v * v * dt))
    return np.where((a0 <= 0) | (a1 <= 0), 1.0, p)


def expect_2d(payoff, S1, S2, T, b1, b2, v1, v2, rho, n_inner=20001):
    """E[payoff(S1_T, S2_T)] para GBMs correlacionados: quad adaptativa em Z2,
    Simpson vetorizado em Z1 condicional (Z1 = rho Z2 + sqrt(1-rho^2) U)."""
    u = np.linspace(-10, 10, n_inner)
    wu = norm.pdf(u)
    c = math.sqrt(1 - rho * rho)

    def g(z2):
        s2 = S2 * math.exp((b2 - v2 * v2 / 2) * T + v2 * math.sqrt(T) * z2)
        z1 = rho * z2 + c * u
        s1 = S1 * np.exp((b1 - v1 * v1 / 2) * T + v1 * math.sqrt(T) * z1)
        return float(integrate.simpson(np.asarray(payoff(s1, s2), float) * wu, x=u)) * norm.pdf(z2)

    val, _ = integrate.quad(g, -10, 10, limit=300, epsabs=1e-10, epsrel=1e-10)
    return val


def bvn_exact(a, b, rho):
    """M(a, b; ρ) = ∫_{-∞}^{a} φ(x) Φ((b − ρx)/√(1−ρ²)) dx, por quad."""
    import math

    from scipy import integrate
    from scipy.stats import norm

    if abs(rho) >= 1:
        return norm.cdf(min(a, b)) if rho > 0 else max(norm.cdf(a) - norm.cdf(-b), 0.0)
    s = math.sqrt(1 - rho * rho)
    f = lambda x: norm.pdf(x) * norm.cdf((b - rho * x) / s)
    lo = -40.0
    pts = [p for p in (b / rho if rho else None,) if p is not None and lo < p < a]
    return integrate.quad(f, lo, a, points=pts or None, epsabs=1e-15, epsrel=1e-13, limit=400)[0]


def tvn_exact(a, b, c, r12, r13, r23):
    """Φ₃ condicionando na primeira variável e usando bvn_exact."""
    import math

    from scipy import integrate
    from scipy.stats import norm

    s2, s3 = math.sqrt(1 - r12 ** 2), math.sqrt(1 - r13 ** 2)
    rp = (r23 - r12 * r13) / (s2 * s3)
    f = lambda x: norm.pdf(x) * bvn_exact((b - r12 * x) / s2, (c - r13 * x) / s3, rp)
    return integrate.quad(f, -40.0, a, epsabs=1e-13, epsrel=1e-11, limit=400)[0]
