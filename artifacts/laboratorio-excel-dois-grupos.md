# Laboratório de Excel: Duelo de Tesourarias

## Parte 1 - Leia isto primeiro (menos de 5 minutos)

### A ideia em quatro frases

A turma se divide em dois grupos, e cada grupo constrói no Excel metade de um simulador de tesouraria com as rodadas da aula anterior. Dentro do grupo, duplas ou trios trabalham por computador, e o grupo elege uma "planilha oficial". Depois os grupos trocam de lugar e auditam a planilha um do outro. No fim, cada aluno aplica tudo em uma meta financeira pessoal e calcula em quantos meses chega lá.

### Os dois grupos

| Grupo | Nome | Rodadas | Slides |
|---|---|---|---|
| A | Tesouraria que paga | 1 (desconto em cascata) e 3 (faltou caixa: juros simples x compostos) | 5 e 8 |
| B | Tesouraria que recebe e aplica | 2 (antecipar cartão ou PIX) e 4 (sobrou caixa: CDB e IR) | 6 e 9 |

### Roteiro

| Etapa | Min | O que acontece |
|---|---|---|
| 1. Abertura | 15 | 5 min no slide 3 (porcentagem, juros simples e compostos) e leitura do enunciado das quatro rodadas, sem apertar R. 10 min no Excel, no projetor: célula de entrada, fórmula, formato de porcentagem e regra de ouro, com o aquecimento "R$ 100,00 sobe 20% e cai 20%" (`=B1*(1+B2)*(1-B2)` dá R$ 96,00). |
| 2. Construção | 45 | Mostre o mapa de cada aba (Parte 2) só com Célula, Conteúdo e Gabarito, sem a coluna Fórmula. Cada dupla escreve as fórmulas até bater com o gabarito. Dupla travada há mais de 5 minutos: dite a fórmula. No fim, confira a planilha oficial de cada grupo e dê os pontos. |
| 3. Auditoria cruzada | 30 | Os grupos trocam de lugar, com os arquivos abertos. Cada dupla audita a planilha que encontrou: (1) Fórmulas > Mostrar Fórmulas, para achar dado digitado dentro de fórmula; (2) muda SÓ as células amarelas para responder os dois desafios e anota no papel; (3) volta as células amarelas ao valor original. Os grupos retornam e têm 5 minutos para corrigir o que foi apontado. |
| 4. Painel de decisão | 15 | Aba Painel, uma linha por movimento das duas rodadas do próprio grupo: Decisão, Entrada ou saída, Valor, Mês, Justificativa. O Valor é uma referência à célula da rodada, nunca digitado. |
| 5. Missão final: Minha Meta | 25 | Cada aluno escolhe uma meta pessoal (celular, moto, viagem, curso, reserva de emergência) e anota no papel: preço, quanto já tem, renda e que parte da renda consegue guardar. A dupla constrói a aba MinhaMeta uma vez (mapa na Parte 2). Depois cada aluno digita os seus dados nas células amarelas e anota em quantos meses chega lá. Quem não quiser usar os próprios números usa os do exemplo. |
| 6. Fechamento | 15 | Cada grupo tem 1 minuto para responder "Qual decisão preservou mais caixa?". Dois ou três voluntários contam a meta e o prazo. Soma dos pontos. Cada aluno cita uma fórmula aprendida. |

Sugestão de horários, se a aula for das 19h às 22h: 19:00 chegada e login; 19:10 abertura; 19:25 construção; 20:10 intervalo; 20:25 auditoria; 20:55 painel; 21:10 missão final; 21:35 fechamento; 21:50 salvar arquivos e folga.

### Regra de ouro

Escreva na lousa: "Dado do problema (valor, taxa, prazo, desconto, IR) só entra em célula de entrada, pintada de amarelo. A fórmula aponta para essas células e nunca repete um desses dados."

O 1 de `(1-B2)` e o 2 de `ARRED(...;2)` podem ficar na fórmula. A auditoria testa exatamente essa regra.

### Pontuação (placar na lousa; só a planilha oficial pontua)

- +10 por rodada cujo resultado bate com o gabarito.
- +5 por desafio respondido corretamente pelos auditores.
- +5 por rodada que passar na auditoria sem correção.
- +5 por computador com a aba MinhaMeta completa (os grupos têm o mesmo número de computadores).

### Antes de começar

