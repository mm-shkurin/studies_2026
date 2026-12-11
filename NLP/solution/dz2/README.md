# MiniWiki (пересборка ДЗ)

Новая папка решения. Архив первой попытки: `../dz/`.

## Быстрый ориентир

Читать сначала: [`CLAUDE.md`](CLAUDE.md) → [`docs/ai/PROGRESS.md`](docs/ai/PROGRESS.md) → [`.memory-bank/index.md`](.memory-bank/index.md).

## Запуск

```bash
# тесты API
cd backend && pytest -q

# одна команда (Docker Desktop должен быть запущен)
cd infra
cp .env.example .env   # один раз
docker compose up --build
```

UI: http://127.0.0.1:8088 (см. `GATEWAY_HOST_PORT` в `infra/.env`) · health: `/health` · backend: `:8020`

Локальная разработка без Compose:

```bash
# терминал 1
cd backend && set PYTHONPATH=. && uvicorn app.main:app --reload --port 8000

# терминал 2
cd frontend && npm install && npm run dev
```

Учётки по умолчанию: `admin`/`admin` (env), демо `editor`/`editor`, `reader`/`reader`. Reader видит только страницы с тегом `public`.

## Структура

| Каталог | Назначение |
| --- | --- |
| `backend/` | async FastAPI, три слоя api → services → models |
| `frontend/` | React + Vite |
| `infra/` | Docker Compose, Dockerfiles, nginx gateway |
| `docs/ai/` | память сессий |
| `.gigacode/` | Rules / Skills |
| `.memory-bank/` | энциклопедия |

## Skills

Микс — `.gigacode/guidelines/skill-layers.md`. Рабочий контур: `delivery-loop`.

## Дальше

Отчёт `report.md` / `report.docx`. Compose поднят (порты 8020/8088).
