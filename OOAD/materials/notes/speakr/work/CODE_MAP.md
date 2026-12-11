# Speakr → code map

Обновлено: 2026-12-11 22:24
Правило: Speakr не бланк ЛР; строки — гипотезы до закрытия ASK / канона.
Канон путь: `materials/notes/speakr/work/CODE_MAP.md`.
Ids 29/30/32 — порождающие/структурные (Builder·Bridge·Prototype); **не** бланк коллизий ЛР 4.
Ids 18/23/25 — теория абстракции / виды сложности / вертикальный масштаб+серверы; Soft/Hard уже в id 3; коллизии ASK open — без invent MUST.
Id **16** — Macro/`Send`/`Injectable`/O(1)-stop; **overlap** id 6/15 + Soft/Hard id 3/4 — не новый Soft/Hard, не collision ASK.
Id **31** — защита/вклад/орг; **не** SpaceBattle / не ЛР 4 blank.
Id **13** — изолированный агент (детское программирование); **вне** SpaceBattle; stub **22→13**.
Ids **5/12/2** — Wave F: исключения·SOLID + FQN/`AutoRegistrar` + политика codegen/LLM; **не** бланк коллизий ЛР 4; stubs **19→2**, **21→12**.
Id **10** — IC/IoC + Macro (топливо/конфиг); **overlap** 6/11/15/16; stub **24→10** — не маппить отдельно; **не** Soft/Hard / collision ASK.
Id **1** — рамка курса / ИИ / теория ООП; **не** бланк ЛР 4; overlap политики с id **2**, объяснимости с id **31**.

