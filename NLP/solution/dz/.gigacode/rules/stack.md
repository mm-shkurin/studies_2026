# Стек и структура проекта

- Backend: Python 3.11+, FastAPI, SQLAlchemy 2, Pydantic Settings.
- БД: SQLite (файл из `DATABASE_URL`; в Docker — `/data/miniwiki.db`).
- Frontend: Jinja2 + HTMX + статический CSS.
- Markdown: пакет `markdown` + очистка HTML через `nh3`.
- Пароли: `argon2-cffi`.
- Тесты: `pytest` + `httpx` (TestClient FastAPI).
- Запуск: `docker compose up --build` или локально `uvicorn app.main:app`.

## Структура каталогов

- `app/` — код приложения (api, web, модели, сервисы).
- `tests/` — автотесты.
- `docs/ai/` — память между сессиями агента.
- `.gigacode/rules/` — Project Rules.
- `.gigacode/skills/` — Skills.

## Зависимости

Не добавляй пакеты «на всякий случай». Новая зависимость — только с записью в `docs/ai/DECISIONS.md` (альтернативы и причина) и обновлением `requirements.txt`.
