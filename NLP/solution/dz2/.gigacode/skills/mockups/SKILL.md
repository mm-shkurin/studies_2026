---
name: mockups
description: Делает HTML-макеты экранов MiniWiki (desktop/mobile) перед переносом в React. Применять при проектировании UI, новых экранах спринта или по запросу mockups / макеты.
---

# mockups

Адаптация `mockups` из AdaptiveTutor / polza_stack / tg_cursor под MiniWiki.
Оригинал опирается на `ProductSpecification/ui/`; здесь — экраны вики и `references/ui-conventions.md`.

## Экраны MVP

| Экран | Состояния | Файлы |
| --- | --- | --- |
| Login | пустая форма; ошибка пароля | `docs/mockups/desktop/login.html`, `.../mobile/login.html` |
| Home / дерево | дерево страниц; пустое дерево | `home.html` |
| Page view | public; private (нет доступа) | `page.html`, `page-forbidden.html` |
| Edit | новый; редактирование; предпросмотр | `edit.html`, `edit-preview.html` |
| Search | пустой запрос; результаты; пусто | `search.html`, `search-empty.html` |

Не пропускать и не сливать состояния без записи в `DECISIONS.md`.

## Workflow

1. Прочитать `references/ui-conventions.md` и `docs/ai/PROGRESS.md` (какой спринт).
2. Screen Plan: таблица состояние → desktop + mobile (числа равны). Не писать HTML до таблицы.
3. Сгенерировать статический HTML в `docs/mockups/{desktop,mobile}/` — русский UI, без бэкенда.
4. Паритет desktop/mobile; общие паттерны — в `ui-conventions.md`.
5. Краткий отчёт: список файлов, решения по layout, что переносить в React.

## Правила

- Текст интерфейса — русский.
- Не затирать существующие макеты без вопроса.
- Макет — источник для `frontend/src/`, не прод-бандл.
- XSS в макете не «чинить» через innerHTML — в проде HTML страницы только после `nh3` на backend.

## Дальше

После согласования макетов — `frontend-delivery` или спринт через `delivery-loop`.
