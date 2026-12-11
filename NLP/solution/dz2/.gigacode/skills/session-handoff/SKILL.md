---
name: session-handoff
description: Сохраняет контекст сессии MiniWiki как в AdaptiveTutor handoff — план в PROGRESS, why в DECISIONS/summaries/GOTCHAS. Применять при noteworthy moment, в конце сессии, перед сменой чата/модели или /clear.
---

# session-handoff

Адаптация `handoff` (AdaptiveTutor / Delikat / tg_cursor) под файлы методички `docs/ai/`.

**Единственный writer** journey-записей (`summaries/`) и дозаписи quirks в `GOTCHAS.md` по триггерам. Чекбоксы `PROGRESS` может обновлять и рабочая сессия; handoff их сверяет и не раздувает дневником.

## Workflow

1. **Identify** — прочитать `docs/ai/PROGRESS.md`, `PROJECT.md`.
2. **Window** — что произошло с последней записи / последнего чекбокса.
3. **Progress (plan only)** — отметить `[x]` / сдвинуть `[~]`; одна строка на чекбокс, без логов pytest в файле. Шаблон чекбоксов: `assets/progress-template.md`.
4. **Triggers → write or nothing** (идемпотентно, без дублей):
   - значимый выбор стека/API/ролей → append `DECISIONS.md` (решение / альтернативы / причина);
   - ошибка агента или quirk → append `GOTCHAS.md`;
   - prediction miss / surprise / mistake worth remembering → append `docs/ai/summaries/<slug>.md` (короткий блок).
   Нечего писать по триггерам → «nothing to record» (кроме возможного сдвига чекбокса).
5. **Memory-bank** — если fact importance ≥ 2, напомнить skill `memory-bank` (не дублировать сюда энциклопедию).
6. **Report** — какие файлы тронуты; одна строка «дальше» = первый `[~]`/`[ ]` в `PROGRESS`.

## Не делать

- Превращать `PROGRESS.md` в журнал чата.
- Писать summaries «на каждый коммит».
- Выдумывать решения, которых не было в сессии.
