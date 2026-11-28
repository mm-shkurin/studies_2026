# ADR-0002: Генерация адаптеров и фабрик через AutoRegistrar + .txt

## Status
Accepted

## Context
По Praktika адаптеры интерфейсов (`IMovingObject` и др.) и фабрики `*Command` нельзя писать руками: алгоритм генерации по FQN, ключи `Adapters.*` / `Commands.*`, доступ к свойствам через `Properties.*`. Ручной адаптер или `new MovingObjectAdapter(...)` — выход за курс.

## Decision
- Шаблоны `Templates/*.txt` (adapter_with_factory, command_factory, property get/getset).
- `AutoRegistrar.RegisterAll(assembly)` компилирует шаблоны Roslyn’ом в делегаты, кэширует только фабрики (не результаты Resolve), вызывает Create через делегат без `MethodInfo.Invoke`.
- Доменные типы (`MoveCommand`, `IMovingObject`) пишутся руками; адаптер и FQN-фабрика — только генерация.

## Alternatives Considered
- **Ручные адаптеры** — запрещены ТЗ / Praktika.
- **Source Generators (compile-time)** — мощнее, но в материалах курса — runtime `.txt` + компиляция.
- **Кэш результатов Resolve** — запрещён ТЗ PR 1.

## Consequences
- Positive: соответствие Praktika; один путь регистрации для всех `*Command` с ctor(interface).
- Negative: зависимость от Roslyn; ошибки шаблонов проявляются в runtime.
- Risks: смена TFM/Common может сломать ссылки при emit.

## Revisit When
- Добавятся новые команды с несколькими параметрами ctor или без интерфейса.
- Курс перейдёт на compile-time генераторы.
