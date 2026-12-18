# Errata — *The Complete Guide to Option Pricing Formulas* (Haug, 2ª ed., 2006) e VBA do CD

Revisão feita ao portar o VBA das 33 planilhas do CD para Python. Cada item
indica onde está o erro (livro, código ou ambos), o efeito numérico e o teste
que o demonstra. As correções estão em `haug/errata.py` e são aplicadas com
`haug.load(nome, corrigido=True)`; a tradução literal continua em
`haug.vba.<planilha>`, reproduzindo exatamente o que o Excel calcula.

Classificação

- **E** erro que muda números
- **C** inconsistência de convenção ou rótulo, sem erro de cálculo
- **O** defeito de planilha ou código que não altera as fórmulas do livro

## Índice

| Item | Onde | Assunto |
|---|---|---|
| E1 | código | `CNDEV` (Moro) usa só o ramo central, erro até 2,2 |
| E2 | livro e código | DdeltaDvar com S a mais |
| E3 | código | `GDeltaFromInTheMoneyProb` |
| E4 | livro e código | sinal de DzetaDtime |
| E5 | código | saddle gamma, segunda versão |
| E6 | código | BS em variância, call com sinal trocado (7 planilhas) |
| E7, E7a, E7b | livro | Tabelas 3-1 e 3-2 |
| E8 | livro | Tabela 4-3 calculada com a normal polinomial |
| E9 | código | lookback de strike flutuante troca mínimo e máximo |
| E10 | código | extreme spread com r no lugar de b |
| E11 | livro | Tabela 4-22, tipos 3 e 4 |
| E12 | livro | Tabela 5-7 (barreira de dois ativos) |
| E13 | livro e código | mínimo/máximo de duas médias geométricas |
| E14 | livro e código | best/worst digital de dois ativos |
| E15 | código | correlação de dois ativos em MonteCarlo.xls |
| E16 | livro | Tabela 6-2 (CEV), coluna X = 110 |
| E17 | livro | vetor σ_f do Miltersen-Schwartz |
| E18 | livro | árvore BDT do exemplo, quarto nível (2,18 vira 2,08) |
| E19 | livro e código | Parkinson com a média dos ranges, viés de −4,2% |
| E20 | código | high-low-close não reproduz o exemplo do livro |
| E21 | livro | precisão de Drezner (1978) com ρ alto |
| O1–O12 | código | defeitos de planilha (choques de gregas, Newton do BAW, barreiras degeneradas, SABR β = 1, malha de diferenças finitas, árvore de Derman, rô da energy swaption) |

## Caps. 1–2 — BSM generalizado e gregas (`PlainVanilla.xls`)

### E1 · `CNDEV` (normal inversa) — código

O ramo central do algoritmo de Beasley-Springer-Moro é escolhido com
`Abs(x) < 0.92`, mas x = U − 0,5 nunca passa de 0,5 em módulo. O ramo da
cauda nunca roda e a aproximação central é usada na reta toda. O polinômio
da cauda também tem um erro de digitação, `r * (c(3) + r + (c(4) + …` em
vez de `r * (c(3) + r * (c(4) + …`, que daria resultado errado se fosse
alcançado.

| U | CNDEV (CD) | N⁻¹(U) exato | erro |
|---|---|---|---|
| 0,001 | −2,753733 | −3,090232 | 0,336 |
| 0,010 | −2,309390 | −2,326348 | 0,017 |
| 0,050 | −1,644841 | −1,644854 | 1,2e-5 |

Afeta todas as funções que invertem delta ou probabilidade
(`GStrikeFromDelta`, `GVegaFromDelta`, `GGammaFromDelta`,
`InTheMoneyProbFromDelta`, `GStrikeFromInTheMoneyProb`,
`GRNDFromInTheMoneyProb`) nos deltas de cauda usados no mercado de FX
(10-delta, 5-delta). Corrigida: erro máximo de 2,3e-9 em U ∈ [1e-12, 1−1e-12].
Testes: `test_CNDEV_literal_tem_erro_na_cauda`, `test_CNDEV_corrigido`,
`test_strike_a_partir_do_delta_*`.

### E2 · `GVarianceDelta`, DdeltaDvar — livro (eq. 2.38) e código

O livro dá ∂²c/∂S∂V = −S·e^{(b−r)T}·n(d₁)·d₂/(2σ²). O fator S não deveria
estar ali. A derivada é a vanna (eq. 2.6) dividida por 2σ, ou seja,
−e^{(b−r)T}·n(d₁)·d₂/(2σ²). O valor impresso fica S vezes maior (100× para
S = 100). Teste: `test_E2_variance_delta_literal_tem_fator_S` e a diferença
finita em `test_grega_analitica_vs_diferenca_finita[GVarianceDelta]`.

