"""Runtime de compatibilidade VBA usado pelos módulos transpilados.

Reproduz a semântica do VBA que importa para as funções do Haug:
arredondamento bancário em Integer/Long, arrays com limite inferior
configurável (Option Base / Dim a(1 To n)), comparação de strings
case-insensitive (Option Compare Text) e as funções de planilha
chamadas via Application.*.
"""
from __future__ import annotations

import math
import random as _random

from scipy import stats as _st
from scipy import special as _sp


class _Missing:
    def __repr__(self):
        return "MISSING"

    def __bool__(self):
        return False


MISSING = _Missing()


class VBAError(Exception):
    """Erro de execução equivalente a um #VALUE! na planilha."""


def IsMissing(x):
    return x is MISSING


# ---------------------------------------------------------------- conversões
def _cint(x):
    """CInt/CLng: arredondamento bancário (meio para o par)."""
    if isinstance(x, bool):
        return -1 if x else 0
    if isinstance(x, str):
        x = float(x)
    return int(round(float(x)))


def _cdbl(x):
    if isinstance(x, bool):
        return -1.0 if x else 0.0
    if x is None or x is MISSING or x == "":
        return 0.0
    return float(x)


def _num(x):
    """Coerção de argumento As Double/Integer vindo da planilha."""
    if isinstance(x, bool):
        return -1.0 if x else 0.0
    if x is None or x == "":
        return 0.0
    if isinstance(x, str):
        return float(x)
    return x


def _str(x):
    if x is None:
        return ""
    if isinstance(x, float) and x.is_integer():
        return str(int(x))
    return str(x)


def _cat(a, b):
    return _str(a) + _str(b)


def _streq(a, b, text_compare):
    a, b = _str(a), _str(b)
    if text_compare:
        return a.lower() == b.lower()
    return a == b


def _idiv(a, b):
    a, b = _cint(a), _cint(b)
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b >= 0) else -q


def _mod(a, b):
    a, b = _cint(a), _cint(b)
    return int(math.fmod(a, b))


def _pow(a, b):
    try:
        r = a ** b
    except ZeroDivisionError as e:
        raise VBAError(str(e))
    if isinstance(r, complex):
        raise VBAError("potência inválida")
    return r


def _div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        raise VBAError("divisão por zero")


def _bool(x):
    if isinstance(x, str):
        lx = x.lower()
        if lx == "true":
            return True
        if lx == "false":
            return False
        return float(x) != 0
    return bool(x)


def _vand(a, b):
    if isinstance(a, bool) or isinstance(b, bool):
        return _bool(a) and _bool(b)
    return _cint(a) & _cint(b)


def _vor(a, b):
    if isinstance(a, bool) or isinstance(b, bool):
        return _bool(a) or _bool(b)
    return _cint(a) | _cint(b)


def _vnot(a):
    if isinstance(a, bool):
        return not a
    return ~_cint(a)


def _vrange(a, b, s=1):
    """Iteração de For i = a To b Step s (limites avaliados uma vez)."""
    i = a
    if s > 0:
        while i <= b + 1e-12 * (abs(b) + 1):
            yield i
            i = i + s
    elif s < 0:
        while i >= b - 1e-12 * (abs(b) + 1):
            yield i
            i = i + s
    else:
        raise VBAError("Step 0")


# --------------------------------------------------------------- matemática
def Log(x):
    try:
        return math.log(x)
    except ValueError:
        raise VBAError("Log de número não positivo")


def Exp(x):
    try:
        return math.exp(x)
    except OverflowError:
        raise VBAError("overflow em Exp")


def Sqr(x):
    if x < 0:
        raise VBAError("Sqr de número negativo")
    return math.sqrt(x)


def Abs(x):
    return abs(x)


def Sgn(x):
    return (x > 0) - (x < 0)


def Atn(x):
    return math.atan(x)


def Sin(x):
    return math.sin(x)


def Cos(x):
    return math.cos(x)


def Tan(x):
    return math.tan(x)


def Int(x):
    return math.floor(x)


def Fix(x):
    return math.trunc(x)


def CDbl(x):
    return _cdbl(x)


def CInt(x):
    return _cint(x)


def CLng(x):
    return _cint(x)


