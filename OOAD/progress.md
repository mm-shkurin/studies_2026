# Прогресс — Объектно-ориентированный анализ и проектирование

Обновлено: 2026-12-06 15:05

## Работы

| № | Работа | Статус | Срок | Баллы | Файлы решения |
|---|---|---|---|---|---|
| 2 | PR 1: инфраструктура (GameScope, Register/RegisterOwned, WorkerPool, gen из .txt) + Vector/Move | готова | | | `solution/lab2/` |
| 2+ | PR 2: Game, Scheduler, квант, Endpoint, Soft/Hard, hashing | в работе | | | `solution/lab2/` (продолжение); код есть, нет `/check-lab … solution` |
| 2++ | PR 3: Angle, Rotate, Start/Stop (долгая операция) | в работе | | | код в `solution/lab2/`; спека `ProductSpecification/stories/03-rotate-start-stop/`; нет `/check-lab … solution` |
| 3 | Игра, авторизация, стрельба | заблокирована (нет текста задания) | | | backlog 04, 07, 08 в `ProductSpecification/stories.md` |
| 4 | Коллизии (ориентир) | — | | | backlog 09 |

## Текущий фокус

PR 3: Angle / Rotate / Start–Stop реализованы в `solution/lab2/` (`dotnet test` 101 OK). Статус `готова` — только после `/check-lab OOAD 2++ solution` (или как зовётся карта PR 3). Спека 07 уплотнена; 04–06/08–11 — драфты.

## Следующий шаг

`/check-lab` по PR 3 (или PR 2+). Либо ревизия спек 08/04. Коммит PR 3 — по просьбе.

## Решения

