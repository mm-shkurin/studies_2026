# Инфра: scope, IoC, WorkerPool, Move

## Brief Description
Инфраструктура игрового сервера: дочерние scope, регистрация IoC, пул Worker’ов и команда движения через сгенерированный адаптер.

## Flow
1. Init scopes + GameScope / Activate / ScopedCommand.
2. Register / RegisterOwned по контракту PR 1.
3. AutoRegistrar.RegisterAll + .txt → адаптер IMovingObject и FQN-фабрика Move.
4. Тонкий алиас Commands.Move.
5. WorkerPool.Start / TrySend / Complete / Dispose; ошибки → handler.
6. Vector + MoveCommand: Location += Velocity.

## Acceptance Criteria
- Критерии «Карта ЛР 2 (PR 1)» / LR2_PR1 — все met (см. progress.md; check-lab solution → сдавать).
- Resolve("Commands.Move", obj) после RegisterAll + алиаса двигает объект.
- Адаптера IMovingObject нет исходником в репо.
- WorkerPool: WorkerCount потоков; TrySend non-blocking; Complete/Dispose/Join по PR 1.
- dotnet test Lab2.sln зелёный (на момент сдачи PR 1).

## Validation Rules
| Field / State | Rule |
|---|---|
| Scope Activate | using, LIFO, не между потоками |
| Register | каждый Resolve — новый; владелец — вызывающий |
| Singleton | запрещён |
| Worker session | одна сессия ≠ разным Worker (планирование — история 02) |

## Runtime States
- Scope активен / закрыт; Worker принимает / Complete; команда Move исполнена.

## Core Requirements
- Common App.Ioc / ICommand / Scopes; ICommandReceiver в solution.
- Файлы и детали — solution/lab2/ + карта PR 1 в progress.md.