### E3 · `GDeltaFromInTheMoneyProb` — só código

A função não está no livro. O VBA copia a fórmula inversa
(`InTheMoneyProbFromDelta`): multiplica a probabilidade por e^{(b−r)T}
dentro de N⁻¹, troca o sinal de σ√T e não aplica e^{(b−r)T} ao resultado.
Para S = 100, X = 70, T = 0,75, r = 5%, b = 2%, σ = 30%, devolve 0,824 com
delta correto de 0,920. A forma correta é
Δ_c = e^{(b−r)T}·N(N⁻¹(ζ) + σ√T) e Δ_p = −e^{(b−r)T}·N(N⁻¹(ζ) − σ√T).
Teste: `test_E3_*`, `test_delta_a_partir_da_probabilidade`.

### E4 · `GDzetaDtime` — livro (eqs. 2.62–2.63) e código

O livro rotula −∂ζ_call/∂T = n(d₂)(b/(σ√T) − d₁/(2T)). Como
∂d₂/∂T = b/(σ√T) − d₁/(2T), essa expressão é **+∂ζ/∂T**. Na convenção das
outras gregas de tempo do capítulo (theta, charm, color, DvegaDtime, todas
−∂/∂T, ou seja, efeito de se aproximar do vencimento), o sinal está trocado.
A saída `"zt"` de `CGBlackScholes` (sensibilidade de um dia) indica a direção
contrária. Corrigida para −∂ζ/∂T. Teste: `test_E4_dzeta_dtime_sinal`.

### O1 · `GBlackScholesNGreeks` ignora o argumento `dS`

`dS = 0.01` é atribuído incondicionalmente logo após o teste `IsMissing`, de
modo que o passo informado pelo usuário nunca é usado. Sem efeito nos valores
da planilha, que não informam `dS`.

### O2 · `GBlackScholesNGreeks("dP", …)` usa choque de ±25%

O delta numérico `"dP"` aparece na coluna de gregas numéricas ao lado do delta
analítico, mas é calculado com S·(1 ± 0,25). O erro é grande: para S = 102,
X = 100, T = 0,25, r = 10%, b = 5%, σ = 20%, dá 0,557 contra 0,637 do delta
analítico (−13%).

### Verificado sem erro

- Preço BSM generalizado contra integral lognormal (erro < 1e-9), paridade
  put-call, Black-76, Garman-Kohlhagen e a forma de variância.
- 27 gregas analíticas contra diferenças finitas do próprio preço, em 7
  conjuntos de parâmetros e para call e put. Exceto E2 e E4, todas batem.
- `CND` (Hart, precisão dupla): erro < 1e-14. `CBND` (Genz): erro < 1e-13
  contra integração exata. As aproximações de Drezner (`CBND2/3/4`): < 2e-6.
- Pontos de máximo de gamma, vega e vanna, strikes espelho e saddle gamma
  (pontos críticos conferidos numericamente).
- Vol implícita por bisseção e Newton-Raphson, intervalo de confiança da vol,
  Bachelier, Bachelier modificado e Sprenkle (contra integração).
- 32 exemplos numéricos impressos nos caps. 1–2 (p. 3 a 84). Todos batem na
  4ª casa. O theta sem drift da p. 68 difere em 4e-4 porque o livro arredonda
  n(d₁) no meio da conta.
- 37 células da planilha com valor numérico em cache: diferença zero.

## Funções auxiliares com versões diferentes entre planilhas

Das 105 funções definidas em mais de uma planilha, 16 têm versões
diferentes. As relevantes:

### E5 · `GSaddleGamma`, segunda versão — código

Em EnergyOptions, FxLinked, JumpDiffusion, SkewnessKurtosis, TwoAssetBarriers,
TwoAssets e VariousExotic a fórmula é e^{(b−r)T}·√(e/π)·√(b/σ²+1)/X, no lugar
de √(e/π)·√((2b−r)/σ²+1)/X (seção 2.2.2, versão do PlainVanilla, conferida
como valor de Γ no ponto crítico). As duas só coincidem quando b = r.

### E6 · `GBlackScholesVariance`, segunda versão — código

Nas mesmas sete planilhas, o ramo da call devolve
−S·e^{(b−r)T}·N(d₁) + X·e^{−rT}·N(d₂), isto é, o preço com o sinal trocado.

