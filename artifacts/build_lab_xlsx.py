"""Build the teacher's answer workbook for the two-group Excel lab.

Objective:
    Generate artifacts/laboratorio-excel-gabarito.xlsx with one sheet per
    lab stage (warm-up, four rounds, decision panel, audit challenges and
    the personal-goal mission). Every result is a live formula that points
    to yellow input cells, exactly as described in
    artifacts/laboratorio-excel-dois-grupos.md.

    The workbook also carries the annotations of a well-done example: an
    "Anotação" column with one sentence per row and an Excel cell note
    (author "Professor") on every formula cell. Annotations never shift the
    cell addresses of the guide; they live in free columns to the right.

Usage:
    python artifacts/build_lab_xlsx.py [output_path]

Parameters:
    output_path  Optional target file. Defaults to
                 artifacts/laboratorio-excel-gabarito.xlsx.

Outputs:
    The .xlsx file. Formulas are stored without cached values, so run a
    recalculation (LibreOffice or Excel) before reading values back.

Notes:
    Formulas are written with English function names and comma separators
    because that is the storage format of .xlsx. Excel in Portuguese shows
    them as SE, ARRED, CONT.SE and uses ";" as the argument separator.
    Column C of each sheet shows the Portuguese text of each formula.
"""

import math
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference, Series
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

FONT = "Arial"
BRL = '"R$" #,##0.00'
PCT0 = "0%"
PCT1 = "0.0%"
PCT2 = "0.00%"
INT = "0"

YELLOW = PatternFill("solid", fgColor="FFFF00")
HEAD_FILL = PatternFill("solid", fgColor="111111")
RESULT_FILL = PatternFill("solid", fgColor="F2F2F2")
THIN = Side(style="thin", color="BFBFBF")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

F_TITLE = Font(name=FONT, size=16, bold=True)
F_NOTE = Font(name=FONT, size=11, italic=True, color="555555")
F_HEAD = Font(name=FONT, size=12, bold=True, color="FFFFFF")
F_LABEL = Font(name=FONT, size=12)
F_INPUT = Font(name=FONT, size=12, bold=True, color="0000FF")
F_FORMULA = Font(name=FONT, size=12, bold=True, color="000000")
F_LINK = Font(name=FONT, size=12, bold=True, color="008000")
F_CODE = Font(name=FONT, size=11, color="555555")
F_ANNOT = Font(name=FONT, size=11, color="1F3864")

ANNOT_WIDTH = 60
ANNOT_TITLE = "Anotação"
NOTE_AUTHOR = "Professor"
INPUT_NOTE = "Entrada: dado do problema. Só esta célula é digitada."

COLOR_BLUE = "257DE0"
COLOR_ORANGE = "F47230"
COLOR_GRAY = "7F7F7F"


def text_cell(ws, ref, value, font=F_LABEL, wrap=False):
    """Write a literal string, even when it starts with '='."""
    cell = ws[ref]
    cell.value = value
    cell.data_type = "s"
    cell.font = font
    cell.alignment = Alignment(vertical="center", wrap_text=wrap)
    return cell


def header(ws, row, labels):
    """Write a dark header row."""
    for col, label in enumerate(labels, start=1):
        cell = ws.cell(row=row, column=col, value=label)
        cell.font = F_HEAD
        cell.fill = HEAD_FILL
        cell.border = BOX
        cell.alignment = Alignment(vertical="center", wrap_text=True)


def setup(ws, widths):
    """Apply column widths and a readable default zoom."""
    for idx, width in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = width
    ws.sheet_view.zoomScale = 120


def input_row(ws, row, label, value, fmt):
    """Yellow input cell in column B with its label in column A."""
    text_cell(ws, f"A{row}", label)
    cell = ws[f"B{row}"]
    cell.value = value
    if fmt:
        cell.number_format = fmt
    cell.font = F_INPUT
    cell.fill = YELLOW
    cell.border = BOX
    text_cell(ws, f"C{row}", "(entrada)", F_CODE)


def formula_row(ws, row, label, formula, fmt, pt_text, link=False):
    """Formula cell in column B with the Portuguese formula text in column C."""
    text_cell(ws, f"A{row}", label)
    cell = ws[f"B{row}"]
    cell.value = formula
    if fmt:
        cell.number_format = fmt
    cell.font = F_LINK if link else F_FORMULA
    cell.fill = RESULT_FILL
    cell.border = BOX
    cell.alignment = Alignment(horizontal="right")
    text_cell(ws, f"C{row}", pt_text, F_CODE)


# ---------------------------------------------------------------------------
# Annotations: column "Anotação" and Excel cell notes
# ---------------------------------------------------------------------------

def fit_height(ws, row, text, width=ANNOT_WIDTH):
    """Raise the row height so wrapped annotation text is fully visible."""
    lines = max(1, math.ceil(len(text) / (width * 0.95)))
    height = max(20, 15 * lines + 6)
    current = ws.row_dimensions[row].height or 0
    ws.row_dimensions[row].height = max(current, height)


