# Известные ловушки (из первой попытки `../dz/`)

Стабильные уроки; свежие находки в этой сборке — сначала в `docs/ai/GOTCHAS.md`, повторяющиеся → сюда и/или в Rules.

| Ловушка | Обход |
| --- | --- |
| SQLite путь разный в Docker и локально → «пропали» данные | Compose: `sqlite:////data/miniwiki.db` + volume `/data`; локально `./data/` в `.gitignore` |
| XSS через Markdown | После `markdown` всегда `nh3.clean` перед HTML |
| `reader` видит private | Фильтр `public` на list, get и search |
| Rename на занятый `path` → 500 | Проверка уникальности → 409 |
| `nh3.clean` PanicException при `rel` в attributes и `link_rel` | Не класть `rel` в allowed attributes; только `link_rel` |
| `grep_dangerous` не видит `\| safe` с пробелом | Паттерн `\|\s*safe\b` |
| Дефолтный `SECRET_KEY` в Settings | В Compose задавать через env; дефолт не считать боевым |

Частые HIGH при проверке MVP: `|safe` без nh3; export у editor; Skills без YAML / `name` ≠ имя папки; в отчёте нет ошибок агента и GOTCHAS.