### O3 · `CBND4` na planilha Asians

Fica num módulo com `Option Base 0` mas percorre `For i = 1 To 5`. No Excel dá
"Subscript out of range". Só é alcançável por `CBNDGeneral(3, …)`.

### Equivalentes ou de convenção

`GDdeltaDvol` (reescrita algébrica equivalente), `GRhoFO` (b = 0 no
PlainVanilla; b genérico, dV/dr com b fixo = −T·V, na segunda versão; ambas
válidas), `GBlackScholesImpVolBisection` (a segunda versão devolve vazio em
vez de "NA" quando não converge).

## Cap. 3 — Aproximações americanas (`AmericanApprox.xls`)

### E7 · Tabela 3-2, coluna "Bjerksund-Stensland-93" — livro

Os 36 valores da coluna BS-93 são os do **Barone-Adesi-Whaley** calculados
pelo código (coincidem com o BAW na 4ª casa em todas as células). O BS-1993
verdadeiro, calculado com o código impresso na p. 104 e conferido pelo exemplo
da p. 103 (5,2704), é menor: por exemplo, call F = 100, T = 0,5, σ = 25%
vale 6,7571, e não 6,8013. A binomial de referência (6,7753) confirma que o
BS-1993 é cota inferior, como deve ser.

### E7a · Tabela 3-1, valores do BAW — livro

O código converge para a raiz exata do preço crítico (conferido com `brentq`
a 1e-14). Os valores impressos ficam até 2,8e-3 acima (call F = 110,
T = 0,1, σ = 15%: impresso 10,0089, correto 10,0061). Parecem vir de uma
versão anterior do cálculo.

### E7b · Tabela 3-1, Black-76 call F = 110, T = 0,5, σ = 35% — livro

Impresso 15,3080, correto 15,3086 (a paridade put-call fecha com 15,3086).

### O4 · Newton do BAW (`Kc`, `Kp`) com N(d₁) no lugar de n(d₁) — código

A inclinação usa a acumulada onde a fórmula da p. 99 tem a densidade: no
chute inicial da call e no laço da put. O preço crítico final não muda, porque
a iteração só para quando LHS = RHS. Muda apenas a velocidade de convergência.

### O5 · `EBSAmericanApprox("BSIVol")` — código

Escolhe call ou put com `If S >= S * Exp(b * T)`, que só depende do sinal de
b, e altera o `CallPutFlag` recebido. A intenção é usar a opção fora do
dinheiro (call se X ≥ S·e^{bT}).

### O6 · BAW diverge com vol baixa e dividendo alto — método/código

Para calls com b = −10%, σ = 5% e T ≥ 2, o ponto fixo do preço crítico sai do
domínio e o VBA para com erro em `Log`. Trocar N por n no chute não resolve. A
versão corrigida usa Newton protegido com bisseção de reserva e coincide com o
CD (diferença ≤ 9e-5) onde este converge.

### Verificado sem erro

- BS-2002 (incluindo `ksi`) e BS-1993: em toda a grade de teste ficam entre si
  e abaixo do preço binomial (BBSR, n = 2000), como cotas inferiores devem
  ficar. BS-2002 ≥ BS-1993 sempre.
- Tabela 3-2 BS-2002: as 36 células batem, exceto a put F = 90, T = 0,5,
  σ = 15% (impresso 10,5406, calculado 10,5400).
- Tabela 3-3 (perpétuas): 35 células batem. A perpétua satisfaz a EDO na
  região de continuação, e o BS-2002 com T = 200 converge para ela.
- Transformação put-call americana (P(S,X,r,b) = C(X,S,r−b,−b)).
- Precisão dos métodos contra a binomial (limitação dos métodos, não erro de
  código): BAW até 6% de erro em puts OTM de 1 ano, BS-1993 até 3%, BS-2002
  até 2,3%.

## Cap. 4 — Exóticas de um ativo

### 4.1–4.14 (`VariousExotic`, `PowerLog`, `MultiTime`)

#### E8 · Tabela 4-3 (powered options) calculada com a normal polinomial — livro

As 18 células foram calculadas com `CND2` (Abramowitz-Stegun 26.2.17, erro
de até 7,5e-8), e não com a `CND` de precisão dupla. Nas powered options esse
erro é multiplicado por S^i. Com i = 3 e σ = 30%, o livro imprime 15.624,1041
e o valor correto é 15.624,2475 (−0,14). Com `CND2` no lugar de `CND`, o port
reproduz as 18 células na 4ª casa. A fórmula está certa.

