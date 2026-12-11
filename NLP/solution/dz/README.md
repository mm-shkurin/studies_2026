# MiniWiki

Упрощённый аналог Wiki.js для домашнего задания по дисциплине «Обработка естественного языка»: агентский харнесс (Rules / Skills / docs/ai) и веб-приложение.

## Быстрый старт (Docker)

```bash
cp .env.example .env
docker compose up --build
```

Откройте http://localhost:8000. API-документация: http://localhost:8000/docs. Health: http://localhost:8000/health.

Пользователь `admin` создаётся при старте из `ADMIN_USERNAME` / `ADMIN_PASSWORD`. Дополнительно создаются демо-учётки `editor`/`editor` и `reader`/`reader`.

## Локальный запуск без Docker

```bash
python -m venv %USERPROFILE%\.venvs\studies2026-miniwiki
%USERPROFILE%\.venvs\studies2026-miniwiki\Scripts\python -m pip install -r requirements.txt
%USERPROFILE%\.venvs\studies2026-miniwiki\Scripts\python -m uvicorn app.main:app --reload
```

## Тесты

```bash
pytest
```

## MVP

1. Страницы с путями вида `docs/nlp`, CRUD.
2. Markdown-редактор с предпросмотром.
3. Роли `admin`, `editor`, `reader` (`reader` видит только тег `public`).
4. Поиск, теги, дерево навигации.
5. Экспорт ZIP с `.md` (только `admin`).
6. REST API (`/docs`).

## Харнесс

- Rules: `.gigacode/rules/`
- Skills: `.gigacode/skills/`
  - `add-wiki-endpoint` ← api-spec
  - `security-review` ← verification-loop
  - `session-handoff` ← handoff
  - `miniwiki-sprint` ← delivery-loop
  - `mvp-skeptic` ← spec-skeptic / check-lab
- Контекст между сессиями: `docs/ai/`
