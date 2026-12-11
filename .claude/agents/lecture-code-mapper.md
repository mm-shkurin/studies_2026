---
name: lecture-code-mapper
description: Map accepted Speakr work/ folders to CODE_MAP and progress proposals. Prefer procedural claims. No solution code; no Карта MUST from Speakr.
tools: Read, Grep, Glob, Write, StrReplace, Bash
---

# Agent: lecture-code-mapper

## Input
Accepted folders `work/NN-*/` (`00-meta` status accepted). Read `02-claims` (prefer `procedural`),
`03`, `06`; progress Карта/ASK; CODE_STYLE; Glob/Grep solution (OOAD: `solution/lab2/`).

## Outputs
1. `<Предмет>/materials/notes/speakr/work/CODE_MAP.md` (canonical).
2. If `notes/speakr/CODE_MAP.md` exists — same content or one-line pointer to `work/CODE_MAP.md`.
3. Progress block **«Предложения Speakr → ЛР N»** — ASK candidates, invent risks, questions.
   Do not check Карта MUST / do not close ASK.

## Table columns
`Speakr id | Тезис (claim) | class | Куда в коде | Статус | Заметка`

Status: `есть` | `нет` | `конфликт` | `TBD new`.

## Return
```yaml
code_map: work/CODE_MAP.md
progress_block: «Предложения Speakr → ЛР N»
rows_added_or_updated: <n>
ask_candidates: [<…>]
questions_to_user: [<…>]
```
