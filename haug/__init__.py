"""haug — port para Python das fórmulas de *The Complete Guide to Option
Pricing Formulas* (E. G. Haug, 2ª ed., McGraw-Hill, 2006).

Os módulos em `haug.vba` são traduções literais do VBA de cada planilha do
CD do livro (um módulo por planilha) e reproduzem os valores que o Excel
calculou. Os erros encontrados na revisão estão corrigidos em
`haug.errata`; use `load(nome, corrigido=True)` para obter o módulo com as
correções aplicadas também às funções que as chamam internamente.

    >>> import haug
    >>> pv = haug.load("PlainVanilla")
    >>> round(pv.GBlackScholes("c", 60, 65, 0.25, 0.08, 0.08, 0.30), 4)
    2.1334
"""
from __future__ import annotations

import importlib
import importlib.util
import sys

__all__ = ["load", "PLANILHAS"]

PLANILHAS = {
    "PlainVanilla": "Caps. 1-2 — Black-Scholes-Merton generalizado, gregas, modelos pré-BS",
    "AmericanApprox": "Cap. 3 — aproximações para opções americanas",
    "VariousExotic": "Cap. 4 — exóticas diversas",
    "Barriers": "Cap. 4 — barreiras",
    "Digitals": "Cap. 4 — binárias/digitais",
    "Lookbacks": "Cap. 4 — lookbacks",
    "Asians": "Cap. 4 — asiáticas",
    "PowerLog": "Cap. 4 — power e log contracts",
    "MultiTime": "Cap. 4 — opções multi-período (compostas, chooser, forward start...)",
    "TwoAssets": "Cap. 5 — opções sobre dois ativos",
    "TwoAssetBarriers": "Cap. 5 — barreiras com dois ativos",
    "FxLinked": "Cap. 5 — opções ligadas a câmbio",
    "BSMAdjustments": "Cap. 6 — ajustes ao BSM",
    "JumpDiffusion": "Cap. 6 — jump-diffusion",
    "StocasticVol": "Cap. 6 — volatilidade estocástica",
    "SkewnessKurtosis": "Cap. 6 — assimetria e curtose",
    "VarandVolSwap": "Cap. 6 — swaps de variância e volatilidade",
    "PlainTrees": "Cap. 7 — árvores binomiais e trinomiais",
    "ThreeDBinomialTrees": "Cap. 7 — árvores 3D (dois ativos)",
    "ImpliedTrinomial": "Cap. 7 — árvores trinomiais implícitas",
    "AmericanAsianTree": "Cap. 7 — árvore para asiática americana",
    "FiniteDifference": "Cap. 7 — diferenças finitas",
    "MonteCarlo": "Cap. 8 — Monte Carlo",
    "AmericanMC": "Cap. 8 — Monte Carlo para americanas (LSM)",
    "DiscreteDividend": "Cap. 9 — dividendos discretos",
    "EnergyOptions": "Cap. 10 — commodities e energia",
    "InterestRateDerivatives": "Cap. 11 — derivativos de juros",
    "SwapFRAVol": "Cap. 11 — volatilidade de swap/FRA",
    "VolatiltyCorrelation": "Cap. 12 — volatilidade e correlação",
    "Distributions": "Cap. 13 — distribuições",
    "Interpolation": "Cap. 14 — interpolação",
}


def load(nome: str, corrigido: bool = False):
    """Módulo traduzido de uma planilha; com `corrigido=True` aplica a errata.

    A versão corrigida é uma cópia independente do módulo: a literal
    continua disponível em `haug.vba.<nome>`.
    """
    if not corrigido:
        return importlib.import_module(f"haug.vba.{nome}")
    from haug import errata

    key = f"haug._corrigido.{nome}"
    if key in sys.modules:
        return sys.modules[key]
    origem = importlib.util.find_spec(f"haug.vba.{nome}").origin
    spec = importlib.util.spec_from_file_location(key, origem)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for fn_name, fn in errata.ERRATA.items():
        if hasattr(mod, fn_name):
            setattr(mod, fn_name, fn)
    for fn_name, maker in getattr(errata, "ERRATA_BOUND", {}).items():
        if hasattr(mod, fn_name):
            setattr(mod, fn_name, maker(mod))
    for fn_name, maker in getattr(errata, "ERRATA_POR_PLANILHA", {}).get(nome, {}).items():
        setattr(mod, fn_name, maker(mod))
    sys.modules[key] = mod
    return mod