- Abra `slides.html` no projetor. Para os alunos reverem: https://profmv.github.io/senac-uc14-tesouraria-black-friday/slides.html (a tecla R mostra o gabarito: só para conferir).
- Escreva a regra de ouro na lousa.
- Divida a turma em dois grupos com o mesmo número de computadores. Número ímpar de alunos: forme um trio.

### Se algo der errado

- Poucos computadores: trios e uma planilha oficial por grupo.
- Sem Excel: Planilhas Google ou LibreOffice Calc, com as mesmas fórmulas.
- Pouco tempo: corte o Painel, nunca a auditoria. A Missão final pode virar tarefa de casa, no Planilhas Google do celular.

## Parte 2 - Cola para consultar durante a aula

Coluna A: rótulos. Coluna B: valores. Entradas (amarelas) primeiro, resultados abaixo. Separador de argumentos: `;`. Nomes das abas: Rodada1 e Rodada3 (Grupo A), Rodada2 e Rodada4 (Grupo B), mais as abas Painel e MinhaMeta. A coluna Fórmula fica só com o professor. Arquivos: GrupoA_Oficial.xlsx e GrupoB_Oficial.xlsx. Planilha pronta do professor, com todas as abas: `artifacts/laboratorio-excel-gabarito.xlsx`. Versão para o celular: `artifacts/laboratorio-excel-dois-grupos.pdf`.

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

Extra para dupla rápida: tabela mês a mês de 0 a 12, a partir da linha 10.

- A10: mês (0 a 12).
- B10: `=$B$1*(1+$B$2*A10)`, preenchida para baixo (simples).
- C10: `=$B$1*(1+$B$2)^A10`, preenchida para baixo (compostos).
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

Extra para dupla rápida: tabela mês a mês de 0 a 12, a partir da linha 13.

- A13: mês (0 a 12).
- B13: `=$B$1*(1+$B$2)^A13`, preenchida para baixo (CDB, bruto).
- C13: `=$B$1`, preenchida para baixo (conta corrente, 0%).
- Gráfico de linhas com as duas curvas.

### Desafios da auditoria

| Quem audita | Aba | Desafio | Resposta |
|---|---|---|---|
| Grupo B | Rodada1 | Qual segundo desconto do Fornecedor A empata com o Fornecedor B? | Cerca de 10,6% (exato: 10,59%). Por tentativa em B3, com 2 casas decimais: 10,50% ainda dá Fornecedor B; 10,60% já dá Fornecedor A. |
| Grupo B | Rodada3 | E no rotativo: 12% ao mês por 6 meses, em juros compostos? | R$ 19.738,23 |
| Grupo A | Rodada2 | Com qual desconto no PIX as duas opções empatam? | 7,5% (B10 mostra R$ 0,00; no empate, o texto de B9 não importa) |
| Grupo A | Rodada4 | E se o dinheiro ficar 5 meses? | Ganho bruto R$ 2.040,40; IR R$ 459,09; ganho líquido R$ 1.581,31 |

Atalho para o primeiro desafio, só no Excel: Dados > Teste de Hipóteses > Atingir Meta. Definir célula: B6. Para valor: 15200. Alternando célula: B3.

### Painel de decisão

Fluxo: decisão -> entrada ou saída -> data -> efeito no saldo de cada cenário -> justificativa.

Para o Valor: digite `=`, clique na aba da rodada, clique na célula e tecle Enter.

| Rodada | Decisão | Entrada ou saída | Valor | Mês | Fórmula do Valor |
|---|---|---|---|---|---|
| 1 | Comprar do Fornecedor B | Saída | R$ 15.200,00 | 0 | `=Rodada1!B7` |
| 2 | Vender no PIX | Entrada | R$ 28.200,00 | 0 | `=Rodada2!B8` |
| 3 | Pagar ao fornecedor em juros simples | Saída | R$ 12.000,00 | 4 | `=Rodada3!B5` |
| 4 | Aplicar no CDB | Saída (aplicação) | R$ 40.000,00 | 0 | `=Rodada4!B1` |
| 4 | Resgatar o CDB após o IR | Entrada (resgate) | R$ 40.939,33 | 3 | `=Rodada4!B10` |

As quatro rodadas são cenários independentes. Não some tudo em um único saldo.

### Missão final: Minha Meta (individual, depois das rodadas)