#### Fórmulas do livro que não estão no CD

Time-switch (4.11), ratchet (4.8) e holder-extendible (4.14.1) têm fórmula e
código impressos no livro, mas não constam do VBA das planilhas.

#### Verificado sem erro

Tabelas 4-1 (VPO), 4-2 (power), 4-4 (log option), 4-5 (fade-in), 4-6 e 4-7
(reset tipos 1 e 2): todas as 334 células batem na 4ª casa (as divergências
aparentes eram erros de OCR, conferidos na imagem). Os 11 exemplos das
seções 4.2–4.14 também batem. Checagens independentes por integração numérica:
compostas (4 tipos) e paridade, chooser complexo, identidade de Rubinstein
para o chooser simples, writer-extendible, reset (tipos 1 e 2, com o payoff
do tipo 1 = (S_T − K)/K), log option, power, powered, capped power (call e
put), VPO, moneyness e forward start. Fade-in por Monte Carlo exato nos
fixings.

### 4.15–4.16 Lookbacks e mirror (`Lookbacks`, `VariousExotic`)

#### E9 · `FloatingStrikeLookback` troca mínimo e máximo — código

A call de strike flutuante paga S_T − mín e deve usar Smin; a put paga
máx − S_T e deve usar Smax (eqs. da seção 4.15.1). O VBA faz o contrário.
No exemplo da p. 143 (S = 120, Smin = 100, T = 0,5, r = 10%, b = 4%,
σ = 30%) o CD dá 19,4363 e o livro, corretamente, 25,3533. O erro não aparece
na planilha porque ela usa S = Smin = Smax.

#### E10 · `ExtremeSpreadOption` com r no lugar de b — código

A eq. (4.49) tem e^{−b(T−t₁)}·S·e^{(b−r)T} no termo do primeiro período
(= S·e^{(b−r)t₁}·e^{−r(T−t₁)}). O VBA escreve e^{−r(T−t₁)}, nas variantes
extreme e reverse extreme. Só coincide quando b = r, justamente o caso da
Tabela 4-11 (r = b = 10%). Com S = 100, Smin = 92, Smax = 107, T = 0,75,
r = 7%, b = 3%, σ = 28%, t₁ = 0,25, a extreme call vale 9,128 (MC com
extremos exatos: 9,116 ± 0,021) e o CD dá 10,698. A versão corrigida
coincide, nos 4 tipos, com uma decomposição independente em lookbacks de
strike fixo (erro < 2e-7). Com t₁ = 0 o código divide por zero; a tabela
mostra o limite.

#### Verificado sem erro

Tabelas 4-8 (fixed strike), 4-9 (partial-time floating), 4-10 (partial-time
fixed), 4-11 (extreme spread com r = b) e 4-12 (mirror): 216 células. Monte
Carlo com máximo e mínimo contínuos exatos (ponte browniana) para fixed
strike, partial floating (λ ≠ 1) e partial fixed, com S, Smin e Smax
diferentes.

### 4.17–4.18 Barreiras (`Barriers`)

#### O7 · `StandardBarrier` com X = H devolve vazio — código

O VBA só tem os ramos `X > H` e `X < H`. Com X = H nenhum roda e a planilha
mostra 0. As duas fórmulas coincidem no limite, e a Tabela 4-13 tabula X = H
(por exemplo, cdi com S = X = H = 100 vale 7,8494, a call vanilla).

#### O8 · `SoftBarrier` com L = U divide por zero — código

O limite é a barreira padrão com H = U, que é o que a linha L = U = 95 da
Tabela 4-18 mostra.

#### Notas sobre as tabelas

- Tabela 4-17 (look-barrier): calculada com a bivariada de Drezner (1978,
  `CBND3`). Com Genz o port fica até 2e-4 acima; com `CBND3` reproduz o livro.
- Tabela 4-15 (dupla barreira): diferenças de até 2e-4 nos casos com σ = 15%.
  Nos casos com barreira plana, a série do CD (n = −5…5) coincide com uma
  implementação independente com n = −60…60.
- Com t₁ = 0 ou t₁ = T, `PartialTimeBarrier` e `LookBarrier` dividem por zero.
  As tabelas mostram os limites.

#### Verificado sem erro

Tabelas 4-13, 4-14 (knock-in americana por simetria put-call, eq. 4.53), 4-15,
4-16, 4-17, 4-18 e a coluna Reiner-Rubinstein da 4-19: 276 células. Paridade
in + out = vanilla. Monte Carlo com monitoramento contínuo exato
(probabilidade de cruzamento da ponte browniana, também para barreiras
exponenciais) para as 8 barreiras padrão com rebate, a dupla barreira
(plana e curva, call e put), as parciais A, B1 e B2 (12 casos), a
look-barrier, a soft barrier e o ajuste discreto de Broadie-Glasserman-Kou.

