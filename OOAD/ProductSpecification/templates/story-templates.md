# Story Spec — OOAD Templates

Адаптация шаблона delikat_ooo / textery под игровой сервер C# (без UI `site/`).

## Main: `NN_StoryName.md` (~50 lines max)

```markdown
# [Story Title]

## Brief Description
[1-2 sentences]

## Flow
[Numbered steps, max 10]

## Acceptance Criteria
[Bullets — what must work; each testable]

## Validation Rules
| Field / State | Rule |
|---------------|------|

## Runtime States
[Distinct object / command / IoC states — not UI screens]

## Core Requirements
[Actionable bullets only]
```

Rules: no warnings, no nice-to-haves, no fluff in the main file.  
Warnings and open questions go to Notes.

## Notes: `NN_StoryName_Notes.md`

```markdown
# [Story Title] - Notes

## Warnings
### Functional
### Technical

## Suggestions & Future
### Functional
### Technical

## Technical Notes
### Sources
[Praktika / issues / brndmgd / шторминг — с пометкой]
### Course fit
[что в материалах есть / чего нет]
### Out of scope
```

## interview.md (краткий)

Рукописный контекст до спеки: Scope in/out, DECISION, открытые вопросы.  
Не дублировать main-спеку целиком.
