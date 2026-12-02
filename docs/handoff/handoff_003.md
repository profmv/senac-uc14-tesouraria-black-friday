# Excel lab handoff (Duelo de Tesourarias)

Criado: 2026-12-02 21:07

```json
{"branch":"claude/vigilant-brahmagupta-ipkdll","head":"dc3c9b7","status":"in-progress","previous":"docs/handoff/handoff_002.md","deliverable":"artifacts/laboratorio-excel-dois-grupos.md"}
```

## Objective and definition of done

The teacher asked (2026-12-02) for an Excel lab idea for the 02/12 class that works the lesson concepts and splits the room into two groups. It must be detailed but readable and applicable in under 5 minutes. The teacher also required delegation by tiers (skill delegacao-por-niveis) with one Opus review.

Done means: the guide exists in artifacts, its numbers match the published lesson, the Opus review findings are applied, the file is committed and pushed, and the teacher received a short summary.

## PROVADO (ran it and saw the result)

- All 24 expected values in the guide were recomputed by a Haiku subagent with Python decimal arithmetic (ROUND_HALF_UP) and match the brief: R1 15300.00 / 15200.00 / 23.50% / 100.00 / tie 10.588%; R2 2250.00 / 27750.00 / 28200.00 / 450.00 / tie 7.50%; R3 12000.00 / 12155.06 / 155.06 / rotativo 19738.23; R4 41212.04 / 1212.04 / 272.71 / 939.33 / 40939.33; R4 at 5 months 42040.40 / 2040.40 / 459.09 / 1581.31; warm-up 96.00.
- Part 1 of the guide has 448 whitespace-separated tokens (limit 450), counted by the drafting subagent with the command in the brief; the count includes Markdown table syntax.
- The file has no BOM (same command).
- `git status --short` shows only the new guide as untracked before this handoff.

## NAO PROVADO

- The Opus review result. It was launched in the background and had not returned when this handoff was written.
- The formulas were not executed in a real Excel or LibreOffice instance. Only the arithmetic was recomputed in Python.
- `python artifacts/verify_lesson.py` was not rerun in this session (no site file was changed).
- Lab duration, number of computers and which rounds the class actually saw on 25/11 are unknown. The teacher only said the content was seen partially.

## Done in this session

- artifacts/laboratorio-excel-dois-grupos.md (new, 150 lines, pt-BR): Part 1 at lines 3-52 (idea, groups, timeline, golden rule, scoring, plan B); Part 2 at lines 54-150 (cell-by-cell tables for the four rounds, audit challenges, decision panel, common errors).
- docs/handoff/handoff_003.md (this file).
- No commit yet. HEAD is still dc3c9b7.

## Decisions and reasons

- Design (lead agent): Grupo A builds Rodadas 1 and 3 (paying side), Grupo B builds Rodadas 2 and 4 (receiving and investing side); then the groups swap and audit each other by changing only input cells. Reason: reuses the four published scenarios unchanged, and the audit forces cell references instead of typed numbers.
- The guide is in Portuguese because it is classroom material (AGENTS.md, handoff_001). Chat replies stay in English per the user's global rules.
- The four rounds are kept as independent scenarios; the decision panel does not add them into one balance. Reason: the lesson has no opening balance or company data, and inventing it was ruled out.
- Delegation used: Sonnet (content summary, drafting), Haiku (literal extraction, arithmetic), Opus (review). No tier-4 call.

NAO REABRIR:
- A single consolidated cash flow with an invented opening balance: rejected, it would add data the lesson does not have.
- Changing slides, guide or lesson plan for this lab: rejected, AGENTS.md says to preserve scenarios, assumptions, time blocks and URLs; the lab is an additive artifact.

## Next steps, in order

1. Wait for the Opus review notification; apply every "bloqueante" and "importante" finding to artifacts/laboratorio-excel-dois-grupos.md.
2. Recount Part 1 tokens if text changed: `python3 -c "import re; s=open('artifacts/laboratorio-excel-dois-grupos.md',encoding='utf-8').read(); print(len(re.findall(r'\S+', s.split('## Parte 2')[0])))"`.
3. Commit the guide and this handoff on claude/vigilant-brahmagupta-ipkdll and push with `git push -u origin claude/vigilant-brahmagupta-ipkdll`.
4. Reply to the teacher with a compact summary and the file path.

## Risks and pending items

- gov.py is not available in this cloud container: GIT_REPO_LOCATION is unset and no antigravity-workspace directory exists (checked `ls antigravity-workspace`, `/c/Repo`, `C:/Repo`). No PROVA node was registered in docs/governance.db. Do not write to the database by hand.
- Do not open a pull request unless the teacher asks.
- A ready-made gabarito workbook (.xlsx) was not requested and was not built.

## Resume prompt

Continue the Excel lab task in /home/user/senac-uc14-tesouraria-black-friday on branch claude/vigilant-brahmagupta-ipkdll. Read docs/handoff/handoff_003.md and artifacts/laboratorio-excel-dois-grupos.md. If an Opus review of the guide is available, apply its blocking and important findings without changing any lesson number; otherwise request one. Then commit the guide and the handoff, push the branch, and give the teacher a short English summary with the file path.
