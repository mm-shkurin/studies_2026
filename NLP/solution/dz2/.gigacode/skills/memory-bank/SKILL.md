---
name: memory-bank
description: Поддерживает лёгкую «энциклопедию» проекта MiniWiki в .memory-bank/ (скилл Arseniy Savin / ayusavin). Применять после значимых изменений архитектуры, стека, соглашений или задач; не для мелкого рефакторинга и опечаток.
---

# Memory Bank Steward

Источник: [ayusavin/skills](https://github.com/ayusavin/skills) → plugin `memory-bank` (MIT).

Курсовая память сессий: `docs/ai/` (`PROGRESS` = план, why = `DECISIONS`/`summaries`, quirks = `GOTCHAS`) через `session-handoff` — как progress/handoff в AdaptiveTutor.

Этот навык — энциклопедия в `.memory-bank/` (стабильные факты). Не дублировать сюда текущий `[~]` шаг из `PROGRESS.md`.

## Структура

```text
.memory-bank/
├── index.md
├── product-overview/
├── steerings/
│   ├── development-conventions.md
│   └── testing-conventions.md
├── tech-details/
└── tasks/
```

## Phase 1 — Evaluate

После значимого изменения спросить:

1. Это стабильное знание проекта (архитектура, API, стек, соглашения, задачи)?
2. Важность ≥ 2?

| Level | Meaning | Action |
| --- | --- | --- |
| 3 | Major (модуль, API, архитектура) | Suggest |
| 2 | Moderate (соглашение, контракт) | Suggest |
| 1 | Minor | Skip |
| 0 | Noise | Skip |

Не писать секреты, дубли и детали текущей реализации «на один спринт».

## Phase 2 — Suggest

```text
MEMORY_SUGGESTION
version: 1
importance: <2|3>
summary: "<short summary>"
rationale: "<why>"
changes:
  - path: ".memory-bank/<...>"
    op: "<create|update|append>"
    section: "<heading or null>"
    content_format: "md"
    content: |-
      <concise fact>
validation:
  conflicts_checked: true
  secrets_present: false
END
```

Сначала прочитать существующий `.memory-bank/`. Один факт — одно предложение.

## Phase 3 — Decline

Если обновление не нужно:

```text
NO_MEMORY_UPDATE
reason: "<one sentence>"
```

## Bootstrap

Если `.memory-bank/` нет и важность ≥ 2 — предложить создать минимум `index.md` с обзором MiniWiki и ссылками на структуру.

## Default

При сомнении — не предлагать обновление.
