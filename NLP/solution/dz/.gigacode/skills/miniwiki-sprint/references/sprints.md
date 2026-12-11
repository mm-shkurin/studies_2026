# Спринты MiniWiki (из методички ДЗ)

Порядок: Plan → согласование → Agent → тесты → сохранение в `docs/ai`.

| Спринт | Содержание | Критерий готовности | Типовые тесты |
| --- | --- | --- | --- |
| 0 | Каркас, README, Docker, `/health` | Запуск одной командой | `tests/test_health.py` |
| 1 | Модель страниц, CRUD, пути, Markdown | XSS `<script>alert(1)</script>` не в HTML | `test_pages_crud`, `test_security` |
| 2 | Поиск, теги, навигация (дерево) | Поиск находит по заголовку и тексту | `test_search` |
| 3 | Аутентификация, роли, ограничения | Тест прав на 3 роли | `test_roles` |
| 4 | Экспорт в `.md` (ZIP) | Структура файлов = пути страниц; только admin | `test_roles::test_export_admin_only` |

Повторяющиеся ошибки агента → `GOTCHAS.md`, затем правило в `.gigacode/rules/`.
