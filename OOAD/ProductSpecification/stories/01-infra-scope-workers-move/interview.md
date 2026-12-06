# История 01 — Инфра: scope, IoC, WorkerPool, Move

## Scope
**Внутри:** GameScope, Register/RegisterOwned, ScopedCommand, WorkerPool/Worker, AutoRegistrar+.txt, Vector, MoveCommand, Commands.Move.
**Вне:** Game/Scheduler/квант/Endpoint (02); Angle/Start/Stop (03); auth/shoot/collision.

## Sources
- materials/notes/LR2_PR1_infrastructure.md (канон)
- Praktika, CODE_STYLE, progress.md «Карта ЛР 2 (PR 1)»
- issue 2.4–2.6 в repos_overview

## Decisions
DECISION: канон критериев — карта PR 1 в progress.md + LR2_PR1; эта папка — ретроспективная спека.
DECISION: адаптеры только .txt + AutoRegistrar; тонкий RegisterIoCDependencyMoveCommand = алиас Commands.Move.
DECISION: Singleton запрещён.

## Open
- Перенос во внешний репо / net7 CI — когда появятся артефакты курса.
