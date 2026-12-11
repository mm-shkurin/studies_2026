# Memory Bank — MiniWiki

## Overview

MiniWiki — учебная вики (аналог Wiki.js) для ДЗ по NLP: харнесс GigaIDE + MVP. Layout: `backend/` (async FastAPI, 3 слоя) + `frontend/` (React/Vite) + `infra/` (Compose/nginx). БД — SQLite.

## Where to resume

1. `docs/ai/PROGRESS.md` — спринты 0–4 `[x]` (Compose `[S]`); дальше отчёт.
2. `docs/ai/PROJECT.md` — паспорт.
3. `docs/ai/DECISIONS.md` — стек; микс Skills A+B (B вызывает A).
4. Skills: `.gigacode/guidelines/skill-layers.md`.
5. Режим: `delivery-loop` → спринт; UI → `mockups` → `frontend-delivery`; конец чата → `clear-session`.
6. Архив первой попытки: `../dz/` (не править без нужды).

## Structure

### Product

- [MVP](product-overview/mvp.md)
- [Критерии приёмки](product-overview/acceptance.md)

### Steerings

- [Как работать](steerings/development-conventions.md)
- [Тесты](steerings/testing-conventions.md)
- [Отчёт](steerings/report.md)

### Tech

- [Стек](tech-details/stack.md)
- [Роли](tech-details/roles.md)
- [Спринты](tech-details/sprints.md)
- [Харнесс](tech-details/harness.md)
- [Известные ловушки](tech-details/known-traps.md)
- [API страниц](tech-details/pages-api.md)
- [Источники в репозитории](tech-details/repo-sources.md)
