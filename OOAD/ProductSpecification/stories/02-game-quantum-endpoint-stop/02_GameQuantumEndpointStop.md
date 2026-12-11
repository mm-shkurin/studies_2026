# Сервер: Game, квант, hashing, Soft/Hard, Endpoint

## Brief Description
Игры живут на Worker’ах: квант исполнения, планировщик, хеш-маршрутизация, создание/миграция игр, Soft/Hard останов пула и HTTP-вход команд.

## Flow
1. CreateGame из JSON → hash → каталог + маркер на Worker.
2. Endpoint принимает заказ → ICommand в очередь игры.
3. Scheduler выбирает игру; BeginGameQuantum добивает команды в бюджете тиков.
4. Macro / Send для композиции и доставки.
5. SoftStop: закрыть приём → MigrateGame всех → Complete/Join.
6. HardStop: Clear + HardKill без migrate.

## Acceptance Criteria
- Чеклист «Карта PR 2» в progress.md (MUST) — код реализован 28.11.
- Очередь игры: 1 writer Receive / 1 reader TryTake.
- Consistent hashing: стабильный WorkerIndex по game-id.
- Endpoint smoke по ADR-0005.
- SoftStop/HardStop/CreateGame/Migrate + Macro/Send — тесты зелёные на момент реализации.
- Перед статусом «готова»: /check-lab OOAD 2+ solution; line coverage > 90%.

## Validation Rules
| Field / State | Rule |
|---|---|
| SoftStop | migrate + Complete, без HardKill |
| HardStop | потеря данных пула |
| SoftStop destination | Worker↔Worker одного процесса |
| Start/Stop объекта | вне (история 03) |

## Runtime States
- Игра на Worker; квант идёт / green-flag красный; пул принимает / SoftStop / HardKill.

## Core Requirements
- Детали и файлы — solution/lab2/ + progress «Карта PR 2» + ADR в solution/lab2/docs/adr/.
