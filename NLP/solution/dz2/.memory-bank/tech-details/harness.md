# Слои агентского харнесса

Источник: условие ДЗ + лекция `agents-2` (Agent Skills).

| Слой | Где в проекте | Зачем |
| --- | --- | --- |
| Rules | `.gigacode/rules/` | Постоянные инварианты (стек, security, workflow, DoD) |
| Skills | `.gigacode/skills/` | Процедуры по классу задач; ≥3 шт., ≥2 со `scripts/`/`references/` |
| Контекст | `docs/ai/` + `.memory-bank/` | Память между сессиями (агент сам прошлые чаты не помнит) |
| Проверки | pytest, `security-review`, `mvp-skeptic` | Не дать «сломать и не заметить» |

Минимальные Rules по методичке: `stack.md`, `security.md`, `workflow.md`, `definition-of-done.md`.

Обязательный минимум Skills (слой A): `add-wiki-endpoint`, `security-review`, `session-handoff`. Микс A+B — в `docs/ai/DECISIONS.md` и `.gigacode/guidelines/skill-layers.md`.

Skill загружается progressive disclosure: сначала `name`/`description`, тело — при совпадении задачи, `references/` — по необходимости (спека agentskills.io; лекция agents-2).
