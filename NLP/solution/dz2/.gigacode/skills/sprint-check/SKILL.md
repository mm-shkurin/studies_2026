---
name: sprint-check
description: Самопроверка спринта MiniWiki перед закрытием критерия (адаптация sprint-check из AdaptiveTutor / automatica). Применять перед «спринт готов», после правок по замечаниям или по /sprint-check.
---

# sprint-check

Адаптация `sprint-check` (AdaptiveTutor / automatica / tg_cursor). В оригинале — аудитор вуза (Stage A/B, probes). Здесь — гейт готовности спринта MiniWiki без чужого CI и ProductSpecification.

## Когда

Перед объявлением спринта 0–4 готовым; перед статусом «готово к сдаче» (тогда смотреть все спринты).

## Stage 0 — гейт

1. Импорт приложения:

```text
python -c "from app.main import app; print(app.title)"
```

2. Тесты:

```text
pytest -q
```

Красный гейт **не** даёт вердикт «готово», но Stage A/B всё равно можно прогнать, чтобы собрать список дыр.

## Stage A — критерий текущего спринта

Прочитать `delivery-loop/references/sprints.md` (или локальный `references/sprints.md` рядом, если скопирован) и `docs/ai/PROGRESS.md`.

Для активного спринта проверить критерий готовности по фактам в коде/тестах, не по обещаниям в README.

## Stage B — чеклист замечаний

Пройти пункты, которые уже всплывали в `GOTCHAS.md` / прошлом sprint-check. Каждый пункт: met / not met + доказательство (файл или вывод теста).

Дополнительно при затрагивании безопасности вызвать `security-review`.

## Отчёт

```text
SPRINT CHECK
============
Sprint:   N
Gate:     PASS/FAIL
Criterion: met / not met — <доказательство>
Findings:
1. ...
Verdict:  READY / NOT READY
Next:     <одна строка>
```

`READY` запрещён при красном `pytest` или незакрытом критерии спринта.

## Ссылки

Таблица спринтов — в навыке `delivery-loop` → `references/sprints.md`.
