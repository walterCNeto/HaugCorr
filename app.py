"""HaugCorr — fórmulas do Haug (2006) com a errata aplicada.

streamlit run app.py
"""
from __future__ import annotations

import inspect
import json
import math
import re
from pathlib import Path

import pandas as pd
import streamlit as st

import haug
from haug import _vba, errata

RAIZ = Path(__file__).parent
EXEMPLOS = json.loads((RAIZ / "haug" / "exemplos.json").read_text())
PDF = RAIZ / "artigo" / "haug_errata.pdf"

st.set_page_config(page_title="HaugCorr", layout="wide")

# --------------------------------------------------------------- utilidades
PADRAO = {"s": 100.0, "x": 100.0, "t": 0.5, "r": 0.08, "b": 0.04, "v": 0.3, "callputflag": "c",
          "outputflag": "p", "rho": 0.5, "ds": 0.01, "n": 100, "s1": 100.0, "s2": 100.0,
          "v1": 0.3, "v2": 0.3, "b1": 0.04, "b2": 0.04, "t1": 0.25, "t2": 0.5, "h": 90.0,
          "ameeurflag": "a", "typeflag": "cdi", "sig": 0.3, "m": 3, "branches": 5, "nsimulations": 100, "f": 100.0, "q": 0.0, "k": 0.0, "delta": 0.5}


def funcoes_corrigidas(nome: str) -> set[str]:
    mod = haug.load(nome)
    out = {k for k in errata.ERRATA if hasattr(mod, k)}
    out |= {k for k in getattr(errata, "ERRATA_BOUND", {}) if hasattr(mod, k)}
    out |= set(getattr(errata, "ERRATA_POR_PLANILHA", {}).get(nome, {}))
    return out


def item_errata(fn) -> str:
    doc = inspect.getdoc(fn) or ""
    m = re.match(r"^([EO]\d+[ab]?)\.", doc)
    return m.group(1) if m else ""


@st.cache_data
def lista_funcoes(nome: str, todas: bool) -> list[str]:
    mod = haug.load(nome)
    nomes = [n for n, f in vars(mod).items()
             if inspect.isfunction(f) and f.__module__ == mod.__name__ and not n.startswith("_")]
    if not todas:
        nomes = [n for n in nomes if f"{nome}.{n}" in EXEMPLOS]
    return sorted(nomes, key=str.lower)


def para_python(v):
    """Lista de listas (Range) vira VArray base 1; o resto passa direto."""
    if isinstance(v, list):
        return _vba.as_range(v)
    return v


def fmt(v):
    if isinstance(v, _vba.VArray):
        return None
    if isinstance(v, float):
        return f"{v:.6f}" if abs(v) >= 1e-4 or v == 0 else f"{v:.6e}"
    return str(v)


def tabela(v):
    if isinstance(v, _vba.VArray):
        if len(v.lb) == 1:
            return pd.DataFrame({"valor": [v(i) for i in range(v.lb[0], v.ub[0] + 1)]})
        return pd.DataFrame([[v(i, j) for j in range(v.lb[1], v.ub[1] + 1)] for i in range(v.lb[0], v.ub[0] + 1)])
    return None


def chamar(fn, args):
    try:
        return fn(*args), None
    except Exception as e:  # noqa: BLE001
        return None, f"{type(e).__name__}: {e}"


# --------------------------------------------------------------- navegação
pagina = st.sidebar.radio("Página", ["Calculadora", "Errata", "Artigo (PDF)", "Sobre"])

