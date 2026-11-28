# ADR-0004: Алиас Commands.Move через тонкую Register-команду

## Status
Accepted

## Context
Issue 2.6 / Praktika: после регистрации FQN-фабрики Move нужен ключ `Commands.Move` для прикладного Resolve. AutoRegistrar уже регистрирует `Commands.<FQN_underscored>`. Дублировать генерацию адаптера в Register-команде нельзя.

## Decision
`RegisterIoCDependencyMoveCommand` — тонкая `ICommand`: в `Execute` только ставит алиас  
`Commands.Move` → фабрика под ключом AutoRegistrar.  
`AutoRegistrar.RegisterAll` вызывается снаружи при подготовке активного scope (до Execute).

## Alternatives Considered
- **RegisterAll внутри Execute Register-команды** — смешивает инфраструктуру и алиас; сложнее тестировать порядок.
- **Только алиас без FQN** — ломает канон Praktika (оба ключа должны жить).
- **Ручной `new MovingObjectAdapter` в фабрике алиаса** — запрещено.

## Consequences
- Positive: один источник правды (AutoRegistrar); тест 2.6 бьёт в `Commands.Move`.
- Negative: порядок вызовов критичен (RegisterAll → Execute алиаса).
- Risks: смена FQN типа MoveCommand потребует обновить только AutoRegistrar-ключ, алиас останется стабильным.

## Revisit When
- Появятся другие канонические алиасы (`Commands.Rotate` и т.п.).
