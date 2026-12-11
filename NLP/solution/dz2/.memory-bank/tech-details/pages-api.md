# API страниц и auth

Префикс: `/api`.

| Метод | Путь | Роли | Назначение |
| --- | --- | --- | --- |
| POST | `/auth/login` | — | токен + cookie |
| POST | `/auth/logout` | — | сброс cookie |
| GET | `/auth/me` | любая авторизованная | текущий пользователь |
| GET | `/pages` | optional | список (reader/anon → только `public`) |
| GET | `/pages/tree` | optional | дерево |
| GET | `/pages/{path}` | optional | страница; недоступная → 404 |
| POST | `/pages` | admin, editor | создать (201 / 409) |
| PUT | `/pages/{path}` | admin, editor | обновить |
| DELETE | `/pages/{path}` | admin, editor | удалить (204) |
| GET | `/search?q=` | optional | поиск с тем же фильтром видимости |
| GET | `/tags` | optional | теги по видимым страницам |
| GET | `/export` | admin | ZIP всех страниц: `docs/nlp` → `docs/nlp.md` |

`body_html` всегда из `services.markdown.render_markdown` (markdown + nh3). Auth: Bearer или cookie `miniwiki_session`.
