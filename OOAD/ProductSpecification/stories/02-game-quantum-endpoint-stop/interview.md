# История 02 — Сервер: Game, квант, hashing, Soft/Hard, Endpoint

## Scope
**Внутри:** GameInstance, очередь игры, BeginGameQuantum, Scheduler, green-flag, consistent hash, CreateGame, MigrateGame, SoftStop, HardStop, Endpoint HTTP, Macro, Send.
**Вне:** Angle/Start/Stop (03); auth/shoot/repo/collision; SoftStop на другой процесс.

## Sources
- Граница PR 1 + Praktika «Архитектура сервера»
- progress.md «Карта PR 2» (канон решений 28.11)
- CODE_STYLE; ADR-0005 Endpoint

## Decisions
DECISION: канон — карта PR 2 в progress.md; эта папка — ретроспективная спека.
DECISION: SoftStop = migrate всех игр Worker↔Worker + Complete; HardStop = HardKill пула.
DECISION: Endpoint POST /commands + X-Game-Id (ADR-0005), не WebSocket.

## Open
- /check-lab OOAD 2+ solution ещё не гоняли; coverlet перед внешней сдачей.
