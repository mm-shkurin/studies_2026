# Стек и структура

Always-on карта. Детали API/UI — в Skills и коде.

- Backend: Python 3.11+, FastAPI (async), SQLAlchemy 2 async, Pydantic Settings
- БД: SQLite + aiosqlite (`DATABASE_URL`; в Docker — volume `/data`)
- Frontend: React + Vite (SPA); в проде отдаёт nginx gateway
- Markdown: `markdown` + очистка `nh3` (сервер)
- Auth hashes: `argon2-cffi`
- Tests: `pytest` + `httpx` (async) в `backend/tests/`
- Run: из `infra/` — `docker compose up --build`

## Каталоги

- `backend/app/` — трёхслойно: `api` → `services` → `models` (+ `schemas`, `db`, `core`)
- `frontend/` — SPA
- `infra/` — Compose, Dockerfile, nginx gateway
- `docs/ai/` — память сессий
- `.memory-bank/` — энциклопедия
- `.gigacode/` — Rules / guidelines / Skills

## Зависимости

Новый пакет — только с записью в `docs/ai/DECISIONS.md` и правкой `backend/requirements.txt` или `frontend/package.json`.
