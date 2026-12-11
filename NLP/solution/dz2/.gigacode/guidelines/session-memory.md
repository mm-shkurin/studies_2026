# Session memory — как работать с памятью

Паттерн как в AdaptiveTutor / Delikat / tg_cursor `handoff`, уложенный в файлы методички ДЗ (`docs/ai/`).

## Разделение ролей файлов

| Файл | Роль | Не класть сюда |
| --- | --- | --- |
| `docs/ai/PROGRESS.md` | План: спринты и чекбоксы `[x]` `[~]` `[ ]` `[S]` | Многострочные отчёты, логи pytest, обсуждения |
| `docs/ai/PROJECT.md` | Паспорт продукта ≤~100 строк | История сессий |
| `docs/ai/DECISIONS.md` | Решение / альтернативы / причина | Мелкие правки кода |
| `docs/ai/GOTCHAS.md` | Ошибка агента или quirk + обход | Очевидные compile errors |
| `docs/ai/summaries/*.md` | Journey: predictions, surprises, mistakes | Рутина «сделал коммит» |
| `.memory-bank/` | Стабильная энциклопедия | Текущий `[~]` шаг |

## Маркеры прогресса

- `[x]` — done
- `[~]` — in progress (ровно один активный шаг желателен)
- `[ ]` — pending
- `[S]` — skipped (с причиной в той же строке, коротко)

Следующий шаг = первый `[~]` или первый `[ ]`.

## Кто пишет

- Чекбоксы `PROGRESS` — обновляет сессия при закрытии куска (и `session-handoff` сверяет).
- `summaries/`, дозапись `DECISIONS`/`GOTCHAS` по триггерам — **`session-handoff`** (единственный writer journey).
- `.memory-bank/` — skill `memory-bank` (importance ≥ 2).

## Старт сессии

1. `docs/ai/PROGRESS.md`
2. `docs/ai/PROJECT.md`
3. `.memory-bank/index.md` (если есть)
4. При продолжении спринта — последний файл в `docs/ai/summaries/` (если есть)

Не переспрашивать то, что уже в этих файлах.

## Конец чата

Skill `clear-session`: сначала `session-handoff`, затем инструкция New Chat / `/clear`. **Без `git push`** (отличие от AdaptiveTutor/Delikat). Resume в новом чате с `PROGRESS.md` + `delivery-loop`.
