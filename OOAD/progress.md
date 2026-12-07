# Прогресс — Объектно-ориентированный анализ и проектирование

Обновлено: 2026-12-07 09:28

## Handoff (новая сессия)

Читать первым после `README.md`. Не переспрашивать ASK — закрыты 07.12 (блок «Решения»).

1. **Сейчас:** ЛР 3 **готова** (скептик solution **сдавать** 07.12).
2. **Сделать:** студент — issue → ветка → PR во внешний репо курса + CI coverage > 90%; при переносе сверить TFM (локально net10 / CI курса 7.x).
3. **Канон:** «Карта ЛР 3» + `CODE_STYLE.md` + ADR-0006. На защите: Move ракеты без Auth; login ≠ Authorizer; фикстуры ammo; 2PC вне scope.
4. **База:** PR1 готова, PR2 сдана, PR3 код есть / check-lab solution нет (параллель). P2 duplex — долг.
5. **Проверка:** 140/140; line **95.96%** / branch 87.9%.
6. **Не делать:** collision, duplex-MUST, 2PC, DSL пустого объекта, Singleton/Composite.

Фраза студенту: «ЛР 3 готова — сдавай PR во внешний репо».

## Работы

| № | Работа | Статус | Срок | Баллы | Файлы решения |
|---|---|---|---|---|---|
| 2 | PR 1: инфраструктура (GameScope, Register/RegisterOwned, WorkerPool, gen из .txt) + Vector/Move | готова | | | `solution/lab2/` |
| 2+ | PR 2: Game, Scheduler, квант, Endpoint, Soft/Hard, hashing | сдана | | | `solution/lab2/` (продолжение); студент: PR 2 сдан (06.12) |
| 2++ | PR 3: Angle, Rotate, Start/Stop (долгая операция) | в работе | | | код в `solution/lab2/`; спека `ProductSpecification/stories/03-rotate-start-stop/`; нет `/check-lab … solution` |
| 3 | Игра, авторизация, стрельба (+ login 04) | готова | | | **`solution/lab2/`**; solution `сдавать` 07.12; руки: внешний PR |
| 4 | Коллизии (ориентир) | — | | | backlog 09 |

## Текущий фокус

ЛР 3 готова (`сдавать`). Осталось сдать PR во внешний репо.

## Следующий шаг

Студент: issue → ветка → PR во внешний репо курса + CI > 90%; при переносе — TFM под CI.

## Решения

