# Excel lab handoff (Duelo de Tesourarias)

Criado: 2026-12-02 21:07
Atualizado: 2026-12-02 21:09

```json
{"branch":"claude/vigilant-brahmagupta-ipkdll","head":"one commit after dc3c9b7; sha not captured, run git rev-parse --short HEAD","status":"interrupted","previous":"docs/handoff/handoff_002.md","deliverable":"artifacts/laboratorio-excel-dois-grupos.md"}
```

## Objective and definition of done

The teacher asked (2026-12-02) for an Excel lab idea for the 02/12 class that works the lesson concepts and splits the room into two groups. It must be detailed but readable and applicable in under 5 minutes. The teacher also required delegation by tiers (skill delegacao-por-niveis) with one Opus review.

Done means: the guide exists in artifacts, its numbers match the published lesson, the Opus review findings are applied, the file is committed and pushed, and the teacher received a short summary.

## PROVADO (ran it and saw the result)

- Version 1 of the guide: all 24 expected values recomputed by a Haiku subagent with Python decimal arithmetic (ROUND_HALF_UP) and matching: R1 15300.00 / 15200.00 / 23.50% / 100.00 / tie 10.588%; R2 2250.00 / 27750.00 / 28200.00 / 450.00 / tie 7.50%; R3 12000.00 / 12155.06 / 155.06 / rotativo 19738.23; R4 41212.04 / 1212.04 / 272.71 / 939.33 / 40939.33; R4 at 5 months 42040.40 / 2040.40 / 459.09 / 1581.31; warm-up 96.00.
- Opus review of version 1 returned "apto_com_ajustes", confidence "alta": 9 findings "importante", 4 "menor", 0 "bloqueante". It recomputed every value and cell reference and reported that all match slides.html and guia-professor.html.
- Version 1 and the first handoff were committed and pushed (`git push -u origin claude/vigilant-brahmagupta-ipkdll` created the remote branch).
- README.md line 5 gives the published URL https://profmv.github.io/senac-uc14-tesouraria-black-friday/ and assets/slides.js line 53 binds key R to reveal the answer (checked with grep).

## NAO PROVADO

- Version 2 of the guide (written after the review) was not re-verified: no token count for Part 1, no BOM check, no re-read.
- The formulas were not executed in a real Excel or LibreOffice instance.
- Excel sheet references such as `=Rodada1!B7` were not tested. Tabs were named Rodada1..Rodada4 instead of the reviewer's R1..R4 because R1 looks like a cell reference and would need quotes.
- The 19:00 to 22:00 timetable in the guide is an assumption taken from the previous class; the guide labels it as a suggestion.
- `python artifacts/verify_lesson.py` was not rerun (no site file changed).

## Done in this session

- artifacts/laboratorio-excel-dois-grupos.md: version 1 committed and pushed; version 2 written to disk and NOT committed.
- Version 2 changes, all from the Opus review: timeline steps 1 to 4 rewritten (slide 3 recap in the opening, students get the cell map without the formula column, three-step audit with reset of yellow cells, Painel values as cell references); golden rule reworded to "dado do problema"; scoring per round; timetable suggestion; R4 extra table from row 13; Atingir Meta parameters (B6, 15200, B3); R4 split into two Painel rows (outflow 40.000,00 month 0, inflow 40.939,33 month 3); percentage-decimals error added.
- docs/handoff/handoff_003.md (this file; this update is not committed).

## Decisions and reasons

- Design (lead agent): Grupo A builds Rodadas 1 and 3, Grupo B builds Rodadas 2 and 4, then they swap and audit by changing only input cells. Reason: reuses the four published scenarios unchanged.
- Guide in Portuguese because it is classroom material (AGENTS.md, handoff_001). Chat replies in English per the user's global rules.
- Delegation used: Sonnet (summary, drafting), Haiku (extraction, arithmetic), Opus (review). No tier-4 call.

NAO REABRIR:
- A single consolidated cash flow with an invented opening balance: rejected, the lesson has no such data.
- Changing slides, guide or lesson plan for this lab: rejected, AGENTS.md preserves scenarios, assumptions, time blocks and URLs.

## Next steps, in order

INTERRUPTED at step 1: version 2 was just written and nothing after it ran.

1. Verify version 2: `python3 -c "import re; t=open('artifacts/laboratorio-excel-dois-grupos.md','rb').read(); print(t[:3]!=b'\xef\xbb\xbf'); s=t.decode('utf-8'); print(len(re.findall(r'\S+', s.split('## Parte 2')[0])))"`. Part 1 grew past the original 450-token limit; trim only if it no longer reads in under 5 minutes.
2. Commit the guide and this handoff, then `git push -u origin claude/vigilant-brahmagupta-ipkdll`.
3. Tell the teacher what the review changed and what stays unverified.

## Risks and pending items

- gov.py is not available in this cloud container (GIT_REPO_LOCATION unset; checked `ls antigravity-workspace`, `/c/Repo`, `C:/Repo`). No PROVA node was registered. Do not write to docs/governance.db by hand.
- Do not open a pull request unless the teacher asks.
- A ready-made answer workbook (.xlsx) was not requested and was not built.

## Resume prompt

Continue the Excel lab task in /home/user/senac-uc14-tesouraria-black-friday on branch claude/vigilant-brahmagupta-ipkdll. Read docs/handoff/handoff_003.md and artifacts/laboratorio-excel-dois-grupos.md. Version 2 of the guide is on disk but uncommitted and unverified: run the check in "Next steps" step 1, confirm no lesson number changed, commit the guide and the handoff, push the branch, and give the teacher a short English summary of what the Opus review changed.