def CStr(x):
    return _str(x)


def Val(x):
    try:
        return float(x)
    except Exception:
        return 0.0


def Round(x, n=0):
    return round(x, int(n))


def UCase(s):
    return _str(s).upper()


def LCase(s):
    return _str(s).lower()


def Len(s):
    return len(_str(s))


def Left(s, n):
    return _str(s)[: int(n)]


def Right(s, n):
    n = int(n)
    return _str(s)[-n:] if n else ""


def Mid(s, start, n=None):
    s = _str(s)
    start = int(start) - 1
    return s[start:] if n is None else s[start : start + int(n)]


def IsNumeric(x):
    try:
        float(x)
        return True
    except Exception:
        return False


xlErrValue = 2015
xlErrNA = 2042
xlErrDiv0 = 2007


def CVErr(code):
    raise VBAError(f"CVErr({code})")


def IsEmpty(x):
    return x is None or x == "" or isinstance(x, _EmptyCell)


def IsArray(x):
    return isinstance(x, (VArray, list, tuple))


# Gerador de números aleatórios: Rnd do VBA não é reproduzível em Python;
# os módulos de Monte Carlo são validados estatisticamente, não célula a célula.
_rng = _random.Random(12345)


def Rnd(*_):
    return _rng.random()


def Randomize(*args):
    if args:
        _rng.seed(args[0])


def Timer():
    import time

    return time.time() % 86400


def DoEvents():
    return 0


def MsgBox(*a, **k):
    return 0


# ------------------------------------------------------------------- arrays
class VArray:
    """Array VBA de n dimensões com limites inferiores arbitrários.

    Indexação por chamada (a(i, j)) espelha a sintaxe VBA; atribuição via
    a[i, j] = v.
    """

    __slots__ = ("lb", "ub", "data")

    def __init__(self, bounds, fill=0.0):
        self.lb = tuple(int(b[0]) for b in bounds)
        self.ub = tuple(int(b[1]) for b in bounds)
        n = 1
        for lo, hi in zip(self.lb, self.ub):
            n *= max(hi - lo + 1, 0)
        self.data = [fill] * n

    @classmethod
    def from_list(cls, values, base=0):
        a = cls([(base, base + len(values) - 1)])
        a.data = list(values)
        return a

    def _off(self, idx):
        if len(idx) == 1 and len(self.lb) == 2:
            # Range-coluna ou Range-linha acessado com um índice (comportamento do Excel)
            if self.lb[1] == self.ub[1]:
                idx = (idx[0], self.lb[1])
            elif self.lb[0] == self.ub[0]:
                idx = (self.lb[0], idx[0])
        if len(idx) != len(self.lb):
            raise VBAError("número de índices errado")
        off = 0
        for k, (i, lo, hi) in enumerate(zip(idx, self.lb, self.ub)):
            i = _cint(i)
            if i < lo or i > hi:
                raise VBAError(f"índice fora do intervalo: {i} não está em [{lo},{hi}]")
            off = off * (hi - lo + 1) + (i - lo)
        return off

    def __call__(self, *idx):
        if not idx:  # `arr()` passa o array inteiro
            return self
        return self.data[self._off(idx)]

    def __getitem__(self, idx):
        if not isinstance(idx, tuple):
            idx = (idx,)
        return self.data[self._off(idx)]

    def __setitem__(self, idx, v):
        if not isinstance(idx, tuple):
            idx = (idx,)
        self.data[self._off(idx)] = v

    def redim(self, bounds, preserve=False, fill=0.0):
        new = VArray(bounds, fill)
        if preserve and len(self.lb) == len(new.lb):
            # Preserve só permite mudar a última dimensão; copia o que couber
            import itertools

            ranges = [range(max(lo, nlo), min(hi, nhi) + 1) for lo, hi, nlo, nhi in zip(self.lb, self.ub, new.lb, new.ub)]
            for idx in itertools.product(*ranges):
                new[idx] = self[idx]
        self.lb, self.ub, self.data = new.lb, new.ub, new.data

    def __len__(self):
        return len(self.data)

    def __iter__(self):
        return iter(self.data)

    def __repr__(self):
        return f"VArray(lb={self.lb}, ub={self.ub})"