def annotation_title(ws, ref):
    """Column title written in a free cell, so no row is ever inserted."""
    cell = ws[ref]
    cell.value = ANNOT_TITLE
    cell.font = F_HEAD
    cell.fill = HEAD_FILL
    cell.border = BOX
    cell.alignment = Alignment(vertical="center")


def annotate(ws, ref, text):
    """Write one wrapped annotation sentence in the Anotação column."""
    cell = text_cell(ws, ref, text, F_ANNOT, wrap=True)
    cell.border = BOX
    fit_height(ws, cell.row, text)
    return cell


def annotate_block(ws, first, last, text):
    """Annotation merged over a block of table rows, so no row grows taller."""
    cell = text_cell(ws, first, text, F_ANNOT, wrap=True)
    cell.alignment = Alignment(vertical="top", wrap_text=True)
    ws.merge_cells(f"{first}:{last}")
    cell.border = BOX


def add_note(ws, ref, text):
    """Attach an Excel cell note authored by the teacher."""
    note = Comment(text, NOTE_AUTHOR)
    note.width = 340
    note.height = 50 + 16 * math.ceil(len(text) / 45)
    ws[ref].comment = note


def explain(ws, row, text, col="D", note_col="B"):
    """Annotation in the Anotação column plus the same reasoning as a cell note."""
    annotate(ws, f"{col}{row}", text)
    add_note(ws, f"{note_col}{row}", text)


def explain_input(ws, row, text, col="D"):
    """Annotation only (inputs carry the shared input note on the first one)."""
    annotate(ws, f"{col}{row}", text)


def mark_first_input(ws, ref):
    """Cell note on the first yellow input cell of the sheet."""
    add_note(ws, ref, INPUT_NOTE)


# ---------------------------------------------------------------------------
# Charts
# ---------------------------------------------------------------------------

def line_chart(ws, anchor, chart_title, x_title, specs, head_row, last_row):
    """Add a line chart with explicit series.

    specs is a list of (column, hex color, dashed) tuples. Each column has its
    series name on head_row and its values below it; column A holds the
    categories. Columns that are not listed (for example a text column) are
    never plotted.
    """
    chart = LineChart()
    chart.title = chart_title
    chart.height = 9
    chart.width = 18
    chart.roundedCorners = False
    chart.x_axis.title = x_title
    chart.y_axis.title = "R$"
    chart.x_axis.delete = False
    chart.y_axis.delete = False
    chart.y_axis.number_format = "#,##0"
    for column, color, dashed in specs:
        values = Reference(ws, min_col=column, min_row=head_row, max_row=last_row)
        series = Series(values, title_from_data=True)
        series.smooth = False
        series.graphicalProperties.line.solidFill = color
        series.graphicalProperties.line.width = 22000
        if dashed:
            series.graphicalProperties.line.dashStyle = "dash"
        chart.series.append(series)
    chart.set_categories(Reference(ws, min_col=1, min_row=head_row + 1, max_row=last_row))
    chart.legend.position = "b"
    chart.legend.overlay = False
    chart.title.overlay = False
    chart.x_axis.title.overlay = False
    chart.y_axis.title.overlay = False
    ws.add_chart(chart, anchor)


# ---------------------------------------------------------------------------
# Sheets
# ---------------------------------------------------------------------------

def sheet_leia_me(wb):
    ws = wb.active
    ws.title = "Leia-me"
    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 96
    ws.sheet_view.zoomScale = 120
    text_cell(ws, "A1", "Duelo de Tesourarias - planilha pronta do professor", F_TITLE)
    rows = [
        ("O que é", "Gabarito do laboratório de Excel em dois grupos. Roteiro completo: artifacts/laboratorio-excel-dois-grupos.md (ou o PDF para celular)."),
        ("Célula amarela", "Entrada: dado do problema (valor, taxa, prazo, desconto, IR). É a única célula que se digita."),
        ("Célula cinza", "Fórmula. Aponta para as células amarelas e nunca repete um dado do problema."),
        ("Texto verde", "Fórmula que busca o valor em outra aba."),
        ("Coluna C", "Texto da fórmula como aparece no Excel em português (separador ';')."),
        ("Coluna Anotação e notas", "Exemplo de uma planilha bem anotada. Em cada aba de cálculo, a coluna Anotação (D; F na MinhaMeta; H no Painel) traz uma frase por linha: o que a célula significa, por que a fórmula tem esse formato e que erro comum ela evita. As mesmas ideias aparecem como nota (balãozinho, triângulo vermelho no canto) nas células de fórmula, e a primeira célula amarela de cada aba tem a nota de entrada. Passe o mouse sobre a célula para ler."),
        ("Aquecimento", "R$ 100,00 sobe 20% e cai 20%: dá R$ 96,00."),
        ("Rodada1 e Rodada3", "Grupo A: desconto em cascata; juros simples x compostos."),
        ("Rodada2 e Rodada4", "Grupo B: antecipar cartão ou PIX; CDB e IR."),
        ("Painel", "Uma linha por movimento de caixa. O Valor é sempre referência a uma célula da rodada."),
        ("Desafios", "Respostas dos quatro desafios da auditoria cruzada."),
        ("MinhaMeta", "Missão final individual. Os valores são um exemplo: troque as células amarelas pelos seus dados."),
        ("Origem dos dados", "Rodadas 1 a 4: enunciados dos slides 5, 6, 8 e 9 da aula publicada em https://profmv.github.io/senac-uc14-tesouraria-black-friday/slides.html. MinhaMeta: valores inventados para exemplo; taxas de 1% e 5% ao mês repetem as Rodadas 4 e 3."),
        ("Teste rápido", "Mude uma célula amarela e veja todos os resultados da aba mudarem. Depois volte ao valor original."),
    ]
    for idx, (key, value) in enumerate(rows, start=3):
        text_cell(ws, f"A{idx}", key, Font(name=FONT, size=12, bold=True), wrap=True)
        text_cell(ws, f"B{idx}", value, F_LABEL, wrap=True)
    ws["A4"].fill = YELLOW
    ws["A5"].fill = RESULT_FILL
    ws["A6"].font = Font(name=FONT, size=12, bold=True, color="008000")
    ws.row_dimensions[8].height = 96


