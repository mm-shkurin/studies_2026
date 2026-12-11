# Грабли

## Docker Desktop не запущен

- Симптом: `docker compose up` → `open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified`.
- Решение: запустить Docker Desktop, дождаться engine, повторить из `infra/`: `docker compose up --build`. Пока — локально `uvicorn` + `npm run dev`.

## Порты 8000 / 8080 заняты другими стеками

- Симптом: `Bind for 127.0.0.1:8000 failed: port is already allocated` (часто delikat).
- Решение: в `infra/.env` задать свободные `BACKEND_HOST_PORT` / `GATEWAY_HOST_PORT` и обновить `CORS_ORIGINS` (на этой машине: 8020 / 8088).

## security-review: ложные/ожидаемые hits

- `secret_key` дефолт в `config.py` — только для локалки; в Compose задавать через env.
- `dangerouslySetInnerHTML` в React — допустим только для `body_html` после `nh3` на сервере.

## SQLite `:memory:` без StaticPool

- Симптом: логин в тестах → `invalid credentials`, хотя bootstrap вызывался.
- Решение: для `sqlite+aiosqlite:///:memory:` использовать `StaticPool`, иначе каждый checkout — пустая БД.

## Cookie после login в httpx AsyncClient

- Симптом: «анонимный» POST после login reader даёт 403, не 401.
- Решение: `client.cookies.clear()` перед запросом без сессии.

## Известные ловушки следующих спринтов

См. `.memory-bank/tech-details/known-traps.md` (XSS/nh3, reader+public, SQLite path в volume).
