# ADR-0006: Login HTTP → opaque token

## Status
Accepted

## Context
Спека 04 / карта ЛР 3: вход с credentials, успех → «авторизован» + opaque token; отказ → нет токена. Канона path/body от преподавателя нет — минимальный контракт при реализации. Не путать с `IAuthorizer` (права в матче). HTTP за Facade.

## Decision
- Путь: `POST /login`.
- Тело JSON: `{ "userId": "...", "secret": "..." }`.
- Успех: `200` + `{ "token": "<opaque>" }` (Guid N, без TTL/JWT claims).
- Отказ: `401`, тела с токеном нет.
- Повторный вход с неверными данными не сбрасывает уже выданную сессию.
- Домен: `LoginCommand` / `IUserDirectory` / `LoginSession` / `ITokenIssuer`; ASP.NET только в `LoginEndpoint` + `AspNetHttpFacade`.

## Alternatives Considered
- Токен в заголовке Set-Cookie — лишняя поверхность без канона.
- Объединить с `POST /commands` — смешивает routing game-id и auth.

## Consequences
- Positive: минимальный контракт; отделён от Authorizer матча.
- Negative: path/body — наше решение до текста преподавателя.
- Risks: смена канона → правка ADR и endpoint.

## Revisit When
- Появится бланк преподавателя по login API.
