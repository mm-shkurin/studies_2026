# Решения

## 2026-12-11 — стек FastAPI + SQLite + Jinja2/HTMX

- Решение: рекомендация методички без замен.
- Альтернативы: Django; NestJS; React/Vue; PostgreSQL.
- Причина: минимальный MVP, один процесс, простой деплой через Compose, достаточно для REST + HTML.

## 2026-12-11 — очистка HTML через nh3

- Решение: `markdown` → `nh3.clean`.
- Альтернативы: bleach (устаревающий API), DOMPurify на клиенте.
- Причина: серверная очистка обязательна для XSS-теста; nh3 указан в методичке.

## 2026-12-11 — сессии через signed cookie / bearer

- Решение: `itsdangerous` URLSafeTimedSerializer; тот же токен в cookie и `Authorization: Bearer`.
- Альтернативы: JWT (PyJWT), server-side sessions в Redis.
- Причина: без внешней инфраструктуры, удобно для API-тестов и HTML-форм.

## 2026-12-11 — демо-пользователи editor/reader

- Решение: создавать при старте, если отсутствуют (пароли `editor`/`reader`).
- Альтернативы: только admin из env.
- Причина: упростить проверку трёх ролей в тестах и демонстрации.

## 2026-12-11 — Skills из боевых проектов, не заглушки

- Решение: переписать минимум ДЗ и добавить два навыка по образцу desktop-проектов:
  - `add-wiki-endpoint` ← `api-spec`
  - `security-review` ← `verification-loop`
  - `session-handoff` ← `handoff`
  - `miniwiki-sprint` ← `delivery-loop` / `sprint-check`
  - `mvp-skeptic` ← `spec-skeptic` / `check-lab`
- Альтернативы: оставить три коротких учебных примера из методички без адаптации.
- Причина: на защите и в скриншотах GigaIDE виден реальный стиль харнесса; пути и команды сужены под MiniWiki (без store_api.yaml / ProductSpecification).