def Array(*values, base=0):
    return VArray.from_list(list(values), base)


def LBound(a, dim=1):
    if isinstance(a, VArray):
        return a.lb[int(dim) - 1]
    return 1


def UBound(a, dim=1):
    if isinstance(a, VArray):
        return a.ub[int(dim) - 1]
    if isinstance(a, (list, tuple)):
        if int(dim) == 2:
            return len(a[0])
        return len(a)
    raise VBAError("UBound de não-array")


class _EmptyCell(float):
    """Célula vazia de um Range: vale 0 em contas (Empty do VBA), mas as
    funções de agregação do Excel (Count, Average, Min...) a ignoram."""

    def __repr__(self):
        return "Empty"


EMPTY_CELL = _EmptyCell(0.0)


def as_range(values):
    """Converte lista/lista de listas (um Range da planilha) em VArray base 1.
    Células vazias (None) viram EMPTY_CELL."""
    if isinstance(values, VArray):
        return values
    e = lambda v: EMPTY_CELL if v is None else v
    if values and isinstance(values[0], (list, tuple)):
        nr, nc = len(values), len(values[0])
        a = VArray([(1, nr), (1, nc)])
        for i in range(nr):
            for j in range(nc):
                a[i + 1, j + 1] = e(values[i][j])
        return a
    return VArray.from_list([e(v) for v in values], 1)


# ---------------------------------------------------- Application.* (Excel)
def _flatten(args):
    out = []
    for a in args:
        if isinstance(a, (VArray, list, tuple)):
            out.extend(_flatten(list(a)))
        elif isinstance(a, (int, float)) and not isinstance(a, (bool, _EmptyCell)):
            out.append(a)
    return out


