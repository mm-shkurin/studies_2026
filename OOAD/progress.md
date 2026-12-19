# Прогресс — Объектно-ориентированный анализ и проектирование

Обновлено: 2026-12-13 12:18

## Handoff (новая сессия)

Читать первым после `README.md`. ЛР 4 **сдана** (PR #5, 11.12).

1. **Сейчас:** чистые PR для преподавателя — ЛР 3 [PR #6](https://github.com/mm-shkurin/ooand_spaceship/pull/6) (57), ЛР 4 [PR #8](https://github.com/mm-shkurin/ooand_spaceship/pull/8) (32); сервер [PR #7](https://github.com/mm-shkurin/ooand_spaceship/pull/7). Старые толстые: [#3](https://github.com/mm-shkurin/ooand_spaceship/pull/3) / [#5](https://github.com/mm-shkurin/ooand_spaceship/pull/5).
2. **Сделать:** merge #7 → retarget #6 на `main` (CI) → merge #6 → retarget #8 на `main` (CI). Перед защитой — `/defense OOAD 4`.
3. **Канон:** «Карта ЛР 4» + ASK/MED + solution **сдавать**.
4. **База:** стек веток `main` ← `lab2/server-stack` ← `lab3/auth-shoot-only` ← `lab4/collision-only`.
5. **Не делать:** врезка в `MoveCommand`; подмена `Commands.Move`; обязательный `Ship`; планета из `point.txt`.

Фраза студенту: «Преподавателю: ЛР 3 — PR #6 (57), ЛР 4 — PR #8 (32). Сервер — PR #7».

## Speakr digests

| | |
|---|---|
| Handoff-файл | [materials/notes/speakr/work/HANDOFF.md](materials/notes/speakr/work/HANDOFF.md) |
| Accepted | 25 id: 1–18, 23, 25, 28–32 (+ stubs 19→2, 20→11, 21→12, 22→13, 24→10, 27→3) |
| Pending | нет |
| Обновить снимок | `/digest-lectures OOAD handoff` |
| Следующая волна | — (очередь пуста; фокус — внешний PR ЛР 4) |

## Работы

| № | Работа | Статус | Срок | Баллы | Файлы решения |
|---|---|---|---|---|---|
| 2 | PR 1: инфраструктура (GameScope, Register/RegisterOwned, WorkerPool, gen из .txt) + Vector/Move | готова | | | `solution/lab2/` |
| 2+ | PR 2: Game, Scheduler, квант, Endpoint, Soft/Hard, hashing | сдана | | | `solution/lab2/` (продолжение); студент: PR 2 сдан (06.12) |
| 2++ | PR 3: Angle, Rotate, Start/Stop (долгая операция) | в работе | | | код в `solution/lab2/`; спека `ProductSpecification/stories/03-rotate-start-stop/`; нет `/check-lab … solution` |
| 3 | Игра, авторизация, стрельба (+ login 04) | сдана | | | **`solution/lab2/`** + чистый [PR #6](https://github.com/mm-shkurin/ooand_spaceship/pull/6) (57 файлов). Старый [PR #3](https://github.com/mm-shkurin/ooand_spaceship/pull/3) — 132 файла в `main` (issue [#2](https://github.com/mm-shkurin/ooand_spaceship/issues/2)) |
| 4 | Коллизии (ориентир) | сдана | | | `solution/lab2/` + чистый [PR #8](https://github.com/mm-shkurin/ooand_spaceship/pull/8) (32 файла). Старый [PR #5](https://github.com/mm-shkurin/ooand_spaceship/pull/5) — 155 в `main` ([issue #4](https://github.com/mm-shkurin/ooand_spaceship/issues/4)) |

## Текущий фокус

ЛР 4 сдана; CI PR #5 зелёный. Дальше — защита / долги аудита.

**EduCab 2026-12-13:** по ООАП в «Контактной работе» **0 заданий** — материалы/сдача идут вне EduCab (вики/GitHub PR), как в учёте.

## Следующий шаг

1. `/defense OOAD 4` перед защитой.
2. Опционально: MED CODE_STYLE if/ForEach; чеклист AUDIT_PR_vs_Speakr.

## Решения

- **Клиент / визуал (06.12, зафиксировано «±»):** цель продукта — игра: C# сервер + клиент, которым можно потыкать. Web UI (меню A–C шторминга) + поле матча **почти fullscreen**. Вид **сверху** (top-down). Стиль — **pixel art «Terraria-like»** (не тайл-копалка). Спрайты: `ProductSpecification/ui/mockups/assets/ship-lime.png` (игрок), `ship-rust.png` (враг). Управление клавишами (WASD/стрелки, Space, R, Esc); подсказка в углу. Мокап-канон UX: `ProductSpecification/ui/mockups/index.html`. Клиент **не** критерий сдачи ЛР; сервер по-прежнему сдаётся PR/тестами. Read-model / снимок мира для клиента — позже (сейчас Endpoint в основном `POST /commands`).
- **PR 2 scope (ответы 28.11 + закрытие #3 агентом):** MUST = Praktika + граница PR 1. Игровые: Macro+Send. Инфра: SoftStop, HardStop, BeginGameQuantum, Empty, **CreateGame**. Квант = добить Execute. HTTP→ICommand + ADR сами. Hashing = реализация. Права/auth → ЛР 3. Start/Stop/Angle → PR 3.
- **SoftStop (чистота + Praktika):** два уровня, композиция: (1) **MigrateGame** — drain + **serialize (JSON)** + enqueue на Worker B того же процесса, без dual-home; (2) **SoftStopCommand** — закрыть внешний приём → migrate **всех** игр (Macro/LINQ над MigrateGame) → Complete/drain пула **без** HardKill. HardStop отдельно убивает пул с потерей. «Новый сервер» в конспекте ≈ другой Worker (не второй процесс).
- **HardStop (Praktika буквально):** **HardStopCommand** = остановить **весь** WorkerPool/процесс с потерей всех данных игр. Отдельного «убить одну игру» в PR 2 нет (это Stop → PR 3).
- **Create (без StartCommand):** инфра **CreateGameCommand** (или фабрика IoC): JSON → Game(scope+queue) → consistent hash → `TrySend`/`Send` на Worker. Критерий + тест обязательны.
- **Стиль кода (28.11 + 07.12):** без `for`/`foreach`/`while` в домене → LINQ; без `if`/`switch`/`?:` в логике → команды / полиморфизм / IoC; стражи `ThrowIf*` допустимы. Канон: `materials/notes/CODE_STYLE.md`. Паттерны: Command, Adapter(ген.), IoC/Strategy, Scope, MacroCommand; сервер — Actor, Endpoint, квант; Builder/Prototype/Bridge; **Proxy** (пара 07.12). **Facade обязателен** при внешней зависимости. **Луковица ≈ гексагон:** зависимости внутрь; порты/`I*Object`; адаптеры снаружи. **Запрещены: Singleton и Компоновщик.** `MacroCommand` ≠ Composite.
- **Proxy / Visitor / State (07.12, лекция/пара):** Proxy — smart_ptr + LSP. Visitor — связка компилятор↔выражения (`FormulaVisitor` → `new Sum`/`Mul`); ≈ действия `operator+`/`*`. State — автомат `Next()`, цикл до `null`. Отложенные матрицы: `Matrix`/`Sum`/`Row`/`Product`. Конспект: `materials/notes/пара_07.12_Proxy_Visitor_отложенные.md`. SpaceBattle: Worker/`ICommandReceiver`; migrate-прокси (ПЗ 3); Visitor/State — не MUST без бланка.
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
- **ЛР 4 режим (07.12):** явное «карта по веткам `lab4/collision`» (вариант 2); канона преподавателя нет — ни один MUST карты не выдавать за бланк.
- **ЛР 4 ASK (11.12, студент «согласен» — Speakr 14/17 + логика пар/ПЗ + канон карты):**
  1. **Папка:** продолжение `solution/lab2/` (как ЛР 3).
  2. **CollisionData:** временно файлы/формат **brndmgd** `lab4/collision` + техдолг + **Python-ноутбук** в PR (id 17); имена пар `point/ship/torpedo` из ветки, не «круг-квадрат» с доски.
  3. **После Move:** Macro `Move → UpdateSpatial → CheckCollision` — отдельные команды; **без** врезки checker в `MoveCommand`; авто-hooks в `BeginGameQuantum` **не MUST** (достаточно Macro/команд + тестов).
  4. **Проскакивание:** **две смещённые сетки** (основной ответ пары id 14); соседи — не выбранный вариант. Размер квадранта ~2× max speed — параметр из пары.
  5. **Типы:** `ICollidable` на существующих объектах (+ типы из `CollisionData`); **отдельный `Ship` не обязателен**.
  6. **`point.txt`:** геометрия точки / пара примитивов — **не** планета; планета из шторминга D п.5 — вне сдачи до канона.
- **ЛР 4 MED (11.12, студент «давай» = как рекомендуешь / ПЗ):**
  1. **`ICollidable`:** интерфейс руками + адаптер `.txt`/AutoRegistrar (как Move); на существующих объектах — реализация порта / property-bag.
  2. **Destroy:** только `Game.Registry.Remove` / `RemoveGameObjectCommand` — без «мёртвого» объекта в repo.
  3. **Macro-ключ:** отдельный `Commands.MoveAndCollide` = Move→UpdateSpatial→CheckCollision; алиас `Commands.Move` **не** подменять.
  4. **CollisionData FS:** Facade чтения файлов (CODE_STYLE).
  5. **Геометрия vs исход:** `CollisionData`/trie = ситуации столкновения; «кто кого» — отдельные правила исхода (данные), не путать с point/ship/torpedo-файлами.

## Открытые вопросы

- **Аудит PR ↔ Speakr (11.12):** [AUDIT_PR_vs_Speakr_2026-12-11.md](materials/notes/AUDIT_PR_vs_Speakr_2026-12-11.md) — вердикт: ядро OK; §5 (A/M/J/C–F); **K MED ЛР 4 закрыты 11.12**.
- **Аудит стиль:** P0/P1 **FIXED** (07.12); остался P2 duplex/step-id — `materials/notes/AUDIT_запреты_и_дыры.md`.
- **Пара 07.12:** конспект дополнен Visitor (`FormulaVisitor`) + State (`Next()`); Proxy/матрицы уже были. При скрине доски — развёртка `(A*C+B)[0][1]` / тело `State1.Next`; сверить migrate-прокси с ПЗ 3.
- **Вопрос пары / отложенные вычисления (C#, 07.12):** код в `solution/deferred-matrix/` — `Matrix`/`Sum`/`Product`/`Row`/`+`/`*`; тесты на суммы, произведения и смешанные; `dotnet test` **10/10**. Конспект: `пара_07.12_Proxy_Visitor_отложенные.md`.
- **Техдолг ЛР 3:** числа ammo/расход/скорость — фикстуры brndmgd (временное); при появлении канона преподавателя — заменить и отметить в log.
- **ЛР 3 / 04:** path/body = ADR-0006 (`POST /login`, userId/secret); повторный неверный вход не сбрасывает сессию — закрыто кодом 07.12.
- Долг архитектуры (ПЗ 3): duplex endpoint (WebSocket и т.п.) vs текущий HTTP `POST /commands` — когда поднимать?
- Когда появятся net7 Common — TFM net7.0.
- **ЛР 3 solution / TFM:** при переносе оставлен **net10** + CI `10.0.x` (как PR1); net7 — когда появятся Common net7.
- Сроки / баллы / методика рейтинга?
- PR 2: студент сказал «сдан» (06.12) — нужен ли тег `ooad-lab2+-submitted` / merge в `main` здесь?
- **ЛР 4:** бланка нет; ASK+MED закрыты; solution **сдавать** → статус **готова** (11.12). Внешний PR → `сдана`.
- **Speakr (11.12):** не бланк; «коллизия в Move» → `Commands.MoveAndCollide`.
- **ЛР 4 MED после сдавать (не блокер `готова`):** CODE_STYLE if/ForEach в Collision; тест `.txt`-адаптера ICollidable; E2E CreateDefault+Facade; CollisionData = техдолг-сэмпл.
- **ЛР 4 сдача:** только Studies_2026 или обязателен внешний PR до `сдана`? (как ЛР 3 — PR; уточнить если иначе)
- **CI внешнего PR ЛР 4:** net10 (как сейчас) или net7 при Common?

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
- [x] issue → ветка → PR во **внешний** репо курса + CI coverage > 90% (как ЛР 2) — INDEX; TFM net10 оставлен (как PR1 CI 10.0.x); issue [#2](https://github.com/mm-shkurin/ooand_spaceship/issues/2), PR [#3](https://github.com/mm-shkurin/ooand_spaceship/pull/3), ветка `lab3/auth-shoot-login` — 07.12. Чистый diff только ЛР 3: [PR #6](https://github.com/mm-shkurin/ooand_spaceship/pull/6), ветка `lab3/auth-shoot-only`, база `lab2/server-stack` — 12.12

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

## Карта ЛР 4

**Режим:** ориентир по веткам (явное разрешение студента 2026-12-07: «карта по веткам lab4/collision», вариант 2).  
**Канона преподавателя нет** — ни один пункт ниже не выдавать за бланк ЛР; при появлении текста — переписать карту.

Источники (порядок доверия для этой карты):
1. Явное решение студента: карта по веткам `lab4/collision` — 2026-12-07
2. `materials/INDEX.md` § «ЛР 4» — spatial index, precomputed checker, `CheckCollisionCommand`, `CollisionData/*`
3. `materials/notes/repos_overview.md` — дерево `brndmgd/OOAnD@lab4/collision` — **ориентир имён/файлов, не acceptance**
4. `materials/notes/SUBJECT_CONTEXT.md` §4 D п.5 — после движений: проверка → правила (планета/корабль/снаряд) → уничтожить
5. `ProductSpecification/stories/09-collisions-destroy-objects/` — спека-ориентир (все AC помечены «нет канона»)
6. `materials/notes/CODE_STYLE.md` — без if-леса в Move; правила как данные/команды; запрет Singleton/Composite; Facade при внешней зависимости
7. `materials/notes/ПЗ_требования_преподавателя.md` — архитектура/генерация/scope; **не** бланк ЛР 4; коллизии в ПЗ почти не детализированы
8. База ЛР 3: repo + Torpedo + Move уже в `solution/lab2/` — не дублировать
9. `materials/notes/speakr/work/14-*`, `work/17-*` (разбор `/digest-lectures`) + raw/summary; **не** бланк; каталог [notes/speakr/README.md](materials/notes/speakr/README.md)
10. `materials/archive_peer_spacebattle/` — **только справка** (правило 9)

**Ловушка имён:** в brndmgd lab4 есть `IMovable` / `IRotatable` — **не тащить**. Канон курса: `IMovingObject` / `IRotatingObject`. Новый порт коллизий — `ICollidable` (имя из ветки, семантика — по ASK/тестам).

**Инварианты:**
- Проверка столкновений — **команда(ы)** в кванте/после Move, не логика внутри `MoveCommand` (OCP; спека 09)
- Правила «кто кого» — данные/матрица (`CollisionData`), не разросшийся `if` в домене (CODE_STYLE)
- Уничтожение опирается на **репозиторий** ЛР 3 (`Remove` / эквивалент)
- Spatial index обновляется отдельной командой (`UpdateSpatialIndexCommand` в дереве ветки)
- 2PC / duplex / астероиды / рейтинг / реплей — **вне** ЛР 4

### MUST (ориентир)

Порядок реализации как у файлов ветки: **порты → index → checker+data → UpdateSpatial → CheckCollision → IoC → тесты → тонкая склейка**.

- [x] **База:** ЛР 3 сдана (repo, Torpedo, Move); Soft/Hard/Endpoint не переписывать — учёт
- [x] **Папка:** продолжение `solution/lab2/` — решение 11.12
- [x] **`ICollidable`:** порт + `CollidableBody` / `Torpedo`; `.txt` EnsureAdapter; без `Ship` — 11.12 / код
- [x] **`ISpatialIndex` + `UniformGridSpatialIndex`:** две смещённые сетки — код
- [x] **`UpdateSpatialIndexCommand`:** — код
- [x] **`ICollisionChecker` + `PrecomputedCollisionChecker`:** trie / 4 числа — код
- [x] **`CollisionData/*`:** point/ship/torpedo + ship_torpedo; генератор `notebooks/generate_collision_tables.py` — техдолг-сэмпл
- [x] **`CheckCollisionCommand`:** → Remove; без правила — без destroy — код + тесты
- [x] **Сборка после Move:** `Commands.MoveAndCollide` Macro; Move чистый — код
- [x] **IoC:** `RegisterIoCDependencyCollision` — код
- [x] **Склейка:** отдельный Register (не внутри каждого GameMatch ЛР 3) — код
- [x] **CODE_STYLE**; Proxy не MUST — учёт
- [x] **Тесты** `CollisionTests` (7) — 11.12
- [x] **`dotnet test` зелёный** — **152 OK**; line coverage **~95.6%** (скептик 11.12)
- [x] **`/check-lab OOAD 4 solution`** → вердикт **сдавать** — 11.12

### ASK (закрыты 11.12)

- [x] **Папка:** `solution/lab2/`
- [x] **CollisionData:** brndmgd + техдолг + ноутбук (id 17)
- [x] **После Move:** Macro UpdateSpatial→Check; без врезки в `MoveCommand`; авто-hooks в квант не MUST
- [x] **Проскакивание:** две смещённые сетки
- [x] **Типы:** `ICollidable` на существующих; отдельный `Ship` не обязателен
- [x] **Планета / `point.txt`:** только геометрия точки; планета вне сдачи до канона

### Вне scope ЛР 4

- Планета как игровой объект (шторминг D п.5) до канона; обязательный класс `Ship`; врезка checker в `MoveCommand`; вариант «только соседние квадранты» (не выбран)
- Астероиды (D п.4), окончание матча / рейтинг (E), реплей (F), лобби (B/C)
- Перепись Soft/Hard / hashing / Endpoint / login
- `IMovable` / копирование peer collision JSON-rules как закон
- Выдуманные размеры сектора / performance SLO без текста ЛР
- Обязательный duplex/WebSocket; 2PC макросов
- UI-клиент как AC
- Авто-hooks collision в `BeginGameQuantum` (не MUST этой сдачи)

### Критерии приёмки (ориентир)

- [x] UpdateSpatial → index (две смещённые сетки) — тесты DualGrid / Update — 11.12
- [x] CheckCollision без правила → объекты остаются — тест — 11.12
- [x] CheckCollision по правилу → Remove — тест — 11.12
- [x] MoveCommand не знает CollisionData; склейка `MoveAndCollide` — тесты — 11.12
- [x] Resolve `Commands.MoveAndCollide` / Move не подменён — тест IoC — 11.12
- [x] Нет `IMovable`, обязательного `Ship`, планеты — код
- [x] coverage > 90% локально (~95.6%); формальный `/check-lab … solution` → **сдавать**

Делает студент руками:
- [x] issue → ветка → PR во внешний репо — [#4](https://github.com/mm-shkurin/ooand_spaceship/issues/4) / [#5](https://github.com/mm-shkurin/ooand_spaceship/pull/5), ветка `lab4/collision`, net10 — 11.12; CI **success** (run 48831612839)

Отчёт: нет (сдача через GitHub issue → PR → CI).

Проверка запуском: `dotnet test OOAD/solution/lab2/Lab2.sln`. TFM net10.0 + Common net8 / CI 10.0.x.

Вне курса (общие знания с пометкой):
- Алгоритм uniform grid (две сетки) / precomputed tables — ориентир brndmgd + id 14/17 + пометка в log
- Формат `CollisionData/*.txt` — временно brndmgd (решение 11.12) до канона преподавателя

## Предложения Speakr → ЛР 4

Обновлено: 2026-12-11 22:33. Источники: `work/14-*`, `work/17-*` (`status: accepted`). Карта: `materials/notes/speakr/work/CODE_MAP.md`.

**ASK закрыты 11.12** (студент «согласен»). Чекбоксы MUST реализации по-прежнему не отмечать из Speakr — только решения ниже.

### Ответы студента (закрытие ASK)

| ASK | Решение | Опора |
|---|---|---|
| Папка | `solution/lab2/` | как ЛР 3 |
| CollisionData | brndmgd + техдолг + ноутбук в PR | id 17; ветка point/ship/torpedo |
| После Move | Macro Move→UpdateSpatial→Check; **не** врезка в MoveCommand; hooks в квант не MUST | карта/спека 09 + дух id 14 |
| Проскакивание | **две смещённые сетки** | id 14 (основной ответ пары) |
| Типы | `ICollidable` на существующих; `Ship` не обязателен | ISP/ПЗ + пары фигур id 17 |
| point.txt | геометрия точки, **не** планета | id 17 vs шторминг D п.5 |

### Дополнительно из Speakr (план, не новые ASK)

- **id 17:** ноутбук Python в PR — в критериях сдачи.
- **id 14 SHOULD:** trie для прав — рефакторинг ЛР 3, не блокер collision.
- Риски invent (круг-квадрат вместо point/ship/torpedo; смещение 5,5 без привязки к max speed; один общий файл пар) — остаются в силе при коде.

## Предложения Speakr → инфра / PR2–3 (ids 6, 11, 15)

Обновлено: 2026-12-11. Источники: `work/15-*`, `work/06-*`, `work/11-*` (`status: accepted`). Карта строк: `materials/notes/speakr/work/CODE_MAP.md`.

**Волна A — контекст инфраструктуры и стиля (Game / Macro / IoC), а не бланк коллизий ЛР 4.** Блок «Предложения Speakr → ЛР 4» (ids 14/17) **не заменяется**. Новых кандидатов на закрытие ASK карты ЛР 4 из 6/11/15 **нет**; повтор мотивации «коллизия внутри Move» уже учтён в вопросе 1 блока 14/17. Чекбоксы MUST и ASK карты **не трогать**.

### Что уже есть в `solution/lab2/` (сверка Grep)

- **id 15:** `GameInstance`, `GameScope`/`ScopedCommand`, `ICommandReceiver`, repo через IoC (`Game.Registry.*`), Endpoint → Resolve, Shoot Macro — статус в CODE_MAP в основном **есть**; UUID как 128-бит — по-прежнему **нет** (как у id 14); пример scopes «Move+collision» — **конфликт** с инвариантом карты ЛР 4 (отдельная `CheckCollision`), не acceptance.
- **id 6:** `MacroCommand` + регистрация IoC, тесты исключения/пустого набора, запрет Singleton — **есть**; имя `SimpleMacroCommand` — **нет** (в коде `MacroCommand`); снова **конфликт** «коллизия в определении Move» vs отдельная команда карты.
- **id 11:** `AutoRegistrar`/`.txt`, `IMovingObject` (не `IMovable`), DI в ctor, `new` только в стратегиях, Rotate как Turn-упражнение — **есть**. Согласуется с уже зафиксированным CODE_STYLE / PR 1–3.

### Риски invent (если трактовать волну A как ТЗ ЛР 4)

- Поднять в MUST карты коллизий пример id 15/6 «collision внутри Move» — ломает OCP/спеку 09 и уже открытый ASK «врезка в квант».
- Переименовать `MacroCommand` → `SimpleMacroCommand` или тащить undo-макро только из пары — вне текущего канона сдачи.
- Invent AC «0 строк в отчёте агента» (id 11 C14) или Linux `nice`/приоритеты планировщика (id 15) как критерии ЛР.
- Считать Speakr бланком репозитория/Game заново — ЛР 3 и PR 2 уже сданы; волна A подтверждает контекст, не открывает перепись.

### `questions_to_user`

Новых вопросов к студенту из ids 6/11/15 нет. Достаточно ответов на пять пунктов в блоке «Предложения Speakr → ЛР 4».

## Предложения Speakr → PR 2 / сервер (ids 3, 4, 28)

Обновлено: 2026-12-11 21:53. Источники: `work/3-*`, `work/4-*`, `work/28-*` (`status: accepted`); **27** = stub `duplicate_of` 3 — **не** маппить отдельно. Карта: `materials/notes/speakr/work/CODE_MAP.md`.

**Контекст уже сданного PR 2 (и смежного PR 3 Start/Stop), не бланк ЛР 4.** Блоки «→ ЛР 4» и «→ инфра / PR2–3 (6/11/15)» **не заменяются**. ASK карты ЛР 4 **не закрывать**. Чекбоксы MUST/ASK карты ЛР 4 **не трогать**. Новых кандидатов на закрытие ASK коллизий из 3/4/28 **нет**.

### Что уже есть в `solution/lab2/` (сверка Grep)

- **id 3:** `GameScheduler.PreferNext`, две очереди (Worker Channels vs `GameInstance` `Queue`), `ScopedCommand`/квант, `GameSnapshot`+`MigrateGame`, Soft/Hard, Create — в CODE_MAP в основном **есть**. Мультисервер / «змей-горыныч» / лимит 50 мс — **нет** (вне текущего PR 2).
- **id 4:** `GameInstance` без доменной конкретики, квант, GameScope, Endpoint→Resolve, `ICommandReceiver` vs Endpoint — **есть**; Stop O(1) через Empty — **есть** в PR 3 (`Start`/`Stop`/`CommandInjectable`). t1+t2 как AC — **конфликт**/не acceptance.
- **id 28:** `TrySend`, `ConsistentHashRing`+catalog, раздельный receiver, планировщик+квант — **есть**. Явный хеш клиенту после migrate / codegen-цепочка `if` роутера — **нет** (hash ring вместо if; клиентский контракт не расширяли).

### Кандидаты ASK (не ЛР 4 — долг / защита / сервер)

| Тема | Что говорит Speakr | Якорь | Рекомендация агента |
|---|---|---|---|
| **Мультисервер / клиентский список** | Клиент держит список; прокси «пересылай туда»; целые серверы не мигрируем | id 3 C6–C7 | **Не поднимать в MUST** до отдельного решения; PR 2 = один процесс |
| **Duplex / тонкий Endpoint** | Разгрузка read-loop; t1+t2; HTTP — пример | id 4 C12, id 28 C5–C7 | Уже долг ПЗ 3 (WebSocket vs HTTP); не invent AC throughput |
| **Хеш клиенту после migrate** | Агент получает hash при connect; обновлять после переноса | id 28 C14 | **Кандидат вопроса** к продукту/клиенту; сейчас `X-Game-Id` + ring на сервере |
| **Codegen if роутера** | Рукописный switch запрещён; генерация константных if ок | id 28 C15 | **Не invent**: у нас `ConsistentHashRing` — достаточно для сдачи PR 2 |

### Риски invent

- Тащить мультипроцессный SoftStop / «другой игровой сервер» буквально из id 3 при уже зафиксированном Worker↔Worker.
- Поднять t1+t2 / «100k→5k msg/s» / 50 мс в критерии приёмки.
- Считать Speakr бланком переписи PR 2 (уже сдан) или Карты ЛР 4.
- Рукописный/сгенерированный лес `if` роутинга без нужды — ломает смысл hash ring и CODE_STYLE для рукописного кода.
- Путать Endpoint и `ICommandReceiver`; регистрировать команды «на лету» с клиента.

### `questions_to_user`

1. Долг **duplex/WebSocket** и клиентский список серверов (id 3/4/28) — поднимаем отдельной историей после ЛР 4 или оставляем «открытый долг» без срока?
2. Нужен ли клиенту **явный worker/hash** в ответах после `MigrateGame`, или достаточно текущего `X-Game-Id` + серверный ring?

(Ответы **не** блокируют ASK ЛР 4 / plan коллизий.)

## Предложения Speakr → Command / TDD / SOLID (ids 7, 8, 9)

Обновлено: 2026-12-11 22:03. Источники: `work/07-*`, `work/08-*`, `work/09-*` (`status: accepted`). Карта: `materials/notes/speakr/work/CODE_MAP.md`.

**Волна C — контекст стиля: Command · TDD · интерфейсы/SOLID (`IMovingObject` / Adapter), не бланк коллизий ЛР 4.** Блоки «→ ЛР 4» (14/17), «→ инфра / PR2–3» (6/11/15) и «→ PR 2 / сервер» (3/4/28) **не заменяются**. Новых кандидатов на закрытие ASK карты ЛР 4 из 7/8/9 **нет**; collision ASK остаются в блоке 14/17. Чекбоксы MUST и ASK карты **не трогать**. Не invent AC CollisionData из C12 id 9.

### Что уже есть в `solution/lab2/` (сверка Grep)

- **id 7:** `ICommand` + конкретные команды, DI в ctor (`MoveCommand(IMovingObject)`), тесты исключений без Location/Velocity, запрет `switch`/`enum` как абстракции в `CODE_STYLE` — в CODE_MAP в основном **есть**. SRP «одна абстракция движения» = `IMovingObject` (иллюстрация пары). UI/callback/qsort — мотивации, не deliverable.
- **id 8:** пакет `Tests/` с Arrange/Act/Assert и моками портов — **есть**; тесты со 2-й ЛР — **есть**. ε для float — **нет** (`Vector` на `int[]`). TDD red–green–refactor и покрытие классов эквивалентности для collision — **TBD new** (дисциплина процесса, не AC формата файлов).
- **id 9:** порты `IMovingObject` / `IRotatingObject` / `IShooter`, `AutoRegistrar` Adapter из `.txt` — **есть** (согласуется с id 11). Доменное «коллизия → выход» (C12) — **нет** в коде и **≠** AC Карты. SOLID-фильтр при новых портах ЛР 4 — практика (**TBD new**), не invent бланка.

### Кандидаты ASK (не ЛР 4)

Новых кандидатов на закрытие ASK коллизий из 7/8/9 **нет**.

### Риски invent

- Поднять C12 («коллизия → уходят из игры» / силуэты) в MUST/CollisionData AC без канона ветки и ответов на блок 14/17.
- Считать ε-сравнения float обязательными при текущих целочисленных `Vector` / без вещественных величин в сдаче.
- Invent «все тесты ЛР 4 только TDD-ритуал» или квадратное уравнение как предмет решения.
- Писать `MovingObjectAdapter` руками вопреки C26 / AutoRegistrar.
- Закрывать ASK «врезка в Move» или другие ASK 14/17 ссылкой на волну C — **нельзя**.

### `questions_to_user`

Новых вопросов к студенту из ids 7/8/9 нет. Достаточно ответов на пять пунктов в блоке «Предложения Speakr → ЛР 4».

## Предложения Speakr → паттерны / Builder·Bridge·Prototype (ids 29, 30, 32)

Обновлено: 2026-12-11 22:03. Источники: `work/29-*`, `work/30-*`, `work/32-*` (`status: accepted`). Карта: `materials/notes/speakr/work/CODE_MAP.md`.

**Теория порождающих/структурных (Builder, Bridge, Prototype) + критика Singleton — не бланк коллизий ЛР 4.** Блоки «→ ЛР 4», «→ инфра», «→ PR 2 / сервер», «→ Command / TDD / SOLID» **не заменяются**. ASK коллизий **не закрывать**. Чекбоксы MUST/ASK карты ЛР 4 **не трогать**. Новых кандидатов на закрытие ASK коллизий из 29/30/32 **нет**.

### Что уже есть в `solution/lab2/` (сверка Grep)

- **id 29:** изоморфизм «чтение матрицы ↔ игровые операции» — язык защиты поверх `MoveCommand`/`RotateCommand` (**есть** как смысл). `MatrixBuilder` / HighTriangle / макро-билдер матриц — **нет** (TBD практика/зачёт). `StringBuilder` только в `AutoRegistrar` (инфра). Prototype/`clone` — **нет**. Singleton в записи — не запрет пары; запрет solution — из progress.
- **id 30:** Bridge как `CommandInjectable` / Start→Empty (**есть**, PR 3). Порт матрицы через `impl` / смена представления по исключению — **нет** (TBD new, не collision). GoF Prototype — **нет** (`Vector` array `.Clone()` не считать).
- **id 32:** Singleton не как GoF-класс, а lifecycle IoC; в коде GoF Singleton **нет** (**есть** соответствие запрету). Builder-каркас (этапы, Result вне интерфейса, композиция) — **нет** в домене. `clone`/ICloneable — **нет**. `TorpedoFactory` вынесена (**есть** дух C10 SRP).

### Кандидаты ASK (не ЛР 4 — практика / защита / соседние задачи)

| Тема | Что говорит Speakr | Якорь | Рекомендация агента |
|---|---|---|---|
| **MatrixBuilder на практике** | `beginRow`/`cell`; Result вне интерфейса; HighTriangle / диагональ / низ; макро-билдер | id 29 C14–C18, C21; id 32 C11–C14 | **Не MUST ЛР 4**; кандидат отдельной практики/зачёта — спросить, нужна ли папка вне SpaceBattle |
| **Мост матриц (`impl`)** | диагональ→треугольник→полная; `next_impl`; без цикла попыток | id 30 C20, C22, C25–C27 | **Не invent в collision**; отдельная задача / deferred-matrix соседство — только после явного «да» |
| **Prototype в SpaceBattle** | `clone` при неизвестном типе / дорогом создании | id 30 C2; id 32 C16–C18 | **Не MUST** до ветки/task; запрет type-switch копирования — если появится Clone |
| **Singleton** | не самостоятельный паттерн; IoC strategy; «вообще не используйте» | id 32 C5–C7 | Уже запрет progress — **подтверждение**, не новый ASK |

### Риски invent

- Тащить `MatrixBuilder` / формулы матриц / Кэртана в MUST карты ЛР 4 или в `CheckCollision`.
- Считать injectable Bridge = бланк смены spatial-index impl без задачи.
- Добавить GoF Singleton «для демо пары» — запрещено solution.
- Composite из хвоста порождающих/структурных — запрещён solution (id 32 FORBIDDEN учёта).
- Закрыть ASK коллизий или invent collision MUST из этих digests.

### `questions_to_user`

1. Нужна ли отдельная практика **MatrixBuilder** / мост матриц (ids 29/30) вне SpaceBattle (например рядом с `deferred-matrix`), или только язык защиты?
2. Появится ли в ближайших ветках **Prototype/`clone`** для игровых объектов, или оставляем «нет до task»?

(Ответы **не** блокируют ASK ЛР 4 / plan коллизий.)

## Предложения Speakr → теория / сложность / серверы (ids 18, 23, 25)

Обновлено: 2026-12-11 22:14. Источники: `work/18-*`, `work/23-*`, `work/25-*` (`status: accepted`). Карта: `materials/notes/speakr/work/CODE_MAP.md`.

**Волна E — теория абстракции/морфизмов (18), виды сложности (23), вертикальный масштаб + эволюция серверов (25).** Блоки «→ ЛР 4», «→ инфра», «→ PR 2 / сервер» (3/4/28), «→ Command / TDD / SOLID», «→ паттерны» **не заменяются**. ASK коллизий **не закрывать**. Чекбоксы MUST/ASK карты ЛР 4 **не трогать**. SoftStop/HardStop **уже решены** (progress + id 3) — из 25 **не** invent заново. Новых кандидатов на закрытие ASK коллизий из 18/23/25 **нет**; аналогии C21 (линейность/деревья) — **только вопросы**, не MUST.

### Что уже есть в `solution/lab2/` (сверка Grep)

- **id 18:** обобщение через порты/`ICommand`/`MacroCommand` (**есть**, C24). Формальные сюръекции/кольца вычетов — язык защиты, не runtime. `Vector` на `int[]` согласуется с «переполнение как гомо≠изо»; float-округление в коде **нет**.
- **id 23:** выбор структур (`Dictionary` repo, `HashSet` grants, bounded Channels) — **есть** как практика C5–C6. «Серебряной пули нет» / не раздувать WorkerCount как MUST — **есть** как ban курса. Степенная кривая / Agile-философия / ROI / COBOL — только объяснительный слой.
- **id 25:** событие→очередь игры→квант (**есть**, C24; **cross-ref** id 3/4). Актор/mailbox (**есть** смысл через id 4). Soft/Hard/Migrate/hash — **не дублировать** (см. блок 3/4/28). Keep-alive / POSIX `select` / «миллион подключений» — **нет**. Event loop vs sync `Execute` в кванте — **конфликт**/осторожность C22–C25. FAT/B-tree → spatial index — **TBD new**, без invent.

### Кандидаты ASK (не ЛР 4 — защита / долг / размышление)

| Тема | Что говорит Speakr | Якорь | Рекомендация агента |
|---|---|---|---|
| **Язык абстракции на защите** | Буч + формальная сюръекция; морфизм/гомо/изо; обобщение | id 18 C6–C7, C14–C24 | **Не MUST карты**; готовить формулировки к защите |
| **Виды сложности** | Буч; ключевая = скорость разработки; верт. масштаб → 25; нет серебряной пули | id 23 C1, C10–C11, C17 | Язык курса; не AC solution |
| **Keep-alive / неблок. I/O** | разгрузка accept; select→деревья; event loop | id 25 C18–C22 | **Не invent** в PR 2 (сдан); долг только если отдельная история |
| **Линейность vs деревья ↔ spatial** | FAT линейный → потолок; B-tree масштаб | id 25 C21 | **Вопрос на размышление** при ASK ЛР 4; **не** collision MUST |

### Риски invent

- Поднять Soft/Hard/Migrate/«поток на запрос» лимиты (~100 клиентов) в AC из id 25.
- Invent collision MUST / trie / spatial из C21 или id 18.
- Считать float-ε / кольца вычетов обязательными в SpaceBattle.
- Дублировать строки Worker/Channels/актор уже закрытые блоком 3/4/28 как «новые» требования.
- Закрыть ASK ЛР 4 ссылкой на волну E.

### `questions_to_user`

1. Держим ли **C21 (линейность vs деревья)** только как фон к открытым ASK spatial index, без новых чекбоксов Карты?
2. Нужна ли отдельная история про **keep-alive / duplex I/O** (id 25 C18–C20) после ЛР 4, или оставляем «нет до task» (как в блоке 3/4/28)?

(Ответы **не** блокируют ASK ЛР 4 / plan коллизий.)

## Предложения Speakr → Macro / Stop (id 16)

Обновлено: 2026-12-11 22:15. Источник: `work/16-реализация_макрокоманд_и_остановки_операций/` (`status: accepted`). Карта: `materials/notes/speakr/work/CODE_MAP.md`.

**Короткий фрагмент пары про Macro / `SendCommand` / `Injectable` / O(1)-stop.** **Overlap** с id **6** (Macro/IoC) и id **15** (агрегат/Macro) + Soft/Hard уже в id **3/4** — **не** новый Soft/Hard, **не** бланк коллизий. Блоки «→ ЛР 4», «→ инфра / PR2–3», «→ PR 2 / сервер», «→ Command / TDD / SOLID», «→ паттерны», «→ теория» **не заменяются**. ASK коллизий **не закрывать**. Чекбоксы MUST/ASK карты ЛР 4 **не трогать**. Новых кандидатов на закрытие ASK коллизий из 16 **нет**.

### Что уже есть в `solution/lab2/` (сверка Grep)

- `CommandInjectableCommand` / `ICommandInjectable.Inject` — **есть** (разрыв цикла C6).
- `SendCommand`, `MacroCommand`, `StartCommand` (Macro + Send self) — **есть**.
- `StopCommand` → Inject `EmptyCommand`; `Actions.Start` / `Actions.Stop` — **есть** (O(1)-stop C8–C10).
- Явное «удалить ссылку у объекта» после stop (C11) — **нет** (остаётся Inject Empty).
- Soft/Hard пула ≠ domain Stop — **есть** (XML-doc `StopCommand`; канон id 3).

### Кандидаты ASK (не ЛР 4)

Новых кандидатов на закрытие ASK коллизий из id 16 **нет**. Overlap «коллизия внутри Move» уже в блоке 14/17 / инфра — **не** дублировать.

### Риски invent

- Поднять Speakr 16 в MUST карты ЛР 4.
- Перепутать domain Stop с Soft/Hard и переписать пул.
- Invent AC из обрыва «в условии» (C12) без бланка.

### `questions_to_user`

Нет. (Ответы **не** нужны для ASK ЛР 4.)

## Предложения Speakr → защита / вклад (id 31)

Обновлено: 2026-12-11 22:15. Источник: `work/31-защита_проекта_и_распределение_работы/` (`status: accepted`). Карта: `materials/notes/speakr/work/CODE_MAP.md`.

**Орг и защита командного проекта** (формат зачёта, видимость вклада, docs в репо) — **не** бланк ЛР 4 / SpaceBattle / коллизии. Предыдущие блоки Speakr **не заменяются**. ASK коллизий **не закрывать**. Чекбоксы MUST/ASK карты **не трогать**. Новых кандидатов на закрытие ASK коллизий из 31 **нет**.

### Что уже есть / чего нет

- Процесс: чтение кода → ~7 мин рассказ → вопросы; отдельного зачёта нет — **орг** (C4/C6), не `solution/`.
- Вклад по git history / не «всё от одного» / польза тройки с LLM (C9, C14) — **практика команды**, не AC Game.
- SHOULD: roadmap / задачи / `agents.md`, демо до защиты (C1, C11) — в code-map **нет** как обязательных файлов учёта ЛР 4.
- Персоналии / чужие ветки/PR на паре — **не** копировать в репозиторий учёта.

### Кандидаты ASK (не ЛР 4)

| Тема | Что говорит Speakr | Якорь | Рекомендация агента |
|---|---|---|---|
| **Docs в корне репо** | задачи, roadmap, `agents.md` | C1 | SHOULD орг; не MUST Карты ЛР 4 |
| **Демо до защиты** | показать запуск заранее | C11 | Процесс сдачи; не collision AC |

### Риски invent

- Закрыть ASK ЛР 4 или invent collision MUST из id 31.
- Тащить состояние чужого репо / имена одногруппников в учёт.

### `questions_to_user`

Нет. (Ответы **не** блокируют ASK ЛР 4 / plan коллизий.)

## Предложения Speakr → изолированный агент (id 13)

Обновлено: 2026-12-11 22:15. Источник: `work/13-изолированный_агент_для_детского_программирования/` (`status: accepted`). Stub **22→13** — **не** маппить отдельно. Карта: `materials/notes/speakr/work/CODE_MAP.md`.

**Вне SpaceBattle / вне бланка коллизий ЛР 4:** архитектура изолированного агента для детского программирования (локальный Docker, состояние на сервере, сайт+pull+WebSocket). Предыдущие блоки Speakr **не заменяются**. ASK коллизий **не закрывать**. Чекбоксы MUST/ASK карты ЛР 4 **не трогать**. Новых кандидатов на закрытие ASK коллизий из 13 **нет**.

### Что уже есть в `solution/lab2/`

- Ничего из контура «детский агент / песочница / матчмейкинг детей» — **нет** (и не предлагать в `solution/` без явного решения пользователя).
- Endpoint матча / Worker — **другой** продукт; не смешивать с C2–C10 id 13.

### Кандидаты ASK (не ЛР 4 — отдельный продукт)

| Тема | Что говорит Speakr | Якорь | Рекомендация агента |
|---|---|---|---|
| **Изоляция агента** | Docker/песочница; чужой код не в игровом сервере | C4–C5 | Только если отдельный проект; **не** ЛР 4 |
| **Сервер состояния vs локальные приказы** | иначе читерство | C6, C8 | Архитектура продукта; не collision AC |
| **Сайт + pull + WebSocket** | загрузка/старт | C9–C10 | TBD new вне lab2 |

### Риски invent

- Поднять MUST id 13 в «Карту ЛР 4» или писать Docker-агента в `solution/lab2/`.
- Маппить stub 22 отдельно от канона 13.
- Invent AC из мотивационного примера стажировки (C16).

### `questions_to_user`

Нет. (Ответы **не** блокируют ASK ЛР 4 / plan коллизий.)

## Предложения Speakr → исключения / FQN / генерация (ids 5, 12, 2)

Обновлено: 2026-12-11 22:17. Источники: `work/5-обработка_исключений_и_принципы_solid/`, `work/12-уникальность_имён_классов_и_архитектура_команд/`, `work/2-ооп,_лабораторные_и_генерация_кода/` (`status: accepted`). Stubs **19→2**, **21→12** — не маппить отдельно. Карта: `materials/notes/speakr/work/CODE_MAP.md`.

**Волна F — стиль + codegen + exception handlers** (SOLID/исключения, FQN/`AutoRegistrar`, политика LLM/генерации), **не** бланк коллизий ЛР 4. Предыдущие блоки Speakr **не заменяются**. ASK коллизий **не закрывать**. Чекбоксы MUST/ASK карты ЛР 4 **не трогать**. Новых кандидатов на закрытие ASK коллизий из 5/12/2 **нет**.

### Что уже есть в `solution/lab2/` (сверка Grep)

- **id 5:** `IExceptionHandler` + `TraceExceptionHandler`; квант ловит `catch (Exception)` и делегирует handler — **есть** (C16). Worker — `catch` + `_onError`/Trace — **есть**. Словарь стратегий команда×исключение → команда-фикс / `RepeatCommand` — **нет** (C26–C28). RAII `using` / `IDisposable` (scopes, Worker) — **есть**.
- **id 12:** `AutoRegistrar`: FQN точки→`_`, `*Command` + ctor(1× interface), две регистрации (адаптер + фабрика команды), макро вне авто-пути — **есть** (C5, C14–C15, C23–C24, C27). Префикс ключей `Commands.`/`Adapters.`, не дословное `Commons`+«Команда» — **конфликт**/частичное совпадение с C25–C26.
- **id 2:** OCP «дописывать» / IoC, макро-политики (`MacroCommand`, Shoot) — **есть** (C8, C16). EventStorming-карточки / полный продукт «регистрация+рейтинг» — **нет** в lab2 (C14, C20). Политика «прочитал сгенерированное» — процесс сдачи, не AC кода.

### Кандидаты ASK (не ЛР 4)

Новых кандидатов на закрытие ASK коллизий из 5/12/2 **нет**.

### Риски invent

- Поднять Speakr 5/12/2 в MUST карты ЛР 4 или invent CollisionData / handler-реестр как AC коллизий.
- Считать текущий `TraceExceptionHandler` «недоделкой» и invent полный словарь стратегий без бланка/PR.
- Переименовать IoC-ключи под дословное `Commons`/`Команда` вопреки уже сданному `AutoRegistrar`.
- Закрывать ASK 14/17 ссылкой на волну F — **нельзя**.

### `questions_to_user`

Нет. (Ответы **не** нужны для ASK ЛР 4.)

## Предложения Speakr → IoC / Macro (id 10)

Обновлено: 2026-12-11 22:24. Источник: `work/10-ic-контейнер_и_макрокоманды_в_ооп/` (`status: accepted`). Stub **24→10** — **не** маппить отдельно. Карта: `materials/notes/speakr/work/CODE_MAP.md`.

**Мотивация IC/IoC + Macro** (устойчивый Resolve call-site, макро ⊆ команда, топливо/конфиг вместо switch). **Overlap** с id **6** (Macro/IoC hands-on), **11** (Resolve/Register), **15** (Game+IoC), **16** (Macro/Stop) — **не** новый Soft/Hard, **не** бланк коллизий. Блоки «→ ЛР 4» и прочие Speakr **не заменяются**. ASK коллизий **не закрывать**. Чекбоксы MUST/ASK карты ЛР 4 **не трогать**. Новых кандидатов на закрытие ASK коллизий из 10 **нет**.

### Что уже есть в `solution/lab2/` (сверка Grep)

- `Ioc.Resolve` / `Commands.Move` (+ Register*) — **есть** (C6; API курса, не STT `biogresolve`).
- Контейнер скрывает состав (move / macro) — **есть** (`MacroCommand`, Shoot Macro, Register IoC) (C14–C15).
- Запрет switch/флажков как абстракции вариативности — **есть** в `CODE_STYLE` / политике IoC (**cross-ref** 6/7).
- Стратегия/конфиг «есть топливо / нет» / Move+fuel Macro — **нет** (C16; как строка fuel у id 14 — вне collision AC).
- Asides zlib / «хитрый кадр» / аксиомы языка — **не** deliverable.

### Кандидаты ASK (не ЛР 4)

Новых кандидатов на закрытие ASK коллизий из id 10 **нет**. Overlap «коллизия внутри Move» / топливо уже в блоках 14/17 и инфра 6/15 — **не** дублировать.

### Риски invent

- Поднять Speakr 10 в MUST карты ЛР 4 или invent Soft/Hard / CollisionData из мотивации топлива.
- Канонизировать STT `biogresolve` / «IC» вместо IoC `Resolve` (сверка с 6/11).
- Править `MoveCommand` вместо макро; флажковый switch «корабль/ракета/метеорит».
- Маппить stub 24 отдельно от канона 10.

### `questions_to_user`

Нет. (Ответы **не** нужны для ASK ЛР 4.)

## Предложения Speakr → рамка курса / ИИ (id 1)

Обновлено: 2026-12-11 22:24. Источник: `work/1-ии_и_объектно-ориентированное_программирование/` (`status: accepted`). Карта: `materials/notes/speakr/work/CODE_MAP.md`.

**Вводная / теория:** политика ИИ, объяснимость, вычислимость → методологии → ООП (актор, наследование). **Не** бланк ЛР 4 / SpaceBattle / коллизии. Overlap политики с id **2**, объяснимости/защиты с id **31** — здесь сильнее рамка курса и теория. Предыдущие блоки Speakr **не заменяются**. ASK коллизий **не закрывать**. Чекбоксы MUST/ASK карты **не трогать**. Новых кандидатов на закрытие ASK коллизий из 1 **нет**.

### Что уже есть / чего нет

- Объяснить по-русски + обязательный ИИ с ускорением — **процесс** сдачи/защиты (C1, C3–C4); не AC `solution/`.
- Архитектуры под экономию токенов / OCP+IoC — **есть** как рамка курса (`CODE_STYLE`, Register) (C9); **не** collision MUST.
- Объект = состояние + сообщения (+ spawn) — **есть** концептуально (Worker / `GameInstance`; **cross-ref** id 4) (C20–C21).
- Бём–Якопини, проблема остановки, continuum, квадрат/прямоугольник, «три буквы» — **теория/политика**, не артефакты ЛР.
- Детали генерации/EventStorming — у id **2**, не дублировать сюда как AC.

### Кандидаты ASK (не ЛР 4)

Новых кандидатов на закрытие ASK коллизий из id 1 **нет**.

### Риски invent

- Поднять MUST id 1 в «Карту ЛР 4» или invent AC из теоремы Бёма–Якопини / акторной модели / автоматов.
- Считать Speakr бланком переписи политики id 2 или орг id 31.
- Закрывать ASK 14/17 ссылкой на рамку курса — **нельзя**.

### `questions_to_user`

Нет. (Ответы **не** нужны для ASK ЛР 4.)

## Проверка ЛР 4 (plan, 2026-12-07)

Вердикт: **доработать карту**. HIGH=1 (открытые ASK) — **снято 11.12** (ASK закрыты; повтор plan → начинать).

## Проверка ЛР 4 (plan, 2026-12-11)

Вердикт: **начинать**. HIGH=0. MED закрыты студентом 11.12 («давай» = рекомендации / ПЗ).

HIGH: нет.

MED:
- [x] Порядок UpdateSpatial → Check — Macro после Move — 11.12
- [x] Proxy в ЛР 4 **не MUST** — 11.12
- [x] Планета vs `point.txt` — вне scope — 11.12
- [x] Адаптер `ICollidable`: `.txt`/AutoRegistrar (ПЗ 2) — 11.12
- [x] Destroy = только `Game.Registry.Remove` — 11.12
- [x] Ключ Macro: `Commands.MoveAndCollide` (Move не трогать) — 11.12
- [x] CollisionData FS → **Facade** — 11.12
- [x] Геометрия/trie vs исход «кто кого» — разделены в Решениях — 11.12
- [x] Trie / 4 числа / межтиковые / ноутбук — в критериях карты / реализации — 11.12
- [x] Тип коллизии без `Ship`: `ICollidable.CollisionType` — 11.12

`questions_to_user`: нет (MED закрыты).

## Проверка ЛР 4 (solution, 2026-12-11)

Вердикт: **сдавать**. HIGH=0. MED=5 (не блокер `готова`; желательно до внешнего PR).

HIGH: нет.

MED:
- [ ] CODE_STYLE: `if`/`?:` в PrecomputedCollisionChecker / UniformGrid / OutcomeTable — рефактор или пометка «инфра» + защита
- [ ] CODE_STYLE: `.ToList().ForEach` — как у `MacroCommand` (допустимый паттерн курса; не блокер)
- [x] Тест property-bag + адаптер `ICollidable` — 11.12
- [x] E2E: `CreateDefault` + FileFacade + `ship_torpedo.txt` — 11.12
- [x] CollisionData — техдолг-сэмпл указан в issue/PR #4/#5 — 11.12

LOW: внешний issue→PR ещё не сделан (руками студента).

Acceptance (скептик):
- [x] `dotnet test` 152 OK
- [x] line coverage > 90% (~95.6%)
- [x] Dual grid / без правила / с Remove / Move чистый / MoveAndCollide / без Ship·IMovable·планеты
- [ ] Внешний PR + CI — студент

`questions_to_user`:
1. CI внешнего PR — net10 или net7?
2. Статус `сдана` только после внешнего PR (как ЛР 3)?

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
