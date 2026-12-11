---
name: security-review
description: Проверяет MiniWiki на XSS, права ролей и опасные паттерны в коде. Применять после фичи с Markdown/auth/export, перед сдачей спринта или по запросу security review.
---

# security-review

Проверка XSS, прав доступа и типовых уязвимостей перед закрытием задачи.

## Когда

После изменения Markdown-рендера, аутентификации, ролей или экспорта; перед «готово к сдаче».

## Шаги

1. Убедиться, что приложение импортируется:

```text
python -c "from app.main import app; print(app.title)"
```

2. Запустить автотесты:

```text
pytest -q
```

3. Запустить сканер опасных паттернов из корня проекта:

```text
python .gigacode/skills/security-review/scripts/grep_dangerous.py
```

4. Вручную проверить:
   - пользовательский HTML очищается перед выводом (не сырой Markdown в `|safe`);
   - пароли хешируются (argon2/bcrypt), не хранятся открытым текстом;
   - SQL только параметризованный;
   - секреты только из переменных окружения;
   - `reader` видит только страницы с тегом `public`; экспорт — только `admin`.

5. При наличии тестов безопасности прогнать их отдельно:

```text
pytest tests/test_security.py tests/test_roles.py -q
```

## Отчёт

```text
SECURITY REVIEW
===============
Import:   PASS/FAIL
Tests:    PASS/FAIL
Scan:     N findings
Overall:  READY / NOT READY

Findings:
1. file:line — риск
```

Находки заносить в `docs/ai/GOTCHAS.md`. Повторяющиеся ошибки — в `.gigacode/rules/security.md`.