def std_sheet(wb, name, widths=(40, 20, 46, ANNOT_WIDTH)):
    ws = wb.create_sheet(name)
    setup(ws, widths)
    return ws


def sheet_aquecimento(wb):
    ws = std_sheet(wb, "Aquecimento")
    input_row(ws, 1, "Valor inicial", 100, BRL)
    input_row(ws, 2, "Variação (sobe e depois cai)", 0.2, PCT0)
    formula_row(ws, 3, "Valor final", "=B1*(1+B2)*(1-B2)", BRL, "=B1*(1+B2)*(1-B2)")
    text_cell(ws, "A5", "Subir 20% e cair 20% não volta ao valor inicial.", F_NOTE)
    annotation_title(ws, "D4")
    explain_input(ws, 1, "Valor de partida do exercício: é um dado do problema, por isso fica numa célula amarela.")
    explain_input(ws, 2, "Uma só taxa, usada duas vezes (sobe e depois cai): digitada uma vez, nunca repetida na fórmula.")
    explain(ws, 3, "Sobe e cai sobre bases diferentes, então os fatores se multiplicam. Erro evitado: achar que +20% e -20% se anulam e o valor volta ao início.")
    mark_first_input(ws, "B1")


def sheet_rodada1(wb):
    ws = std_sheet(wb, "Rodada1")
    input_row(ws, 1, "Valor da compra", 20000, BRL)
    input_row(ws, 2, "Desconto 1 do Fornecedor A", 0.15, PCT0)
    input_row(ws, 3, "Desconto 2 do Fornecedor A", 0.10, PCT0)
    input_row(ws, 4, "Desconto do Fornecedor B", 0.24, PCT0)
    formula_row(ws, 6, "Custo A", "=B1*(1-B2)*(1-B3)", BRL, "=B1*(1-B2)*(1-B3)")
    formula_row(ws, 7, "Custo B", "=B1*(1-B4)", BRL, "=B1*(1-B4)")
    formula_row(ws, 8, "Desconto efetivo de A", "=1-B6/B1", PCT1, "=1-B6/B1")
    formula_row(ws, 9, "Melhor proposta", '=IF(B6<B7,"Fornecedor A","Fornecedor B")', None,
                '=SE(B6<B7;"Fornecedor A";"Fornecedor B")')
    formula_row(ws, 10, "Economia", "=ABS(B6-B7)", BRL, "=ABS(B6-B7)")
    text_cell(ws, "A12", "Grupo A. Contas a pagar: desconto em cascata (slide 5).", F_NOTE)
    annotation_title(ws, "D5")
    explain_input(ws, 1, "Valor cheio da compra: dado do problema, comum às duas propostas.")
    explain_input(ws, 2, "Primeiro desconto de A, em porcentagem (0,15 ou 15%), nunca o número solto 15.")
    explain_input(ws, 3, "Segundo desconto de A: incide sobre o preço que já saiu do primeiro desconto.")
    explain_input(ws, 4, "Desconto único do Fornecedor B, guardado à parte para a fórmula do custo B apontar para ele.")
    explain(ws, 6, "Descontos em cascata se multiplicam: o segundo incide sobre o preço já reduzido, então 15% + 10% não é 25%.")
    explain(ws, 7, "Desconto único: basta multiplicar o valor por (1 - desconto), sem cascata.")
    explain(ws, 8, "Resume a cascata em um só percentual para comparar com o de B: 1 menos a razão entre o custo final e o valor cheio. Fica abaixo da soma dos descontos.")
    explain(ws, 9, "O SE compara os dois custos e escolhe o menor, porque quem paga quer gastar menos. O texto vem da fórmula, não é digitado.")
    explain(ws, 10, "ABS dá a diferença sempre positiva, sem depender de qual proposta é a vencedora.")
    mark_first_input(ws, "B1")


