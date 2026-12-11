# skill-mix-ab

Дата: 2026-12-11

## Decision

Микс Skills зафиксирован: два слоя, **B вызывает A**.

- A: `add-wiki-endpoint`, `security-review`, `session-handoff` — не прятать в отчёте/скринах.
- B: `delivery-loop` оркестрирует; внутри A + UI; конец чата — `clear-session`.

## Quirk

В absolute555 нет `clear-session`; источник — AdaptiveTutor/Delikat, push вырезан.

## Resume

Следующий чат: `PROGRESS` → спринт **0** через `delivery-loop`.
