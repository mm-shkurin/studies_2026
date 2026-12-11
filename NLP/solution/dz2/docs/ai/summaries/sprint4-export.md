# Спринт 4 — экспорт ZIP

`GET /api/export` отдаёт ZIP со структурой `path` → `path.md` (front matter + body). Доступ только `admin`; editor/reader → 403. UI: кнопка «Экспорт ZIP» у admin. pytest 11/11. Compose по-прежнему отложен.
