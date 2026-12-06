# Корабль поворачивается; долгая операция стартует и стопается

## Brief Description

Объект меняет ориентацию через `RotateCommand` и `Angle`; долгая операция — `Actions.Start` (тело + повторный `Send` `StartCommand`) и `Actions.Stop` (`Inject` → `EmptyCommand`).

## Flow

1. IoC: AutoRegistrar + тонкий алиас Rotate; зарегистрировать `Commands.CommandInjectable`, `Actions.Start`, `Actions.Stop` (Empty/Macro/Send уже из PR 2).
2. `Angle`: класс, `Denominator = 8`, нормализация числителя; Cos/Sin через implicit `double` (`2π·n/8`).
3. `Commands.Rotate` → `RotateCommand`: `Orientation += AngularSpeed` (адаптер из `.txt`).
4. Уровень A: `Actions.Start`(`target`,`command`,`receiver`) → `Resolve(command,target)` → `StartCommand` → Execute тела + `Receive` того же Start на `receiver`.
5. Уровень B (стоп): один `CommandInjectableCommand`; `Inject(domain)`; `StartCommand(injectable, receiver)` в цикле; `Actions.Stop`(`Injectable` → тот же reference) → `Inject(Empty)`.
6. После Stop `Execute` injectable не гоняет прежнее доменное тело.

## Acceptance Criteria

- `Angle` — класс; `Angle(5)+Angle(7)` → равен `Angle(4)` при знаменателе 8.
- `Angle(-5)` нормализуется к `Angle(3)` (знаменатель 8).
- `Angle(15)` Equals/`==` `Angle(23)`; `Angle(1)` != `Angle(2)`; равные — один hash; неравные — разный hash.
- `Math.Cos`/`Math.Sin(angle)` без явного cast; `Angle(0)`: |cos−1|<1e-9, |sin|<1e-9.
- Unit: после Rotate `Orientation` увеличивается на `AngularSpeed` (пример: 1+1→2 при Denominator 8).
- После RegisterAll + `RegisterIoCDependencyRotateCommand`: `Resolve("Commands.Rotate", obj)` меняет Orientation; исходников адаптера `IRotatingObject` в репо нет.
- `RegisterIoCDependencyRotateCommand` — только алиас на FQN (как Move), без ручного `new` адаптера.
- IoC smoke: после регистраций Resolve `Actions.Start` / `Actions.Stop` / `Commands.CommandInjectable` без throw.
- Уровень A: `Actions.Start` с командой (например `Commands.Move` или мок): один Execute тела + один `Receive` того же `StartCommand`.
- Уровень B: `Resolve("Actions.Stop", order)` с ключом `Injectable` (тот же reference) → один `Inject(Empty)`; повторный Execute injectable без прежнего доменного тела.
- `CommandInjectableCommand.Execute` до `Inject` бросает (InvalidOperation / аналог).
- `dotnet test` зелёный; `CODE_STYLE.md` в домене (инфра-исключения PR 1–2 сохраняются).

## Validation Rules

| Field / State | Rule |
|---------------|------|
| Angle | class; static Denominator=8; numerator ∈ [0,8); implicit double = 2π·n/8 |
| Actions.Start order | ключи `target`, `command`, `receiver` (lowercase) |
| Actions.Stop order | ключ `Injectable` (PascalCase) → `ICommandInjectable` |
| Start.Execute | Macro+Send через `Ioc.Resolve` (`Commands.Macro`, `Commands.Send`), не `new` |
| Stop.Empty | `Ioc.Resolve("Commands.Empty")` |
| Start ↔ Stop (B) | один reference injectable |
| Stop vs Soft/Hard | `Actions.Stop` ≠ SoftStop/HardStop пула |

## Runtime States

- Orientation/AngularSpeed до и после Rotate.
- Долгая операция активна (Start снова в очереди) / остановлена (injectable = Empty).
- IoC: `Commands.Rotate`, `Actions.Start`, `Actions.Stop`, `Commands.CommandInjectable`.

## Core Requirements

- `IRotatingObject` { Orientation get/set, AngularSpeed get } — Praktika; файлы — `interview.md` § Create/Modify.
- `RotateCommand(IRotatingObject)`; адаптер/FQN — AutoRegistrar; алиас — тонкий Register*.
- `StartCommand(longOperation, receiver)`; петля Send себя; композиция Macro/Send через IoC.
- `StopCommand` / фабрика `Actions.Stop`: из order взять `Injectable`, `Inject(Resolve("Commands.Empty"))`.
- `ICommandInjectable` / `CommandInjectableCommand` / `RegisterIoCDependencyCommandInjectableCommand`.
- Вне scope: auth, shoot, collision, Soft/Hard пула, топливо, MacroMoveRotate, JSON-rules.
