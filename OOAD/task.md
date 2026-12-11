# Задание — OOAD / ООАиП

Источники:
- **Контекст сессии (читать первым):** `materials/notes/SUBJECT_CONTEXT.md`
- **Event storming:** `materials/ООАиП кораблики.jpg` → разбор в SUBJECT_CONTEXT §3–4
- **ЛР 2 / PR 1 (инфраструктура)** — текст от одногруппницы (Шушакова В., 27.11.2026), канон: `materials/notes/LR2_PR1_infrastructure.md`
- ранние шаги ЛР 2 (Vector/Move/…) — [ooaip_space_ship2026/issues](https://github.com/mm-shkurin/ooaip_space_ship2026/issues), [space_ooaip](https://github.com/mm-shkurin/space_ooaip)
- конспект практики: `materials/Практика.docx` → `materials/notes/Praktika.md`
- свои репо курса (можно на их основе): `materials/notes/repos_overview.md`

## Предмет в двух словах

Игровой сервер (космический корабль) на **C#**: `App.Ioc` / `App.ICommand` / `App.Scopes` из Common, команды, адаптеры, пул воркеров. Сдача через GitHub: issue → PR → CI, покрытие **> 90%**.

---

## ЛР 2 — PR 1: Инфраструктура (актуальное задание)

Полный текст: `materials/notes/LR2_PR1_infrastructure.md`. Краткий чек-лист:

### Scope / IoC

- [ ] База: существующие `App.Ioc`, `App.ICommand`, `App.Scopes` из Common
- [ ] `GameScope` — дочерняя область относительно текущего scope
- [ ] `Register` — фабрика: **каждый** Resolve → новый экземпляр; владелец — вызывающий код
- [ ] `RegisterOwned` — тоже новый экземпляр на Resolve, но область освобождает все созданные `IDisposable` при закрытии; ошибки → `AggregateException`
- [ ] **Singleton запрещён** (требование преподавателя), в т.ч. «один экземпляр на регистрацию/scope»
- [ ] **Компоновщик (Composite) запрещён** (решение 07.12); `MacroCommand` разрешён — не путать
- [ ] `Activate()` — синхронная аренда: только `using`, не между потоками, без `await` внутри; закрытие LIFO
- [ ] Одновременная активация одной области на разных потоках — отклонять; после закрытия аренды — можно на другом потоке
- [ ] `ScopedCommand` — восстанавливает предыдущий scope даже после исключения
- [ ] Пул завершать **до** освобождения используемых им областей
- [ ] `AutoRegistrar.RegisterAll(assembly)` при подготовке активного scope
- [ ] **Адаптеры и фабрики команд не писать вручную и не генерировать ИИ** — сами генерируются во время выполнения по **`.txt`-шаблонам** (подстановка имён типов/зависимостей → компиляция в делегаты). Порядок: сначала шаблон(ы) **по образцу практики**, затем на их основе — остальные подобные генерации
- [ ] Кэш компиляции на тип; вызов через делегаты (не `MethodInfo.Invoke`); кэш только функций создания, не результатов (команды/адаптеры заново)
- [ ] Инфраструктуру регистрировать до отправки игровых команд

### WorkerPool

- [ ] `WorkerOptions.FromJson` (`WorkerCount`, `QueueCapacity`)
- [ ] У каждого Worker — ровно один поток + ограниченная FIFO-очередь
- [ ] `TrySend(workerIndex, command)` — неблокирующий: `false` = очередь полна/закрыта; retry снаружи
- [ ] Порядок = порядок успешной записи; между конкурентными отправителями порядка нет
- [ ] Одну игровую сессию не слать разным Worker (планирование игр — **PR 2**)
- [ ] Worker реализует `ICommandReceiver` (прокси для `SendCommand`); выполнениенение только в Worker; отказ `Receive` → исключение; отдельная очередь прокси не нужна
- [ ] `Complete()` — закрыть приём
- [ ] `Dispose()` — старт ещё не запущенных, дождаться принятых, завершить потоки (из управляющего потока); кооперативно
- [ ] `Join(timeout)` — ограниченное ожидание, команду не прерывает
- [ ] Повторный `Start()` не создаёт потоки и не открывает завершённую очередь
- [ ] Ошибки команд → обработчик (по умолчанию Trace); ошибка обработчика тоже в Trace; Worker живёт дальше

### Вне scope PR 1

`Game`, `Scheduler`, квант исполнения, `Endpoint` — **следующий этап (PR 2+)**.

---

## ЛР 2 — PR 2: Game / Scheduler / квант / Endpoint

Официального текста PR 2 **нет** (в отличие от PR 1). Канон карты: `progress.md` → «Карта PR 2». Источники: граница в `LR2_PR1_infrastructure.md` + «Архитектура сервера» в `Praktika.md` + `CODE_STYLE.md`. Имена из brndmgd — ориентир.

Решения 28.11: Soft/Hard+JSON; HTTP→ICommand (ADR сами); hashing; квант=добить.  
Игровые: Macro+Send. Инфра: SoftStop (пул = migrate всех A→B), HardStop (весь пул), Quantum, Empty, CreateGame (JSON→hash→Worker). Права → ЛР 3. Start/Stop/Angle → PR 3.

Чек-лист (детали — «Карта PR 2»): код реализован 28.11; перед сдачей — `/check-lab OOAD 2+ solution`.

---

## ЛР 2 — PR 3: Angle / Rotate / Start / Stop

Спека (канон): `ProductSpecification/stories/03-rotate-start-stop/` (`interview.md`, `03_RotateStartStop.md`, Notes).  
Карта всех историй: `ProductSpecification/stories.md`.

Краткий чек-лист:

- [ ] `Angle` (знаменатель 8, +, Equals/`==`/`!=`, hash, Cos/Sin без явного cast)
- [ ] `IRotatingObject` + `RotateCommand` + IoC `Commands.Rotate` (адаптер из `.txt`)
- [ ] `ICommandInjectable` + Start (`Actions.Start`) / Stop (`Actions.Stop` → Empty)
- [ ] CODE_STYLE; без auth/shoot/collision

---

## ЛР 2 — ранние шаги из своих issues (2.1–2.7)

Могут быть пререквизитом/параллельными задачами к инфраструктуре (в ooaip_space_ship / space_ooaip шли до WorkerPool):

1. `.gitignore` — нет артефактов сборки
2. CI (только PR): build + test + coverage > 90% + комментарий в PR
3. `ICommand` (если ещё нет в Common — у нас уже есть в Common)
4. `Vector`, `MoveCommand`, IoC `Commands.Move`, `Angle` — см. issues

## ЛР 3 — игра, авторизация, стрельба (карта по веткам, 06.12)

Канона текста преподавателя **нет**. Карта: `progress.md` → «Карта ЛР 3» (режим ориентир по веткам — явное разрешение студента).

Краткий чек-лист (детали — в карте `progress.md`; ASK закрыты 07.12):

- [ ] Папка: `solution/lab2/`
- [ ] `IGameObjectRepository` в GameScope (`lab3/01`); Create → Add(repo)
- [ ] `IAuthorizer` / TreeAuthorizer — права **в игре** на Shoot+Move+Rotate (`lab3/02`); не путать с логином
- [ ] Логин/токен (спека 04) — **MUST** в сдаче; отдельные типы Login/Token*, **не** `IAuthorizer`; транспорт за Facade; opaque token без TTL/OpenAPI
- [ ] Torpedo + фабрика (`lab3/03`); Shoot = Macro CheckAmmo→Create→Start (`lab3/04`); ammo-числа — фикстуры (техдолг)
- [ ] Не копировать Game/квант из `lab3/05` (PR 2 уже сдан)
- [ ] Вне: collision (ЛР 4), лобби/рейтинг/реплей, pipeline «пустой объект», duplex

## ЛР 4 — коллизии (карта по веткам, 07.12)

Канона преподавателя **нет**. Режим: ориентир `lab4/collision` + спека 09 + шторминг D п.5. Полная карта — `progress.md` → «Карта ЛР 4».

Краткий чек-лист (не бланк):
- [ ] `ICollidable` / spatial index / precomputed checker + `CollisionData`
- [ ] `CheckCollisionCommand` + `UpdateSpatialIndexCommand` + IoC
- [ ] Уничтожение по правилу → repo; **не** матрица внутри `MoveCommand`
- [ ] CODE_STYLE; **не** `IMovable`; Singleton/Composite запрещены
- [ ] Тесты + `dotnet test`; coverage > 90% при внешней сдаче
- [ ] Вне: астероиды, рейтинг, реплей, invent формата matrix без ASK

## Открыто

- Как соотносятся «инфраструктура PR 1» и шаги 2.1–2.7?
- Сроки, баллы, методика рейтингового контроля?
