---
id: "L001"
titulo: "Graficos do openpyxl: nome do atributo e uma cor por serie"
estado: "ativa"
categoria: "geral"
tags: []
ferramenta: ""
entrada: ""
erro: ""
bloquear: false
assinaturas: ["0f5e6225086d"]
ocorrencias: 1
reincidencias: 0
criada: "2026-12-02 21:25"
ultima: "2026-12-02 21:25"
origem: "O3"
---

# L001 — Graficos do openpyxl: nome do atributo e uma cor por serie

## Regra

Em graficos do openpyxl, formate a serie por series.graphicalProperties (nao graphicProperties) e garanta uma cor para cada serie antes de indexar a lista de cores; rode o script gerador logo apos escrever o primeiro grafico.

## Erro

```text
$ python3 - <<'EOF'
p='artifacts/build_lab_xlsx.py'
s=open(p,encoding='utf-8').read()
s=s.replace('graphicProperties','graphicalProperties')
a='''    for idx, series in enumerate(chart.series):
        series.graphicalProperties.line.solidFill = SERIES_COLORS[idx]
        series.graphicalProperties.line.dashStyle = "dash" if idx == 2 else None
'''
b='''    for idx, series in enumerate(chart.series):
        series.graphicalProperties.line.solidFill = SERIES_COLORS[idx]
        if idx == 2:
            series.graphicalProperties.line.dashStyle = "dash"
'''
assert a in s; s=s.replace(a,b)
a='''de…
Exit code 1
Traceback (most recent call last):
  File "/home/user/senac-uc14-tesouraria-black-friday/artifacts/build_lab_xlsx.py", line 404, in <module>
    print(build(target))
          ~~~~~^^^^^^^^
  File "/home/user/senac-uc14-tesouraria-black-friday/artifacts/build_lab_xlsx.py", line 395, in build
    sheet_minha_meta(wb)
    ~~~~~~~~~~~~~~~~^^^^
  File "/home/user/senac-uc14-tesouraria-black-friday/artifacts/build_lab_xlsx.py", line 375, in sheet_minha_meta
    line_chart(ws, "G5", "Saldo mês a mês e a meta", "Mês", 2, 5, 20, 81)
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/user/senac-uc14-tesouraria-black-friday/artifacts/build_lab_xlsx.py", line 132, in line_chart
    series.graphicalProperties.line.solidFill = SERIES_COLORS[idx]
                                                ~~~~~~~~~~~~~^^^^^
IndexError: list index out of range
```

## Correção

```bash
python3 - <<'EOF'
p='docs/handoff/handoff_004.md'
s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:50]; s=s.replace(a,b)
rep('Criado: 2026-12-02 21:23\n','Criado: 2026-12-02 21:23\nAtualizado: 2026-12-02 21:24\n')
rep('"status":"in_progress"','"status":"interrupted"')
rep('- artifacts/build_lab_xlsx.py was written and never executed.\n- The PDF does not exist yet.\n',
'- artifacts/build_lab_xlsx.py does not finish yet (see Next steps); no .xlsx was produced, nothing was recalculated.\n- The PDF: a background Sonnet subagent was launched at 21:23 to write artifacts/laboratorio-excel-dois-grupos.html, artifacts/build_lab_pdf.js and the PDF. Its result was never received. The files may exist, be partial, or be absent: check with ls and review before trusting them.\n')
rep('## Next steps, in order\n\n1. Run `python3 artifacts/build_lab_xlsx.py`, then',
'''## Next steps, in order

INTERRUPTED at step 1 by the context limit. Two runs of artifacts/build_lab_xlsx.py failed:
- Run 1: AttributeError graphicProperties (fixed: openpyxl name is graphicalProperties).
- Run 2: IndexError in line_chart(), line `series.graphicalProperties.line.solidFill = SE…
```

## Histórico

- 2026-12-02 21:25 · criada a partir de O3 (correcao)
