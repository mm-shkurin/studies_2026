---
name: clear-session
description: Сохраняет контекст через session-handoff и говорит очистить чат без git push. Применять на /clear-session, /clear, перед New Chat после куска работы.
---

# clear-session

Адаптация `clear-session` из AdaptiveTutor / Delikat (в absolute555 такого файла нет).
Отличие для MiniWiki ДЗ: **без `git push`** — только handoff на диск + инструкция очистить чат.

Агент сам UI чата не закрывает.

## Workflow

1. **Выполнить `session-handoff` целиком** — по `.gigacode/skills/session-handoff/SKILL.md` (PROGRESS-чекбоксы, DECISIONS/GOTCHAS/summaries или «nothing to record»). Не изобретать параллельный формат.

2. **Snapshot progress (read-only)** — одна строка: last `[x]` / current `[~]` / next `[ ]` из `docs/ai/PROGRESS.md`. Здесь `PROGRESS` не редактировать сверх того, что уже сделал handoff.

3. **Не пушить.** Не вызывать `git push`. Если пользователь в этом же ходе явно просит commit/push — это отдельная просьба, не часть clear-session.

4. **Закрывающий блок** (заполнить скобки) и **стоп** — после блока не продолжать реализацию:

```text
Saved. Safe to clear.

• Handoff: {files touched / "nothing to record"}
• Progress: {last [x] / [~] / next [ ] }
• Push: skipped (dz2 clear-session без push)
• Clear chat:
  - Cursor / Agent UI → New Chat
  - CLI → /clear
• Resume: в новом чате прочитать docs/ai/PROGRESS.md (+ PROJECT, .memory-bank/index.md);
  дальше delivery-loop или явный спринт N
```

## Constraints

- Не утверждать, что чат уже очищен.
- Не пропускать `session-handoff`.
- Не пушить и не force-push.
- Не запускать следующий спринт внутри этого скилла.
- Не заменять handoff на `/compact` или устный пересказ.
