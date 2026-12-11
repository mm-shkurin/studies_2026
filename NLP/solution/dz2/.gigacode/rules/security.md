# Безопасность

Инварианты (always-on). Перед сдачей auth/XSS/export — skill `security-review`.

- Пароли только хеш argon2/bcrypt; plaintext — лишь на входе и bootstrap admin из env
- HTML из Markdown — через `nh3`; сырой пользовательский HTML не отдавать
- SQL только ORM / параметризованный; склейка строк SQL запрещена
- Секреты только из env / `.env` (`.env` не коммитить)
- Роли: `admin` — всё + экспорт; `editor` — CRUD страниц; `reader` — только тег `public`
- Экспорт `.md` — только `admin`