### 4.19 Binárias (`Digitals`)

#### E11 · Tabela 4-22, tipos (3) e (4) — livro

Os tipos (3) e (4) (asset-at-hit-or-nothing com K = H) pagam H no toque. Com
H = 100, valem 100/15 vezes os tipos (1) e (2) (cash-at-hit, K = 15). O código
dá 64,8426 e 77,7017, e o MC confirma. O livro imprime 68,0848 e 11,6553; o
(4) repete o valor do tipo (2).

#### Verificado sem erro

As outras 52 células da Tabela 4-22 e as tabelas 4-20, 4-23 e 4-24 (a 4-24
corresponde ao tipo 1 da dupla barreira binária assimétrica). Os exemplos do
gap (−0,0053), cash-or-nothing, asset-or-nothing e supershare. Integração
numérica para gap, cash-or-nothing, asset-or-nothing e supershare. Monte
Carlo com monitoramento contínuo exato para os **28 tipos** de binary barrier
(incluindo at-hit, com desconto no tempo de toque), a dupla barreira binária
(in e out) e a assimétrica (tipos 1 e 2).

### 4.20 Asiáticas (`Asians`, `TwoAssets`)

Sem erros. Tabelas 4-25 (Turnbull-Wakeman), 4-26 (HHM) e 4-27 (Curran),
135 células, e os 5 exemplos batem. A geométrica contínua coincide com a
forma fechada lognormal (erro < 1e-12). Contra Monte Carlo exato nos fixings:
Curran dentro de 0,4% e HHM dentro de 2%, também no meio do período de média
(m > 0, média realizada diferente de S). Turnbull-Wakeman dentro de 2% da
média contínua. A Tabela 4-28 (estrutura a termo de vol) não tem função no CD.

## Cap. 5 — Dois ativos (`TwoAssets`, `TwoAssetBarriers`, `FxLinked`)

### E12 · Tabela 5-7 (barreira de dois ativos) imprecisa — livro

O código coincide com uma integral 1D exata (condicionando em W₂(T), com a
probabilidade de não cruzamento da ponte e Black-Scholes condicional para S₁)
até a 5ª casa. Os valores impressos ficam sistematicamente abaixo, entre
0,0009 e 0,0054 (por exemplo, cdo X = 110, ρ = 0,5: correto 1,9003, impresso
1,8949). A Tabela 5-8 (versão parcial) está certa.

### E13 · Mínimo/máximo de duas médias geométricas — livro (eq. 5.32) e código

Ŝᵢ = Sᵢ·e^{(μᵢ−r)T} já é o forward descontado da média geométrica, mas a₁ e
a₃ usam (bᵢ + σ̂ᵢ²/2)T. O certo é (r + σ̂ᵢ²/2)T. O erro só some com bᵢ = r,
justamente o caso da Tabela 5-13 (r = b₁ = b₂ = 5%). Com b₁ = 2%, b₂ = 4%,
r = 6%, a call no mínimo vale 0,4622 (integral 2D exata) e o CD dá 0,5106
(+10%). A versão corrigida coincide com a integral nos 4 tipos.

### E14 · Best/worst of two assets cash-or-nothing — livro (eqs. 5.28–5.31, Tabela 5-12) e código

As fórmulas usam zᵢ = [ln(Sᵢ/X) + (bᵢ + σᵢ²/2)T]/(σᵢ√T) e y com +σ̂²/2.
Esses são argumentos da medida do ativo (asset-or-nothing), mas a opção paga
dinheiro e precisa da probabilidade neutra ao risco (bᵢ − σᵢ²/2). O resultado
viola até a desigualdade óbvia best ≥ worst: na Tabela 5-12, com X = 90,
best call = 3,1495 e worst call = 4,7641. O correto (S₁ = 105, S₂ = 100,
ρ = −0,75) é best 4,7955 e worst 2,6451. Forma correta:
best call = K·e^{−rT}·[1 − M(−z₁, −z₂; ρ)], worst call = K·e^{−rT}·M(z₁, z₂; ρ),
best put = K·e^{−rT}·[1 − M(z₁, z₂; ρ)], worst put = K·e^{−rT}·M(−z₁, −z₂; ρ).

### Verificado sem erro

