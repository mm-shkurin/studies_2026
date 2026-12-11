# Чеклист MVP MiniWiki (для скептика)

Источник: `disciplines/nlp/hometasks/agent-harness`.

## Приложение

- [ ] `docker compose up --build` (или эквивалент) поднимает сервис
- [ ] `/health` отвечает ok
- [ ] Admin создаётся из env при старте, если его нет
- [ ] Страницы с иерархическими путями; CRUD
- [ ] Markdown + предпросмотр; XSS не проходит в HTML
- [ ] Роли admin / editor / reader
- [ ] reader видит только тег `public`
- [ ] Поиск по заголовку и тексту
- [ ] Теги и дерево навигации
- [ ] Экспорт всех страниц в структуру `.md` — только admin
- [ ] REST API задокументирован (`/docs`)

## Харнесс

- [ ] `.gigacode/rules/` — stack, security, workflow, definition-of-done
- [ ] `docs/ai/` — PROJECT, PROGRESS, DECISIONS, GOTCHAS
- [ ] ≥3 Skills в `.gigacode/skills/`
- [ ] ≥2 Skills со `scripts/` или `references/`
- [ ] Политика: в начале сессии читать PROGRESS+PROJECT; в конце обновлять PROGRESS

## Отчёт / сдача

- [ ] Отчёт по 4 этапам ДЗ
- [ ] Список источников по требованиям кафедры
- [ ] Подпись и загрузка в EduCab (студент)

## Ловушки (часто HIGH)

- reader читает private-страницы
- `|safe` без `nh3`
- export доступен editor
- Skills без YAML frontmatter / name ≠ имя папки
- в отчёте нет упоминания ошибок агента и GOTCHAS
