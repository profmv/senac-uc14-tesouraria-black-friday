# Laboratório de Excel: Duelo de Tesourarias

## Parte 1 - Leia isto primeiro (menos de 5 minutos)

### A ideia em três frases

A turma se divide em dois grupos, e cada grupo constrói no Excel metade de um simulador de tesouraria. Dentro do grupo, duplas ou trios trabalham por computador, e o grupo elege uma "planilha oficial". Depois os grupos trocam de computador e auditam a planilha um do outro.

Em 25/11 a turma viu o conteúdo em parte. Quem não viu o cenário abre o slide dele em `slides.html` e lê o enunciado.

### Os dois grupos

| Grupo | Nome | Rodadas | Slide |
|---|---|---|---|
| A | Tesouraria que paga | 1 (contas a pagar, desconto em cascata); 3 (faltou caixa: juros simples x compostos) | 5 e 8 |
| B | Tesouraria que recebe e aplica | 2 (contas a receber: antecipar cartão ou PIX); 4 (sobrou caixa: CDB e IR) | 6 e 9 |

### Roteiro

| Etapa | Minutos | O que acontece |
|---|---|---|
| 1. Abertura | 15 | No projetor: célula de entrada, fórmula, formato de porcentagem e regra de ouro. Aquecimento: R$ 100,00 sobe 20% e cai 20% (`=B1*(1+B2)*(1-B2)` dá R$ 96,00). |
| 2. Construção | 50 | Cada grupo monta duas abas (uma por rodada) até bater com o gabarito. |
| 3. Auditoria cruzada | 30 | Os grupos trocam de computador. Quem audita muda SÓ as células amarelas para responder dois desafios. Se não recalcula, quem construiu corrige na hora. |
| 4. Painel de decisão | 20 | Aba "Painel", uma linha por rodada. Colunas: Decisão, Entrada ou saída, Valor, Mês, Justificativa. |
| 5. Fechamento | 20 | Cada grupo tem 1 minuto para responder "Qual decisão preservou mais caixa?". Soma dos pontos. Cada aluno cita uma fórmula aprendida. |

Total: 135 minutos de trabalho. O resto: intervalo e acesso.

### Regra de ouro

Escreva na lousa: "Número só entra em célula de entrada (pintada de amarelo). Fórmula só aponta para célula, nunca tem número digitado dentro."

A auditoria testa exatamente isso.

### Pontuação

- +10 por rodada cujo resultado bate com o gabarito.
- +5 por desafio respondido corretamente pelos auditores.
- +5 para quem construiu, se a planilha sobreviveu à auditoria sem correções.

### Antes de começar

- Abra `slides.html` no projetor.
- Escreva a regra de ouro na lousa.
- Divida a turma nos grupos A e B.

### Se algo der errado

- Poucos computadores: trios e uma "planilha oficial" por grupo.
- Sem Excel: Google Planilhas ou LibreOffice Calc, com as mesmas fórmulas.
- Pouco tempo: corte o Painel, nunca a auditoria.

## Parte 2 - Cola para consultar durante a aula

Coluna A: rótulos. Coluna B: valores. Entradas (amarelas) primeiro, resultados abaixo. Separador de argumentos: `;`.

### Rodada 1 (Grupo A): contas a pagar, desconto em cascata

| Célula | Conteúdo | Fórmula | Gabarito |
|---|---|---|---|
| B1 | Valor da compra (entrada) | - | R$ 20.000,00 |
| B2 | Desconto 1 do Fornecedor A (entrada) | - | 15% |
| B3 | Desconto 2 do Fornecedor A (entrada) | - | 10% |
| B4 | Desconto do Fornecedor B (entrada) | - | 24% |
| B6 | Custo A | `=B1*(1-B2)*(1-B3)` | R$ 15.300,00 |
| B7 | Custo B | `=B1*(1-B4)` | R$ 15.200,00 |
| B8 | Desconto efetivo de A | `=1-B6/B1` | 23,5% |
| B9 | Melhor proposta | `=SE(B6<B7;"Fornecedor A";"Fornecedor B")` | Fornecedor B |
| B10 | Economia | `=ABS(B6-B7)` | R$ 100,00 |

### Rodada 3 (Grupo A): faltou caixa, juros simples x compostos