- Tabelas 5-1, 5-2, 5-3, 5-5, 5-6, 5-8, 5-11 e 5-13 (com r = b) batem na 4ª
  casa (5-11 na 5ª).
- Tabela 5-4 (troca americana): não há função no CD. As 18 células batem
  com Bjerksund-Stensland 1993 via a transformação r' = r − b₂, b' = b₁ − b₂.
- Exemplos: correlação de dois ativos (4,7073), ação estrangeira com strike
  doméstico (8,3056).
- Contra referência exata (integral 2D ou CDF bivariada): outperformance,
  produto, troca europeia, correlação de dois ativos, opções sobre max/min
  (4 tipos), dois ativos cash-or-nothing (4 tipos), quanto, ação estrangeira
  em moeda doméstica e equity-linked FX. A barreira de dois ativos e a
  parcial foram conferidas por integral 1D exata. Kirk (spread) dentro de
  0,2% para X > 0 e exata para X = 0.

## Caps. 6–9 — Alternativas ao BSM, árvores, diferenças finitas, Monte Carlo, dividendos

### E15 · `TwoAssetCorrelation` em MonteCarlo.xls — código

A cópia da opção de correlação de dois ativos usada como referência
analítica em MonteCarlo.xls tem, na call, y₁ + ρσ₁√T no lugar de y₁ + ρσ₂√T.
A versão de TwoAssets.xls está certa (exemplo da p. 206, 4,7073; o CD
de MonteCarlo dá 4,4771).

### E16 · Tabela 6-2 (CEV), coluna X = 110 — livro

O código (aproximação de Hagan-Woodward) coincide com a solução exata de
Schroder (qui-quadrado não central) na 4ª casa em todas as células, inclusive
X = 110: 0,0481, 0,8701 e 2,3222 para σ = 1, 2 e 3. O livro imprime 0,0028,
0,3330 e 1,3468. As outras 17 células batem.

### Nota · Tabela 6-6 (Bates), coluna λ = 10, T = 0,5 — livro

As 10 células dessa coluna ficam abaixo do código (25,88 contra 26,04 para
X = 80). Um MC com 1 milhão de trajetórias dá 25,99 ± 0,03: o código está
a 1,6 erro padrão e o livro a 4. Provável série truncada no cálculo da
tabela. As outras 80 células batem.

### O9 · `FindAlpha` (SABR) divide por zero com β = 1 — código

Com β = 1 (SABR lognormal) o coeficiente cúbico da equação de α é zero, e o
solver de cúbicas divide por zero. A correção resolve a quadrática.

### O10 · `ExplicitFiniteDifferenceLnS` dimensiona a malha errada — código

A matriz é criada como `C(0 To M/2, …)`, mas é indexada pelo passo de tempo,
`C(N, i)`. Só funciona com N ≤ M/2 ("Subscript out of range" caso
contrário). As condições de contorno são de call também para a put. A versão
corrigida (dimensão N, contornos de put) converge para a referência (3e-4).

### O11 · `TrinomialTreeBarrierDerman` converge devagar e por baixo — código

Com a correção de Derman, a trinomial fica 3% abaixo do valor analítico com
n = 400 (cdo, H = 92) e 12% com H = 99. Na mesma planilha,
`BinomialBridgeBarrier` e `BarrierBinomial` acertam (erro < 0,01). Testei e
descartei duas hipóteses: a guarda `i - 1 > 0` e o peso da interpolação.
Não proponho correção.

### Convenção · `LogNormalKurt` devolve curtose em excesso

Jarrow-Rudd espera curtose cheia. A planilha soma 3 ao resultado, de forma
consistente.

### Verificado sem erro

- Cache do Excel: 13 planilhas, 100%.
- Tabelas 6-2 (exceto a coluna X = 110), 6-3, 6-4, 6-5 (Merton, 133/135, com
  diferenças de arredondamento), 6-6 (80/90) e 6-7 (HW-88, 39/42, com
  diferenças de 1e-4).
- Merton contra MC com saltos. CEV contra a fórmula exata (Hagan dentro de
  0,2%). SABR contra uma implementação independente de Hagan (1e-9).
  Hull-White 87 contra MC. Corrado-Su, Corrado-Su modificado e Jarrow-Rudd
  reduzem ao BS.
- Árvores CRR, Jarrow-Rudd, Leisen-Reimer e trinomial (europeias e
  americanas) contra BS e BBSR. Crank-Nicolson e implícita. Barreira binomial
  contra a analítica. Composta binomial (4 tipos) contra a analítica.
  Árvore 3D contra a call no máximo.
