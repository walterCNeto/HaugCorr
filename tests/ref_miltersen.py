"""Miltersen-Schwartz (1998) por integração numérica das fórmulas gerais
(variâncias como integrais de normas de vetores), independente das
expressões fechadas do livro (p. 408)."""
import math

import numpy as np
from scipy import integrate
from scipy.stats import norm


def _vols(ss, se, sf, rsf, rse, ref, ke, kf, unit=True):
    a = (ref - rse * rsf) / math.sqrt(1 - rse ** 2)
    den = (1 - rse ** 2) if unit else math.sqrt(1 - rse ** 2)
    c = math.sqrt(1 - rsf ** 2 - (ref - rse * rsf) ** 2 / den)
    vS = np.array([ss, 0.0, 0.0])
    ue = np.array([rse, math.sqrt(1 - rse ** 2), 0.0])
    uf = np.array([rsf, a, c])
    return vS, ue * se, uf * sf, ke, kf


def ms_variancias(t, T, ss, se, sf, rsf, rse, ref, ke, kf, unit=True):
    vS, ve, vf, ke, kf = _vols(ss, se, sf, rsf, rse, ref, ke, kf, unit)

    def intexp(k, a, b, u):  # ∫_a^b e^{-k(s-u)} ds
        return (math.exp(-k * (a - u)) - math.exp(-k * (b - u))) / k

    def sigF(u):
        return vS + vf * intexp(kf, u, T, u) - ve * intexp(ke, u, T, u)

    def sigPt(u):
        return -vf * intexp(kf, u, t, u)

    sz2 = integrate.quad(lambda u: float(sigF(u) @ sigF(u)), 0, t, epsabs=1e-14, epsrel=1e-12)[0]
    sxz = integrate.quad(lambda u: -float(sigPt(u) @ sigF(u)), 0, t, epsabs=1e-14, epsrel=1e-12)[0]
    return sz2, sxz


def ms_option(cp, F, X, t, T, Pt, *par, unit=True):
    sz2, sxz = ms_variancias(t, T, *par, unit=unit)
    sz = math.sqrt(sz2)
    d1 = (math.log(F / X) - sxz + sz2 / 2) / sz
    d2 = d1 - sz
    if cp == "c":
        return Pt * (F * math.exp(-sxz) * norm.cdf(d1) - X * norm.cdf(d2))
    return Pt * (X * norm.cdf(-d2) - F * math.exp(-sxz) * norm.cdf(-d1))


def ms_fechada_livro(t, T, ss, se, sf, rsf, rse, ref, ke, kf):
    """Expressões fechadas da p. 408, transcritas como impressas."""
    E = math.exp
    sz2 = (ss ** 2 * t
           + 2 * ss * (sf * rsf / kf * (t - 1 / kf * E(-kf * T) * (E(kf * t) - 1))
                       - se * rse / ke * (t - 1 / ke * E(-ke * T) * (E(ke * t) - 1)))
           + se ** 2 / ke ** 2 * (t + 1 / (2 * ke) * E(-2 * ke * T) * (E(2 * ke * t) - 1)
                                  - 2 / ke * E(-ke * T) * (E(ke * t) - 1))
           + sf ** 2 / kf ** 2 * (t + 1 / (2 * kf) * E(-2 * kf * T) * (E(2 * kf * t) - 1)
                                  - 2 / kf * E(-kf * T) * (E(kf * t) - 1))
           - 2 * se * sf * ref / (ke * kf) * (t - 1 / ke * E(-ke * T) * (E(ke * t) - 1)
                                              - 1 / kf * E(-kf * T) * (E(kf * t) - 1)
                                              + 1 / (ke + kf) * E(-(ke + kf) * T) * (E((ke + kf) * t) - 1)))
    sxz = sf / kf * (ss * rsf * (t - 1 / kf * (1 - E(-kf * t)))
                     + sf / kf * (t - 1 / kf * E(-kf * T) * (E(kf * t) - 1) - 1 / kf * (1 - E(-kf * t))
                                  + 1 / (2 * kf) * E(-kf * T) * (E(kf * t) - E(-kf * t)))
                     - se * ref / ke * (t - 1 / ke * E(-ke * T) * (E(ke * t) - 1) - 1 / kf * (1 - E(-kf * t))
                                        + 1 / (ke + kf) * E(-ke * T) * (E(ke * t) - E(-kf * t))))
    return sz2, sxz