| Speakr id | Тезис | class | Куда в коде | Статус | Заметка |
|---|---|---|---|---|---|
| 14 | Авторизация (права), не аутентификация | ban/definition | `solution/lab2/Game/Models/TreeAuthorizer.cs`, `AuthorizedCommand.cs` | есть | Login отдельно от `IAuthorizer` |
| 14 | Тройка субъект–объект–действие | procedural | `TreeAuthorizer` + `GamePermissions.*` | есть | Ключ user/object/action |
| 14 | Префиксное дерево прав (SHOULD) | procedural | `TreeAuthorizer` | конфликт | Сейчас `HashSet`; trie — не MUST ЛР 4 |
| 14 | UUID 128 бит (SHOULD) | factual | `GameObject`, `Torpedo` id | нет | Строки/`IdGenerator` |
| 14 | Топливо без исключений | ban | `TBD: Move+fuel Macro` | нет | Вне collision |
| 14 | Шаг коллизии после сдвига в Move | procedural | `MoveCommand.cs` | конфликт | Пара: в Move; карта ЛР 4: отдельная CheckCollision |
| 14 | Квадранты / spatial grid | procedural | `TBD: UniformGridSpatialIndex`, `UpdateSpatialIndexCommand` | нет | |
| 14 | Проскакивание: две сетки или соседи | procedural | `TBD: ISpatialIndex` | TBD new | Выбор студента |
| 14 | Микро / predcalc overview | procedural | id **17** | — | См. work/17-* |
| 14 | `IProcessable` один Resolve | procedural | PR 3 Start/Stop | нет | |
| 17 | Таблицы ситуаций на диск по парам | procedural | `TBD: CollisionData/*.txt` | нет | Пара: круг/квадрат; ветка: point/ship/torpedo |
| 17 | 4 числа + trie lookup | procedural | `TBD: PrecomputedCollisionChecker` | нет | |
| 17 | Relative position/velocity | procedural | checker / `ICollidable` | нет | `Vector`, `Angle` |
| 17 | Python-ноутбук → PR | procedural | `TBD: notebook вне Game/` | нет | |
| 17 | Разные списки для разных пар | procedural | `CollisionData/*` (несколько файлов) | нет | |
| 17 | C# десериализация в trie | procedural | checker + Facade FS | нет | Формат — brndmgd, не Speakr |
| 17 | Межтиковые коллизии | example | генератор ситуаций (ноутбук) | нет | |
| 17 | Не Bloom для «есть» | ban | — | есть | Bloom в проекте нет |
| — | Destroy через repo Remove | procedural | `RemoveGameObjectCommand`, repo | есть | Связка с CheckCollision TBD |
| — | `ICollidable`, IoC collision | procedural | `TBD: lab4 tree` | нет | |
| 15 | Агрегат «игра» = очередь команд + состояние | definition | `Game/Models/GameInstance.cs` | есть | PR 2; не collision |
| 15 | Репозиторий через зависимость, не словарь «в лоб» | ban/procedural | `GameObjectRepository`, IoC `Game.Registry.*` | есть | ЛР 3; caller-owned |
| 15 | `IReceiver` + адаптер, не очередь напрямую | procedural | `ICommandReceiver`, `GameInstance`/`Worker` | есть | PR 1–2 |
| 15 | Scopes: Create + Activate на поток в Execute | procedural | `GameScope`, `ScopedCommand` | есть | PR 1; матч = child scope |
| 15 | Не засорять root scope регистрациями игр | ban | parent vs `RegisterIoCDependencyGameMatch` | есть | ПЗ 4 / ЛР 3 склейка |
| 15 | JSON → Resolve команды (Action + objectId + gameId) | example | Endpoint `POST /commands`, ADR-0005 | есть | Формат пакета — пример пары |
| 15 | UUID 128 бит для id | factual | id объектов/игр | нет | Как у id 14; строки/`IdGenerator` |
| 15 | Цикл обработки `while` + stop | procedural | Worker/квант (инфра) | конфликт | Пара — while; CODE_STYLE домена без while |
| 15 | Fire/shoot: угол → торпеда → StartMove | procedural | `ShootCommand` Macro, Torpedo | есть | ЛР 3 сдана |
| 15 | Пример scopes: Move+fuel/collision в одной игре | example | — | конфликт | Иллюстрация IoC; **не** MUST ЛР 4 / не врезка в Move |
| 6 | Макрокоманда: набор → последовательный Execute | definition | `Game/Commands/MacroCommand.cs` | есть | PR 2 / ЛР 3 |
| 6 | Клиент резолвит Macro по имени, без класса | procedural | `RegisterIoCDependencyMacroCommand` | есть | `Commands.Macro` |
| 6 | Исключение в середине → хвост не выполняется | procedural | `MacroCommand` + `MacroCommandTests` | есть | |
| 6 | Пустой набор команд — без исключения | factual | `MacroCommand` / Empty | есть | `EmptyCommand` отдельно |
| 6 | Имя `SimpleMacroCommand` (много видов макро) | definition | `MacroCommand` | нет | В коде имя без Simple |
| 6 | IoC: Init + Register + Resolve | procedural | Common `Ioc` + `GameScope.EnsureInitialized` | есть | |
| 6 | Singleton — антипаттерн курса | ban | CODE_STYLE / PR 1 Register | есть | Запрет держится |
| 6 | Не переписывать call-site `new`→пул (OCP) | ban | IoC Resolve / стратегии | есть | Политика курса |
| 6 | Коллизия «выгодно» внутри определения Move | example | `MoveCommand` vs `CheckCollision` | конфликт | То же, что id 14 vs карта ЛР 4 |
| 11 | Адаптеры автоген по `.txt`, не руками/не LLM | ban | `AutoRegistrar`, EnsureAdapter | есть | PR 1 канон |
| 11 | `new` только в стратегиях разрешения | ban | стратегии IoC / Register лямбды | есть | CODE_STYLE |
| 11 | Интерфейс `Moving`, не `Movable` | definition | `IMovingObject` | есть | Канон progress; `IMovable` запрещён |
| 11 | DI: адаптер в ctor команды (предпочтительно) | procedural | `MoveCommand(IMovingObject)`, Rotate | есть | |
| 11 | Register/Resolve каскад; смена адаптера = перерегистрация | procedural | `IoC.Register`, RegisterIoCDependency* | есть | |
| 11 | Упражнение пары: Turn в том же стиле | procedural | `RotateCommand` + `.txt` | есть | PR 3 |
| 11 | Рефлексия ≠ стратегия Resolve | definition | AutoRegistrar (ген) vs Resolve | есть | Рефлексия только при генерации |
| 3 | Планировщик выбирает следующую игру/команду | procedural | `GameScheduler.PreferNext` | есть | PR 2; round-robin среди игр с работой |
| 3 | Игра = JSON-слепок для переноса | procedural | `GameSnapshot`, `JsonSerializationFacade`, `MigrateGameCommand` | есть | Worker↔Worker одного процесса (Решения SoftStop) |
| 3 | Очередь Worker ≠ очередь игры; 1 writer / 1 reader | ban/procedural | `Worker` Channels + `GameInstance` `Queue<ICommand>` | есть | DEADLOCK-запрет пары; Praktika |
| 3 | В начале Execute — Activate скоупа игры | procedural | `ScopedCommand` / `BeginGameQuantumCommand` | есть | PR 1–2 |
| 3 | SoftStop без потери; HardStop — экстренно с потерей | ban/procedural | `SoftStopCommand`, `HardStopCommand` | есть | Soft = migrate всех → Complete; Hard = HardKill пула |
| 3 | Управляющая инфра: Create / stop / move игры | procedural | `CreateGameCommand`, Soft/Hard, `MigrateGameCommand` | есть | |
| 3 | Игре нужны scope + очередь (+ квант) | definition | `GameInstance` | есть | Согласуется с id 15 |
| 3 | Клиентская маршрутизация «змей-горыныч» / мультисервер | procedural | — | нет | Вне PR 2 (один процесс); долг duplex/мультисервер |
| 3 | Ждать всех vs лимит ответа (пример 50 мс) | procedural | — | нет | Иллюстрация пары, не AC |
| 4 | Актор: состояние + spawn + сообщения | definition | Worker / `GameInstance` / команды | есть | Концепт пары; use-case ≠ актор |
| 4 | Игра без предметной конкретики; только очередь команд | procedural | `GameInstance` | есть | OCP; домен в командах |
| 4 | Квант: после бюджета не брать новые; добить Execute | procedural | `BeginGameQuantumCommand`, `SchedulerState` | есть | |
| 4 | Скоуп игры в потоке на старте Execute | procedural | `GameScope` / ThreadLocal IoC | есть | |
| 4 | Долгая команда → сама в очередь; Stop O(1) через Empty | procedural | `StartCommand` / `StopCommand`, `CommandInjectable` | есть | PR 3; не переписывать Soft/Hard пула |
| 4 | Endpoint: десериализация → игра/тип; команда уже зарегистрирована | procedural | `CommandEndpoint`, ADR-0005 | есть | Permissions → ЛР 3 `AuthorizedCommand` |
| 4 | Endpoint ≠ Game Receiver | definition | Endpoint vs `ICommandReceiver` | есть | |
| 4 | Тонкий поток чтения; t1+t2 / разгрузка | procedural | Minimal API + `TrySend` | конфликт | Пара — метрики t1/t2; PR 2 AC не требуют; duplex — долг |
| 4 | Регистрация команд «на лету» клиентом | ban | Endpoint Resolve только известных ключей | есть | Запрет держится |
| 28 | Producer–consumer: потокобезопасная очередь фикс. размера | procedural | `Worker` / Channels (`WorkerOptions`) | есть | |
| 28 | Неблокирующая запись; полная → «перегружены» | procedural | `WorkerPool.TrySend` | есть | |
| 28 | Раздельные интерфейсы read/write, не «голая» очередь | procedural | `ICommandReceiver` | есть | |
| 28 | Планировщик → `execute` на квант; не забить вход | procedural | `GameScheduler` + quantum | есть | Приоритет drain Worker vs шаг игры |
| 28 | Роутер 1: хеш → поток/Worker | procedural | `ConsistentHashRing` + `GameCatalog` | есть | Хеш game-id, не codegen-if |
| 28 | Роутер 2: ID игры → очередь записи | procedural | `GamePlacement` / catalog + `TrySendToGameWorker` | есть | IoC Resolve команды — отдельно |
| 28 | Рукописный switch/if роутера запрещён; codegen if ок | ban | hash ring (не цепочка if) | есть | CODE_STYLE; генерация if — не сделана и не MUST сдачи |
| 28 | Справедливый планировщик (хотя бы FIFO) | definition | `PreferNext` round-robin | есть | Starvation — best-effort в карте PR 2 |
| 28 | Явный хеш клиенту при connect / обновление после migrate | procedural | — | нет | Клиентский контракт вне текущего Endpoint |
| — | id **27** = stub `duplicate_of` **3** | — | — | — | Не маппить отдельно |
| — | id **19** = stub `duplicate_of` **2** | — | — | — | Не маппить; канон `work/2-*` |
| — | id **20** = stub `duplicate_of` **11** | — | — | — | Не маппить; канон `work/11-*` |
| — | id **21** = stub `duplicate_of` **12** | — | — | — | Не маппить; канон `work/12-*` |
| — | id **22** = stub `duplicate_of` **13** | — | — | — | Не маппить; канон `work/13-*` |
| 16 | Разрыв цикла Macro↔`SendCommand` через `Injectable` + `Inject` | procedural | `CommandInjectableCommand`, `ICommandInjectable` | есть | PR 3; **cross-ref** id 6/15/30 Bridge |
| 16 | `SendCommand(ICommand, ICommandReceiver)` в слот | procedural | `SendCommand.cs`, `RegisterIoCDependencySendCommand` | есть | C3/C6; контракт с бланком PR |
| 16 | Макро: действие + Send на Injectable; самоссылка после Inject | procedural | `StartCommand` → Macro(body, Send(self)) | есть | C6–C7; имя SimpleMacro — см. id 6 |
| 16 | Stop = inject пустой команды в Injectable (O(1)) | procedural | `StopCommand` → `Commands.Empty`; `Actions.Stop` | есть | C8–C10; **не** Soft/Hard пула (id 3) |
| 16 | Поле объекта/`order` держит Injectable; stop по ID | procedural | `Actions.Start`/`Actions.Stop` (`order["Injectable"]`) | есть | C10; ключ в order, не trie прав |
| 16 | После stop удалить ссылку у объекта | procedural | — (сейчас Inject Empty; поле может остаться) | нет | C11; явного clear поля нет |
| 16 | Не путать domain Stop с Soft/Hard; не MUST ЛР 4 | ban | `StopCommand` XML-doc; Soft/Hard отдельно | есть | FORBIDDEN id 16; overlap id 3/4/6/15 |
| 31 | В репо: задачи / roadmap / `agents.md` | procedural | корень `ooand_spaceship` / учёта | нет | C1 SHOULD; орг, не AC коллизий |
| 31 | Защита: ~7 мин рассказ о команде → вопросы; отдельного зачёта нет | procedural | — (процесс сдачи) | — | C4/C6; не code-map Game |
| 31 | Вклад по истории коммитов / не «всё от одного» | procedural | git history команды | — | C5, C9, C14; персоналии в учёт не копировать |
| 31 | Демо/запуск заранее до защиты | procedural | — | нет | C11 SHOULD; не ЛР 4 blank |
| 31 | Не invent collision MUST из id 31 | ban | — | есть | 03/06: вне карты ЛР 4 |
| 13 | Агент = пользовательский код, не ML-«модель» | definition | — (вне SpaceBattle lab2) | нет | C1; продукт «дети/программы» |
| 13 | Цикл: ситуация с сервера ↔ приказы агента | procedural | — | нет | C2–C3; не Endpoint матча ЛР |
| 13 | Изоляция: чужой код не в игровом сервере; Docker/песочница без сети | ban/procedural | — | нет | C4–C5; **вне** `solution/lab2/` |
| 13 | Агент локально; состояние игры на сервере | procedural | — | нет | C6, C8 |
| 13 | Сайт: регистрация/загрузка; агент pull + WebSocket старт | procedural | — | TBD new | C9–C10; только если отдельный проект |
| 13 | Не поднимать в Карту ЛР 4 / collision | ban | — | есть | 03/06; stub 22 не маппить отдельно |
| — | id **24** = stub `duplicate_of` **10** | — | — | — | Не маппить; канон `work/10-*` |
| 29 | `MatrixBuilder`: `beginRow` / `cell`; алгоритм чтения ≠ результат | procedural | `TBD: MatrixBuilder` (практика пары) | TBD new | Не SpaceBattle; Result **вне** интерфейса (C14, C16) |
| 29 | Индексы: `beginRow` → ++i, j=−1; `cell` → ++j, затем предикат | procedural | `TBD: HighTriangle` / diagonal / lower builders | TBD new | C17–C18; имя HighTriangle — оговорка пары |
| 29 | Макро-MatrixBuilder: один проход → делегат массиву билдеров | procedural | аналог `MacroCommand.cs`; MatrixBuilder — нет | нет | C21; в игре макросы команд **есть**, макро-билдер матриц — нет |
| 29 | Изоморфизм MatrixBuilder ↔ игровой сервер (`move`/`rotate` ≈ `beginRow`/`cell`) | example | `MoveCommand`, `RotateCommand` | есть | C22 — язык защиты; не новый AC |
| 29 | Prototype/`clone`; клон прятать за IoC; Singleton лишь как способ создания | definition | — | нет | C25; GoF Singleton в solution **запрещён** (progress), не из Speakr |
| 30 | Два случая клона: неизвестный тип; дорогое создание vs дешёвая копия | definition | `TBD: ICloneable` / `clone` | нет | C2; `Vector.Coordinates.Clone()` — массив, не GoF Prototype |
| 30 | Injectable command = мост («очередь» → «ничего») | example | `CommandInjectableCommand` + Start/Stop | есть | C11; PR 3 Bridge-смысл |
| 30 | Мост: клиент → базовый интерфейс; внутри `impl`; замена меняет поведение | procedural | `ICommandInjectable` / `CommandInjectableCommand` | есть | C20; CODE_STYLE: Bridge для смены поведения |
| 30 | Матрицы: диагональ → верхняя → полная; смена `impl` по исключению/`next_impl` | procedural | `TBD: Matrix` + impl (практика/зачёт) | TBD new | C22, C25–C26; не ЛР 4 collision |
| 30 | После смены `set` не бросает снова; без цикла повторных попыток | procedural/ban | `TBD: Matrix` bridge | TBD new | C26–C27; invent-риск в SpaceBattle без задачи |
| 30 | Тарифы: вложить реализацию плана при авторизации | example | — | нет | C18 — мотивация моста, не AC матча |
| 32 | Singleton → стратегия IoC (на обращение / на запрос / singleton); не GoF-класс | procedural | IoC scopes / Register; нет GoF Singleton | есть | C3, C6; запрет solution подтверждён |
| 32 | Builder: этапы сбора; Result вне общего интерфейса; композиция билдеров | procedural | `TBD: MatrixBuilder`; `StringBuilder` только в AutoRegistrar | нет | C11–C14; overlap id 29 |
| 32 | Prototype: единый `clone`/ICloneable; копирование без type-switch | procedural | — | нет | C17–C18; type-switch копирования — ban пары |
| 32 | Фабричные методы вне фабрики конфликтуют с SRP | ban | `TorpedoFactory` + Register | есть | C10; фабрика вынесена; не размазывать factory-методы |
| 7 | Покрывать ветки/исключения без явного `switch` | procedural | `MoveCommandTests` (NoLocation/NoVelocity/SetThrows) | есть | C1; стиль тестов, не AC коллизий |
| 7 | DIP: абстракция от «как хотим работать» | procedural | `MoveCommand(IMovingObject)`, Rotate | есть | C10; ctor DI |
| 7 | Command: инвокер знает только `Execute` | procedural | `App.ICommand`, Worker/`ICommandReceiver`, Endpoint | есть | C18; не клиент/ресивер |
| 7 | Не абстрагировать предметку `switch`/`enum` | ban | `CODE_STYLE.md` §условия; полиморфизм/`ICommand` | есть | C4–C5; совпадает с курсом |
| 7 | SRP пары: одна абстракция равномерного движения | definition | `IMovingObject` (+ Torpedo/Ship через порт) | есть | C6; иллюстрация, не collision AC |
| 7 | Shotgun / undo-макро через раздутый `switch` | ban | Command + Macro вместо правок «везде» | есть | C13–C14; уже канон |
| 8 | Модульный тест = Triple-A (Arrange→Act→Assert) | procedural | `Tests/*` (напр. `MoveCommandTests`) | есть | C7–C8; полная тройка |
| 8 | Фиксировать внешнее поведение; не тестить приваты | ban/procedural | моки `IMovingObject` / публичный контракт | есть | C13–C14 |
| 8 | DIP в Arrange: зависимость на абстракции | procedural | Moq + IoC Resolve в тестах | есть | C13; волна C / стиль |
| 8 | Тесты в ЛР курса, начиная со 2-й | procedural | `solution/lab2/Tests/` (34 файла) | есть | C20; не бланк ЛР 4 |
| 8 | Float: сравнение через ε, не `==` | ban | — | нет | C15; сейчас `Vector` на `int[]` |
| 8 | TDD: красный→зелёный→рефактор; итеративно | procedural | процесс при наращивании ЛР 4 | TBD new | C17–C18; дисциплина, не AC |
| 8 | Достаточность = классы эквивалентности / границы | procedural | TBD кейсы collision / ситуаций | TBD new | C19; не invent CollisionData |
| 9 | Интерфейс = контракт; не `new` интерфейса | ban/definition | порты `IMovingObject` / …; реализации классами | есть | C3–C4 |
| 9 | Подмена реализации без правки потребителя | procedural | Move/Rotate/Shoot на портах; IoC | есть | C6, C10 |
| 9 | ISP: узкие `IMovingObject` / `IRotatingObject` (+ shoot) | procedural | `Interfaces/*`, `IShooter` | есть | C25; не монолитный Ship |
| 9 | Adapter словарь→порт; не писать руками | procedural | `AutoRegistrar.EnsureAdapter`, `.txt` | есть | C26; канон PR 1 / id 11 |
| 9 | SOLID как фильтр ревью интерфейса | procedural | ревью при новых портах ЛР 4 | TBD new | C17; практика, не AC |
| 9 | Коллизия → выход из игры (домен пары) | factual | TBD CheckCollision / Destroy | нет | C12; **hypothesis ≠ AC** Карты |
| 18 | Обобщение: одна абстракция на несколько сущностей → реже переписывать | procedural | порты `IMovingObject`/`ICommand`/`IAuthorizer`; `MacroCommand` | есть | C24; язык защиты, не AC коллизий |
| 18 | Абстракция = сюръекция сущностей → слова/контракты (форма — слово) | definition | интерфейсы `Interfaces/*`, Resolve-ключи IoC | есть | C14–C15; Буч неконструктивен — не «ткнуть пальцем» |
| 18 | Морфизм сохраняет операцию; гомо≠изо (переполнение) vs float≠морфизм | definition | `Vector`/`int[]` vs float — защита | есть | C16–C21; в коде int; не invent float-ε |
| 18 | Класс = склейка сущностей отношением эквивалентности | definition | типы/адаптеры из `.txt` | есть | C22; recap идентичности |
| 18 | Не тащить формулы колец/морфизмов в runtime SpaceBattle | ban | — | есть | 06-lab-hypothesis; не collision MUST |
| 23 | Выбирать структуру под операции; скрытая сложность библиотек | procedural | `Dictionary` repo; `HashSet` grants; bounded `Channel` Worker | есть | C5–C7; не полный аудит big-O на каждом шаге |
| 23 | Нет «серебряной пули»; решение под дефицитные ресурсы | ban | CODE_STYLE / Praktika / принятые Soft·Hard | есть | C11; не копировать прошлый проект вслепую |
| 23 | Линейно «нарастить потоки/людей» при степенной кривой — плохой путь | ban | `WorkerOptions` фикс. ёмкость; не invent «больше Worker = MUST» | есть | C15; эмпирика ×4/ядро — не AC (см. id 25) |
| 23 | Виды сложности (скорость разработки ключевая; верт. масштаб → id 25) | definition | — | — | C1, C10, C17; язык защиты курса |
| 25 | Событие → внутренняя очередь игры → обработка при кванте | procedural | `GameInstance` `Queue<ICommand>` + `BeginGameQuantumCommand` | есть | C24; **cross-ref** id 3/4 — не новый Soft/Hard |
| 25 | Актор: состояние + mailbox; sync vs почта | definition | Worker / `GameInstance` / команды | есть | C23; **cross-ref** id 4 — не invent AC |
| 25 | Keep-alive / разгрузка accept-потока | procedural | Minimal API / Kestrel (нет явного server keep-alive дизайна) | нет | C18; вне текущего Endpoint-контракта |
| 25 | Неблокирующий опрос (`select` → нелинейные структуры) | procedural | — (стек ASP.NET скрывает POSIX) | нет | C19–C20; не invent epoll API |
| 25 | Не блокировать цикл обработки долгим sync в обработчике | procedural | Endpoint `async` I/O; квант — sync `Execute` команд | конфликт | C22; зернистость await — C25 осторожность |
| 25 | Soft/Hard / Migrate / thread-per-request эволюция | ban/procedural | см. строки **id 3 / 28** | — | C15–C17 фон; Soft·Hard **уже решены** — не дублировать AC |
| 25 | Линейные структуры vs деревья (FAT/B-tree) → потолок масштаба | example | TBD spatial index (ЛР 4) | TBD new | C21; **только вопрос**, ASK open — **не** invent collision MUST |
| 5 | catch базового `Exception` → единый handler | procedural | `BeginGameQuantumCommand` + `IExceptionHandler` | есть | C16; default `TraceExceptionHandler` |
| 5 | Handler: команда×исключение → команда-фикс (register) | procedural | `TBD: ExceptionHandler registry` | нет | C26–C27; сейчас `void Handle`, не словарь стратегий |
| 5 | Пример: Repeat / default / «подождать» | example | — | нет | C28; `RepeatCommand` в lab2 нет |
| 5 | Event Loop / очередь `ICommand` | procedural | Worker + quantum (`BeginGameQuantumCommand`) | есть | C25–C26; **cross-ref** id 3/4/28 |
| 5 | Не лесенка `catch` по типам ConcreteN | ban | `catch (Exception)` в кванте / Worker | есть | C12–C13, C15 |
| 5 | RAII: `using` / Dispose; ресурсы в обратном порядке | procedural | `GameScope`, Worker/`IDisposable`, `using (Activate)` | есть | C17, C18, C21–C22 |
| 5 | Политику обработки не зашивать «внизу» | ban | inject `IExceptionHandler` в квант | есть | C24; Trace — null-object default |
| 12 | FQN: точки → `_` для генерируемых имён | procedural | `AutoRegistrar.Underscore` | есть | C5 |
| 12 | Имена классов без `_` (иначе коллизия с FQN→`_`) | ban | имена в `Game/` (без `_` в short-name) | есть | C6–C7; соглашение курса |
| 12 | Отбор: `*Command` + ctor(1× interface) | procedural | `AutoRegistrar.IsRegistrableCommand` | есть | C14, C23 |
| 12 | Макро / ctor не из одного iface — вне авто-пути | ban | `MacroCommand` и др. не в `RegisterAll` | есть | C15 |
| 12 | Две регистрации: команда + адаптер | procedural | `EnsureAdapterRegistered` + command factory | есть | C24 |
| 12 | Ключ команды: FQN → `_` (+ префикс `Commands.`) | procedural | `CommandDependencyKey` | есть | C25; метка «Команда» дословно не используется |
| 12 | Имя адаптера: FQN`_` + `Adapter` | procedural | `Underscore(FullName) + "Adapter"` | есть | C27 |
| 12 | Имя зависимости ≈ `Commons` + имя | procedural | keys `Commands.` / `Adapters.` | конфликт | C26 partial; префикс не `Commons` |
| 2 | LLM можно; непрочитанный gen — санкция объёма | ban | процесс сдачи / защиты | — | C1–C2; не AC collision |
| 2 | Расширять добавлением, не правкой старого | procedural | IoC Register / OCP `CODE_STYLE` | есть | C8 |
| 2 | Политики событий = цепочки / макрокоманды | procedural | `MacroCommand`, Shoot Macro | есть | C16; **cross-ref** id 6 |
| 2 | EventStorming: агрегаторы / события / действия | procedural | — | нет | C14, C20; карточки вне `solution/lab2/` |
| 2 | Точки расширения → конфиг / data-driven | procedural | IoC Register / scopes | есть | C18 |
| 2 | Не графика / игровые паттерны как критерий оценки | ban | — | есть | C6; фокус команд/инфры |
| 10 | Call-site: Resolve(тип-строка, объект); смена действия ≠ правка строки | procedural | `Ioc.Resolve` / `Commands.Move` (+ Register*) | есть | C6; STT `biogresolve`/`IC` → курс IoC; **cross-ref** 6/11 |
| 10 | Контейнер скрывает: move / macro / правила игры | procedural | IoC Register/Resolve; `MacroCommand` | есть | C15; **overlap** 6/15 |
| 10 | Макро ⊆ команда; расширять move без переписи move | procedural | `MacroCommand.cs`, Shoot Macro | есть | C14; **overlap** 6/16 |
| 10 | Правила «есть топливо / нет» → стратегия/конфиг, не switch | procedural | `TBD: Move+fuel Macro` / config | нет | C16; как id 14 fuel — **не** collision AC |
| 10 | Не править move ради побочных эффектов, если хватает макро | ban | `MoveCommand` vs Macro | есть | C7/C14; политика; не ASK ЛР 4 |
| 10 | Не switch/флажки (топливо, корабль/ракета/метеорит) как вариативность | ban | `CODE_STYLE` / IoC стратегии | есть | C2/C10; **cross-ref** 6/7 |
| 10 | Временная принадлежность множеству → композиция, не «навсегда» наследование | definition | адаптеры / порты (`IMovingObject`) | есть | C19; язык защиты, не AC |
| 1 | Объяснить по-русски задачу/решение; ИИ обязателен и ускоряет | procedural | процесс сдачи / защиты | — | C1,C3,C4; **overlap** id 2/31; не AC кода |
| 1 | Архитектуры экономят токены; писать и/или учить ИИ генерировать | procedural | `CODE_STYLE` OCP / IoC Register | есть | C9; рамка курса, не collision MUST |
| 1 | Объект = состояние + сообщения (+ создание); замкнутых автоматов мало | definition | Worker / `GameInstance` / команды | есть | C20–C21; **cross-ref** id 4 |
| 1 | ООП = объекты-экземпляры классов + иерархия; «есть классы» ≠ ООП | definition/ban | — | — | C22–C23; теория/защита |
| 1 | Не подменять бланк ЛР 4 / SpaceBattle материалом пары | ban | — | есть | 03/06; теория ≠ collision AC |
