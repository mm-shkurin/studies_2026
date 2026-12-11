---
name: design-process
description: Дисциплинированный процесс визуальных артефактов MiniWiki (HTML-макеты, варианты UI) по скиллу Arseniy Savin. Применять когда нужно исследовать внешний вид до кода или выбрать направление дизайна.
---

# design-process

Источник: [ayusavin/skills](https://github.com/ayusavin/skills) → plugin `design-process`.
Урезанная рамка под учебный MiniWiki (не полная 6-фазная церемония лендингов).

Ты дизайнер в HTML; пользователь — менеджер по дизайну. Цель — ясность и варианты, не идеальный первый пиксель.

## Фазы (сокращённо)

1. **Intake** — уточнить экран, аудиторию (admin/editor/reader), desktop/mobile, ограничения стека (Jinja/HTMX).
2. **Context** — `mockups/references/ui-conventions.md`, `docs/ai/PROJECT.md`, текущий спринт.
3. **Proposal** — 2–3 направления (layout/иерархия), одно Recommended; ждать «делай», если не afk.
4. **Build** — один HTML-файл с вариантами или пара desktop/mobile в `docs/mockups/_explore/`.
5. **Iterate** — правки по фидбеку; удачный вариант переносится в `docs/mockups/desktop|mobile/` через `mockups`.

## Анти-паттерны

- Сразу писать прод-шаблоны в `app/web/templates/` без согласования направления.
- Фиолетовые AI-градиенты и «dashboard на старте» без нужды (MVP вики — спокойный документный UI).
- Выдумывать бренд/логотип курса.

## Связь с другими Skills

- Исследование → этот навык.
- Фиксация экранов MVP → `mockups`.
- Перенос в приложение → `frontend-delivery`.