- **Клиент / визуал (06.12, зафиксировано «±»):** цель продукта — игра: C# сервер + клиент, которым можно потыкать. Web UI (меню A–C шторминга) + поле матча **почти fullscreen**. Вид **сверху** (top-down). Стиль — **pixel art «Terraria-like»** (не тайл-копалка). Спрайты: `ProductSpecification/ui/mockups/assets/ship-lime.png` (игрок), `ship-rust.png` (враг). Управление клавишами (WASD/стрелки, Space, R, Esc); подсказка в углу. Мокап-канон UX: `ProductSpecification/ui/mockups/index.html`. Клиент **не** критерий сдачи ЛР; сервер по-прежнему сдаётся PR/тестами. Read-model / снимок мира для клиента — позже (сейчас Endpoint в основном `POST /commands`).
- **PR 2 scope (ответы 28.11 + закрытие #3 агентом):** MUST = Praktika + граница PR 1. Игровые: Macro+Send. Инфра: SoftStop, HardStop, BeginGameQuantum, Empty, **CreateGame**. Квант = добить Execute. HTTP→ICommand + ADR сами. Hashing = реализация. Права/auth → ЛР 3. Start/Stop/Angle → PR 3.
- **SoftStop (чистота + Praktika):** два уровня, композиция: (1) **MigrateGame** — drain + **serialize (JSON)** + enqueue на Worker B того же процесса, без dual-home; (2) **SoftStopCommand** — закрыть внешний приём → migrate **всех** игр (Macro/LINQ над MigrateGame) → Complete/drain пула **без** HardKill. HardStop отдельно убивает пул с потерей. «Новый сервер» в конспекте ≈ другой Worker (не второй процесс).
- **HardStop (Praktika буквально):** **HardStopCommand** = остановить **весь** WorkerPool/процесс с потерей всех данных игр. Отдельного «убить одну игру» в PR 2 нет (это Stop → PR 3).
- **Create (без StartCommand):** инфра **CreateGameCommand** (или фабрика IoC): JSON → Game(scope+queue) → consistent hash → `TrySend`/`Send` на Worker. Критерий + тест обязательны.
- **Стиль кода (28.11):** без `for`/`foreach`/`while` в домене → LINQ; без `if`/`switch`/`?:` в логике → команды / полиморфизм / IoC; стражи `ThrowIf*` допустимы. Канон: `materials/notes/CODE_STYLE.md`. Паттерны: Command, Adapter(ген.), IoC/Strategy, Scope, MacroCommand; сервер — Actor, Endpoint, квант; Builder/Prototype/Bridge/Facade — по задаче. Singleton запрещён. Качество — дух sprint-check (SRP, короткие Execute, тесты), без чужого Clean Architecture.
- **Где код:** `OOAD/solution/` в Studies_2026; во внешний репо курса — только когда написан, прогнан и чист.
- **Свои репо курса:** mm-shkurin/* и brndmgd/OOAnD — можно использовать и делать на их основе.
- **TFM / Common (временно):** проекты **net10.0** (на машине только runtime 10.x) + Common DLL **net8**. Пользователь разрешил временно не net7; net10 вместо net8-TFM — чтобы `dotnet test` запускался локально. При переносе — подстроить под CI курса (7.0.x + net7 Common, когда появятся).
- **ICommandReceiver:** объявить в solution; в Common нет.
- **Демо AutoRegistrar:** Vector + MoveCommand + RegisterIoCDependencyMove (2.4–2.6).
- **Канон регистрации Move (выбор агента под ТЗ PR 1 + issue 2.6):**
  1. Класс `MoveCommand` и интерфейс `IMovingObject` — пишем руками (домен, не адаптер).
  2. Адаптер `IMovingObject` и фабрика команды по алгоритму Praktika — **только** AutoRegistrar + `.txt` (не руками, не ИИ).
  3. `RegisterIoCDependencyMoveCommand` — **тонкая** `ICommand`: `Execute` **только** ставит алиас `Commands.Move` → фабрика под `Commands.<FQN_underscored>`. `AutoRegistrar.RegisterAll` вызывается **снаружи** при подготовке scope (до Execute). Ручной адаптер и `new MovingObjectAdapter(...)` **запрещены**.
- **Ключи:** оба — FQN по Praktika **и** алиас `Commands.Move`; тесты 2.6 бьют в `Commands.Move`.
- **Интерфейс:** `IMovingObject` (Praktika). Добавка: `Vector Location { get; set; }`, `Vector Velocity { get; }`; адаптер через `Properties.Location` / `Properties.Location.Set` / `Properties.Velocity`. `IMovable` не использовать.
- **`.txt`-шаблоны:** реконструкция по Praktika.
- **CI / coverage:** локально line **100%** / branch 95.1% (50 тестов); ADR в `solution/lab2/docs/adr/`.
- **ADR:** 0001 GameScope, 0002 AutoRegistrar+.txt, 0003 WorkerPool/Channels, 0004 Commands.Move alias.
- **Event storming:** для PR 1 не блокер; для PR 2 — опора на акторов/игры, не чек-лист всего матча.
- **Вне scope PR 1 (закрыто):** Game / Scheduler / квант / Endpoint → теперь scope **PR 2**.
- **Вне scope PR 2:** auth/права/Authorizer, repository, torpedo, shoot, collision (ЛР 3–4); Start/Stop/Angle → PR 3 (Empty — в PR 2 как инфра).
- **Endpoint транспорт (28.11):** HTTP / Minimal API + ADR контракта сами (path/body/headers).
- **SoftStop destination (28.11 #2):** Worker↔Worker одного процесса.
- **SoftStop/HardStop мощность + Create (28.11, агент):** см. решения выше (SoftStop пул = Macro migrate всех; HardStop = весь пул; CreateGame из JSON+hash).
- **Game/квант (28.11):** класс `GameInstance` (не `Game` — конфликт с namespace); очередь `Queue<ICommand>`; квант = дискретные тики `SchedulerState` (как brndmgd); цикл кванта — инфра актора; green-flag отдельно от PreferNext игр.
- **Hashing/Create/Stop/Endpoint (28.11):** `ConsistentHashRing` (SHA256 ring); `GameServer`+`GameCatalog`; Migrate = drain+JSON snapshot+смена индекса (команды по ссылке, тот же процесс); SoftStop → worker 0; Endpoint `POST /commands` + `X-Game-Id` (ADR-0005).

## Открытые вопросы

- **ЛР 3:** бланка задания всё ещё нет; появились транскрипты ПЗ_1…4 в `materials/pz/` + `notes/` (сырьё пар, не ТЗ). Нужен текст/скрин ЛР 3 или явное «карта по веткам + ПЗ».
- Нужно ли поднимать формулировки из ПЗ в `task.md` отдельными цитатами (после вычитки)?
- Когда появятся net7 Common — TFM net7.0.
- Сроки / баллы / методика рейтинга?

## Карта историй (ProductSpecification)

Источник: `ProductSpecification/stories.md`.  
Шаблоны: `ProductSpecification/templates/story-templates.md`.  
Спеки: 01–11 папки в `stories/` (06.12 пакетный драфт 04–11 — только ориентир).  
UI-мокап: `ProductSpecification/ui/mockups/index.html`.

## Карта ЛР 3

Не построена. `/start-lab OOAD 3` (2026-11-28): в материалах нет требований/критериев приёмки — только имена веток и файлов в `repos_overview.md` и блоки шторминга в SUBJECT_CONTEXT. По правилу 8 карту не выдумывать.

Известный ориентир (не ТЗ):
- ветки: `lab3/01_game_object_repository`, `02_authorization`, `03_torpedo`, `04_shoot_command`, `05_game_class` (+ `lab3/authorization`)
- типы (brndmgd): `IGameObjectRepository`, `IAuthorizer`/`TreeAuthorizer`, `Torpedo`/`ITorpedoFactory`, `ShootCommand`/`IShooter`, регистрации IoC
- Praktika: «права доступа содержатся в игре»; чувствительные данные — хэш-ключ
- шторминг: блок A (авторизация) + D п.3 (выстрел/ракета); лобби/рейтинг/реплей — вне ориентира ЛР 3
- пересечение с PR 2: `Game`/квант в `lab3/05` — для сервера приоритет у карты PR 2, не копировать lab3 целиком

Делает студент руками: неизвестно (нет текста).

Отчёт: неизвестно.

Проверка запуском: неизвестно (ожидаемо `dotnet test` в `solution/lab3/` или продолжение `lab2/` — уточнить).

Вне курса: неизвестно.

## Карта PR 2

Источники (порядок доверия для PR 2):
1. `materials/notes/LR2_PR1_infrastructure.md` — граница этапа: Game / Scheduler / квант / Endpoint; планирование игр; сессия ≠ разным Worker
2. `materials/notes/Praktika.md` — «Архитектура сервера»
3. `materials/notes/CODE_STYLE.md`, `SUBJECT_CONTEXT.md` §2, §5
4. `materials/INDEX.md` / ветки brndmgd — **ниже приоритетом**; INDEX относит Game+квант+Soft/Hard ещё и к «ЛР 3» рядом с auth/shoot — **не копировать lab3/05 целиком**
5. `repos_overview.md` — только ориентир имён, не ТЗ

**Конфликт INDEX vs LR2_PR1:** для серверного этапа побеждает LR2_PR1 + SUBJECT_CONTEXT §5. Soft/Hard в PR 2 по решению 28.11 — **в MUST**. Shoot/auth/repo — вне. Не копировать `lab3/05_game_class` целиком.

Отдельного канонического текста PR 2 **нет** (решение 28.11: опираемся на Praktika + границу PR 1).

### MUST (PR 2)

- [x] База PR 1: `WorkerPool`/`Worker`/`ICommandReceiver`, `GameScope`/`ScopedCommand`, IoC/AutoRegistrar — LR2_PR1
- [x] **Actor:** Worker/GameInstance квант как акторный цикл; Receive → очередь; Send — PR 2 шаг 1 — Praktika
- [x] **Game** = `GameInstance` (очередь + `GameScope`); «игра ничего не знает о данных» — Praktika
- [x] Очередь игры — `Queue<ICommand>` не concurrent; 1 writer (`Receive`) / 1 reader (`TryTake` в кванте) — Praktika
- [x] Очередь Worker — потокобезопасная (PR 1); число ≠ числу игр — Praktika
- [x] Scope переключается в `Execute` (`ScopedCommand`/`Activate` в BeginGameQuantum) — Praktika; PR 1
- [x] **Квант:** `BeginGameQuantumCommand` + `SchedulerState`; добить Execute; после бюджета новые не стартовать — Praktika + решение 28.11
- [x] **Scheduler:** `GameScheduler.PreferNext` round-robin среди игр с работой — Praktika
- [x] **Green-flag (отдельно):** `IGreenFlagPolicy` / `PredicateGreenFlagPolicy`; красный → не Take, квант стоп — Praktika
- [x] **Consistent hashing** `ConsistentHashRing` + `GameCatalog` (один WorkerIndex) — Praktika; решение 28.11
- [x] **Endpoint HTTP:** `POST /commands` → ICommand; `X-Game-Id`; ADR-0005 — Praktika; решение 28.11
- [x] **MigrateGame:** drain + JSON snapshot + смена WorkerIndex; без dual-home — Praktika; решение агента
- [x] **SoftStopCommand:** CloseExternalAccept → migrate на worker 0 → Complete/Join без HardKill — plan #4
- [x] **HardStopCommand:** Clear catalog + `WorkerPool.HardKill` — Praktika
- [x] JSON-конфиг: `WorkerOptions.FromJson` + `GameSpec` / `GameSnapshot` — Praktika
- [x] **CreateGameCommand** (инфра): JSON → GameInstance → hash → каталог + маркер на Worker — решение агента
- [x] **Игровые команды PR 2:** MacroCommand + SendCommand (+ IoC) — решение 28.11
- [x] **Инфра-ICommand PR 2:** SoftStop, HardStop, BeginGameQuantum, Empty, CreateGame, MigrateGame — 28.11
- [x] **Endpoint HTTP-контракт:** ADR-0005 — решение 28.11 #2
- [x] Стиль CODE_STYLE (квант/Worker — инфра-циклы; Endpoint switch на границе транспорта) — CODE_STYLE; LR2_PR1

### План PR 3 (2++, не сдаём в PR 2)

- StartCommand / StopCommand / Angle (2.7) и прочие lab2/08…19 **кроме** Macro+Send и инфра Soft/Hard/Quantum/Empty
- Расширение Actions.*; Authorizer / права — с ЛР 3

### Ориентир имён (не критерий)

BeginGameQuantumCommand, GameSchedulerQueue, GameSchedulerState, Soft/Hard stop команды, SendCommand, MacroCommand, RegisterIoCDependency* — brndmgd/repos_overview. Не acceptance.

### Вне scope PR 2

- repository, authorization / TreeAuthorizer / «права в игре», torpedo, ShootCommand, collision — **ЛР 3–4** (решение 28.11 #2)
- StartCommand / StopCommand / Angle — PR 3
- SoftStop на другой процесс/сервер — вне (в PR 2 только Worker↔Worker)
- лобби / рейтинг / реплей — шторминг
- копирование всего `lab3/05_game_class`
- t1+t2 Endpoint — не acceptance

### Критерии приёмки

- [x] Game (queue + scope): в кванте исполняет; Execute **добивается**; после кванта новые не стартуют — Praktika + решение 28.11
- [x] Очередь игры: контракт 1 writer / 1 reader (тест `QueueType` + Receive/TryTake) — Praktika
- [x] Scheduler: предпочтение/выбор игры + тест (round-robin; starvation — best-effort) — Praktika
- [x] Green-flag: политика допуска **команд** в квант + тест — Praktika
- [x] Consistent hashing: game-id → стабильный WorkerIndex — Praktika; решение 28.11
- [x] MigrateGame / SoftStop / HardStop + тесты — Praktika; plan #4
- [x] Endpoint: ADR-0005 + smoke TestServer — Praktika; решение 28.11 #2
- [x] JSON: WorkerOptions + GameSpec/GameSnapshot — Praktika
- [x] CreateGame: JSON → Game на Worker по hash + тест — решение агента
- [x] Macro + Send (+ IoC, тесты) — решения 28.11
- [x] Quantum + Empty(Null Object) + тесты — 28.11
- [x] инфра Soft/Hard/Create/Migrate — ICommand + тесты — решения 28.11
- [x] Actor: приём / квант / send / CreateGame — Praktika
- [ ] `dotnet test` зелёный; **line coverage > 90%** (branch best-effort) — прогнать coverlet перед сдачей
- [x] CODE_STYLE; нет auth/shoot/collision/Start/Stop/Angle в сдаче PR 2

Делает студент руками: нет.

Отчёт: нет

Проверка запуском: `dotnet test OOAD/solution/lab2/Lab2.sln` (net10.0 + Common net8). Endpoint — WebApplicationFactory smoke. Перед внешней сдачей желателен `/check-lab OOAD 2+ solution`.

## Карта PR 3 (история 03)

Источники: `ProductSpecification/stories/03-rotate-start-stop/` (канон); issue 2.7; Praktika; CODE_STYLE; brndmgd lab2/08…19 — ориентир поведения.

Требования / критерии — AC в `03_RotateStartStop.md`. Краткая отсылка:

- [x] Angle (class, Denominator 8, нормализация, Equals/hash, Cos/Sin)
- [x] IRotatingObject + RotateCommand + тонкий алиас Commands.Rotate (.txt)
- [x] CommandInjectable + Actions.Start (A) + Start/Stop E2E (B, ключ Injectable)
- [x] Start: Macro/Send через IoC; Stop: Empty через IoC; CODE_STYLE
- [x] без auth/shoot/collision / SoftHard пула
- [ ] `/check-lab` solution → вердикт `сдавать` перед статусом `готова`

Проверка скептиком спеки (2026-12-06): pass3-verify → **начинать**. Код 2026-12-06: `dotnet test` 101 OK.

Делает студент руками: нет.

Отчёт: нет.

Проверка запуском: `dotnet test OOAD/solution/lab2/Lab2.sln`.

Вне курса: нет (brndmgd — ориентир поведения, не имён).

Вне курса (общие знания с пометкой):
- ASP.NET Minimal API / Kestrel + WebApplicationFactory (PR 2)
- Алгоритм consistent hashing (PR 2)

## Проверка PR 2 (plan, 2026-11-28 #1)

Вердикт: **доработать**. HIGH Soft/Hard/JSON при вопросах; INDEX vs LR2_PR1. (закрыто ответами + правкой)

## Проверка PR 2 (plan, 2026-11-28 #2)

Вердикт: **доработать**. HIGH Macro+Send vs Soft/Hard → игровые vs инфра. HIGH hashing≠SoftStop. MED права/Scheduler/HTTP. Ответы #2 получены → карта обновлена.

## Проверка PR 2 (plan, 2026-11-28 #3)

Вердикт: **доработать**. MED Soft/Hard мощность + create. Закрыто агентом 28.11 (композиция SoftStop; HardStop=пул; CreateGame).

## Проверка PR 2 (plan, 2026-11-28 #4)

Вердикт: **начинать**. HIGH нет. MED SoftStop постусловие + serialize в MigrateGame — выровнены в карте. LOW Empty=Null Object; starvation best-effort.

## Карта ЛР 2 (PR 1, архив)

Источники:
- `materials/notes/LR2_PR1_infrastructure.md` — канон PR 1
- `task.md` — чек-лист PR 1
- `materials/notes/SUBJECT_CONTEXT.md` §2, §5–7
- `materials/notes/Praktika.md` — «Цели занятия», «Алгоритм…», «Генерация адаптера» — инструкция для `.txt` и `IMovingObject`
- `materials/INDEX.md`; `solution/lab2/Common/`
- `materials/notes/repos_overview.md` — issues 2.4–2.6, CI 7.0.x (ориентир после переноса)

Требования:
- [ ] База: `App.Ioc`, `App.ICommand`, `App.Scopes` из Common (текущие net8 DLL) — LR2_PR1; временно net8 — решение 27.11
- [ ] `ICommandReceiver` — в solution — LR2_PR1; repos_overview
- [ ] `GameScope` — дочерняя область — LR2_PR1
- [ ] `Register` — параметризованная фабрика (args в Resolve); каждый Resolve → новый; владелец — вызывающий — LR2_PR1
- [ ] `RegisterOwned` — новый на Resolve; dispose `IDisposable` при закрытии; `AggregateException` — LR2_PR1
- [ ] Singleton запрещён; стратегию Singleton из Praktika не делать — LR2_PR1
- [ ] `Activate()` — `using`, не между потоками, без `await`; LIFO; после закрытия аренды — Activate на другом потоке можно — LR2_PR1
- [ ] Одновременная активация одной области на разных потоках — отклонять — LR2_PR1
- [ ] `ScopedCommand` — восстанавливает scope после исключения — LR2_PR1
- [ ] Пул завершать до Dispose используемых scope — LR2_PR1
- [ ] `AutoRegistrar.RegisterAll(assembly)` при подготовке активного scope (снаружи, до RegisterIoC* Execute) — LR2_PR1; канон «Решения»
- [ ] Алгоритм Praktika: `*Command` : `ICommand` с 1 ctor(interface); ключ `Commands.<FQN_underscored>`; адаптер из FQN интерфейса; Properties.*; new только в стратегиях; рефлексия только при генерации; не звать Resolve в прикладном коде — Praktika
- [ ] Адаптеры/фабрики — только `.txt` runtime (реконструкция Praktika) — LR2_PR1
- [ ] Кэш только скомпилированных фабрик; вызов через делегаты, **без** `MethodInfo.Invoke`; результаты не кэшировать — LR2_PR1
- [ ] Инфраструктуру регистрировать до игровых команд — LR2_PR1
- [ ] **`IMovingObject`**: `Location` get/set, `Velocity` get; адаптер генерируется, не пишется руками — Praktika + решение 27.11
- [ ] **Vector** (2.4): n-мерный int; `+`; Equals/`==`/`!=`; hash; тесты repos_overview #6
- [ ] **MoveCommand** (2.5): ctor(`IMovingObject`); location += velocity; исключения без location/velocity/set — repos_overview #7; Praktika
- [ ] **RegisterIoCDependencyMoveCommand** (2.6): Execute **только** алиас `Commands.Move` → FQN-фабрика (RegisterAll уже выполнен); тест Resolve(`Commands.Move`) — repos_overview #8
- [ ] Оба ключа живы: FQN (AutoRegistrar) и `Commands.Move` (алиас) — решение 27.11
- [ ] `WorkerOptions.FromJson` (`WorkerCount`, `QueueCapacity`) — LR2_PR1
- [ ] ctor `WorkerPool(options, errorHandler)` — LR2_PR1
- [ ] `Start()` → ровно `WorkerCount` потоков; повторный Start безопасен — LR2_PR1
- [ ] Worker: 1 поток + ограниченная FIFO — LR2_PR1
- [ ] `TrySend` non-blocking; порядок = успешной записи — LR2_PR1
- [ ] Одна игровая сессия ≠ разным Worker (PR 2) — LR2_PR1
- [ ] Worker : `ICommandReceiver`; отказ Receive → исключение — LR2_PR1
- [ ] `Complete` / `Dispose` (кооперативно) / `Join(timeout)` — LR2_PR1
- [ ] Ошибки команд → handler (default Trace); ошибка handler тоже в Trace; Worker живёт — LR2_PR1

Критерии приёмки:
- [ ] Scope/IoC/Activate/ScopedCommand — unit-тесты по LR2_PR1
- [ ] WorkerPool — unit-тесты по LR2_PR1 + пример
- [ ] AutoRegistrar + `.txt` создают адаптер `IMovingObject` и FQN-фабрику Move без исходников-адаптеров в репо
- [ ] Тесты 2.4–2.6; после `RegisterIoCDependencyMoveCommand.Execute` Resolve(`Commands.Move`) работает
- [ ] Сборка/тесты: `TargetFramework=net10.0` + Common net8 — временно; отклонение от CI 7.0
- [x] CI/gitignore/>90% — локально 96.6%/91.9%; push в PR остаётся
- [ ] Нет Game/Scheduler/квант/Endpoint/Angle в scope

Делает студент руками:
- [ ] После готовности кода: перенос во внешний репо + `.gitignore` + CI
- [ ] (когда будут) заменить Common на net7 и TFM → net7.0 под CI курса

Отчёт: нет

Проверка запуском: `dotnet test OOAD/solution/lab2/Lab2.sln` (net10.0 + Common net8). Сейчас: **50/50 OK**, coverage line **100%** / branch 95.1%.

Вне курса (общие знания с пометкой):
- `System.Threading.Channels` для FIFO Worker
- Roslyn / `CSharpCompilation` для компиляции шаблонов
- Структура .csproj / xUnit — ориентир по своим репо
- Временный net10 + Common net8 вместо CI net7 — отклонение среды

## Проверка ЛР 2 (plan, 2026-11-27 #1–#3)

#1–#2: доработать (закрыто). #3: **начинать**.

## Проверка ЛР 2 (solution, 2026-11-27 #1)

Вердикт: **сдавать** → статус `готова`. MED закрыты после вердикта.

## Проверка ЛР 2 (solution, 2026-11-27 #2)

Вердикт: **сдавать** (повтор после прогона). Оставался MED Trace → добавлены `HandlerError_IsWrittenToTrace` / `CommandError_WithoutHandler_IsWrittenToTrace`.

## Проверка ЛР 2 (solution, 2026-11-27 #3)

Вердикт: **сдавать**. HIGH/MED: нет. Acceptance: все `met` (TFM net10/Common net8 — documented deviation; CI/coverage — documented deferral). `dotnet test` 32/32.
