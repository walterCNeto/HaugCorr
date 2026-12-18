

# ---------------------------------------------------------------------------
# Traduções manuais (tools/manual/Distributions.py). O VBA original usa
# GoTo para trás (ADONED) e devolve o erro do Kronrod por ByRef (KRNRDD);
# a lógica abaixo é a mesma do VBA, linha a linha.

def KRNRDD(a, b, abserr, b2p, b3p, rho21, rho31, rho):
    """VBA Trivariat.bas: KRNRDD. `abserr` é uma lista de 1 elemento (ByRef)."""
    a, b = _num(a), _num(b)
    wg = [0.272925086777901, 0.0556685671161745, 0.125580369464905,
          0.186290210927735, 0.233193764591991, 0.262804544510248]
    xgk = [0.0, 0.996369613889543, 0.978228658146057, 0.941677108578068,
           0.887062599768095, 0.816057456656221, 0.730152005574049,
           0.630599520161965, 0.519096129206812, 0.397944140952378,
           0.269543155952345, 0.136113000799362]
    wgk = [0.136577794711118, 0.00976544104596129, 0.0271565546821044,
           0.0458293785644267, 0.0630974247503748, 0.0786645719322276,
           0.0929530985969007, 0.105872074481389, 0.116739502461047,
           0.125158799100319, 0.131280684229806, 0.135193572799885]
    hflgth = (b - a) / 2
    center = (b + a) / 2
    fc = TRVFND(center, b2p, b3p, rho21, rho31, rho)
    resltg = fc * wg[0]
    resltk = fc * wgk[0]
    for j in range(1, 12):
        abscis = hflgth * xgk[j]
        funsum = (TRVFND(center - abscis, b2p, b3p, rho21, rho31, rho)
                  + TRVFND(center + abscis, b2p, b3p, rho21, rho31, rho))
        resltk += wgk[j] * funsum
        if j % 2 == 0:
            resltg += wg[j // 2] * funsum
    if isinstance(abserr, list):
        abserr[0] = 3 * abs((resltk - resltg) * hflgth)
    return resltk * hflgth


def ADONED(a, b, tol, b2p, b3p, rho21, rho31, rho):
    """VBA Trivariat.bas: ADONED (integração adaptativa global, GoTo 10 → laço)."""
    nl = 100
    ei = [0.0] * (nl + 1)
    ai = [0.0] * (nl + 1)
    bi = [0.0] * (nl + 1)
    fi = [0.0] * (nl + 1)
    ip = 1
    ai[ip] = _num(a)
    bi[ip] = _num(b)
    e = [ei[ip]]
    fi[ip] = KRNRDD(ai[ip], bi[ip], e, b2p, b3p, rho21, rho31, rho)
    ei[ip] = e[0]
    im = 1
    while True:
        im += 1
        bi[im] = bi[ip]
        ai[im] = (ai[ip] + bi[ip]) / 2
        bi[ip] = ai[im]
        fin = fi[ip]
        e = [ei[ip]]
        fi[ip] = KRNRDD(ai[ip], bi[ip], e, b2p, b3p, rho21, rho31, rho)
        ei[ip] = e[0]
        e = [ei[im]]
        fi[im] = KRNRDD(ai[im], bi[im], e, b2p, b3p, rho21, rho31, rho)
        ei[im] = e[0]
        err = abs(fin - fi[ip] - fi[im]) / 2
        ei[ip] += err
        ei[im] += err
        ip = 1
        err = 0.0
        fin = 0.0
        for i in range(1, im + 1):
            if ei[i] > ei[ip]:
                ip = i
            fin += fi[i]
            err += ei[i]
        if not (err > tol and im < nl):
            break
    return fin
