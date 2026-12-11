# Грабли

## SQLite path в Docker vs локально

- Симптом: приложение пишет БД не туда, данные «пропадают» после перезапуска контейнера.
- Решение: в Compose `DATABASE_URL=sqlite:////data/miniwiki.db` и volume на `/data`; локально — `sqlite:///./data/miniwiki.db` и каталог `data/` в `.gitignore`.

## XSS через Markdown

- Симптом: `<script>alert(1)</script>` оказывается в HTML страницы.
- Решение: всегда пропускать результат `markdown.markdown` через `nh3.clean` перед отдачей в шаблон/`body_html`.

## Reader видит приватные страницы

- Симптом: роль `reader` читает страницы без тега `public`.
- Решение: фильтровать и list, и get, и search через `user_can_read` / join по тегу `public`.

## Конфликт пути при rename

- Симптом: 500 при смене path на уже занятый.
- Решение: перед update проверять уникальность path и отдавать 409.

## nh3 + link_rel

- Симптом: `PanicException` в `nh3.clean`, если в `attributes["a"]` есть `rel` и одновременно передан `link_rel=...`.
- Решение: не включать `rel` в allowed attributes; задавать его только через `link_rel`.

## grep_dangerous не видел `| safe`

- Симптом: в шаблонах `{{ body_html | safe }}` (пробел), скрипт искал только `|safe` → 0 hits при живом XSS-риске в шаблоне.
- Решение: паттерн `\|\s*safe\b`. Сами `|safe` допустимы, если HTML уже из `render_markdown`/`nh3` — иначе HIGH.

## Дефолтный SECRET_KEY в Settings

- Симптом: `config.py` содержит строковый дефолт secret — удобно для локалки, опасно в проде без `.env`.
- Решение: в Docker/Compose задавать `SECRET_KEY` через env; перед сдачей не считать дефолт «боевым».