def sheet_rodada2(wb):
    ws = std_sheet(wb, "Rodada2")
    input_row(ws, 1, "Valor da venda", 30000, BRL)
    input_row(ws, 2, "Taxa de antecipação ao mês", 0.025, PCT1)
    input_row(ws, 3, "Meses", 3, INT)
    input_row(ws, 4, "Desconto no PIX", 0.06, PCT0)
    formula_row(ws, 6, "Juros da antecipação", "=B1*B2*B3", BRL, "=B1*B2*B3")
    formula_row(ws, 7, "Cartão antecipado, líquido", "=B1-B6", BRL, "=B1-B6")
    formula_row(ws, 8, "PIX à vista", "=B1*(1-B4)", BRL, "=B1*(1-B4)")
    formula_row(ws, 9, "Melhor opção", '=IF(B8>B7,"PIX","Cartão antecipado")', None,
                '=SE(B8>B7;"PIX";"Cartão antecipado")')
    formula_row(ws, 10, "Diferença", "=ABS(B8-B7)", BRL, "=ABS(B8-B7)")
    text_cell(ws, "A12", "Grupo B. Contas a receber (slide 6). Juros simples sobre o total, por 3 meses.", F_NOTE)
    annotation_title(ws, "D5")
    explain_input(ws, 1, "Valor total da venda no cartão: é sobre ele que a antecipação cobra a taxa.")
    explain_input(ws, 2, "Taxa de antecipação ao mês, em porcentagem: a taxa vale para cada mês antecipado.")
    explain_input(ws, 3, "Quantos meses o dinheiro é adiantado; entra na fórmula dos juros, nunca digitado dentro dela.")
    explain_input(ws, 4, "Desconto que a loja dá para quem paga no PIX, em porcentagem.")
    explain(ws, 6, "Juros simples sobre o valor cheio durante todos os meses: valor x taxa x meses, sem juros sobre juros.")
    explain(ws, 7, "O líquido do cartão é a venda menos os juros que o banco cobra para antecipar.")
    explain(ws, 8, "O desconto do PIX incide uma vez só sobre o valor da venda: valor x (1 - desconto).")
    explain(ws, 9, "Aqui quem recebe quer o maior valor, por isso o teste é B8>B7, o contrário da Rodada 1, em que quem paga quer o menor.")
    explain(ws, 10, "Diferença em módulo: quanto a melhor opção rende a mais, sem sinal negativo.")
    mark_first_input(ws, "B1")


def sheet_rodada3(wb):
    ws = std_sheet(wb, "Rodada3")
    input_row(ws, 1, "Valor que falta", 10000, BRL)
    input_row(ws, 2, "Taxa ao mês", 0.05, PCT0)
    input_row(ws, 3, "Meses", 4, INT)
    formula_row(ws, 5, "Total em juros simples", "=B1*(1+B2*B3)", BRL, "=B1*(1+B2*B3)")
    formula_row(ws, 6, "Total em juros compostos", "=B1*(1+B2)^B3", BRL, "=B1*(1+B2)^B3")
    formula_row(ws, 7, "Diferença", "=B6-B5", BRL, "=B6-B5")
    header(ws, 9, ["Mês", "Juros simples", "Juros compostos", ANNOT_TITLE])
    for month in range(13):
        row = 10 + month
        ws[f"A{row}"] = month
        ws[f"B{row}"] = f"=$B$1*(1+$B$2*A{row})"
        ws[f"C{row}"] = f"=$B$1*(1+$B$2)^A{row}"
        for col in "ABC":
            ws[f"{col}{row}"].font = F_LABEL
            ws[f"{col}{row}"].border = BOX
        ws[f"B{row}"].number_format = BRL
        ws[f"C{row}"].number_format = BRL
    text_cell(ws, "A24", "Grupo A. Faltou caixa (slide 8). Tabela: B10 =$B$1*(1+$B$2*A10) e C10 =$B$1*(1+$B$2)^A10.", F_NOTE)
    line_chart(ws, "E2", "Juros simples x compostos", "Mês", [(2, COLOR_BLUE, False), (3, COLOR_ORANGE, False)], 9, 22)
    annotation_title(ws, "D4")
    explain_input(ws, 1, "Quanto falta pagar ao fornecedor hoje: dado do problema, base de cálculo dos dois regimes.")
    explain_input(ws, 2, "Taxa ao mês em porcentagem, a mesma nos dois regimes para a comparação ser justa.")
    explain_input(ws, 3, "Prazo em meses: multiplica a taxa nos juros simples e é o expoente nos compostos.")
    explain(ws, 5, "Juros simples: a taxa incide sempre sobre o valor original, então taxa x meses entra uma única vez dentro dos parênteses.")
    explain(ws, 6, "Juros compostos: a cada mês a taxa incide sobre o saldo que já tem juros, por isso o fator (1 + taxa) é elevado ao número de meses, não multiplicado por ele.")
    explain(ws, 7, "Compostos menos simples: é o custo dos juros sobre juros. Só fica positiva depois do primeiro mês, e cresce com o prazo.")
    annotate_block(ws, "D10", "D22", "Tabela do mês 0 ao 12: o $ trava as entradas ao preencher para baixo e só o mês (coluna A) muda. Começa em 0, quando ainda não há juros.")
    add_note(ws, "B10", "Juros simples mês a mês: $B$1 e $B$2 ficam travados com $ e só o mês da coluna A muda. Erro evitado: esquecer o $ e ver a referência andar ao preencher para baixo.")
    add_note(ws, "C10", "Juros compostos mês a mês: o mês da coluna A é o expoente. Começando em 0, a linha mostra o valor original, sem juros.")
    mark_first_input(ws, "B1")


