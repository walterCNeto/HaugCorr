"""Preço de referência para opções americanas, independente do código do Haug.

Binomial CRR com o último passo substituído pelo valor Black-Scholes europeu
(BBS, Broadie-Detemple 1996) e extrapolação de Richardson em n e n/2 (BBSR).
Com n = 4000 o erro fica na ordem de 1e-5 para os casos usuais.
"""
import math

import numpy as np
from scipy.stats import norm


def _bs(cp, S, X, T, r, b, v):
    S = np.asarray(S, float)
    d1 = (np.log(S / X) + (b + v * v / 2) * T) / (v * math.sqrt(T))
    d2 = d1 - v * math.sqrt(T)
    if cp == "c":
        return S * math.exp((b - r) * T) * norm.cdf(d1) - X * math.exp(-r * T) * norm.cdf(d2)
    return X * math.exp(-r * T) * norm.cdf(-d2) - S * math.exp((b - r) * T) * norm.cdf(-d1)


def bbs(cp, S, X, T, r, b, v, n):
    dt = T / n
    u = math.exp(v * math.sqrt(dt))
    d = 1 / u
    p = (math.exp(b * dt) - d) / (u - d)
    disc = math.exp(-r * dt)
    j = np.arange(n)  # nós no passo n-1
    St = S * u ** (j - (n - 1 - j)).astype(float)
    pay = (St - X) if cp == "c" else (X - St)
    V = np.maximum(_bs(cp, St, X, dt, r, b, v), pay)
    for i in range(n - 2, -1, -1):
        j = np.arange(i + 1)
        St = S * u ** (j - (i - j)).astype(float)
        cont = disc * (p * V[1 : i + 2] + (1 - p) * V[: i + 1])
        pay = (St - X) if cp == "c" else (X - St)
        V = np.maximum(cont, pay)
    return float(V[0])


def american(cp, S, X, T, r, b, v, n=4000):
    return 2 * bbs(cp, S, X, T, r, b, v, n) - bbs(cp, S, X, T, r, b, v, n // 2)