Pergunta da missão: "Em quantos meses eu chego na minha meta?" A aba MinhaMeta junta o que as quatro rodadas ensinaram: desconto (Rodada 1), pagar à vista (Rodada 2), custo do crédito em juros compostos (Rodada 3) e dinheiro aplicado (Rodada 4).

Os valores abaixo são um exemplo. Cada aluno troca as células amarelas pelos seus dados. Para apresentar a missão aos alunos, projete `minha-meta.html` (cartão "Minha Meta" na página inicial do site).

| Célula | Conteúdo | Fórmula | Exemplo |
|---|---|---|---|
| B1 | Minha meta (entrada, texto) | - | Celular novo |
| B2 | Preço hoje (entrada) | - | R$ 3.000,00 |
| B3 | Desconto à vista (entrada) | - | 10% |
| B4 | Quanto já tenho guardado (entrada) | - | R$ 300,00 |
| B5 | Minha renda mensal (entrada) | - | R$ 1.500,00 |
| B6 | Parte da renda que vou guardar (entrada) | - | 10% |
| B7 | Taxa da aplicação ao mês (entrada) | - | 1% |
| B8 | Taxa do crédito ao mês (entrada) | - | 5% |
| B9 | Meses do crédito (entrada) | - | 4 |
| B11 | Valor da meta à vista | `=B2*(1-B3)` | R$ 2.700,00 |
| B12 | Depósito mensal | `=B5*B6` | R$ 150,00 |
| B13 | Falta hoje | `=B11-B4` | R$ 2.400,00 |
| B14 | Meses guardando sem aplicar | `=CONT.SE(C21:C81;"<"&B11)` | 16 |
| B15 | Meses guardando e aplicando | `=CONT.SE(B21:B81;"<"&B11)` | 15 |
| B16 | Meses ganhos com os juros | `=B14-B15` | 1 |
| B17 | Preço se comprar hoje a prazo | `=B2*(1+B8)^B9` | R$ 3.646,52 |
| B18 | Quanto custa a pressa | `=B17-B11` | R$ 946,52 |
| B19 | Pressa em % da meta | `=B18/B11` | 35,1% |

As taxas de 1% (aplicação) e 5% (crédito) são as mesmas das Rodadas 4 e 3.

Tabela mês a mês, de 0 a 60, com títulos na linha 20:

- A21: 0. A22: `=A21+1`, preenchida para baixo até a linha 81.
- B21: `=$B$4`. B22: `=B21*(1+$B$7)+$B$12`, preenchida para baixo (saldo aplicando).
- C21: `=$B$4`. C22: `=C21+$B$12`, preenchida para baixo (saldo sem aplicar).
- D21: `=SE(B21>=$B$11;"SIM";"")`, preenchida para baixo. O primeiro SIM é o mês da meta.
- Opcional, para o gráfico: E21 `=$B$11`, preenchida para baixo. Gráfico de linhas com as colunas B, C e E.

O `CONT.SE` conta os meses em que o saldo ainda está abaixo da meta, e esse número é o mês em que a meta é atingida. Se der 61, a meta não é atingida em 5 anos: aumente o depósito ou reveja a meta.

Perguntas para pensar (respostas do exemplo):

| Pergunta | Resposta do exemplo |
|---|---|
| Em quantos meses você chega guardando sem aplicar? E aplicando? | 16 e 15 meses. No mês 15 o saldo aplicado é R$ 2.762,83. |
| O que encurta mais o prazo: guardar 15% da renda em vez de 10%, ou dobrar a taxa para 2% ao mês? | Guardar 15%: 11 meses. Taxa de 2%: 14 meses. Em prazo curto, o hábito de guardar pesa mais que a taxa. |
| Quanto custa a pressa de comprar hoje a prazo? | R$ 946,52, ou 35,1% a mais do que esperar e pagar à vista. |

### Erros comuns no Excel

- Digitar 15 em vez de 15% (ou 0,15).
- Somar 15% + 10% em vez de aplicar um desconto após o outro.
- Digitar um dado do problema dentro da fórmula.
- Esquecer o `$` antes de preencher para baixo.
- Aplicar o IR sobre o valor total.
- Na tabela mês a mês: esquecer o `$` em `$B$7` e `$B$12`, ou começar o mês em 1 em vez de 0.
- Formato de porcentagem sem casas decimais: 23,5% aparece como 24%. Use Página Inicial > Aumentar Casas Decimais.