def sheet_rodada4(wb):
    ws = std_sheet(wb, "Rodada4")
    input_row(ws, 1, "Valor aplicado", 40000, BRL)
    input_row(ws, 2, "Taxa ao mês", 0.01, PCT0)
    input_row(ws, 3, "Meses", 3, INT)
    input_row(ws, 4, "IR sobre o ganho", 0.225, PCT1)
    formula_row(ws, 6, "Montante", "=B1*(1+B2)^B3", BRL, "=B1*(1+B2)^B3")
    formula_row(ws, 7, "Ganho bruto", "=B6-B1", BRL, "=B6-B1")
    formula_row(ws, 8, "IR", "=ROUND(B7*B4,2)", BRL, "=ARRED(B7*B4;2)")
    formula_row(ws, 9, "Ganho líquido", "=B7-B8", BRL, "=B7-B8")
    formula_row(ws, 10, "Saldo líquido", "=B1+B9", BRL, "=B1+B9")
    header(ws, 12, ["Mês", "CDB, bruto", "Conta corrente, 0%", ANNOT_TITLE])
    for month in range(13):
        row = 13 + month
        ws[f"A{row}"] = month
        ws[f"B{row}"] = f"=$B$1*(1+$B$2)^A{row}"
        ws[f"C{row}"] = "=$B$1"
        for col in "ABC":
            ws[f"{col}{row}"].font = F_LABEL
            ws[f"{col}{row}"].border = BOX
        ws[f"B{row}"].number_format = BRL
        ws[f"C{row}"].number_format = BRL
    text_cell(ws, "A27", "Grupo B. Sobrou caixa (slide 9). O IR incide só sobre o ganho.", F_NOTE)
    line_chart(ws, "E2", "CDB x conta corrente", "Mês", [(2, COLOR_BLUE, False), (3, COLOR_ORANGE, False)], 12, 25)
    annotation_title(ws, "D5")
    explain_input(ws, 1, "Capital aplicado: dado do problema, ponto de partida do CDB.")
    explain_input(ws, 2, "Taxa do CDB ao mês, em porcentagem.")
    explain_input(ws, 3, "Prazo da aplicação em meses: é o expoente do montante.")
    explain_input(ws, 4, "Alíquota do IR, em porcentagem: vale só para o ganho, não para o capital.")
    explain(ws, 6, "Montante com juros compostos: capital x (1 + taxa) elevado ao número de meses. Já inclui o capital de volta.")
    explain(ws, 7, "Ganho bruto é o montante menos o capital aplicado; é só esse pedaço que rendeu.")
    explain(ws, 8, "IR só sobre o ganho (B7), nunca sobre o valor todo. O ARRED fecha em centavos, como o banco cobra.")
    explain(ws, 9, "Ganho líquido: o que sobra do ganho depois de pagar o imposto.")
    explain(ws, 10, "Saldo líquido: capital de volta mais o ganho líquido. É o valor que entra no resgate.")
    annotate_block(ws, "D13", "D25", "Tabela do mês 0 ao 12: o CDB cresce pelo mesmo cálculo do montante e a conta corrente fica parada em B1 (0%). O $ trava as entradas ao preencher para baixo.")
    add_note(ws, "B13", "CDB bruto mês a mês: mesma ideia do montante, com o mês da coluna A como expoente. Os $ travam capital e taxa.")
    add_note(ws, "C13", "Conta corrente rende 0%: a linha fica reta no valor aplicado, e a distância até o CDB mostra o ganho bruto.")
    mark_first_input(ws, "B1")