- **Клиент / визуал (06.12, зафиксировано «±»):** цель продукта — игра: C# сервер + клиент, которым можно потыкать. Web UI (меню A–C шторминга) + поле матча **почти fullscreen**. Вид **сверху** (top-down). Стиль — **pixel art «Terraria-like»** (не тайл-копалка). Спрайты: `ProductSpecification/ui/mockups/assets/ship-lime.png` (игрок), `ship-rust.png` (враг). Управление клавишами (WASD/стрелки, Space, R, Esc); подсказка в углу. Мокап-канон UX: `ProductSpecification/ui/mockups/index.html`. Клиент **не** критерий сдачи ЛР; сервер по-прежнему сдаётся PR/тестами. Read-model / снимок мира для клиента — позже (сейчас Endpoint в основном `POST /commands`).
- **PR 2 scope (ответы 28.11 + закрытие #3 агентом):** MUST = Praktika + граница PR 1. Игровые: Macro+Send. Инфра: SoftStop, HardStop, BeginGameQuantum, Empty, **CreateGame**. Квант = добить Execute. HTTP→ICommand + ADR сами. Hashing = реализация. Права/auth → ЛР 3. Start/Stop/Angle → PR 3.
- **SoftStop (чистота + Praktika):** два уровня, композиция: (1) **MigrateGame** — drain + **serialize (JSON)** + enqueue на Worker B того же процесса, без dual-home; (2) **SoftStopCommand** — закрыть внешний приём → migrate **всех** игр (Macro/LINQ над MigrateGame) → Complete/drain пула **без** HardKill. HardStop отдельно убивает пул с потерей. «Новый сервер» в конспекте ≈ другой Worker (не второй процесс).
- **HardStop (Praktika буквально):** **HardStopCommand** = остановить **весь** WorkerPool/процесс с потерей всех данных игр. Отдельного «убить одну игру» в PR 2 нет (это Stop → PR 3).
- **Create (без StartCommand):** инфра **CreateGameCommand** (или фабрика IoC): JSON → Game(scope+queue) → consistent hash → `TrySend`/`Send` на Worker. Критерий + тест обязательны.
- **Стиль кода (28.11 + 07.12):** без `for`/`foreach`/`while` в домене → LINQ; без `if`/`switch`/`?:` в логике → команды / полиморфизм / IoC; стражи `ThrowIf*` допустимы. Канон: `materials/notes/CODE_STYLE.md`. Паттерны: Command, Adapter(ген.), IoC/Strategy, Scope, MacroCommand; сервер — Actor, Endpoint, квант; Builder/Prototype/Bridge; **Proxy** (пара 07.12). **Facade обязателен** при внешней зависимости. **Луковица ≈ гексагон:** зависимости внутрь; порты/`I*Object`; адаптеры снаружи. **Запрещены: Singleton и Компоновщик.** `MacroCommand` ≠ Composite.
- **Proxy (07.12, лекция/пара):** паттерн в фокусе преподавателя. Уже в курсе: Worker/`ICommandReceiver` как прокси для `SendCommand` (LR2_PR1); после migrate — «на месте игры» может остаться прокси (ПЗ 3 — не блокировать чужую очередь). Детали с пары — дописать в notes, когда будут конспект/скрин.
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
- **ПЗ_требования (06.12, сводка пар):** архитектура курса обязательна (иначе «не принимаю»); команда+интерфейс руками / адаптер+регистрация генерацией; игра в своём scope; сервер = duplex+очереди+квант (уже PR 2 по смыслу); 2PC/транзакции макросов — **бонус**, не MUST ЛР 3; duplex WebSocket vs наш HTTP — **долг сервера**, не блокер домена ЛР 3; следы решений/roadmap/коммитов — как у нас `log`/`progress` (+ во внешнем репо).
- **ЛР 3 ASK закрыты (07.12, студент):**
  1. **Логин/токен (04) — в сдачу ЛР 3** (да).
  2. Папка решения — **`solution/lab2/`** (продолжение).
  3. Пороги ammo / расход / скорость — **фикстуры brndmgd** временно; техдолг: заменить каноном преподавателя, когда появится текст.
  4. **Shoot = Macro** (CheckAmmo → Create → Start).
  5. Чувствительные для Authorizer — **Shoot + Move + Rotate**.
  6. **Create → Add(repo)** обязателен.
  7. Код ЛР 3 **можно до** `/check-lab OOAD 2++ solution` по PR 3.
  8. Pipeline «пустой объект → тип → на поле» — **вне scope** ЛР 3.
- **Repo без IoC-singleton (07.12):** `GameObjectRepository` владеет вызывающий код (позже — поле/подготовка GameScope); `RegisterIoCDependencyGameRepository(repo)` регистрирует только фабрики `Game.Registry.Add|Get|Remove` (новые команды на Resolve). Не `Register("Game.Repository", _ => same)`. Ориентир ключей — brndmgd lab3/01.
- **Auth (07.12):** `TreeAuthorizer` — плоский `HashSet` ключей user/object/action (семантика дерева brndmgd, без if — CODE_STYLE); `AuthorizedCommand` выбирает ветку индексом `[denied, allowed][CheckPermission]`; deny → `EmptyCommand`. IoC: `Game.Authorizer.Grant|Revoke|Check`, `Commands.Authorized`; caller-owned как repo. Действия: `GamePermissions.Move|Rotate|Shoot`.
- **Torpedo (07.12):** `Torpedo` : `IGameObject`+`IMovingObject`+`IRotatingObject` (не IMovable); `IShooter` : Moving+Rotating+Ammo; `TorpedoFactory`+`IdGenerator`; IoC `Generators.Id` / `Game.Torpedo.Factory`; `TorpedoFixtures.DefaultInitialVelocity=(6,7)`, `AmmoCost=1` — техдолг brndmgd.
- **Shoot Macro (07.12):** `CheckAmmoCommand` → `CreateTorpedoCommand`(+Add) → `StartTorpedoMoveCommand`; `ShootCommand` гоняет Macro через IoC; снаружи `AuthorizedCommand`; Register `Commands.Shoot`; `.txt` адаптер `IShooter` через `AutoRegistrar.EnsureAdapter` (свойства с базовых интерфейсов).
- **Login 04 (07.12):** `LoginCommand` / `IUserDirectory` / `LoginSession` / `OpaqueTokenIssuer`; fail→Empty (сессию не трогает); success→opaque Guid N; HTTP `POST /login` ADR-0006 за Facade; не `IAuthorizer`.
- **Склейка (07.12):** `RegisterIoCDependencyLab3Parent` (AutoRegistrar+Move/Rotate+Login) + `RegisterIoCDependencyGameMatch` (repo/auth/torpedo/shoot+Macro/Send/Start/Move-IMovingObject); без Game/квант.

## Открытые вопросы

- **Аудит:** P0/P1 **FIXED** (07.12); остался P2 duplex/step-id — `materials/notes/AUDIT_запреты_и_дыры.md`.
- **Proxy (пара 07.12):** нужен конспект/скрин с пары → `/add-material` или выжимка в notes; сверить с MigrateGame / GameProxy из ПЗ 3.
- **Техдолг ЛР 3:** числа ammo/расход/скорость — фикстуры brndmgd (временное); при появлении канона преподавателя — заменить и отметить в log.
- **ЛР 3 / 04:** path/body = ADR-0006 (`POST /login`, userId/secret); повторный неверный вход не сбрасывает сессию — закрыто кодом 07.12.
- Долг архитектуры (ПЗ 3): duplex endpoint (WebSocket и т.п.) vs текущий HTTP `POST /commands` — когда поднимать?
- Когда появятся net7 Common — TFM net7.0.
- **ЛР 3 solution:** перед внешним PR — net7+Common net7 или оставить net10 и подстроить при переносе?
- Сроки / баллы / методика рейтинга?
- PR 2: студент сказал «сдан» (06.12) — нужен ли тег `ooad-lab2+-submitted` / merge в `main` здесь?

## Карта историй (ProductSpecification)

Источник: `ProductSpecification/stories.md`.  
Шаблоны: `ProductSpecification/templates/story-templates.md`.  
Спеки: 01–11 папки в `stories/` (06.12 пакетный драфт 04–11 — только ориентир).  
UI-мокап: `ProductSpecification/ui/mockups/index.html`.

## Карта ЛР 3

**Режим:** ориентир по веткам (явное разрешение студента 2026-12-06: «карта по веткам»).  
**Канона преподавателя нет** — ни один пункт ниже не выдавать за бланк ЛР; при появлении текста — переписать карту.

Источники (порядок доверия для этой карты):
1. Явное решение студента: карта по веткам `lab3/*` (не invent порогов) — 2026-12-06
2. `materials/INDEX.md` § «ЛР 3» — repository, authorizer, torpedo, ShootCommand; не копировать Game/квант из lab3 в уже сданный PR 2
3. `materials/notes/Praktika.md` — «права доступа содержатся в игре»; фраза «чувствительные данные — хэш-ключ» = **routing/game-id (PR 2)**, не login/токен (04)
4. `materials/notes/CODE_STYLE.md` + `LR2_PR1_infrastructure.md` — политика = команда/объект; адаптеры/фабрики команд — **AutoRegistrar + `.txt`**, не руками
5. `materials/notes/ПЗ_требования_преподавателя.md` — сводка MUST/запретов с пар (архитектура, генерация, scope, сервер); **не** бланк ЛР 3
6. `materials/notes/SUBJECT_CONTEXT.md` §4 A + D п.3 — шторминг (вход/токен; выстрел→ammo→ракета→движение)
7. `ProductSpecification/stories/08-*`, `07-*`, `04-*` — спеки-ориентиры
8. `materials/notes/repos_overview.md` — ветки/имена brndmgd `lab3/01`…`05`, `lab3/authorization` — **ориентир имён, не acceptance**
9. `materials/notes/ПЗ_1.md`…`ПЗ_4.md` — сырьё пар; отдельного ТЗ shoot/auth нет
10. `materials/archive_peer_spacebattle/` — **только справка** (правило 9), не MUST

**Ловушка имён:** в brndmgd lab3 встречается `IMovable` — **не тащить**. Канон курса: `IMovingObject` (Решения progress). `IAuthorizer` в ЛР 3 = **права в матче** (08), не сервис логина (04).

**Инварианты из ПЗ (для ЛР 3, не заменяют ветки):**
- Архитектура курса обязательна; «другой рабочий мультиплеер» не принимается — ПЗ 3
- Команда + интерфейс руками; адаптер/регистрация — генерация (уже MUST `.txt`) — ПЗ 2
- Макрокоманда = композиция при контракте `ICommand` (ammo+create+start — тот же дух, что Move+топливо) — ПЗ 1
- Repo/auth/shoot/torpedo живут в **scope игры**; общие Move/Rotate — родительский scope — ПЗ 4
- 2PC / транзакции макросов — бонус «если нет вопросов», **не** MUST ЛР 3 — ПЗ 4
- Duplex endpoint (WebSocket…) — требование сервера ПЗ 3; у нас сейчас HTTP — **долг**, не критерий веток lab3/*
- В ПЗ **нет**: login/токен, пороги ammo, TreeAuthorizer-алгоритм, coverage, номер ЛР

### MUST (ориентир)

Порядок реализации как у веток: **repo → auth → torpedo → shoot → тонкая склейка → login 04**.

- [x] **База:** PR 1 + PR 2 **сданы**. **PR 3** код есть, check-lab solution нет — параллель ок; Soft/Hard не переписывали
- [ ] **Папка:** всё в `solution/lab2/` — решение 07.12
- [x] **Логин/токен (04):** `LoginCommand`+session/directory/issuer; fail→нет токена; success→opaque; не `IAuthorizer`; HTTP Facade ADR-0006 — 07.12
- [x] **`IGameObjectRepository` (+ объект с id):** Add/Get/Remove + `GameObject`/`IGameObject`; IoC `Game.Registry.*` в GameScope — ветка `lab3/01`; спека 08; 07.12
- [x] **Create → Add(repo):** **Add внутри CreateTorpedoCommand** — MED 07.12; код 07.12
- [x] **Права в игре:** `IAuthorizer` / `TreeAuthorizer` только для матча, caller-owned — Praktika; lab3/02; 07.12
- [x] **Чувствительные:** Shoot + Move + Rotate — `AuthorizedCommand`; Shoot — обёртка вокруг Macro — MED 07.12; спека 08
- [x] **Authorizer → Shoot:** без прав нет эффекта Macro; с правами — успех; отдельно от ammo — спека 08
- [x] **Torpedo + фабрика:** `Torpedo` / `ITorpedoFactory` + Register — lab3/03; спека 07; 07.12
- [x] **Shoot = Macro:** CheckAmmo → Create(→Add) → Start через IoC — решение 07.12; ПЗ 1
- [x] **Адаптер / FQN-фабрика Shoot:** `IShooter` + `ShootCommand` руками; адаптер `.txt` через EnsureAdapter — LR2_PR1
- [x] **Политика боеприпасов до Create:** `CheckAmmoCommand`; `AmmoCost` фикстура — спека 07
- [x] **Успех выстрела:** ракета создана + Add; velocity из аргумента/фикстур — спека 07
- [x] **Движение ракеты:** `StartTorpedoMoveCommand` → Actions.Start → Commands.Move — спека 07
- [x] **Scopes (ПЗ 4):** repo/Authorizer/Torpedo/Shoot в GameScope; Move/Rotate (+Login) — parent — 07.12
- [x] **Регистрация IoC:** repo / Authorizer / Torpedo / Shoot / login* — склейка 07.12
- [x] **Склейка `lab3/05`:** `RegisterIoCDependencyGameMatch` + Parent; **не** копировать Game/квант — 07.12
- [x] **CODE_STYLE**; Singleton/Composite запрещены; MacroCommand ок; **новый Proxy в ЛР 3 не MUST**
- [x] **Тесты** repo, Authorizer, Torpedo, Shoot, login, склейка Resolve; 140 OK
- [x] **`dotnet test` зелёный**; coverage line **96%** (> 90%)

### ASK (закрыты 07.12)

- [x] **Логин/токен (04):** да, в сдачу
- [x] **Папка:** `solution/lab2/`
- [x] **Пороги ammo:** фикстуры brndmgd + техдолг
- [x] **Shoot = Macro:** да
- [x] **Чувствительные:** Shoot + Move + Rotate
- [x] **Create → Add(repo):** да
- [x] Код ЛР 3 до check-lab PR 3: да
- [x] Pipeline пустого объекта: вне scope

### Вне scope ЛР 3

- SoftStop / HardStop / Migrate / hashing / Endpoint контракт — уже PR 2 (хэш-ключ = routing, не login)
- Angle / Rotate / Start–Stop инфраструктуры долгой операции — PR 3 (переиспользовать, не дублировать); check-lab PR3 — параллель, не блокер старта ЛР 3
- Collision / spatial index — ЛР 4 (история 09)
- Лобби / поиск / стратегии / рейтинг / реплей — шторминг B/C/E/F (истории 05–06, 10–11)
- UI-мокап / Phaser-клиент — не AC сервера
- Копирование peer `CheckAmmo`/`Ammo:5`/2PC / `game-rules.json` / `IMovable` как закон — archive / чужие имена (фикстуры чисел — временно, техдолг, не «закон продукта»)
- Выдуманные TTL токена / OpenAPI клиента (минимальный 04 — да; раздувать контракт — нет)
- Обязательный duplex/WebSocket **в этой** сдаче ЛР 3 (долг сервера ПЗ 3 — отдельно)
- Обязательный 2PC макросов (бонус ПЗ 4)
- Полный DSL / pipeline «пустой объект → тип → на поле» сверх TorpedoFactory (решение 07.12)

### Критерии приёмки (ориентир)

- [x] Repo: Add → Get по id в том же GameScope — 08 / lab3/01; тесты 07.12
- [x] Create делает Add(repo) — CreateTorpedoCommand; 07.12
- [x] Authorizer: deny на Shoot/Move/Rotate → без эффекта; allow → эффект; Shoot — Auth вокруг Macro — 08
- [x] Authorizer→Shoot: без прав нет выстрела; с правами — успех Macro (отдельно от ammo) — 08
- [x] Shoot = Macro; fail ammo → Create/Add не вызван — 07
- [x] Shoot success: ракета + velocity; Start→Move (receiver) — 07
- [x] Адаптер `IShooter` из `.txt` (EnsureAdapter) — LR2_PR1
- [x] Login 04: fail→нет токена; success→opaque string; не `IAuthorizer`; Facade HTTP — спека 04; ADR-0006
- [x] Login 04: повторный вход с неверными данными не сбрасывает сессию — спека 04; тесты 07.12
- [x] Resolve Shoot/Torpedo/Repo/Authorizer/login*; Shoot* из game scope; Move/Rotate — parent — тесты склейки 07.12
- [x] Нет collision/лобби/SoftHard-переписывания / `IMovable` / DSL пустого объекта / TTL токена
- [x] `dotnet test` OK; line coverage 96% > 90%

Делает студент руками:
- [ ] issue → ветка → PR во **внешний** репо курса + CI coverage > 90% (как ЛР 2) — INDEX; TFM под CI при переносе

Отчёт: нет (сдача через GitHub issue → PR → CI, как ЛР 2).

Проверка запуском: `dotnet test OOAD/solution/lab2/Lab2.sln`. TFM временно net10.0 + Common net8.

Вне курса (общие знания с пометкой):
- Модель дерева прав `TreeAuthorizer`, если в Praktika/ПЗ нет алгоритма — ориентир brndmgd + пометка в log
- HTTP login/token endpoint (04 включён) — формат токена в materials нет; отдельные типы, не `IAuthorizer`; минимальный контракт

## Проверка ЛР 3 (plan, 2026-12-06)

Вердикт: **доработать карту**. ASK тогда открыты — закрыты 07.12. См. повтор ниже.

## Проверка ЛР 3 (plan, 2026-12-07)

Вердикт: **начинать**. HIGH=0.  
MED закрыты правкой карты/task после вердикта:
- [x] `task.md`: 04 = MUST (было ASK)
- [x] AC login: fail/success + opaque; запрет `IAuthorizer` для 04; Facade
- [x] Create→Add = Add внутри Create
- [x] Auth×Shoot = обёртка вокруг Macro; Move/Rotate — отдельные обёртки
- [x] Proxy в ЛР 3 не MUST; scopes ПЗ 4 в MUST/AC

Открыто (не блокер старта):
- [x] path/body login — минимальный ADR-0006 при реализации
- [x] AC «повторный вход» — в сдаче (тесты 07.12)

## Проверка ЛР 3 (plan, 2026-12-07 #2, /start-lab)

Вердикт: **начинать**. HIGH=0.  
Проверены прошлые MED — держатся в `task.md`/карте.  
Новые MED (не блокер):
- [x] AC «повторный вход» — в чек-лист/тестах
- [x] path/body login HTTP — ADR-0006

LOW закрыты текстом карты:
- [x] Порядок MUST: «→ login 04»
- [x] Проверка прошлых MED (не дефекты)

## Проверка ЛР 3 (solution, 2026-12-07)

Вердикт: **сдавать**. HIGH=0.  
Acceptance: заявленные AC `met`; руки issue→PR — `unmet` (ожидаемо).  
MED (не блокер сдачи кода):
- [ ] Move/Rotate IoC без обязательного Auth (Shoot — с Auth); на защите объяснить / контракт Authorized
- [ ] Login token не связан с TreeAuthorizer / POST /commands (login ≠ Authorizer — осознанно)

LOW: property-bag тест IShooter; ammo до Create без 2PC; TFM net10 vs CI 7.x.

`questions_to_user`: целевой CI — net7 или net10 при переносе?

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
