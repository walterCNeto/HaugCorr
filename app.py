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
EXEMPLOS = json.loads((RAIZ / "haug" / "exemplos.json").read_text(encoding="utf-8"))
PDF = RAIZ / "artigo" / "haug_errata.pdf"

st.set_page_config(page_title="HaugCorr", layout="wide")

# --------------------------------------------------------------- utilidades
CATALOGO = json.loads((RAIZ / "haug" / "catalogo.json").read_text(encoding="utf-8"))
ROTULO = {"corrigida": "✎ corrigida", "indireta": "↳ usa função corrigida", "ok": "sem alteração"}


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
    _vba._rng.seed(12345)  # Monte Carlo: mesma sequência nas duas versões
    try:
        return fn(*args), None
    except Exception as e:  # noqa: BLE001
        return None, f"{type(e).__name__}: {e}"


def rotulo_funcao(nome, fn):
    i = CATALOGO[nome][fn]
    if i["situacao"] == "corrigida":
        return f"✎ {fn}  [{i['item']}]" if i["item"] else f"✎ {fn}"
    if i["situacao"] == "indireta":
        return f"↳ {fn}"
    return fn


def tabela_corrigidas():
    linhas = []
    for nome, fs in CATALOGO.items():
        for fn, i in fs.items():
            if i["situacao"] == "corrigida":
                linhas.append({"Item": i["item"], "Planilha": nome, "Função": fn,
                               "Na planilha do CD": "sim" if i["planilha_fn"] else "auxiliar",
                               "Correção": re.sub(r"^[EO]\d+[ab]?\.\s*", "", i["resumo"])})
    def chave(it):
        m = re.match(r"([EO])(\d+)", it or "")
        return (m.group(1), int(m.group(2)), it) if m else ("Z", 0, "")

    linhas.sort(key=lambda d: (chave(d["Item"]), d["Planilha"]))
    return pd.DataFrame(linhas)


# --------------------------------------------------------------- navegação
pagina = st.sidebar.radio("Página", ["Calculadora", "Funções corrigidas", "Errata", "Artigo (PDF)", "Sobre"])
tot = {k: sum(1 for fs in CATALOGO.values() for i in fs.values() if i["situacao"] == k) for k in ROTULO}

if pagina == "Calculadora":
    st.title("Revisão das fórmulas do Haug com auxílio de IA")
    st.caption("*The Complete Guide to Option Pricing Formulas*, 2ª ed. (2006). "
               f"{sum(tot.values())} funções do CD; cada uma roda na versão literal e na corrigida. "
               f"✎ {tot['corrigida']} corrigidas diretamente · ↳ {tot['indireta']} usam uma função corrigida.")

    nome = st.sidebar.selectbox("Planilha", list(haug.PLANILHAS),
                                format_func=lambda k: f"{k} · {haug.PLANILHAS[k]}")
    filtro = st.sidebar.multiselect("Situação", list(ROTULO), default=list(ROTULO),
                                    format_func=lambda k: ROTULO[k])
    so_planilha = st.sidebar.checkbox("Só funções usadas nas células da planilha", value=False)
    busca = st.sidebar.text_input("Buscar função", "")
    ordem = {"corrigida": 0, "indireta": 1, "ok": 2}
    nomes = [fn for fn, i in CATALOGO[nome].items()
             if i["situacao"] in filtro and (i["planilha_fn"] or not so_planilha)
             and busca.lower() in fn.lower()]
    nomes.sort(key=lambda fn: (ordem.get(CATALOGO[nome][fn]["situacao"], 3), fn.lower()))
    if not nomes:
        st.warning("Nenhuma função com esses filtros.")
        st.stop()
    fn_nome = st.sidebar.selectbox(f"Função ({len(nomes)})", nomes, format_func=lambda f: rotulo_funcao(nome, f))
    info = CATALOGO[nome][fn_nome]

    orig = getattr(haug.load(nome), fn_nome)
    corr = getattr(haug.load(nome, corrigido=True), fn_nome)
    st.subheader(f"`{fn_nome}`")
    if info["situacao"] == "corrigida":
        st.error(f"✎ **Função corrigida{(' · ' + info['item']) if info['item'] else ''}.** {re.sub(r'^[EO]\d+[ab]?\.\s*', '', info['resumo'])}")
    elif info["situacao"] == "indireta":
        st.warning("↳ **Usa função corrigida** (" + ", ".join(f"`{v}`" for v in info.get("via", []))
                   + "). O código desta função não mudou, mas o resultado pode mudar.")
    else:
        st.success("Sem alteração em relação ao CD.")
    origem = {"planilha": "valores da própria planilha do CD", "manual": "valores de exemplo",
              "auto": "valores de exemplo gerados automaticamente"}.get(info["fonte"], "")
    st.caption(f"Entradas iniciais: {origem}.")

    sig = inspect.signature(orig)
    ex = info["args"] or []
    with st.form("entradas"):
        cols = st.columns(4)
        args = []
        for k, (pn, p) in enumerate(sig.parameters.items()):
            if p.kind == p.VAR_POSITIONAL:
                continue
            ini = ex[k] if k < len(ex) else None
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
            else:
                val = col.text_input(pn, "" if ini is None else repr(ini),
                                     help="Opcional; deixe em branco para omitir." if ini is None else None)
                if not val.strip():
                    args.append(_vba.MISSING)
                    continue
                try:
                    args.append(float(val) if any(c in val for c in ".eE") else int(val))
                except ValueError:
                    args.append(val)
        st.form_submit_button("Calcular")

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
        if abs(d) <= 1e-12 * max(1.0, abs(r0)):
            st.info("As duas versões coincidem para estas entradas.")
        else:
            st.warning(f"Diferença corrigida − original = {d:.6g}")
    exp = EXEMPLOS.get(f"{nome}.{fn_nome}", {}).get("valor")
    if info["fonte"] == "planilha" and exp is not None:
        st.caption(f"Valor que o Excel do CD calculou para as entradas da planilha: {fmt(exp)}")

    with st.expander("Código Python da versão usada à direita"):
        try:
            st.code(inspect.getsource(corr), language="python")
        except (OSError, TypeError):
            st.write("Fonte indisponível.")

