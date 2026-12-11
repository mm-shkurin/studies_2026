# Стек MiniWiki

| Компонент | Выбор | Примечание |
| --- | --- | --- |
| Backend | Python 3.11+, async FastAPI | три слоя: api → services → models |
| БД | SQLite + aiosqlite | volume `/data` в Compose |
| Frontend | React + Vite | допустимая замена Jinja2/HTMX |
| Gateway | nginx | SPA + proxy `/api`, `/health` |
| Markdown | markdown + nh3 | серверная очистка |
| Auth (пароли) | argon2-cffi | — |
| Тесты | pytest + httpx | `backend/tests/` |
| Run | `infra/docker compose up --build` | — |

Обоснование: `docs/ai/DECISIONS.md`. Rule: `.gigacode/rules/stack.md`.
