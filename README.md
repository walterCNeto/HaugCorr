# HaugCorr

Fórmulas de *The Complete Guide to Option Pricing Formulas* (E. G. Haug,
2ª ed., 2006) portadas do VBA do CD para Python, com a errata aplicada, numa
aplicação Streamlit.

- **Calculadora**: as 1.588 funções do VBA das 33 planilhas, cada uma
  calculada na versão literal do CD e na corrigida, lado a lado. As entradas
  iniciais vêm da própria planilha quando a função é usada nela e, nas
  demais, de exemplos gerados e testados automaticamente.
  ✎ marca as 98 funções corrigidas pela errata (com o item, E1–E20 ou O3–O12)
  e ↳ as 151 que não mudaram de código, mas chamam uma corrigida.
- **Funções corrigidas**: tabela de todas as correções por planilha, os erros
  que são só do livro e as funções afetadas indiretamente.
- **Errata**: todos os itens (E1–E21, O1–O12) com efeito numérico.
- **Artigo (PDF)**: `artigo/haug_errata.pdf`, com as alterações em relação ao livro.

## Rodar

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Uso como pacote

```python
import haug
pv = haug.load("PlainVanilla")                   # tradução literal do VBA
pvc = haug.load("PlainVanilla", corrigido=True)  # com a errata aplicada
pvc.CNDEV(0.001)
```

## Estrutura

- `app.py` aplicação Streamlit
- `haug/vba/` traduções geradas por `tools/vba2py.py` (não editar à mão)
- `haug/errata.py` correções; `haug/exemplos.json` entradas das planilhas;
  `haug/catalogo.json` situação e entradas de cada função
  (gerado por `tools/gerar_catalogo.py`)
- `tools/` tradutor, conferência contra o cache do Excel, coleta de exemplos
- `tests/` 553 testes (tabelas e exemplos do livro, referências independentes)
- `artigo/` fonte LaTeX e PDF do artigo

## Validação

```bash
python -m pytest tests -q              # ~5 min
python tools/coverage.py PlainVanilla  # compara com os valores salvos pelo Excel
```

36.572 células das planilhas reproduzidas sem divergência (tolerância
relativa 1e-7).
