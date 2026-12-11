---
name: add-wiki-endpoint
description: Расширяет REST-контракт MiniWiki (адаптация api-spec из продуктовых проектов). Применять при новом /api/* методе, смене схемы ответа или когда нужно синхронизировать код с OpenAPI /docs.
---

# add-wiki-endpoint

Адаптация рабочего скилла `api-spec` (Delikat / AdaptiveTutor / absolute555): там мастер-файл YAML и story `endpoints.md`, здесь контракт живёт в FastAPI (`response_model` + `/docs`) и в `references/api-conventions.md`.

## MVP mindset

- Минимум эндпоинтов; не плодить «на будущее».
- Префикс `/api`; пути страниц без ведущего `/` (`docs/nlp`).
- Отход от соглашений — только с записью в `docs/ai/DECISIONS.md`.

## Workflow

1. Прочитать задачу и `references/api-conventions.md`.
2. Зафиксировать контракт: метод, путь, роли, коды 2xx/4xx, тело (Pydantic в `app/schemas.py`).
3. Логика в `app/services.py`; HTTPException только для домена (403/404/409).
4. Маршрут в `app/api/` → уже подключённый `api_router`.
5. Тест в `tests/`: happy path + отказ по роли, если эндпоинт защищён.
6. `pytest` из корня MiniWiki. Красный — не предлагать коммит.
7. Если менялись роли/экспорт/Markdown — напомнить про `security-review`.

## Проверка

- [ ] Путь начинается с `/api`
- [ ] Роли совпадают с `security.md`
- [ ] OpenAPI `/docs` отражает изменение
- [ ] Тест покрывает успех (и 403, если нужно)