def sheet_painel(wb):
    ws = wb.create_sheet("Painel")
    for col, width in zip("ABCDEFGH", (10, 40, 20, 18, 8, 58, 22, ANNOT_WIDTH)):
        ws.column_dimensions[col].width = width
    ws.sheet_view.zoomScale = 120
    header(ws, 1, ["Rodada", "Decisão", "Entrada ou saída", "Valor", "Mês", "Justificativa",
                   "Diferença a favor", ANNOT_TITLE])
    rows = [
        (1, "Comprar do Fornecedor B", "Saída", "=Rodada1!B7", 0,
         "Custa menos que o Fornecedor A, mesmo com dois descontos em cascata.", "=Rodada1!B10"),
        (2, "Vender no PIX", "Entrada", "=Rodada2!B8", 0,
         "Entra mais dinheiro, e hoje, do que antecipando o cartão.", "=Rodada2!B10"),
        (3, "Pagar ao fornecedor em juros simples", "Saída", "=Rodada3!B5", "=Rodada3!B3",
         "No mesmo prazo e taxa, juros simples custam menos que compostos.", "=Rodada3!B7"),
        (4, "Aplicar no CDB", "Saída (aplicação)", "=Rodada4!B1", 0,
         "Dinheiro parado em conta corrente rende zero.", None),
        (4, "Resgatar o CDB após o IR", "Entrada (resgate)", "=Rodada4!B10", "=Rodada4!B3",
         "Volta o capital mais o ganho líquido de IR.", "=Rodada4!B9"),
    ]
    for idx, (rodada, decisao, tipo, valor, mes, just, dif) in enumerate(rows, start=2):
        ws[f"A{idx}"] = rodada
        text_cell(ws, f"B{idx}", decisao)
        text_cell(ws, f"C{idx}", tipo)
        ws[f"D{idx}"] = valor
        ws[f"D{idx}"].number_format = BRL
        ws[f"D{idx}"].font = F_LINK
        ws[f"E{idx}"] = mes
        ws[f"E{idx}"].font = F_LINK if isinstance(mes, str) else F_LABEL
        text_cell(ws, f"F{idx}", just, wrap=True)
        if dif:
            ws[f"G{idx}"] = dif
            ws[f"G{idx}"].number_format = BRL
            ws[f"G{idx}"].font = F_LINK
        ws[f"A{idx}"].font = F_LABEL
        for col in "ABCDEFG":
            ws[f"{col}{idx}"].border = BOX
        ws.row_dimensions[idx].height = 34
    text_cell(ws, "A8", "As quatro rodadas são cenários independentes. Não some tudo em um único saldo.", F_NOTE)
    text_cell(ws, "A9", "Para o Valor: digite =, clique na aba da rodada, clique na célula e tecle Enter. Exemplo: =Rodada1!B7", F_NOTE)
    # The Valor formulas live in column D, so the cell notes go there.
    explain(ws, 2, "Valor é link para o custo do Fornecedor B na Rodada1 (B7): saída de caixa no mês 0, sem redigitar o número.", col="H", note_col="D")
    explain(ws, 3, "Valor é link para o PIX à vista da Rodada2 (B8): entrada hoje, sem juros de antecipação.", col="H", note_col="D")
    explain(ws, 4, "Valor é link para o total em juros simples da Rodada3 (B5), pago no mês que vem de Rodada3!B3.", col="H", note_col="D")
    explain(ws, 5, "Aplicar é saída de caixa no mês 0: o valor é o capital aplicado na Rodada4 (B1).", col="H", note_col="D")
    explain(ws, 6, "Resgate é entrada no mês final e usa o saldo líquido (Rodada4!B10), já descontado o IR, não o montante bruto.", col="H", note_col="D")
    add_note(ws, "E4", "O mês também é link (Rodada3!B3): se o prazo da rodada mudar, o painel acompanha.")
    add_note(ws, "E6", "O mês do resgate é link para o prazo da Rodada4 (B3), não um número digitado.")
    add_note(ws, "G2", "Economia da Rodada1 (B10): quanto a decisão poupa em relação à proposta descartada.")
    add_note(ws, "G3", "Diferença da Rodada2 (B10): quanto o PIX rende a mais que o cartão antecipado.")
    add_note(ws, "G4", "Diferença da Rodada3 (B7): o que a escolha por juros simples poupa em relação aos compostos.")
    add_note(ws, "G6", "Ganho líquido da Rodada4 (B9): o que o CDB rende depois do IR.")


def sheet_desafios(wb):
    ws = std_sheet(wb, "Desafios", widths=(52, 20, 52, ANNOT_WIDTH))
    header(ws, 1, ["Desafio", "Resposta", "Fórmula (Excel em português)", ANNOT_TITLE])
    text_cell(ws, "A2", "Rodada1 (audita o Grupo B): segundo desconto de A que empata com B", wrap=True)
    formula_row(ws, 3, "Segundo desconto de empate", "=1-Rodada1!B7/(Rodada1!B1*(1-Rodada1!B2))", PCT2,
                "=1-Rodada1!B7/(Rodada1!B1*(1-Rodada1!B2))", link=True)
    text_cell(ws, "A5", "Rodada3 (audita o Grupo B): e no rotativo, em juros compostos?", wrap=True)
    input_row(ws, 6, "Taxa do rotativo ao mês", 0.12, PCT0)
    input_row(ws, 7, "Meses", 6, INT)
    formula_row(ws, 8, "Total em juros compostos", "=Rodada3!B1*(1+B6)^B7", BRL, "=Rodada3!B1*(1+B6)^B7", link=True)
    text_cell(ws, "A10", "Rodada2 (audita o Grupo A): desconto no PIX que empata", wrap=True)
    formula_row(ws, 11, "Desconto de empate", "=Rodada2!B6/Rodada2!B1", PCT1, "=Rodada2!B6/Rodada2!B1", link=True)
    text_cell(ws, "A13", "Rodada4 (audita o Grupo A): e se o dinheiro ficar mais meses?", wrap=True)
    input_row(ws, 14, "Meses", 5, INT)
    formula_row(ws, 15, "Montante", "=Rodada4!B1*(1+Rodada4!B2)^B14", BRL, "=Rodada4!B1*(1+Rodada4!B2)^B14", link=True)
    formula_row(ws, 16, "Ganho bruto", "=B15-Rodada4!B1", BRL, "=B15-Rodada4!B1", link=True)
    formula_row(ws, 17, "IR", "=ROUND(B16*Rodada4!B4,2)", BRL, "=ARRED(B16*Rodada4!B4;2)", link=True)
    formula_row(ws, 18, "Ganho líquido", "=B16-B17", BRL, "=B16-B17")
    text_cell(ws, "A20", "Na aula, os auditores respondem mudando só as células amarelas da aba auditada.", F_NOTE)
    explain(ws, 3, "Trabalha de trás para frente: divide o custo de B pelo preço depois do primeiro desconto de A. O que falta para chegar a 1 é o segundo desconto que empata.")
    explain_input(ws, 6, "Taxa do cenário do desafio: só esta célula amarela muda, a Rodada3 fica intacta.")
    explain_input(ws, 7, "Prazo do cenário do desafio, também só nesta aba.")
    explain(ws, 8, "Mesmo valor devido da Rodada3, mas com a taxa e o prazo do desafio. É juros compostos porque no rotativo os juros incidem sobre o saldo já com juros.")
    explain(ws, 11, "No empate, os juros da antecipação igualam o desconto do PIX em reais. Dividindo os juros pelo valor da venda, sai o desconto em porcentagem.")
    explain_input(ws, 14, "Novo prazo do desafio da Rodada4: só esta célula amarela muda.")
    explain(ws, 15, "Mesmo montante da Rodada4, mas com o prazo do desafio (B14) e não o da rodada. Capital e taxa vêm de lá.")
    explain(ws, 16, "Ganho bruto do novo prazo: montante menos o capital aplicado.")
    explain(ws, 17, "IR só sobre o ganho, com a alíquota da Rodada4, arredondado em centavos. Erro evitado: aplicar o imposto sobre o valor total.")
    explain(ws, 18, "Ganho líquido: o ganho bruto menos o IR, o que realmente fica com a empresa.")
    mark_first_input(ws, "B6")


