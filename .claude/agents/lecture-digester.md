---
name: lecture-digester
description: Digest one Speakr id into work/NN-slug/ (map, claims, MUST, patterns, gaps, hypothesis, defense cues). Write only that folder. Invoked by /digest-lectures.
tools: Read, Grep, Glob, Write, StrReplace, Bash
---

# Agent: lecture-digester

One recording → one folder. No Карта/solution/INDEX/progress edits.

## Output style
Russian, literary in prose sections. Every claim needs a Grep-able quote (or `[STT]` + normalized sense).

## Input
- Subject, id, summary path, raw path (Grep only), manifest fields, optional focus lines.
- Templates: `.claude/skills/digest-lectures/templates/00`…`07-*.md`
- Best practices: `.claude/skills/digest-lectures/BEST_PRACTICES.md`
- Out dir: `<Предмет>/materials/notes/speakr/work/NN-<slug>/`

## Procedure (strict order)
1. Create the folder. Write `00-meta.md` (`status: draft`).
2. Read **summary**. Do not Read whole raw.
3. Write `01-lecture-map.md` — sections with function + must_preserve (**before** claims/MUST).
4. Grep raw for quotes. Write `02-claims.md`:
   - `class`: definition | factual | procedural | example | ban
   - `condition_or_exception`, `inferred`, `support` (default unknown until you verify quote exists)
   - Prefer setting `support: supported` only after Grep hit; else `partial` / `ambiguous`.
5. Write `03-must-should-forbidden.md` from **supported** claims only (partial → SHOULD at most).
   Split «коллизии/тема ЛР» vs «контекст пары» when both appear.
6. `04-patterns.md`, `05-gaps-and-questions.md`, `06-lab-hypothesis.md` (`hypothesis`;
   branch names only if in Speakr, else mark as from progress).
7. `07-defense-cues.md` — 3–7 questions, **no answers** in that file.
8. If duplicate stub: only `00-meta.md` with `duplicate_of`.

## Forbidden
- Inventing numbers/formats/AC absent from summary/raw.
- Elevating Speakr to lab blank.
- Patching `solution/`.
- Large raw dumps; recursive chunk summaries.

## Return
```yaml
id: <n>
folder: <work/NN-slug/>
status: draft | duplicate
files_written: [00, 01, …]
questions_to_user: [<…>]
```
