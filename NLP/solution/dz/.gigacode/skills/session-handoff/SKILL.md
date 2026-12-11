---
name: session-handoff
description: Сохраняет память сессии MiniWiki в docs/ai (адаптация handoff из продуктовых проектов). Применять в конце сессии, перед сменой чата/модели, или когда нужно зафиксировать решение, грабель или следующий шаг.
---

# session-handoff

Адаптация `handoff` (Delikat / textery / AdaptiveTutor): там `summaries/` + `carryover.md`, здесь единый каталог `docs/ai/` по методичке ДЗ.

Единственный writer прогресса сессии. Следующая сессия только читает эти файлы (как `/continue` читает carryover).

## Workflow

1. **Identify** — прочитать текущий `docs/ai/PROGRESS.md` и `PROJECT.md`.
2. **Window** — что сделано с последней записи (код, тесты, решения, ошибки).
3. **Write or nothing** — обновить `PROGRESS.md` по `assets/progress-template.md`. Нечего писать → явно «nothing to record».
4. **Decisions** — значимый выбор стека/API/ролей → append в `DECISIONS.md` (решение / альтернативы / причина).
5. **Gotchas** — ошибка агента или неочевидный баг → append в `GOTCHAS.md`.
6. **Report** — какие файлы обновлены; одна строка «дальше».

## Layout

| Артефакт | Путь | Аналог в продуктах |
| --- | --- | --- |
| Прогресс | `docs/ai/PROGRESS.md` | `summaries/{slug}.md` |
| Решения | `docs/ai/DECISIONS.md` | часть carryover / ADR |
| Грабли | `docs/ai/GOTCHAS.md` | quirks в carryover |
| Каркас продукта | `docs/ai/PROJECT.md` | паспорт / architecture note |

`PROJECT.md` не раздувать (>~100 строк). Детали сессии — только в `PROGRESS.md`.
