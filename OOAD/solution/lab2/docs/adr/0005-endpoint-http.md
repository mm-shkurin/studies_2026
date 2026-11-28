# ADR-0005: Endpoint HTTP → ICommand

## Status
Accepted

## Context
Praktika: Endpoint принимает внешнее сообщение и превращает его в объект/команду; маршрут по hash-ключу / game-id; лишние id в команду не тащить. Официального контракта путей/тела нет — решение 28.11: HTTP Minimal API + ADR сами.

## Decision
- Один путь: `POST /commands`.
- Заголовок `X-Game-Id` — ключ consistent hashing / каталога (чувствительный маршрут; в тело команды game-id не дублируем, кроме `create`, где id в JSON-спеке игры).
- Тело JSON: `{ "type": "<имя>", ... }` → сразу конкретный `ICommand` (`create` → `CreateGameCommand`, `empty` → `EmptyCommand`, `soft-stop` / `hard-stop`).
- После построения команды — `Receive` на Worker, выбранный по каталогу (hash при CreateGame).
- Игра / домен не ссылаются на ASP.NET.

## Alternatives Considered
- **gRPC / raw TCP** — нет в материалах; HTTP проще для smoke-теста.
- **Несколько REST-ресурсов** (`/games`, `/stop`) — раздувает поверхность; один path проще для «сразу ICommand».
- **game-id только в body** — смешивает маршрут и полезную нагрузку; header явнее для hashing.

## Consequences
- Positive: один контракт; легко WebApplicationFactory smoke; ADR фиксирует «сами».
- Negative: ASP.NET — вне курса (помечено в Карте); `type` — дискриминатор (узкий switch на границе транспорта, не в домене игры).
- Risks: разрастание `type` — позже заменить на IoC-стратегию по ключу.

## Revisit When
- Появится канон преподавателя по путям/заголовкам; auth (ЛР 3).
