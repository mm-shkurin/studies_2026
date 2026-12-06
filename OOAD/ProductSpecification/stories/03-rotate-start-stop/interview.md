# История 03 — Корабль поворачивается; долгая операция стартует и стопается

## Scope

**Внутри (Goals):**
- `Angle` + Cos/Sin без явного cast.
- `RotateCommand` + `IRotatingObject` + IoC (AutoRegistrar + `.txt`, тонкий алиас `Commands.Rotate`).
- Долгая операция: `StartCommand` (тело + `Send` себя) и `StopCommand` (`Inject(Empty)`).
- Deliverables: `ICommandInjectable` / `CommandInjectableCommand` + `Actions.Start` / `Actions.Stop`.

**Prerequisite (уже есть):** PR 1 AutoRegistrar/Move; PR 2 Empty + Macro + Send.

**Non-Goals:** Soft/Hard пула; auth/shoot/repo/collision; топливо шторминга; MacroMoveRotate; Specs/JSON-rules; UI-мокап как AC.

## Sources (порядок доверия)

1. Issue 2.7 Angle — `repos_overview.md`
2. Praktika — `IRotatingObject`, генерация
3. `CODE_STYLE.md`
4. brndmgd lab2/08…19 — ориентир поведения (не имён `IRotatable`)
5. Шторминг D — якорь

## Decisions

DECISION: `IRotatingObject` — `Orientation` get/set, `AngularSpeed` get, тип `Angle`. Не `IRotatable`.

DECISION: `Angle` — **класс**; `Denominator` static = 8; нормализация числителя в `[0,8)`; implicit `double` = `2π * n / 8`.

DECISION: `RegisterIoCDependencyRotateCommand` — **тонкий алиас** `Commands.Rotate` → FQN AutoRegistrar (как Move / ADR-0004). Fat-register с ручным `Adapters.IRotatable` — запрещён.

DECISION: два уровня проверок Start/Stop:
- **(A) IoC-контракт brndmgd:** `Actions.Start(order)` с ключами `target`, `command`, `receiver` (lowercase); `longOperation = Resolve(command, target)`; возвращает `StartCommand(longOperation, receiver)`.
- **(B) E2E стопаемой операции:** один экземпляр `CommandInjectableCommand`; в него `Inject` доменной команды; в `StartCommand` передаётся **этот** injectable как `longOperation`; `Actions.Stop(order)` с ключом **`Injectable`** (PascalCase, как brndmgd Stop) и **тем же** reference.

DECISION: `StartCommand.Execute` собирает Macro+Send через **`Ioc.Resolve("Commands.Macro", …)` и `Ioc.Resolve("Commands.Send", this, receiver)`** — без `new` в Execute (CODE_STYLE). Отклонение brndmgd `new` внутри Execute — сознательно.

DECISION: `StopCommand` берёт Empty через **`Ioc.Resolve<ICommand>("Commands.Empty")`**, не `new EmptyCommand()`.

DECISION: `CommandInjectableCommand` до первого `Inject`: **`ThrowIfNull` / InvalidOperation на Execute** (как brndmgd), не тихий Empty.

DECISION: отклонена схема «Start = один Send(injectable) без петли StartCommand».

## Create / Modify

**Create** (`OOAD/solution/lab2/`):
- `Game/Models/Angle.cs`
- `Game/Interfaces/IRotatingObject.cs`
- `Game/Interfaces/ICommandInjectable.cs`
- `Game/Commands/RotateCommand.cs`, `StartCommand.cs`, `StopCommand.cs`, `CommandInjectableCommand.cs`
- `Game/IoC/RegisterIoCDependencyRotateCommand.cs`
- `Game/IoC/RegisterIoCDependencyActionsStart.cs`
- `Game/IoC/RegisterIoCDependencyActionsStop.cs`
- `Game/IoC/RegisterIoCDependencyCommandInjectableCommand.cs`
- тесты: Angle, Rotate (+ IoC), Start, Stop, CommandInjectable (+ IoC), Actions Start/Stop IoC smoke

**Modify:** не трогать Empty/Macro/Send (PR 2); `.txt` шаблоны переиспользовать.

## Open

- Если защита потребует `IRotatable` — сверка с Praktika; в коде канон `IRotatingObject`.
- `MacroMoveRotate` — по запросу, не MUST.
