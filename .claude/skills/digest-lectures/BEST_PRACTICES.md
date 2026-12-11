# Best practices behind `/digest-lectures`

Sources distilled into this skill (2026-12-11):

- Lecture notes: map-before-compress, claim units, inferred vs said — [ai-summary guide](https://ai-summary.net/guides/lecture-transcript-to-study-notes/)
- ASR uncertainty: do not “fix” unknown terms into confident prose — [Whisper study notes](https://blog.whisperaitranscribe.com/lecture-study-notes/), [Whisper cleanup](https://dev.to/chenshicanshipit/how-to-clean-up-a-whisper-transcript-or-any-ai-transcription-output-elh)
- Quote-verified extract → fresh verifier (meeting notes) — [Multigrid](https://multigrid.ai/learn/build-meeting-summariser), [FutureCraft validation-first](https://futurecraft.pro/blog/meeting-notes-actions/), [Octomind meeting workflow](https://octomind.run/tap/workflows/meeting)
- Moment metadata: definitions / examples / procedural vs factual — [UMich lecture metadata](https://websites.umich.edu/kevynct/pubs/adaptive_student_system_neurips_aied_23_final.pdf)
- Skill pattern: clean ≠ overwrite source — [clean-lecture-notes](https://github.com/ljim17502-hub/clean-lecture-notes-skill)

## Rules we enforce

1. **Map before MUST** — `01-lecture-map.md` first.
2. **Claim units** — each claim: knowledge class, condition, inferred flag, support status, verbatim quote.
3. **Quote verify** — skeptic Grep/normalize; `wrong` / missing quote → drop or flag, never silent keep as MUST.
4. **STT** — mark `[STT]`; keep normalized meaning separate from garble.
5. **Proposals ≠ commitments** — Speakr MUST ≠ Карта MUST; code-map and progress proposals only after `accepted`.
6. **No chunk-summary merge** — digesters work from summary + Grep hits, not recursive summaries of summaries.