class _WorksheetFunction:
    @staticmethod
    def Max(*a):
        return max(_flatten(a))

    @staticmethod
    def Min(*a):
        return min(_flatten(a))

    @staticmethod
    def Sum(*a):
        return sum(_flatten(a))

    @staticmethod
    def Average(*a):
        v = _flatten(a)
        return sum(v) / len(v)

    @staticmethod
    def Pi():
        return math.pi

    @staticmethod
    def Ln(x):
        return Log(x)

    @staticmethod
    def NormSDist(x):
        return float(_st.norm.cdf(x))

    @staticmethod
    def NormSInv(p):
        return float(_st.norm.ppf(p))

    @staticmethod
    def NormDist(x, mean, sd, cumulative):
        return float(_st.norm.cdf(x, mean, sd) if cumulative else _st.norm.pdf(x, mean, sd))

    @staticmethod
    def NormInv(p, mean, sd):
        return float(_st.norm.ppf(p, mean, sd))

    @staticmethod
    def ChiInv(p, df):
        # CHIINV do Excel é a inversa da cauda direita
        return float(_st.chi2.isf(p, df))

    @staticmethod
    def ChiDist(x, df):
        return float(_st.chi2.sf(x, df))

    @staticmethod
    def GammaLn(x):
        return float(_sp.gammaln(x))

    @staticmethod
    def Fact(n):
        return float(math.factorial(int(n)))

    @staticmethod
    def Combin(n, k):
        return float(math.comb(int(n), int(k)))

    @staticmethod
    def Power(a, b):
        return _pow(a, b)

    @staticmethod
    def Floor(x, sig=1):
        return math.floor(x / sig) * sig

    @staticmethod
    def Ceiling(x, sig=1):
        return math.ceil(x / sig) * sig

    @staticmethod
    def Round(x, n=0):
        # ROUND do Excel arredonda o meio para longe do zero
        f = 10.0 ** int(n)
        return math.copysign(math.floor(abs(x) * f + 0.5) / f, x)

    @staticmethod
    def Asin(x):
        return math.asin(x)

    @staticmethod
    def Acos(x):
        return math.acos(x)

    @staticmethod
    def Atan2(x, y):
        return math.atan2(y, x)

    @staticmethod
    def Odd(x):
        n = math.ceil(abs(x))
        if n % 2 == 0:
            n += 1
        return math.copysign(n, x)

    @staticmethod
    def Even(x):
        n = math.ceil(abs(x))
        if n % 2:
            n += 1
        return math.copysign(n, x)

    @staticmethod
    def BesselI(x, n):
        return float(_sp.iv(int(n), x))

    @staticmethod
    def Index(arr, i, j=None):
        """INDEX do Excel: posições contadas a partir de 1, qualquer que seja o
        limite inferior do array VBA (um array 0-based tem a posição 1 em 0)."""
        i = _cint(i)
        if isinstance(arr, VArray):
            lb, ub = arr.lb, arr.ub
            if len(lb) == 1:
                return arr(lb[0] + i - 1)
            if j is None:
                if ub[0] == lb[0]:  # vetor-linha
                    return arr(lb[0], lb[1] + i - 1)
                return arr(lb[0] + i - 1, lb[1])
            return arr(lb[0] + i - 1, lb[1] + _cint(j) - 1)
        if j is None:
            return arr(i, 1)
        return arr(i, j)

    @staticmethod
    def Correl(a, b):
        import numpy as np

        x, y = _flatten([a]), _flatten([b])
        return float(np.corrcoef(x, y)[0, 1])

    @staticmethod
    def Match(v, arr, typ=1):
        vals = _flatten([arr]) if not isinstance(arr, VArray) else list(arr.data)
        if typ == 0:
            for k, x in enumerate(vals):
                if x == v:
                    return k + 1
            raise VBAError("#N/A")
        best = None
        for k, x in enumerate(vals):
            if isinstance(x, (int, float)) and not isinstance(x, _EmptyCell) and x <= v:
                best = k + 1
        if best is None:
            raise VBAError("#N/A")
        return best

    @staticmethod
    def SumSq(*a):
        return sum(x * x for x in _flatten(a))

    @staticmethod
    def Transpose(a):
        m = _to2d(a)
        return as_range([list(col) for col in zip(*m)]) if not (isinstance(a, VArray) and len(a.lb) == 1) else as_range([[x] for x in a.data])

    @staticmethod
    def Count(*a):
        return len(_flatten(a))

    @staticmethod
    def StDev(*a):
        v = _flatten(a)
        m = sum(v) / len(v)
        return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))

    @staticmethod
    def Var(*a):
        v = _flatten(a)
        m = sum(v) / len(v)
        return sum((x - m) ** 2 for x in v) / (len(v) - 1)

    @staticmethod
    def Kurt(*a):
        import statistics  # noqa: F401

        v = _flatten(a)
        return float(_st.kurtosis(v, bias=False))

    @staticmethod
    def Skew(*a):
        v = _flatten(a)
        return float(_st.skew(v, bias=False))

    @staticmethod
    def GammaDist(x, alpha, beta, cumulative):
        d = _st.gamma(alpha, scale=beta)
        return float(d.cdf(x) if cumulative else d.pdf(x))

    @staticmethod
    def GammaInv(p, alpha, beta):
        return float(_st.gamma.ppf(p, alpha, scale=beta))

    @staticmethod
    def MMult(a, b):
        import numpy as np

        A = np.array(_to2d(a))
        B = np.array(_to2d(b))
        return as_range((A @ B).tolist())

    @staticmethod
    def MInverse(a):
        import numpy as np

        return as_range(np.linalg.inv(np.array(_to2d(a))).tolist())

    @staticmethod
    def Exp(x):
        return Exp(x)

    @staticmethod
    def Sqrt(x):
        return Sqr(x)


def _nrows(a):
    if isinstance(a, VArray):
        return a.ub[0] - a.lb[0] + 1
    return len(a)


def _ncols(a):
    if isinstance(a, VArray):
        return 1 if len(a.lb) == 1 else a.ub[1] - a.lb[1] + 1
    return len(a[0]) if a and isinstance(a[0], (list, tuple)) else 1


def _to2d(a):
    if isinstance(a, VArray):
        if len(a.lb) == 1:
            return [[a(i)] for i in range(a.lb[0], a.ub[0] + 1)]
        return [[a(i, j) for j in range(a.lb[1], a.ub[1] + 1)] for i in range(a.lb[0], a.ub[0] + 1)]
    return a


class _Application(_WorksheetFunction):
    WorksheetFunction = _WorksheetFunction

    @staticmethod
    def Volatile(*a):
        return None


Application = _Application()
WorksheetFunction = _WorksheetFunction