- Funções Monte Carlo sem viés. Roll-Geske-Whaley exato no modelo escrow
  (contra árvore própria).

## Cap. 10 — Commodities e energia (`EnergyOptions`)

### E17 · Vetor de volatilidade σ_f do Miltersen-Schwartz — livro (p. 408)

Na terceira componente de σ_f(t, s), o livro divide (ρ_εf − ρ_Sε ρ_Sf)² por
√(1 − ρ²_Sε). O divisor certo é (1 − ρ²_Sε), que dá ‖σ_f‖ = σ_f. Com os
parâmetros da Tabela 10-1 o efeito é desprezível (σ_f = 0,0096), e as
expressões fechadas de σ²_z e σ_xz batem com a integração numérica das
fórmulas gerais até 1e-10.

### O12 · Rô de `EEnergySwaption` ("fr") — código

A perna de cima desloca rj e rb em +1%, a de baixo desloca rj em +1% e rb em
−1%. O resultado é a sensibilidade só a rb, medida em rj + 1% (−0,004783 no
exemplo da p. 403). O rô da eq. (10.16), com as duas taxas em paralelo, é
−0,005902, 19% maior em módulo. A versão corrigida desloca as duas taxas nos
dois sentidos.

### Verificado sem erro

- Exemplos das pp. 399–404 (valor do forward de energia 34,0940, Black-76F
  1,6591, energy swaption 0,8761 exata e aproximada).
- `EnergySwaption` contra a soma dos pagamentos diários descontados um a um,
  paridade put-call e preço implícito do swap.
- Tabela 10-1 inteira (Black-76, Black-76F e Miltersen-Schwartz, este por
  implementação própria). O livro imprime 0,3903 na linha X = 110, t = 0,25,
  T = 0,5, que confere com a imagem e com o cálculo.
- Delta, gama, vega e teta de `EEnergySwaption` contra diferenças finitas.

## Cap. 11 — Derivativos de juros (`InterestRateDerivatives`, `SwapFRAVol`)

### E18 · Árvore BDT do exemplo, quarto nível — livro (pp. 439–441)

Os três primeiros níveis da árvore saem iguais numa calibragem exata à
Tabela 11-2. O quarto nível impresso (7,12% a 22,99%) reprecifica o zero de
5 anos (59,35), mas implica vol do yield de 17,0%, não os 16% da tabela. O
livro diz ter usado a aproximação de Bjerksund e Stensland nesse passo.
Calibrada a 16%, a call americana vale 2,0808, contra 2,18 no livro. Com 17%
a calibragem exata reproduz 2,18.

### Notas de texto

- p. 416, convexidade do Eurodollar. Os parâmetros listam F = 96,50, mas o
  enunciado e a conta usam 95,50 (resultado 95,8437, que `MMFutures` repete).
- p. 494, Sharpe. O texto lista r_p = 0,12; o enunciado e a conta usam 28%.

### Verificado sem erro

- Exemplos de FRA, FRA sintético por câmbio, convexidade do Eurodollar, put
  sobre Eurodollar (0,1428), caplet (295.995), swaption (0,5227% e 1,7964%),
  convexidade de CMS (0,0019), put sobre bond (1,1155), volatilidade de preço
  e de yield (25,92% e 20,25%), Tabela 11-1 (Schaefer-Schwartz).
- `Swaption` contra a anuidade somada fluxo a fluxo.
- `VasicekBondOption` contra a esperança exata de e^{−∫r} vezes o payoff, com
  (r_T, ∫r) normal bivariada (1e-9); exemplos da p. 431 (1,43) e do bond com
  cupom por Jamshidian (r* = 8,0050%, seis opções, total 3,6703).
- `BDTYieldOnly` contra calibragem própria nível a nível por reprecificação
  dos zeros (1e-8), em três configurações.
- `SwaptionVol` contra o cache (55 células) após corrigir variável implícita
  não inicializada no tradutor.

## Cap. 12 — Volatilidade e correlação (`VolatiltyCorrelation`)

### E19 · Volatilidade high-low de Parkinson — livro (eq. 12.2) e código

A eq. (12.2) aplica 1/(2√ln 2) à média dos ranges ln(H/L). Parkinson (1980)
usa a média dos quadrados, σ² = Σ ln²(H/L) / (4n ln 2). Como
E[ln(H/L)] = √(8/π) σ, a versão do livro subestima σ em 4,2% mesmo com
monitoramento contínuo (0,2004 na Tabela 12-1; Parkinson dá 0,2251). Um MC
com 3.000 dias de 2.000 passos confirma o viés.

