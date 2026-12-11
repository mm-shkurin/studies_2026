---
name: frontend-delivery
description: Переносит UI MiniWiki в React/Vite по макетам и критериям спринта. Применять при вёрстке экранов, дереве/поиске, preview Markdown или /frontend-delivery.
---

# frontend-delivery

Стек UI: React + Vite в `frontend/` (решение в `DECISIONS.md`). HTML из Markdown рендерится на backend через `nh3`; фронт показывает уже безопасный HTML или сырой MD в редакторе.

## Режим

```text
mockups (если ещё нет) → компоненты frontend/src/
                       → styles
                       → вызовы /api (proxy Vite / gateway nginx)
                       → pytest backend + ручная проверка в браузере
                       → session-handoff
```

## Перед кодом (gate)

1. Есть макет в `docs/mockups/` **или** пользователь явно сказал «без макета».
2. Текущий спринт из `docs/ai/PROGRESS.md` допускает UI-работу (обычно 1–3).
3. Не трогать API-контракт в обход `add-wiki-endpoint`.

## Алгоритм

1. Resolve — какой экран/состояние из Screen Plan или спринта.
2. Реализовать в `frontend/src/` (features/pages по мере роста).
3. Dev: `npm run dev` в `frontend/` (proxy `/api` и `/health` на backend).
4. Прод-сборка: gateway Dockerfile; с хоста — `docker compose up --build` из `infra/`.
5. Проверка: `pytest -q` в `backend/`; при auth/XSS — `security-review`.
6. `session-handoff`.

## Check

```text
cd backend && pytest -q
python .gigacode/skills/security-review/scripts/grep_dangerous.py
```

## Не делать

- Возвращать Jinja2/HTMX без записи в `DECISIONS.md`.
- Рендерить пользовательский Markdown в `dangerouslySetInnerHTML` без серверной очистки.
- Ломать REST ради удобства UI без теста.
