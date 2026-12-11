# MiniWiki — продукт и архитектура

Учебный аналог Wiki.js для ДЗ «Проектирование и применение агентской обвязки».

## Назначение

Веб-вики: иерархические пути страниц (`docs/nlp`), Markdown с предпросмотром, роли `admin`/`editor`/`reader`, поиск, теги, дерево навигации, экспорт всех страниц в ZIP с `.md` (только admin), REST API.

## Архитектура

- `app/main.py` — FastAPI, `/health`, подключение API и HTML.
- `app/models.py` + SQLite — пользователи, страницы, теги.
- `app/api/*` — REST (`/api/auth`, `/api/pages`, `/api/search`, `/api/export`).
- `app/web/*` — Jinja2 UI.
- Bootstrap: при старте создаётся admin из env; демо-пользователи editor/reader.

## Харнесс

Rules в `.gigacode/rules/`, Skills в `.gigacode/skills/`, память сессий в `docs/ai/`.
