# Как смешать обязательные Skills и «мои» Skills

Методичка требует ≥3 Skills (и ≥2 со scripts/references). Остальное — твой рабочий контур; преподаватель смотрит, что навыки вызываются и помогают делать MiniWiki.

## Слой A — обязательные (критерии приёмки)

| Skill | Роль в миксе |
| --- | --- |
| `add-wiki-endpoint` | Контракт нового `/api/*` |
| `security-review` | Гейт XSS/ролей/секретов |
| `session-handoff` | Единственный writer why/quirks + сверка плана |

Их **не выкидывать** и не переименовывать: в отчёте и скриншотах GigaIDE они должны читаться как Skills из задания.

## Слой B — рабочий контур (как AdaptiveTutor)

| Skill | Роль в миксе |
| --- | --- |
| `delivery-loop` | Оркестратор спринта 0–4 |
| `sprint-check` | «Спринт готов?» перед закрытием `[x]` |
| `mvp-skeptic` | Атака карты/MVP (plan/solution) |
| `clear-session` | Конец чата: handoff → clear **без push** |
| `memory-bank` | Энциклопедия `.memory-bank/` |
| `mockups` / `frontend-delivery` / `design-process` | UI-цепочка |

## Провода (кто кого зовёт)

```text
mvp-skeptic (plan)
    → delivery-loop (спринт N)
        → add-wiki-endpoint   # если новый API
        → mockups → frontend-delivery   # если UI
        → pytest
        → security-review     # если auth/XSS/export
        → sprint-check
        → session-handoff     # чекбокс / why
    → clear-session           # конец чата (внутри снова handoff, без push)
```

Правило: слой B **вызывает** слой A в нужных точках, а не подменяет его своими именами в отчёте.

## Что писать в отчёте ДЗ

- Раздел Skills: сначала три обязательных (с scripts/references), затем «дополнительно» слой B.
- Скриншоты GigaIDE: хотя бы обязательные + 1–2 своих (например `delivery-loop`, `clear-session`).
- В `GOTCHAS`/заключении — ошибки агента из реального контура (B), это усиливает отчёт.