if pagina == "Calculadora":
    st.title("Fórmulas do Haug com a errata aplicada")
    st.caption("*The Complete Guide to Option Pricing Formulas*, 2ª ed. (2006). "
               "Cada função roda na versão literal do CD e na versão corrigida.")

    nome = st.sidebar.selectbox("Planilha", list(haug.PLANILHAS),
                                format_func=lambda k: f"{k} · {haug.PLANILHAS[k]}")
    todas = st.sidebar.checkbox("Mostrar também funções auxiliares", value=False)
    corrigidas = funcoes_corrigidas(nome)
    so_corr = st.sidebar.checkbox("Só funções com correção", value=False)
    nomes = lista_funcoes(nome, todas) or [
        n for n in lista_funcoes(nome, True)
        if all(q in PADRAO or p.default is not inspect.Parameter.empty
               for q, p in inspect.signature(getattr(haug.load(nome), n)).parameters.items())]
    if so_corr:
        nomes = [n for n in nomes if n in corrigidas] or nomes
    marcador = lambda n: f"{n}  ✎" if n in corrigidas else n
    fn_nome = st.sidebar.selectbox("Função", nomes, format_func=marcador)

    orig = getattr(haug.load(nome), fn_nome)
    corr = getattr(haug.load(nome, corrigido=True), fn_nome)
    if fn_nome in corrigidas:
        item = item_errata(corr)
        st.info(f"**{item or 'Correção'}** · " + (inspect.getdoc(corr) or "").split("\n\n")[0])

    sig = inspect.signature(orig)
    ex = EXEMPLOS.get(f"{nome}.{fn_nome}", {}).get("args")
    st.subheader(f"`{fn_nome}`")
    with st.form("entradas"):
        cols = st.columns(4)
        args = []
        for k, (pn, p) in enumerate(sig.parameters.items()):
            if p.kind == p.VAR_POSITIONAL:
                continue
            ini = ex[k] if ex and k < len(ex) else PADRAO.get(pn, None)
            col = cols[k % 4]
            if isinstance(ini, list):
                txt = col.text_area(pn, "\n".join(";".join("" if x is None else str(x) for x in r) for r in ini),
                                    help="Uma linha por linha do Range; colunas separadas por ';'.")
                linhas = txt.split("\n")  # linhas vazias são células vazias do Range
                val = [[(float(x) if re.fullmatch(r"\s*-?[\d.eE+-]+\s*", x) else (None if not x.strip() else x.strip()))
                        for x in ln.split(";")] for ln in linhas]
                args.append(para_python(val))
            elif isinstance(ini, str):
                args.append(col.text_input(pn, ini))
            elif ini is None and p.default is not inspect.Parameter.empty:
                txt = col.text_input(pn, "", help="Opcional; deixe em branco para omitir.")
                args.append(_vba.MISSING if not txt.strip() else float(txt))
            else:
                val = col.text_input(pn, "" if ini is None else repr(ini))
                if not val.strip():
                    args.append(_vba.MISSING)
                    continue
                try:
                    args.append(float(val) if "." in val or "e" in val.lower() else int(val))
                except ValueError:
                    args.append(val)
        ok = st.form_submit_button("Calcular")

    if True:  # recalcula a cada interação
        while args and args[-1] is _vba.MISSING:
            args.pop()
        r0, e0 = chamar(orig, list(args))
        r1, e1 = chamar(corr, list(args))
        a, b = st.columns(2)
        for col, titulo, r, e in ((a, "Original (VBA do CD)", r0, e0), (b, "Corrigida", r1, e1)):
            col.markdown(f"**{titulo}**")
            if e:
                col.error(e)
            elif tabela(r) is not None:
                col.dataframe(tabela(r), width="stretch")
            else:
                col.metric("resultado", fmt(r))
        if not e0 and not e1 and isinstance(r0, (int, float)) and isinstance(r1, (int, float)):
            d = r1 - r0
            if d == 0 or (math.isfinite(d) and abs(d) < 1e-14):
                st.success("As duas versões coincidem para estas entradas.")
            else:
                st.warning(f"Diferença corrigida − original = {d:.6g}")
        exp = EXEMPLOS.get(f"{nome}.{fn_nome}", {}).get("valor")
        if ex is not None and exp is not None:
            st.caption(f"Valor que o Excel do CD calculou para as entradas da planilha: {fmt(exp)}")

    with st.expander("Código da versão corrigida"):
        try:
            st.code(inspect.getsource(corr), language="python")
        except (OSError, TypeError):
            st.write("Fonte indisponível.")

elif pagina == "Errata":
    st.title("Errata")
    st.markdown((RAIZ / "ERRATA.md").read_text())

elif pagina == "Artigo (PDF)":
    st.title("Artigo")
    if PDF.exists():
        st.download_button("Baixar o PDF", PDF.read_bytes(), file_name="haug_errata.pdf", mime="application/pdf")
        import base64
        b64 = base64.b64encode(PDF.read_bytes()).decode()
        st.markdown(f'<iframe src="data:application/pdf;base64,{b64}" width="100%" height="900"></iframe>',
                    unsafe_allow_html=True)
    else:
        st.warning("PDF não encontrado em artigo/haug_errata.pdf.")

else:
    st.title("Sobre")
    st.markdown((RAIZ / "README.md").read_text())