elif pagina == "Funções corrigidas":
    st.title("Funções corrigidas")
    st.caption(f"{tot['corrigida']} ocorrências de funções substituídas pela errata nas planilhas do CD "
               f"(a mesma função auxiliar aparece em várias planilhas). Outras {tot['indireta']} funções "
               "não mudaram de código, mas chamam uma delas.")
    df = tabela_corrigidas()
    itens = list(dict.fromkeys(df["Item"]))
    sel = st.multiselect("Item da errata", itens, default=itens)
    st.dataframe(df[df["Item"].isin(sel)], width="stretch", hide_index=True)
    st.subheader("Erros só do livro (tabelas e texto)")
    st.caption("Não há função a corrigir; o código do CD está certo ou a fórmula não está no CD.")
    st.dataframe(pd.DataFrame([
        ("E7, E7a, E7b", "Tabelas 3-1 e 3-2", "Coluna BS-93 com valores do BAW; BAW e Black-76 com pequenas diferenças"),
        ("E8", "Tabela 4-3", "Powered options calculadas com a normal polinomial"),
        ("E11", "Tabela 4-22", "Tipos 3 e 4 (asset-at-hit-or-nothing)"),
        ("E12", "Tabela 5-7", "Barreira de dois ativos até 0,0054 abaixo do exato"),
        ("E16", "Tabela 6-2", "CEV, coluna X = 110"),
        ("E17", "p. 408", "Vetor σ_f do Miltersen-Schwartz (divisor trocado)"),
        ("E18", "pp. 439-441", "Árvore BDT do exemplo calibrada a 17%; call 2,081 e não 2,18"),
        ("E21", "p. 471", "Precisão de Drezner (1978) com ρ alto"),
    ], columns=["Item", "Onde", "Erro"]), width="stretch", hide_index=True)
    st.subheader("Funções afetadas indiretamente")
    ind = pd.DataFrame([{"Planilha": n, "Função": f, "Chama": ", ".join(i.get("via", []))}
                        for n, fs in CATALOGO.items() for f, i in fs.items() if i["situacao"] == "indireta"])
    st.dataframe(ind, width="stretch", hide_index=True)

elif pagina == "Errata":
    st.title("Errata")
    st.markdown((RAIZ / "ERRATA.md").read_text(encoding="utf-8"))

elif pagina == "Artigo (PDF)":
    st.title("Artigo")
    if PDF.exists():
        c1, c2 = st.columns(2)
        c1.download_button("Baixar o PDF", PDF.read_bytes(), file_name="haug_errata.pdf", mime="application/pdf")
        c2.link_button("Abrir no GitHub",
                       "https://github.com/walterCNeto/HaugCorr/blob/main/artigo/haug_errata.pdf")

        @st.cache_data(show_spinner="Renderizando o artigo…")
        def paginas_pdf(dados: bytes, escala: float = 2.0):
            """Páginas do PDF como imagens. O Chrome bloqueia PDF em iframe com data:,
            então o artigo é mostrado como imagem, que funciona em qualquer navegador."""
            import io

            import pypdfium2 as pdfium

            doc = pdfium.PdfDocument(dados)
            out = []
            for i in range(len(doc)):
                img = doc[i].render(scale=escala).to_pil()
                buf = io.BytesIO()
                img.save(buf, format="PNG")
                out.append(buf.getvalue())
            return out

        for k, png in enumerate(paginas_pdf(PDF.read_bytes()), 1):
            st.image(png, caption=f"Página {k}", width="stretch")
    else:
        st.warning("PDF não encontrado em artigo/haug_errata.pdf.")

else:
    st.title("Sobre")
    st.markdown((RAIZ / "README.md").read_text(encoding="utf-8"))
