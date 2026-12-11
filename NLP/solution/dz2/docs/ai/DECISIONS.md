# Решения

## 2026-12-11 — пересборка в `dz2`

- Решение: новое решение ДЗ в `NLP/solution/dz2/`; `solution/dz/` не трогать.
- Альтернативы: править первую попытку на месте; удалить `dz/`.
- Причина: сохранить архив и начать харнесс/приложение с чистого листа.

## 2026-12-11 — стек FastAPI + SQLite + Jinja2/HTMX

- Решение: ~~рекомендация методички без замен~~ — **заменено** решением ниже про layout и React.
- Альтернативы: Django; NestJS; React/Vue; PostgreSQL.
- Причина (историческая): минимальный MVP в одном процессе.

## 2026-12-11 — layout backend / frontend / infra + React

- Решение: каталоги `backend/`, `frontend/`, `infra/`; UI — React + Vite (допустимая замена методички); backend — простой трёхслойный async FastAPI (`api` → `services` → `models`) + SQLAlchemy async + SQLite; Compose и nginx gateway в `infra/`.
- Альтернативы: монолит Jinja2/HTMX в одном `app/`; PostgreSQL вместо SQLite; feature-major с кучей доменов сразу.
- Причина: разделение API и SPA удобнее для спринтов; SQLite сохраняет простоту MVP; три слоя без лишней декомпозиции.

## 2026-12-11 — спринт 0 без Compose; CRUD без auth до спринта 3

- Решение: критерий Compose помечен `[S]` до Docker Desktop; локально — uvicorn + Vite. Спринт 1: CRUD `/api/pages` открытый (без ролей); auth/роли — спринт 3.
- Альтернативы: блокировать работу до Docker; тащить auth в спринт 1.
- Причина: пользователь явно продолжил без Docker; методичка относит роли к спринту 3.

## 2026-12-11 — сессии cookie + Bearer (itsdangerous)

- Решение: `URLSafeTimedSerializer`; тот же токен в httponly cookie и `Authorization: Bearer`. Пароли — argon2-cffi.
- Альтернативы: JWT (PyJWT); server-side sessions.
- Причина: как в первой попытке `dz/`; достаточно для MVP без отдельного store сессий.

## 2026-12-11 — демо-пользователи editor/reader

- Решение: при старте создавать `editor`/`editor` и `reader`/`reader`, если нет; admin — из env.
- Альтернативы: только admin из env.
- Причина: тесты трёх ролей и демо UI без ручной регистрации.

## 2026-12-11 — формат экспорта ZIP

- Решение: `path` страницы → файл `path.md` в ZIP; YAML front matter (title/path/tags) + `# title` + `body_md`.
- Альтернативы: плоский список имён; только сырой Markdown без meta.
- Причина: критерий «структура файлов = пути страниц»; meta удобна для повторного импорта.

## 2026-12-11 — UI: направление B (Wiki.js + роли)

- Решение: мокапы как wiki.pmifi (чёрная шапка, синий сайдбар); document-first; отдельные экраны admin (Export) / editor / reader; без отдельного экрана фильтра тегов (chips).
- Альтернативы: A — пиксельный клон без role chrome; C — «Material app» с карточками.
- Причина: design-process Recommended B; mvp-skeptic требовал Export + reader happy-path.

## 2026-12-11 — память и правила как в AdaptiveTutor/Delikat

- Решение: always-on `.gigacode/rules/` + on-demand `.gigacode/guidelines/`; `PROGRESS.md` = план-чекбоксы; why → `DECISIONS`/`summaries/`; энциклопедия → `.memory-bank/`; writer journey = `session-handoff`. Сохранены имена файлов методички `docs/ai/*`.
- Альтернативы: только журнальный `PROGRESS` «Сделано/В работе/Дальше» как в первой попытке `dz/`; полный ProductSpecification/stories без `docs/ai`.
- Причина: привычный контур агента + критерии приёмки ДЗ (Rules + docs/ai).

## 2026-12-11 — clear-session без push

- Решение: `clear-session` из AdaptiveTutor/Delikat (в absolute555 файла нет) с вызовом `session-handoff` и **без** `git push`.
- Альтернативы: clear-session с обязательным push как в Delikat.
- Причина: пользователь явно запретил push в ритуале clear.

## 2026-12-11 — Микс Skills: два слоя, B вызывает A

- Решение:
  - **A (обязательные):** `add-wiki-endpoint`, `security-review`, `session-handoff` — в отчёте и скриншотах GigaIDE не прятать.
  - **B (рабочий контур):** `delivery-loop` — оркестратор; внутри зовёт A + UI (`mockups` / `frontend-delivery` / `design-process`); также `sprint-check`, `mvp-skeptic`, `memory-bank`; конец чата — `clear-session` (→ `session-handoff`, без push).
  - Провода зафиксированы в `.gigacode/guidelines/skill-layers.md`.
- Альтернативы: только три Skills методички; переименовать A под «свои» имена в отчёте.
- Причина: приёмка ДЗ требует видимый слой A; привычная работа идёт через B, который вызывает A в точках API / security / handoff.