### E20 · `HighLowCloseVolatility` não reproduz o exemplo — código

O exemplo da p. 449 usa n = 20, com as 20 log-variações de fechamento e os
ranges dos mesmos dias (2 a 21), e dá 0,2038. O código soma os 21 ranges,
inclusive o do primeiro dia, que não tem variação de fechamento, e divide por
21, dando 0,2009. A versão corrigida segue o livro.

### Nota · `VolatilityCone` no livro (p. 453)

A listagem impressa chama `VolatilityCone` dentro do laço, uma recursão sem
fim. O CD chama `CloseVolatility`, que é o certo.

### Verificado sem erro

- Tabela 12-1 (as duas colunas de log-variações batem com os preços
  transcritos). Volatilidade de fechamento 0,2743, EWMA com λ = 0,94 de 0,2456
  (contra recursão própria), intervalo de confiança [0,2086; 0,4006] contra
  qui-quadrado do SciPy.
- Aproximações de vol implícita (23,96% e 29,90%) e os valores exatos
  (23,99% e 30,00%) por `GImpliedVolatilityNR`.
- Vol forward implícita 7,94%, limite inferior 10,61%, correlação implícita
  0,6685, vol de cesta contra w'Σw, correlação, assimetria e curtose
  históricas contra NumPy/SciPy, cone de volatilidade contra janelas móveis.

## Cap. 13 — Distribuições (`Distributions`)

### E21 · Precisão de Drezner (1978) — livro (p. 471)

O livro atribui seis casas decimais a `CBND2`. Isso vale até |ρ| ≈ 0,8. O
erro máximo numa grade de a, b chega a 4,9e-5 com |ρ| = 0,9 e a 3,9e-3 com
|ρ| = 0,99. Nenhuma fórmula de preço do CD usa `CBND2`.

### Verificado sem erro

Contra integração numérica de alta precisão:

| Função | Erro máximo |
|---|---|
| `CND` (Hart) | 1e-16 |
| `CND2` | 7,4e-8 |
| `CNDEV` corrigida (E1), cauda inferior até 7 desvios | 3e-9 |
| `CBND` (Genz) | 3e-16 |
| `CBND4` | 8,8e-9 |
| `CBND3` (Drezner-Wesolowsky) | 5,0e-7 |
| `CTND` (trivariada de Genz) | 1e-12 |

O exemplo da p. 468 dá 0,59435 pelo polinômio de três termos, impresso como
0,5943. A `CTND` depende de `ADONED`, que usa GoTo para trás e devolve o erro
por ByRef. Essa função foi traduzida à mão.

## Cap. 14 — Fórmulas úteis (`Interpolation`)

### Nota · Interpolação bidimensional (p. 490)

O exemplo interpola variâncias e tira a raiz (6,60%). `TwoDimensionalInterpolation`
interpola linearmente a matriz que recebe. Passando variâncias, reproduz o
livro; passando vols, dá 6,50%. A planilha passa vols.

### Verificado sem erro

- Linear 6,75%, log-linear 6,735%, exponencial em fatores de desconto 0,7957,
  conversões de taxa (7,92%, 12,75%, 8,24%, 7,06%), bootstrap de zeros
  (5,83% a 8,34%), Sharpe 0,8385 e razão de confiança [0,5741; 1,1026].
- `CubicInterpolation` contra Lagrange do SciPy; `CubicSpline` contra o
  spline natural do SciPy (1e-12).

## Ferramentas de validação

Bugs do próprio porte encontrados e corrigidos ao longo dos caps. 10–14, com
a suíte e o cache revalidados depois de cada um.

- `Application.Index` indexava pela posição absoluta do array VBA. Arrays
  0-based (os coeficientes do spline) devolviam o segmento vizinho. Passou a
  contar a posição a partir de 1, como o Excel.
- As 20 fórmulas matriciais (314 células) não eram conferidas contra o cache.
  Agora são, célula a célula.
- Células vazias de um Range viravam `None`. Agora valem Empty (0 em contas,
  ignoradas por Count, Average, Min, Max e MATCH), como no VBA. Era o que
  impedia `DiscreteDividendYield` de rodar.
- Variáveis implícitas (sem `Dim`) passaram a começar em Empty.

Ao final, 36.572 células com UDF nas 31 planilhas que têm funções
(33 no CD; `BasicFRAs` e `Seasonality` não têm VBA), todas iguais ao cache do
Excel com tolerância relativa de 1e-7, e 553 testes passando.