| Célula | Conteúdo | Fórmula | Gabarito |
|---|---|---|---|
| B1 | Valor que falta (entrada) | - | R$ 10.000,00 |
| B2 | Taxa ao mês (entrada) | - | 5% |
| B3 | Meses (entrada) | - | 4 |
| B5 | Total em juros simples | `=B1*(1+B2*B3)` | R$ 12.000,00 |
| B6 | Total em juros compostos | `=B1*(1+B2)^B3` | R$ 12.155,06 |
| B7 | Diferença | `=B6-B5` | R$ 155,06 |

Extra: tabela mês a mês de 0 a 12, a partir da linha 10.

- A10: mês (0 a 12).
- B10: `=$B$1*(1+$B$2*A10)`, preenchida para baixo.
- C10: `=$B$1*(1+$B$2)^A10`, preenchida para baixo.
- Gráfico de linhas com as duas curvas.

### Rodada 2 (Grupo B): contas a receber, antecipar cartão ou PIX

| Célula | Conteúdo | Fórmula | Gabarito |
|---|---|---|---|
| B1 | Valor da venda (entrada) | - | R$ 30.000,00 |
| B2 | Taxa de antecipação ao mês (entrada) | - | 2,5% |
| B3 | Meses (entrada) | - | 3 |
| B4 | Desconto no PIX (entrada) | - | 6% |
| B6 | Juros da antecipação | `=B1*B2*B3` | R$ 2.250,00 |
| B7 | Cartão antecipado, líquido | `=B1-B6` | R$ 27.750,00 |
| B8 | PIX à vista | `=B1*(1-B4)` | R$ 28.200,00 |
| B9 | Melhor opção | `=SE(B8>B7;"PIX";"Cartão antecipado")` | PIX |
| B10 | Diferença | `=ABS(B8-B7)` | R$ 450,00 |

Nota: o enunciado cobra juros simples sobre o total, por 3 meses.

### Rodada 4 (Grupo B): sobrou caixa, CDB e IR

| Célula | Conteúdo | Fórmula | Gabarito |
|---|---|---|---|
| B1 | Valor aplicado (entrada) | - | R$ 40.000,00 |
| B2 | Taxa ao mês (entrada) | - | 1% |
| B3 | Meses (entrada) | - | 3 |
| B4 | IR sobre o ganho (entrada) | - | 22,5% |
| B6 | Montante | `=B1*(1+B2)^B3` | R$ 41.212,04 |
| B7 | Ganho bruto | `=B6-B1` | R$ 1.212,04 |
| B8 | IR | `=ARRED(B7*B4;2)` | R$ 272,71 |
| B9 | Ganho líquido | `=B7-B8` | R$ 939,33 |
| B10 | Saldo líquido | `=B1+B9` | R$ 40.939,33 |

Nota: o IR incide só sobre o ganho, nunca sobre o capital inteiro.

### Desafios da auditoria

| Quem audita | Planilha | Desafio | Resposta |
|---|---|---|---|
| Grupo B | Rodada 1 | Qual segundo desconto do Fornecedor A empata com o Fornecedor B? | Cerca de 10,6% (por tentativa em B3, ou Dados > Teste de Hipóteses > Atingir Meta) |
| Grupo B | Rodada 3 | E no rotativo: 12% ao mês por 6 meses, em juros compostos? | R$ 19.738,23 |
| Grupo A | Rodada 2 | Com qual desconto no PIX as duas opções empatam? | 7,5% |
| Grupo A | Rodada 4 | E se o dinheiro ficar 5 meses? | Ganho bruto R$ 2.040,40; IR R$ 459,09; ganho líquido R$ 1.581,31 |

### Painel de decisão

Fluxo: Decisão -> entrada ou saída -> data -> efeito no saldo -> justificativa.

| Rodada | Decisão | Entrada ou saída | Valor | Mês |
|---|---|---|---|---|
| 1 | Comprar do Fornecedor B | Saída | R$ 15.200,00 | 0 |
| 2 | Vender no PIX | Entrada | R$ 28.200,00 | 0 |
| 3 | Pagar ao fornecedor em juros simples | Saída | R$ 12.000,00 | 4 |
| 4 | Aplicar no CDB | Entrada (resgate) | R$ 40.939,33 | 3 |

As quatro rodadas são cenários independentes. Não some tudo em um único saldo.

### Erros comuns no Excel

- Digitar 15 em vez de 15% (ou 0,15).
- Somar 15% + 10% em vez de aplicar um desconto após o outro.
- Digitar um número dentro da fórmula.
- Esquecer o `$` antes de preencher para baixo.
- Aplicar o IR sobre o valor total.
