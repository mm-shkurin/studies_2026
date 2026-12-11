# Полезные источники в Studies_2026 (для MiniWiki)

Что брать в работу; что не копировать слепо.

## Обязательные (порядок доверия курса)

| Что | Путь |
| --- | --- |
| Условие ДЗ | `NLP/materials/notes/disciplines__nlp__hometasks__agent-harness.md` |
| Лекция про Skills / агентов | `NLP/materials/notes/disciplines__nlp__lectures__agents-2.md` |
| Титул | `NLP/materials/files/2026_титульник_дз_нлп_бугаенко.docx` |
| Нормоконтроль отчёта | `NLP/materials/notes/pravila-oformleniya-otchetov.md` |
| ГОСТ списка | `NLP/materials/notes/gost-7-0-100-2018.md` |
| Карта предмета | `NLP/progress.md`, `NLP/task.md` |

## Архив первой попытки (`NLP/solution/dz/`)

Полезно как справочник, не как «текущая правда» `dz2`:

- `docs/ai/GOTCHAS.md` — перенесено в `known-traps.md`.
- `docs/ai/DECISIONS.md` — решения auth (cookie/Bearer), nh3, демо editor/reader — переиспользовать осознанно, зафиксировать в `DECISIONS` `dz2`.
- `app/` + `tests/` — рабочие паттерны CRUD/ролей/XSS; при спринтах сверять с MVP, не мёржить папку целиком.
- `report.md` — структура отчёта как черновик оглавления.

## Не подменяет условие ДЗ

| Что | Почему осторожно |
| --- | --- |
| Skills из AdaptiveTutor / Delikat / absolute555 | Образец стиля харнесса; имена и пути уже сужены под MiniWiki в `.gigacode/skills/` |
| `NLP/solution/lab4/` (FastAPI/Streamlit RAG) | Другой продукт; стек UI другой (Streamlit ≠ Jinja2/HTMX) |
| WebDev / SE / DBMS solutions | Другие предметы; Docker/отчёты — только идеи, не API |
| Корневой `CLAUDE.md` Studies | Учёт ЛР (`progress`/`log`); Memory Bank MiniWiki им не заменять |
| `materials/archive_*`, homework-2025, hometasks/rag | Архив / другое ДЗ |

## Внешние (в Карте как «вне курса»)

- Спека Skills: https://agentskills.io/specification
- Docs Wiki.js (аналог UX): https://docs.requarks.io/
- GigaIDE Desktop: https://gitverse.ru/features/gigaide/desktop/download/
