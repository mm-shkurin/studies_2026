# MiniWiki — продукт

Учебный аналог Wiki.js для ДЗ «агентский харнесс» (GigaIDE).

## MVP

Иерархические пути (`docs/nlp`), Markdown + preview, роли admin/editor/reader, поиск, теги, дерево, экспорт ZIP `.md` (admin), REST `/api` + `/docs`.

## Стек

- Backend: async FastAPI, три слоя (`api` → `services` → `models`), SQLite + aiosqlite
- Frontend: React + Vite (допустимая замена Jinja2/HTMX)
- Infra: Docker Compose + nginx gateway
- Markdown: markdown + nh3; auth hashes: argon2; tests: pytest + httpx

## Где что читать

- Состояние: `docs/ai/PROGRESS.md`
- Почему: `DECISIONS.md`, `summaries/`
- Энциклопедия: `.memory-bank/`
- Always-on: `.gigacode/rules/`
- Entry: `CLAUDE.md`
