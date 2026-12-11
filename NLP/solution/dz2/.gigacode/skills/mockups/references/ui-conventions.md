# UI-соглашения MiniWiki

Стек UI: React + Vite (`frontend/`). Макеты: `docs/mockups/`.
Эталон UX: [wiki.pmifi.ru](https://wiki.pmifi.ru) (Wiki.js) + паттерн мокапов AdaptiveTutor.

## Layout (Wiki.js)

- Чёрная шапка (`#000`): бренд слева, поиск по центру, теги/пользователь справа.
- Синий сайдбар (`#1976D2`): «Главная» / «Обзор», дерево путей, «Новая страница».
- Основная колонка: breadcrumb → заголовок по центру → Markdown / карточки.
- Mobile: сайдбар за ☰ (`body.nav-open`); ширина макета 390px.

## Типографика и цвет

| Токен | Значение |
| --- | --- |
| Header | `#000000` |
| Sidebar | `#1976D2` / hover `#1565C0` / active `#0D47A1` |
| Page | `#F5F5F5` |
| Surface | `#FFFFFF` |
| Accent | `#1976D2` |
| Font | Roboto / system |

## Компоненты

| Паттерн | Поведение |
| --- | --- |
| Дерево | иерархия по `path` (`docs/nlp`), как «Обзор» Wiki.js |
| Markdown view | HTML после `nh3` на сервере |
| Editor | path/title/tags + textarea; «Предпросмотр» / «Сохранить» |
| Теги | chip; `public` влияет на reader |
| Login | карточка на синем градиенте; ошибка под полями |
| Export | только admin — в меню пользователя / toolbar |

## Доступность (минимум)

- `<label>` у полей форм
- Кнопки — `<button>` / submit
- Один `h1` на страницу (`page-title`)
