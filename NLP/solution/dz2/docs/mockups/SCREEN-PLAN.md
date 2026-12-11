# Screen Plan — MiniWiki UI (по wiki.pmifi / Wiki.js)

Источник UX: https://wiki.pmifi.ru · паттерн мокапов: AdaptiveTutor.
После design-process + mvp-skeptic (2026-12-11): направление **B** — document-first + role chrome.

## Токены

| Токен | Значение |
| --- | --- |
| Header | `#000000` |
| Sidebar | `#1976D2` / hover `#1565C0` / active `#0D47A1` |
| Page bg | `#F5F5F5` |
| Accent | `#1976D2` |

## Экраны

| Экран | Состояние | Desktop | Mobile |
| --- | --- | --- | --- |
| Login | пустая форма | `01-login.html` | = |
| Login | ошибка пароля | `01-login-error.html` | = |
| Home | дерево (editor) | `02-home.html` | = |
| Page | editor + write | `03-page.html` | = |
| Page | **admin + Export ZIP** | `03-page-admin.html` | = |
| Page | **reader/guest read-only** | `03-page-reader.html` | = |
| Page | нет доступа | `03-page-forbidden.html` | = |
| Edit | правка | `04-edit.html` | = |
| Edit | **новая (пустая форма)** | `04-edit-new.html` | = |
| Edit | предпросмотр | `04-edit-preview.html` | = |
| Search | результаты | `05-search.html` | = |
| Search | пусто | `05-search-empty.html` | = |

Отложено (DECISIONS): отдельный экран фильтра тегов — chips на странице/в форме достаточно; мёртвую кнопку «Теги» убрали.

## Роли в UI

| Роль | Дерево | Write | Export |
| --- | --- | --- | --- |
| admin | всё | да | да (меню + toolbar) |
| editor | всё | да | нет |
| reader / guest | только public | нет | нет |

## Layout

```
┌─────────────────────────────────────────────────────────┐
│ [logo] MiniWiki     [  Поиск…  ]        [user ▾]        │  ← чёрная шапка
├──────────┬──────────────────────────────────────────────┤
│ Главная  │  breadcrumb                                  │
│ Обзор    │           Заголовок (hero)                   │
│──────────│           meta + actions (под заголовком)    │
│ ▸ docs   │           Markdown                           │
└──────────┴──────────────────────────────────────────────┘
```

Mobile: ☰ · mark · search-icon · avatar; сайдбар drawer.
