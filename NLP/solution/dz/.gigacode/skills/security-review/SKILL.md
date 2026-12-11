---
name: security-review
description: Гейты качества и безопасности MiniWiki перед сдачей спринта (адаптация verification-loop). Применять после фичи, перед Docker/сдачей, после правок Markdown/auth/export, или по запросу security review / verify.
---

# security-review

Адаптация `verification-loop` (AdaptiveTutor / automatica): те же фазы build → checks → tests → security → diff, суженные под FastAPI-вики.

## Когда

После значимого изменения; перед «готово к сдаче»; после XSS/ролей/секретов.

## Фазы

### 1. Импорт / старт

```text
python -c "from app.main import app; print(app.title)"
```

Падение → STOP.

### 2. Тесты

```text
pytest -q
```

В отчёте: passed / failed. Красный → NOT READY.

### 3. Security scan

1. Запустить `scripts/grep_dangerous.py` из корня проекта.
2. HTML страниц только через `render_markdown` / `nh3` (не сырой `body_md` в `|safe` без очистки).
3. Пароли только `hash_password` / `verify_password` (argon2).
4. Секреты не в git: нет захардкоженных `SECRET_KEY` / паролей (кроме тестовых в `tests/`).
5. Роли: write = admin|editor; export = admin; reader → только `public`.

Прогнать узкие тесты:

```text
pytest tests/test_security.py tests/test_roles.py -q
```

### 4. Diff sanity

Посмотреть изменённые файлы: нет лишних секретов, `.env`, `data/*.db`.

## Отчёт

```text
VERIFICATION / SECURITY
=======================
Import:    PASS/FAIL
Tests:     PASS/FAIL (N passed)
Security:  PASS/FAIL (K findings)
Overall:   READY / NOT READY

Findings:
1. file:line — риск — статус
```

Находки → `docs/ai/GOTCHAS.md`; повторяющиеся → `.gigacode/rules/security.md`.
