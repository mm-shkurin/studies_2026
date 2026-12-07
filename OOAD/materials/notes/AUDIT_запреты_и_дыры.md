# Аудит: запреты преподавателя и слабые места

Дата: 2026-12-07 (правка P0/P1 в том же дне).  
Код: `OOAD/solution/lab2/`.  
Канон правил: `CODE_STYLE.md`, `LR2_PR1_infrastructure.md`, `Praktika.md`, `ПЗ_требования_преподавателя.md`, решения в `progress.md` (07.12).

**Не бланк ЛР.** Это список того, что сейчас слабо или нарушает зафиксированные ограничения — чтобы чинить / не тащить дальше в ЛР 3.

Легенда приоритета:
- **P0** — явное нарушение жёсткого правила стиля/запрета (чинить до следующего PR / защиты)
- **P1** — против Praktika / луковицы / Facade (решение 07.12)
- **P2** — долг с пар (ПЗ), не блокер веток lab3
- **OK** — проверено, нарушения нет (для спокойствия)
- **FIXED** — было в аудите, закрыто правкой кода

---

## OK — запреты, которых у нас нет

| Правило | Статус |
|---|---|
| Singleton (GoF / один на scope) | Нет `RegisterSingleton` / `GetInstance`. Статики в `RuntimeCompiler`/`TemplateLoader` — кэш фабрик компиляции (разрешено). |
| Компоновщик (Composite) | Нет дерева Component/Leaf. `MacroCommand` ≠ Composite — ок. |
| Ручные `*Adapter.cs` в репо | Адаптеры из `.txt` + AutoRegistrar. |
| `IMovable` | Не используется; канон `IMovingObject`. |

---

## FIXED — было P0 (жёсткий стиль)

### 1. `Vector.Add` — LINQ + `ThrowIf*`

- Файл: `Game/Models/Vector.cs`
- Было: `for` + `if` в домене
- Стало: `Zip` для сложения; стражи `ThrowIfNull` / `ThrowIfZero` / `ThrowIfNotEqual`; `==` через `Equals`

### 2. `new` внутри `Execute` команд

| Файл | Было | Стало |
|---|---|---|
| `SoftStopCommand` | `new Migrate` / `new Macro` | Resolve `Commands.Migrate` / `Commands.Macro` в scope сервера |
| `CreateGameCommand` | `new GameInstance` / `SchedulerState` / `Empty` | зависимости из стратегии `RegisterIoCDependencyCreateGame` |
| `MigrateGameCommand` | `new EmptyCommand` | `emptyMarker` из `RegisterIoCDependencyMigrateGame` |
| `BeginGameQuantumCommand` | `new SetScheduler*` / `Scoped` / Advance | инлайн StartDate + `using Scope.Activate`; шаги — вложенные команды кванта |
| `GameScheduler` | тернарный `?:` + `new` | LINQ `DefaultIfEmpty(Empty)` / `Select(BeginQuantum)` |

Регистрация пакета: `RegisterIoCDependencyServerCommands` + `GameServer.EnsureServerCommandsRegistered` / `Start`.

### 3. `if` в командах

| Файл | Стало |
|---|---|
| `BeginGameQuantumCommand` | green-flag → `IGreenFlagPolicy.WhenPeeked(admit, deny)`; handler → `TraceExceptionHandler` (Null Object), без `if (handler is not null)` |
| `CommandInjectableCommand` | страж `?? throw` вместо `if (_inner is null)` |

`while` кванта — оставлен (цикл актора, исключение CODE_STYLE).

### 4. `Angle`

- `Normalize` — двойной mod без ветвления; `Equals` / `==` без `if` (`is` + `Equals`)

---

## FIXED — было P1 (Facade / луковица)

| Дыра | Стало |
|---|---|
| ASP.NET в Endpoint | `AspNetHttpFacade` — тонкая оболочка над Minimal API |
| JSON в Models | `JsonSerializationFacade`; `GameSpec` / `GameSnapshot` — чистые DTO; `WorkerOptions.FromJson` делегирует фасаду |
| switch type→команда | карта `Endpoint.Commands.*` в IoC; `Dispatch` без `switch` (наборы Type + LINQ) |

**Не дыра:** порты `IMovingObject` / `IRotatingObject` + `.txt`-адаптеры. Worker/Channels в Infrastructure — ок.

Остаточный долг P1 (низкий): `BuildCreateJson` / разбор `type` на границе HTTP ещё с `?:` (транспорт, не домен); оркестрация SoftStop/Create знает `GameServer` — ожидаемо для инфра-команд.

---

## P2 — требования с пар (ПЗ), ещё не в коде

Источник: `ПЗ_требования_преподавателя.md`.

| Ожидание пары | Сейчас | Комментарий |
|---|---|---|
| Duplex endpoint (WebSocket / аналог) | Только HTTP `POST /commands` | Долг сервера; не блокер lab3 repo/auth/shoot |
| Состояние поля → агенту | Нет исходящего push снимка мира | Клиент/read-model — позже |
| Сообщения с номером шага, ignore устаревших | Нет | ПЗ 3 |
| Синтетический тест «сообщений в единицу времени» | Нет | ПЗ 3 |
| Файл решений + roadmap во внешнем репо | В Studies есть `log`/`progress`; во внешнем курсе — уточнить | ПЗ 3 мета |

Числа вроде «50 ms» / «10 тиков» — примеры, не SLA.

---

## Явно не тащить в ЛР 3 (запреты / вне scope)

- Singleton, Composite / дерево Authorizer как GoF Компоновщик
- `IMovable`, peer `Ammo:5` / 2PC как закон
- Чужие Clean-папки `Domain/Application/Infrastructure` вместо IoC+Command
- Копирование Game/квант из `lab3/05` (PR 2 сдан)
- Логин/токен (04) — пока ASK; в ПЗ нет

---

## Порядок починки (статус)

1. ~~**P0** `Vector.Add` → LINQ~~ **FIXED**
2. ~~**P0** SoftStop / Empty / Macro через IoC Resolve~~ **FIXED**
3. ~~**P0** green-flag / errorHandler без `if`~~ **FIXED**
4. ~~**P1** Facade над Endpoint + JSON-mapper~~ **FIXED**
5. **P2** duplex / step-id — отдельная история сервера, не смешивать с repo/shoot  

Проверка: `dotnet test OOAD/solution/lab2/Lab2.sln` — **101/101 OK** (2026-12-07).
