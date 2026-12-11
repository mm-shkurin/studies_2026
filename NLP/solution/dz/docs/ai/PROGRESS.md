# Прогресс

Обновлено: 2026-12-11 (после прогона Skills)

## Сделано

- Каркас, Docker/Compose-файлы, `/health`, CRUD, Markdown+nh3, роли, поиск, теги, дерево, экспорт admin.
- Харнесс: Rules + 5 Skills + docs/ai.
- pytest 7/7.
- Прогон Skills:
  - `security-review` → import OK, pytest OK; grep нашёл `| safe` в шаблонах (источник HTML = nh3) и дефолтный `secret_key`; скрипт починен под `\s*safe`.
  - `mvp-skeptic` (solution) → вердикт **доработать** (Docker не гоняли; EduCab/подпись; скриншоты GigaIDE).
  - `miniwiki-sprint` → спринты 1–4 по коду/тестам закрыты; спринт 0 критерий «одной командой» не подтверждён без Compose.
  - `session-handoff` → эта запись.
  - `add-wiki-endpoint` → на этом прогоне новый API не добавляли (контракт стабилен).

## В работе

- `docker compose up --build`
- Скриншоты Skills в GigaIDE
- Подпись `report.docx` → EduCab

## Дальше

1. Compose / ручной UI.
2. Скрины: `miniwiki-sprint`, `mvp-skeptic`, `session-handoff`, `security-review`.
3. Сдать отчёт.
