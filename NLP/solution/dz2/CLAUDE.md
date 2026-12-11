# MiniWiki (ДЗ NLP)

Учебный аналог Wiki.js + агентский харнесс GigaIDE. Стек и команды — `.gigacode/rules/stack.md`.

## Architecture

```text
backend/app/api  →  services  →  models   (async FastAPI + SQLite)
frontend/        →  React/Vite SPA
infra/           →  Compose + nginx gateway
```

Gateway отдаёт SPA и проксирует `/api` и `/health` на backend.

## Always-on vs on-demand

Always-on (короткие инварианты): `.gigacode/rules/*.md`.
Детали по теме — **не** автозагрузка; читать перед работой:

| Когда… | Читать |
| --- | --- |
| Старт сессии / «что дальше» | `docs/ai/PROGRESS.md`, `docs/ai/PROJECT.md`, `.memory-bank/index.md` |
| Как смешать Skills | `.gigacode/guidelines/skill-layers.md` |
| Спринт целиком | `.gigacode/skills/delivery-loop/SKILL.md` |
| Новый `/api/*` | `.gigacode/skills/add-wiki-endpoint/SKILL.md` |
| UI / макеты | `.gigacode/skills/mockups/SKILL.md` → `frontend-delivery` |
| XSS / роли / экспорт | `.gigacode/rules/security.md` + `security-review` |
| Память / handoff | `.gigacode/guidelines/session-memory.md` |
| Конец чата | `.gigacode/skills/clear-session/SKILL.md` (без push) |

## Session memory

| Что | Где | Кто пишет |
| --- | --- | --- |
| Состояние шагов (план) | `docs/ai/PROGRESS.md` | любая сессия; чекбоксы `[x]`/`[~]`/`[ ]` |
| Почему так решили | `docs/ai/DECISIONS.md`, `docs/ai/summaries/` | только `session-handoff` для summaries |
| Грабли / quirks | `docs/ai/GOTCHAS.md` | `session-handoff` при находке |
| Энциклопедия проекта | `.memory-bank/` | skill `memory-bank` |

`PROGRESS.md` — **план, не дневник**.

Новая сессия читает `PROGRESS` + `PROJECT` + `.memory-bank/index.md` **до** вопросов пользователю.
