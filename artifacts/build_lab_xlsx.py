"""Build the teacher's answer workbook for the two-group Excel lab.

Objective:
    Generate artifacts/laboratorio-excel-gabarito.xlsx with one sheet per
    lab stage (warm-up, four rounds, decision panel, audit challenges and
    the personal-goal mission). Every result is a live formula that points
    to yellow input cells, exactly as described in
    artifacts/laboratorio-excel-dois-grupos.md.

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

import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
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

SERIES_COLORS = ["257DE0", "F47230", "7F7F7F"]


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


def line_chart(ws, anchor, chart_title, x_title, min_col, max_col, head_row, last_row):
    """Add a line chart whose series headers sit on head_row."""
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
    data = Reference(ws, min_col=min_col, max_col=max_col, min_row=head_row, max_row=last_row)
    cats = Reference(ws, min_col=1, min_row=head_row + 1, max_row=last_row)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    for idx, series in enumerate(chart.series):
        series.smooth = False
        series.graphicalProperties.line.solidFill = SERIES_COLORS[idx]
        series.graphicalProperties.line.width = 22000
        if idx == 2:
            series.graphicalProperties.line.dashStyle = "dash"
    chart.legend.position = "b"
    chart.legend.overlay = False
    chart.title.overlay = False
    chart.x_axis.title.overlay = False
    chart.y_axis.title.overlay = False
    ws.add_chart(chart, anchor)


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
        text_cell(ws, f"A{idx}", key, Font(name=FONT, size=12, bold=True))
        text_cell(ws, f"B{idx}", value, F_LABEL, wrap=True)
    ws["A4"].fill = YELLOW
    ws["A5"].fill = RESULT_FILL
    ws["A6"].font = Font(name=FONT, size=12, bold=True, color="008000")


def std_sheet(wb, name, widths=(40, 20, 46)):
    ws = wb.create_sheet(name)
    setup(ws, widths)
    return ws


def sheet_aquecimento(wb):
    ws = std_sheet(wb, "Aquecimento")
    input_row(ws, 1, "Valor inicial", 100, BRL)
    input_row(ws, 2, "Variação (sobe e depois cai)", 0.2, PCT0)
    formula_row(ws, 3, "Valor final", "=B1*(1+B2)*(1-B2)", BRL, "=B1*(1+B2)*(1-B2)")
    text_cell(ws, "A5", "Subir 20% e cair 20% não volta ao valor inicial.", F_NOTE)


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


def sheet_rodada3(wb):
    ws = std_sheet(wb, "Rodada3")
    input_row(ws, 1, "Valor que falta", 10000, BRL)
    input_row(ws, 2, "Taxa ao mês", 0.05, PCT0)
    input_row(ws, 3, "Meses", 4, INT)
    formula_row(ws, 5, "Total em juros simples", "=B1*(1+B2*B3)", BRL, "=B1*(1+B2*B3)")
    formula_row(ws, 6, "Total em juros compostos", "=B1*(1+B2)^B3", BRL, "=B1*(1+B2)^B3")
    formula_row(ws, 7, "Diferença", "=B6-B5", BRL, "=B6-B5")
    header(ws, 9, ["Mês", "Juros simples", "Juros compostos"])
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
    line_chart(ws, "E2", "Juros simples x compostos", "Mês", 2, 3, 9, 22)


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
    header(ws, 12, ["Mês", "CDB, bruto", "Conta corrente, 0%"])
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
    line_chart(ws, "E2", "CDB x conta corrente", "Mês", 2, 3, 12, 25)


def sheet_painel(wb):
    ws = wb.create_sheet("Painel")
    for col, width in zip("ABCDEFG", (10, 40, 20, 18, 8, 58, 22)):
        ws.column_dimensions[col].width = width
    ws.sheet_view.zoomScale = 120
    header(ws, 1, ["Rodada", "Decisão", "Entrada ou saída", "Valor", "Mês", "Justificativa", "Diferença a favor"])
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


def sheet_desafios(wb):
    ws = std_sheet(wb, "Desafios", widths=(52, 20, 52))
    header(ws, 1, ["Desafio", "Resposta", "Fórmula (Excel em português)"])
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


def sheet_minha_meta(wb):
    ws = wb.create_sheet("MinhaMeta")
    for col, width in zip("ABCDE", (40, 22, 46, 12, 16)):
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
    header(ws, 20, ["Mês", "Saldo aplicando", "Saldo sem aplicar", "Chegou?", "Meta"])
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
    ws.freeze_panes = "A21"
    text_cell(ws, "G1", "Missão final: em quantos meses eu chego na minha meta?", F_TITLE)
    text_cell(ws, "G2", "Troque só as células amarelas pelos seus dados. Os valores atuais são um exemplo.", F_NOTE)
    text_cell(ws, "G3", "Se B14 ou B15 der 61, a meta não é atingida em 5 anos: aumente o depósito ou reveja a meta.", F_NOTE)
    line_chart(ws, "G5", "Saldo mês a mês e a meta", "Mês", 2, 5, 20, 81)
    # The chart must skip the text column D ("Chegou?"): rebuild its series list.
    chart = ws._charts[-1]
    chart.series = [s for i, s in enumerate(chart.series) if i != 2]
    for idx, series in enumerate(chart.series):
        series.graphicalProperties.line.solidFill = SERIES_COLORS[idx]
        if idx == 2:
            series.graphicalProperties.line.dashStyle = "dash"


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
