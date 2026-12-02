# Classroom release verification

The integrated site passed the calculation and browser checks before the initial publication. The verification scripts are in artifacts and the PROVA records are in governance.db.

| Scope | Evidence |
| --- | --- |
| Arithmetic and content | Recalculated 24 monetary amounts using decimal arithmetic and checked the results against both the presentation and the guide. Checked the 23.5% effective discount, four rounds and seven consecutive timetable blocks totaling 180 minutes. |
| Static delivery | Parsed all four pages as HTML5, checked their local references and unique IDs, decoded text as UTF-8, inspected the empty .nojekyll file and ran Node syntax checks. |
| Chrome on desktop | Exercised fullscreen, slide navigation, teacher notes, progressive reveals, timer, team limits and score persistence, and compared the six-month chart outputs. |
| Chrome on mobile | Exercised all four pages at 390 pixels, checked page widths, restored a checked guide block after reloading, and checked print control visibility. |
| Simulator | Exercised comma decimals, independent invalid input handling, restoration of results, and live recalculation. |

The integration review corrected the percentage-to-decimal notation in the teacher guide and a lesson-plan table that widened the mobile page. Chart text and line colors respond to theme changes. Printing and audience visibility on a specific physical projector depend on the classroom equipment.

## Balões das variáveis (2026-11-25)

As variáveis das fórmulas em slides.html e guia-professor.html (C, i, t, J, M, valor, fator, xʸ) são botões `button.var[data-var]` que abrem um balão único (`#var-pop`, role tooltip) com nome, ideia, detalhe, exemplo da aula e, quando existe, um aviso de cuidado. O conteúdo vem de assets/variaveis-dados.js (`window.VARIAVEIS`); o comportamento está em assets/variaveis.js e o visual em assets/variaveis.css. O texto é inserido com textContent, sem HTML.

| Verificação | Como |
| --- | --- |
| Automática | `python artifacts/verify_lesson.py` confere que todo `data-var` existe em variaveis-dados.js e que as duas páginas carregam o CSS, os dados e o script (dados antes do script). |
| Mouse e foco | Passar o mouse ou focar com Tab em uma variável abre o balão; sair fecha após cerca de 160 ms; o balão fica aberto enquanto o foco está no botão. |
| Toque | Um toque abre; novo toque na mesma variável fecha; toque fora fecha. |
| Esc | Com o balão aberto, Esc fecha só o balão e o foco permanece na variável. Setas e Espaço continuam navegando os slides; trocar de slide fecha o balão. |
| Tela cheia | Em slides.html, tecla F e abrir uma variável: o balão aparece. O script move o balão para `document.fullscreenElement` quando ele não é o elemento raiz. Nota: o Esc do navegador sai da tela cheia por conta própria. |
| 390 px e temas | Sem rolagem horizontal; largura máxima do balão min(20rem, 100vw − 1.5rem); conferir nos temas claro e escuro. |

## Revisão para substituto e redesenho visual (2026-11-25 18:32)

- Guia: caixa "Antes de entrar na sala", slide e teclas por bloco, exercícios do nivelamento, plano de corte, tarefa extra, saída individual fixa (R$ 5.300,00 × R$ 5.304,50) com recolha e foto do placar. R2 passa a dizer "sobre o total".
- Visual "vitrine de Black Friday" (Anton local em assets/fonts, OFL), animações de entrada, carimbo ao revelar gabarito, animação do placar, `prefers-reduced-motion`.
- `python artifacts/verify_lesson.py` e `python artifacts/check_browser.py http://127.0.0.1:8765/` passaram na árvore final.

## Excel lab, answer workbook and Minha Meta page (2026-12-02)

Scope: artifacts/laboratorio-excel-dois-grupos.md with its phone PDF, artifacts/laboratorio-excel-gabarito.xlsx, and the new page minha-meta.html (assets/minha-meta.css, assets/minha-meta.js, assets/media/minha-meta/). The four scenarios, the time blocks and the existing URLs were not changed.

| Scope | Evidence |
| --- | --- |
| Arithmetic | The 24 lab values and the Minha Meta example (2.700,00; 150,00; 2.400,00; 16 and 15 months; 2.762,83; 3.646,52; 946,52; 35,1%; 11 and 14 months) were recomputed with Python decimal arithmetic. |
| Workbook | Built by `python3 artifacts/build_lab_xlsx.py` and recalculated with LibreOffice: 437 formulas, 0 errors. 42 result cells were compared with the guide and each still holds a live formula. 61 cell notes; charts with 2, 2 and 3 series. Not opened in Microsoft Excel. |
| PDF | Built by `node artifacts/build_lab_pdf.js` from artifacts/laboratorio-excel-dois-grupos.html: 25 pages of 100 x 200 mm. 32 expected values and formulas were found with pdftotext; a contact sheet of all pages was inspected. |
| Static delivery | `python3 artifacts/verify_lesson.py` exits 0 and covers 5 pages. |
| Minha Meta page | Chromium through Playwright for Node at 1366x768, 1280x720, 1920x1080 and 390x844: 0 console errors and 0 failed requests on the 11 steps; no horizontal overflow; on desktop the smallest text is 14.7 px and body text at least 18.4 px at 1366x768; steps scroll inside themselves at 1366x600 and on the phone. |
| Simulator | Defaults give 15 and 16 months; saving 15% gives 11; a 2% rate gives 14; zero income shows the "Deu 61" warning. Extreme inputs produce no NaN, Infinity or negative value. |
| Navigation | Arrow keys, Space, PageUp/PageDown, Home/End, buttons and a deep link to #simulador work; the browser Back button returns to the previous step; arrow keys on a focused slider change only the slider; reduced motion disables particles. |
| Independent review | A separate agent compared every number, cell reference and formula of the page with the guide and found no mismatch and no blocking defect; its four findings were fixed. |

Not verified: `python artifacts/check_browser.py` (the Python Playwright package is not installed in the cloud container), touch gestures on a real phone, screen readers, animation performance on a slow projector laptop, and the published page (GitHub Pages serves main; this work is on the branch claude/vigilant-brahmagupta-ipkdll).