def sheet_minha_meta(wb):
    ws = wb.create_sheet("MinhaMeta")
    for col, width in zip("ABCDEF", (40, 22, 46, 12, 16, ANNOT_WIDTH)):
        ws.column_dimensions[col].width = width
    ws.sheet_view.zoomScale = 120
    input_row(ws, 1, "Minha meta", "Celular novo", None)
    input_row(ws, 2, "Preço hoje", 3000, BRL)
    input_row(ws, 3, "Desconto à vista", 0.10, PCT0)
    input_row(ws, 4, "Quanto já tenho guardado", 300, BRL)
    input_row(ws, 5, "Minha renda mensal", 1500, BRL)
    input_row(ws, 6, "Parte da renda que vou guardar", 0.10, PCT0)
    input_row(ws, 7, "Taxa da aplicação ao mês", 0.01, PCT0)
    input_row(ws, 8, "Taxa do crédito ao mês", 0.05, PCT0)
    input_row(ws, 9, "Meses do crédito", 4, INT)
    ws["B1"].alignment = Alignment(horizontal="right")
    formula_row(ws, 11, "Valor da meta à vista", "=B2*(1-B3)", BRL, "=B2*(1-B3)")
    formula_row(ws, 12, "Depósito mensal", "=B5*B6", BRL, "=B5*B6")
    formula_row(ws, 13, "Falta hoje", "=B11-B4", BRL, "=B11-B4")
    formula_row(ws, 14, "Meses guardando sem aplicar", '=COUNTIF(C21:C81,"<"&B11)', INT, '=CONT.SE(C21:C81;"<"&B11)')
    formula_row(ws, 15, "Meses guardando e aplicando", '=COUNTIF(B21:B81,"<"&B11)', INT, '=CONT.SE(B21:B81;"<"&B11)')
    formula_row(ws, 16, "Meses ganhos com os juros", "=B14-B15", INT, "=B14-B15")
    formula_row(ws, 17, "Preço se comprar hoje a prazo", "=B2*(1+B8)^B9", BRL, "=B2*(1+B8)^B9")
    formula_row(ws, 18, "Quanto custa a pressa", "=B17-B11", BRL, "=B17-B11")
    formula_row(ws, 19, "Pressa em % da meta", "=B18/B11", PCT1, "=B18/B11")
    header(ws, 20, ["Mês", "Saldo aplicando", "Saldo sem aplicar", "Chegou?", "Meta", ANNOT_TITLE])
    for month in range(61):
        row = 21 + month
        if month == 0:
            ws[f"A{row}"] = 0
            ws[f"B{row}"] = "=$B$4"
            ws[f"C{row}"] = "=$B$4"
        else:
            ws[f"A{row}"] = f"=A{row - 1}+1"
            ws[f"B{row}"] = f"=B{row - 1}*(1+$B$7)+$B$12"
            ws[f"C{row}"] = f"=C{row - 1}+$B$12"
        ws[f"D{row}"] = f'=IF(B{row}>=$B$11,"SIM","")'
        ws[f"E{row}"] = "=$B$11"
        for col in "ABCDE":
            ws[f"{col}{row}"].font = F_LABEL
            ws[f"{col}{row}"].border = BOX
        for col in "BCE":
            ws[f"{col}{row}"].number_format = BRL
        ws[f"D{row}"].alignment = Alignment(horizontal="center")
    # No frozen panes: the wrapped annotation rows above the table would make
    # the frozen area taller than the screen.
    text_cell(ws, "H1", "Missão final: em quantos meses eu chego na minha meta?", F_TITLE)
    text_cell(ws, "H2", "Troque só as células amarelas pelos seus dados. Os valores atuais são um exemplo.", F_NOTE)
    text_cell(ws, "H3", "Se B14 ou B15 der 61, a meta não é atingida em 5 anos: aumente o depósito ou reveja a meta.", F_NOTE)
    # Series: B (aplicando), C (sem aplicar) and E (meta, dashed). Column D is text.
    line_chart(ws, "H5", "Saldo mês a mês e a meta", "Mês",
               [(2, COLOR_BLUE, False), (3, COLOR_ORANGE, False), (5, COLOR_GRAY, True)], 20, 81)
    annotation_title(ws, "F10")
    explain_input(ws, 1, "Nome da meta, só para identificar: é texto e não entra em nenhuma conta.", col="F")
    explain_input(ws, 2, "Preço de etiqueta hoje, antes de qualquer desconto.", col="F")
    explain_input(ws, 3, "Desconto de quem paga à vista, em porcentagem.", col="F")
    explain_input(ws, 4, "Ponto de partida das duas tabelas de saldo (mês 0).", col="F")
    explain_input(ws, 5, "Renda mensal: a base para calcular quanto sobra para guardar.", col="F")
    explain_input(ws, 6, "Fatia da renda reservada todo mês, em porcentagem (0,10 ou 10%).", col="F")
    explain_input(ws, 7, "Rendimento mensal do dinheiro aplicado, igual ao da Rodada 4.", col="F")
    explain_input(ws, 8, "Juros do crédito ao mês, os mesmos da Rodada 3.", col="F")
    explain_input(ws, 9, "Prazo do crédito em meses: é o expoente do preço a prazo.", col="F")
    explain(ws, 11, "A meta real é o preço com o desconto à vista, não o preço cheio. Multiplica por (1 - desconto), como na Rodada 1.", col="F")
    explain(ws, 12, "Depósito mensal = renda x parte guardada. A parte vem em porcentagem, por isso a multiplicação.", col="F")
    explain(ws, 13, "Falta hoje = meta à vista menos o que já está guardado. Não é a meta inteira.", col="F")
    explain(ws, 14, "CONT.SE conta os meses em que o saldo sem aplicar ainda está abaixo da meta, e isso é igual ao mês em que a meta é atingida. Erro evitado: contar na mão olhando a tabela.", col="F")
    explain(ws, 15, "CONT.SE conta os meses em que o saldo aplicado ainda está abaixo da meta, o que é igual ao mês em que a meta é atingida. Se der 61, não chega em 5 anos.", col="F")
    explain(ws, 16, "Diferença entre os dois prazos: quantos meses os juros da aplicação economizam.", col="F")
    explain(ws, 17, "Comprar a prazo hoje usa juros compostos (Rodada 3) sobre o preço cheio: preço x (1 + taxa) elevado ao prazo.", col="F")
    explain(ws, 18, "A pressa custa o que se paga a mais por comprar a prazo hoje em vez de esperar e pagar à vista.", col="F")
    explain(ws, 19, "A pressa em porcentagem da meta à vista, para comparar com outras metas. Divide pela meta à vista, não pelo preço cheio.", col="F")
    annotate_block(
        ws, "F21", "F40",
        "Mês 0: os dois saldos começam no valor já guardado (B4), sem depósito nem juros ainda. "
        "Saldo aplicando: o saldo do mês anterior rende juros e só depois entra o depósito; o $ trava taxa e depósito ao preencher para baixo. "
        "Saldo sem aplicar: só soma o depósito, sem juros. O mês é o anterior mais 1, a partir de 0. "
        "Chegou? mostra SIM quando o saldo aplicado alcança a meta, e o primeiro SIM é o mês da meta. "
        "A coluna Meta repete B11 só para o gráfico.")
    add_note(ws, "B22", "Saldo aplicando: o saldo anterior ganha a taxa e depois soma o depósito do mês. Os $ em B7 e B12 evitam que a referência ande ao preencher para baixo.")
    add_note(ws, "C22", "Saldo sem aplicar: o saldo anterior mais o depósito, sem juros. Mesmo depósito, por isso termina atrás do saldo aplicado.")
    add_note(ws, "D21", "SIM quando o saldo aplicado é maior ou igual à meta. O primeiro SIM da coluna é o mês em que a meta é atingida.")
    add_note(ws, "E21", "Repete a meta em todas as linhas só para desenhar a linha tracejada do gráfico.")
    mark_first_input(ws, "B1")


def build(output):
    wb = Workbook()
    sheet_leia_me(wb)
    sheet_aquecimento(wb)
    sheet_rodada1(wb)
    sheet_rodada2(wb)
    sheet_rodada3(wb)
    sheet_rodada4(wb)
    sheet_painel(wb)
    sheet_desafios(wb)
    sheet_minha_meta(wb)
    wb.properties.title = "Duelo de Tesourarias - gabarito do laboratório de Excel"
    wb.properties.language = "pt-BR"
    wb.save(output)
    return output


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("laboratorio-excel-gabarito.xlsx")
    print(build(target))
