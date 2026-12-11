---
name: digest-lectures
description: Orchestrate Speakr/lecture transcript digests via digester → skeptic → code-mapper. Per-id folder under notes/speakr/work/. Flags batch-nonstop, interactive, handoff. Use on /digest-lectures or when analyzing speakr transcripts / mapping to code.
---

# /digest-lectures

ORCHESTRATOR. One Speakr id → one folder of artifacts. Speakr is **pair raw material**,
not a lab blank (trust order: task/branches → Praktika/ПЗ → Speakr → general knowledge).

See also: [BEST_PRACTICES.md](BEST_PRACTICES.md).

## Invocation
```
/digest-lectures <Предмет> <id[,id…]>
/digest-lectures <Предмет> lab <N>
/digest-lectures <Предмет> all-pending
/digest-lectures <Предмет> handoff              # only refresh HANDOFF + progress (no digesters)
/digest-lectures <Предмет> <…> batch-nonstop    # default when ≥2 ids
/digest-lectures <Предмет> <…> interactive
/digest-lectures <Предмет> <…> handoff          # after digest: force progress Handoff sync
```

Flags may combine with ids (`6,7,8 handoff`). Default corpus (OOAD): `materials/notes/speakr/`.

## Mode `batch-nonstop` (default for queues with ≥2 ids or `all-pending`)

Goal: drain the queue in **one** user turn without mid-queue confirmations.

1. **Slice** into waves of **≤3** ids.
2. Per wave: digesters → skeptic → fix (`доработать`, ≤2 rounds) → code-map → next wave.
3. No mid-queue “продолжать?”; accumulate `questions_to_user` for the final report.
4. Early stop only on `блок`, missing paths, or unresolved trust-order conflict.
5. Opt out: `interactive`. One-line wave progress OK.

## Flag `handoff` — progress snapshot for the next session

**Always** at the end of a digest run (step 4): rewrite
`<Предмет>/materials/notes/speakr/work/HANDOFF.md` from disk + this run.

**Additionally** when `handoff` is present (or alone):

1. Scan `work/*/00-meta.md` → accepted / draft / needs_fix / duplicate_of.
2. Pending = manifest ids without accepted (or stub-dup) folder.
3. Write `work/HANDOFF.md` from [templates/HANDOFF.md](templates/HANDOFF.md):
   done, drafts, dups, pending, last run, **next step** (prefer recommended wave A/B/… 
   from template if pending matches; else first 3 pending), open questions.
4. Sync into `<Предмет>/progress.md`:
   - Update top **Handoff** bullets that mention Speakr (done ids, next digest command or
     “очередь Speakr: см. work/HANDOFF.md”).
   - Upsert block **«Speakr digests»** (short table: done count / pending / next wave /
     link to `work/HANDOFF.md`).
   - Set «Обновлено» date; adjust «Следующий шаг» **only if** it was Speakr-queue related
     or empty — do not overwrite an active «ответь на ASK ЛР N» unless digests were the focus.
5. Append `log.md`: «материалы: Speakr handoff» (done/pending counts, next ids).
6. Root README panel — only if subject «Следующий шаг» changed.

**Standalone** `/digest-lectures OOAD handoff` — steps above only (no digester/skeptic).

## Output layout

```
<Предмет>/materials/notes/speakr/work/
├── HANDOFF.md                  # session handoff + queue progress
├── CODE_MAP.md
├── DIGEST_AUDIT.md
└── NN-<slug>/                  # 00–07 per recording
```

## Hard efficiency rules
- Do **not** read any `*_raw.txt` whole; Grep for quotes only.
- Do **not** recursively summarize chunks then merge.
- One digester = **one** id → **one** folder. Max **3** parallel.
- Map (`01`) before MUST (`03`). Only `supported` → MUST.
- STT: `[STT]` + normalized meaning.
- Do **not** rewrite «Карта ЛР N» MUST. Only «Предложения Speakr → ЛР N».
- Do **not** write solution code. Do **not** mix with `/check-lab`.
- Conflict Speakr vs higher source → `questions_to_user`.
- Commit only if the user asks.

## Steps

### 0. Queue
1. Read INDEX, speakr README, `manifest.json`, progress (focus/ASK, 1–2 lines).
2. If args are **only** `handoff` → jump to step 4 (handoff-only).
3. Queue: ids | `lab N` | `all-pending` (no accepted `work/NN-*/00-meta.md`).
4. Dedup stubs for near-duplicates (same duration + similar title → smaller id canonical).
5. Ensure `work/`. Enable batch-nonstop if ≥2 ids / all-pending (unless `interactive`).

### 1–3. Digest → skeptic → code-map
(per wave; same as before — digester / lecture-skeptic / lecture-code-mapper agents)

### 4. Record + handoff
1. INDEX touch if needed; subject `log.md` for the digest run.
2. **Write/refresh `work/HANDOFF.md`** (always after a digest run; also when `handoff` flag).
3. If `handoff` flag or handoff-only: sync progress «Speakr digests» + Handoff bullets.
4. Final user report: waves, ids, remaining queue, questions, path to `HANDOFF.md`.

## Examples
```
/digest-lectures OOAD 15,6,11
/digest-lectures OOAD 15,6,11 handoff
/digest-lectures OOAD handoff
/digest-lectures OOAD all-pending
/digest-lectures OOAD 9,10,11 interactive
```
