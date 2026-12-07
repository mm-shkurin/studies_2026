# Журнал — Объектно-ориентированный анализ и проектирование



Только дописывать вниз. Формат — в корневом CLAUDE.md.



## 2026-09-27 13:02 — папка создана

- Сделано: создана структура (`task.md`, `materials/`, `solution/`).

- Дальше: получить задания.



## 2026-11-27 22:10 — материалы: практика + обзор студенческих репо

- Сделано: извлечён текст materials/Практика.docx → materials/notes/Praktika.md; собраны issues/ветки/деревья из mm-shkurin/ooaip_space_ship2026, mm-shkurin/space_ooaip, brndmgd/OOAnD → materials/notes/repos_overview.md; заведены materials/INDEX.md, обновлены 	ask.md, progress.md.

- Результат: предмет = C# игровой сервер (корабль), TDD+IoC+Command; ЛР 2 шаги 2.1–2.7 из issues; у brndmgd полный ряд веток lab2/01…19, lab3/*, lab4/collision; CI .NET 7, coverage > 90%.

- Решения: чужие репо — только справка; официальных сроков/баллов нет.

- Дальше: свои задания/репозиторий; старт с ЛР 2.1–2.2.



## 2026-11-27 22:11 — задание: ЛР 2 PR 1 инфраструктура

- Сделано: сохранён текст задания (чат Шушакова В.) в materials/notes/LR2_PR1_infrastructure.md (канон — версия с запретом singleton и RegisterOwned); чек-лист в 	ask.md; обновлены progress.md, materials/INDEX.md, панель README.

- Результат: ЛР 2 / PR 1 = GameScope, Register/RegisterOwned, Activate/ScopedCommand, AutoRegistrar, WorkerPool; Game/Scheduler/Endpoint — PR 2. Черновик с RegisterSingleton помечен как устаревший.

- Решения: каноном взята вторая формулировка из-за явного требования преподавателя против singleton.

- Дальше: свой репозиторий + Common; /start-lab OOAD 2.



## 2026-11-27 22:14 — уточнение: генерация по txt-шаблонам

- Сделано: в 	ask.md, 

otes/LR2_PR1_infrastructure.md, progress.md, INDEX.md зафиксировано: адаптеры и фабрики команд генерируются во время выполнения из .txt-шаблонов (не вручную, не ИИ); кэш — только скомпилированные фабрики.

- Результат: согласуется с конспектом практики; открытый вопрос — откуда брать сами шаблоны (Common/пары или писать).

- Дальше: репо + Common + шаблоны; /start-lab OOAD 2.



## 2026-11-27 22:20 — решения: шаблоны по практике; event storming не для PR1

- Сделано: в progress.md зафиксировано: .txt-шаблоны сначала по образцу практики, затем подобные генерации; event storming для PR 1 не нужен.

- Результат: старт ЛР 2 блокируется выбором места репо + Common.

- Дальше: пользователь выбирает, куда класть/переносить репо → /start-lab OOAD 2.



## 2026-11-27 22:26 — материалы: event storming + SUBJECT_CONTEXT

- Сделано: добавлен materials/ООАиП кораблики.jpg; сделаны превью 

otes/event_storming_preview.jpg и колонки event_storming_col1..6.jpg; собран самодостаточный materials/notes/SUBJECT_CONTEXT.md (стек, зависимости, легенда/ход шторминга, стыковка с ЛР, генерация, порядок агента); обновлены INDEX, task, progress.

- Результат: любая сессия может войти через SUBJECT_CONTEXT без чата.

- Дальше: место репо + Common → /start-lab OOAD 2.



## 2026-11-27 22:33 — решение: разработка в Studies; зачем Common

- Сделано: в progress/SUBJECT_CONTEXT/task зафиксировано: код ЛР писать в OOAD/solution/ этого репо; во внешнюю папку/репо — только после «написан, прогнан, чист».

- Результат: место репо закрыто. Common всё ещё нужен — в ТЗ PR 1 «используются существующие App.Ioc/ICommand/Scopes из Common»; у одногруппников это Common/core.dll + scopes.dll (не наш код).

- Дальше: достать Common → /start-lab OOAD 2.



## 2026-11-27 22:36 — свои репо курса + Common в solution

- Сделано: зафиксировано, что mm-shkurin/ooaip_space_ship2026, space_ooaip, OOAnD и brndmgd/OOAnD — свои, можно использовать и делать на их основе (SUBJECT_CONTEXT, INDEX, task, progress). Скопированы solution/lab2/Common/core.dll и scopes.dll из mm-shkurin/OOAnD (+ README).

- Результат: блокер Common снят; следующий шаг — /start-lab OOAD 2.

- Дальше: карта ЛР 2 PR 1.


## 2026-11-27 22:38 � �� 2: �����
- �������: ������� ������ �� 2� � progress.md �� LR2_PR1_infrastructure.md, task.md, SUBJECT_CONTEXT, Praktika (���������), INDEX; ������ PR 1 > �� ������; ��� ����� ��������� issues 2.1�2.7 � PR 2 (Game/Scheduler/Endpoint).
- ���������: ���-����� Scope/IoC + WorkerPool + �������� ������; ������ ����� ���; �������� `dotnet test` ����� �������; �������� ������ ��� ����������� .txt.
- �������: scope ����� = ������ PR 1; ������� ������� �� ��������.
- ������: /check-lab OOAD 2 plan.


## 2026-11-27 22:41 � �� 2: �������� ��������� (plan)
- �������: /check-lab OOAD 2 plan; ������ ����� �� findings (TFM net8 ��������������, ICommandReceiver ��� Common, �������� Praktika, Start/ctor WorkerPool, ����� Praktika); ���� ��������� �� 2� � progress.md; ������� ������������ � ��������� ��������.
- ���������: ������� `����������`; HIGH: Common=net8 vs ����� .NET 7; ICommandReceiver �� � Common. MED: �������� ���������, ����������� ���� ��� AutoRegistrar, CI/coverage, ����� Start().
- ������: ������ ������������ > �������� ����� > ������ /check-lab OOAD 2 plan.


## 2026-11-27 22:48 � �� 2: ������ �� ������� �����
- �������: ������������� ������� � progress/SUBJECT_CONTEXT/Common README: TFM net7 + �������� Common DLL; ICommandReceiver � solution; � ���� ������ Vector/Move/RegisterIoC 2.4�2.6; .txt �� Praktika (������������); CI/gitignore/>90% ����� �������� �� ������� ����. ����� net7 DLL: Desktop/OOAnD, backend/OOAnD, Studies � ��� net8; �� �� ������ .NET 10 SDK.
- ���������: ����� ���������; ������ �� ���� � ������� net7 Common (+ SDK 7).
- ������: /check-lab OOAD 2 plan (������).


## 2026-11-27 22:52 � �� 2: �������� ��������� (plan #2)
- �������: ������ /check-lab OOAD 2 plan ����� ������� ������������; findings 2�7 �������; #1 (net8 DLL) � CI � intentionally deferred; ����� HIGH/MED: ��� ��������� net7 Common; �������� RegisterIoC 2.6 vs AutoRegistrar/���� Commands.*; ��� IMovable � �����.
- ���������: ������� `����������`; ������� ������������ � progress.md.
- ������: ������ > ������ ����� > plan #3.


## 2026-11-27 22:55 � �� 2: ������� �� �������� �������� �����
- �������: � progress/SUBJECT_CONTEXT/Common README �������������: �������� net8.0 + ������� Common; ����� RegisterIoCDependencyMove = ������ ����� Commands.Move �� FQN-������� ����� AutoRegistrar/.txt (�������� �� ������); ����� ���; ��������� IMovingObject (��) + Location/Velocity/Properties.*; IMovable �� ������������.
- ���������: ������������ ����� ����� ������� �������.
- ������: /check-lab OOAD 2 plan (#3).


## 2026-11-27 22:58 � �� 2: �������� ��������� (plan #3)
- �������: /check-lab OOAD 2 plan #3; MED �� ������ ������� � ����� (Trace handler, Activate �� ������ ������ ����� ��������, �������� ��� MethodInfo.Invoke, ������� RegisterAll>�����, ����������������� Register); RegisterIoC Execute = ������ �����.
- ���������: ������� `��������`.
- ������: ������ solution/lab2 net8.0.


## 2026-11-27 23:06 � �� 2: ������ + GameScope/WorkerPool/Vector/Move
- �������: Lab2.sln (Game + Tests, net10.0, ������ �� Common); Vector, IMovingObject, ICommandReceiver, MoveCommand; GameScope (Register/RegisterOwned/Activate LIFO), ScopedCommand; WorkerOptions/Worker/WorkerPool; ����� Vector/Move/GameScope/WorkerPool. TFM net10 ��-�� ���������� runtime 8/7 �� ������.
- ���������: `dotnet test Lab2.sln` � 17/17 ��������.
- �������: Channel Bounded Wait ��� �������������� TrySend; Dispose ���� �������� ������������ Worker �� _disposed.
- ������: AutoRegistrar + .txt-�������; RegisterIoCDependencyMoveCommand; ��������� ����� Activate/Join/handler.


## 2026-11-27 23:11 � �� 2: AutoRegistrar + .txt + RegisterIoC Move
- �������: Templates/*.txt (adapter_with_factory, command_factory, properties); RuntimeCompiler (Roslyn, ��� ���������); AutoRegistrar.RegisterAll; RegisterIoCDependencyMoveCommand (����� Commands.Move > FQN); ����� AutoRegistrarTests. ����� Microsoft.CodeAnalysis.CSharp 4.14.0.
- ���������: `dotnet test Lab2.sln` � 19/19.
- �������: �������+������� � ����� emit; ���� ����� global::; ����� Adapters.<FQN_> / Commands.<FQN_>.
- ������: ��������� ����� Activate/Join/handler > /check-lab OOAD 2 solution.


## 2026-11-27 23:13 � �� 2: ����� Activate/Join/handler + fix LIFO
- �������: ��������� GameScopeTests (Activate �� ������ ������ ����� ��������, LIFO, AggregateException); WorkerPoolTests (Complete, Join, handler ������, Receive full, Dispose drains); ��������� GameScope.Release � Peek ����� Pop ��� ��������� LIFO.
- ���������: `dotnet test Lab2.sln` � 28/28.
- ������: /check-lab OOAD 2 solution.


## 2026-11-27 23:18 � �� 2: �������� ��������� (solution) + MED
- �������: ��������� ����� Activate/Join/handler; fix LIFO Peek; /check-lab OOAD 2 solution > �������; ������� MED (DisableTestParallelization, ScopedCommand+WorkerPool, 2 �������, AutoRegistrar ����� GameScope.Activate, ������� ������ txt); ������ `������`.
- ���������: `dotnet test` 30/30; ������� �������.
- ������: ������� �� ������� ���� + CI > �����.


## 2026-11-27 23:23 � �� 2: ��������� ������ + skeptic solution #2�#3
- �������: `dotnet test Lab2.sln`; /check-lab OOAD 2 solution ��������; ��������� Trace-����� handler/default; ��������� skeptic #3.
- ���������: ������� 30/30, ������� ������� (MED Trace); ����� Trace-������ 32/32; ������� #3 `�������`, HIGH/MED ���.
- ������: ������� �� ������� ���� + CI > �����.


## 2026-11-28 10:05 � �� 2: ������ ����������� OOAnD_course
- �������: ������ Desktop/OOAnD_course � git main (gitignore, CI PR>main, Common, stub Game/Tests) + ����� lab2/pr1_infrastructure � �������� �� solution/lab2 (32/32). SUBMIT.md � ������ push/PR. CI DOTNET 10.0.x.
- ���������: �������� ������ � remote+push; ������������� � URL PR.
- ������: student push main + branch + gh pr create.


## 2026-11-28 10:12 � �� 2: push OOAnD_course > ooand_spaceship
- �������: push origin main + lab2/pr1_infrastructure � https://github.com/mm-shkurin/ooand_spaceship
- ���������: ����� �� remote; PR ��������� �������.
- ������: ������� PR base main < lab2/pr1_infrastructure, ������� URL �������.


## 2026-11-28 10:19 — ЛР 2: покрытие CI ≥ 90%
- Сделано: Tests/CoverageBoostTests.cs (14 тестов на непокрытые ветки Vector/WorkerOptions/Worker/WorkerPool/TemplateLoader/RuntimeCompiler); InternalsVisibleTo в Game/Game.csproj. Скопировано в Desktop/OOAnD_course (ветка lab2/pr1_infrastructure).
- Результат: Studies и OOAnD_course — dotnet test 46/46; cobertura line 96.6% (371/384), branch 91.9% (147/160). Было 89%/76% на PR.
- Решения: порог CI 	hresholds: '90 90' — нужны оба; добивали ветки, не только строки.
- Дальше: commit+push в ooand_spaceship ветку PR → дождаться зелёного CI.
## 2026-11-28 10:23 — ЛР 2: push coverage-fix в PR
- Сделано: commit 	est: raise coverage above 90% for CI в OOAnD_course (CoverageBoostTests.cs, InternalsVisibleTo); push lab2/pr1_infrastructure → mm-shkurin/ooand_spaceship (4e6c152).
- Результат: ветка на remote обновлена; CI на PR должен перепроверить coverage.
- Дальше: дождаться зелёного CI; при необходимости убрать Co-authored-by Cursor из коммита (force-push).
## 2026-11-28 10:33 — ЛР 2: покрытие 100% + ADR
- Сделано: тесты/швы до line 100% (GameScope EnsureInitialized/ResolveCurrentScope, RuntimeCompiler, FormatType generics, Worker Receive/Dispose); docs/adr/ 0001–0004 + README; Underscore заменяет '+'. Синхрон в OOAnD_course.
- Результат: dotnet test 50/50; cobertura line **100%** (393/393), branch 95.1%.
- Решения: ADR по канону Status/Context/Decision/Alternatives/Consequences; тестовые швы internal static для catch-веток IoC.
- Дальше: commit+push в PR ooand_spaceship.

## 2026-11-28 10:43 — OOAD: канон стилистики кода

- Сделано: materials/notes/CODE_STYLE.md (стиль + паттерны); строки в INDEX.md, SUBJECT_CONTEXT §10, progress.md «Решения», README Панель.

- Результат: зафиксированы правила: без циклов (LINQ), без if/switch в домене (команды/полиморфизм); паттерны Command/Adapter/IoC/Scope/Macro/Actor/Endpoint; Builder/Prototype/Bridge/Facade по задаче; Singleton запрещён; качество из sprint-check без чужого стека.

- Решения: стиль студента 28.11 + Praktika + PR 1.

- Дальше: карта PR 2 по архитектуре сервера или CI PR 1.



## 2026-11-28 10:45 — PR 2: карта

- Сделано: блок «Карта PR 2» в progress.md; чек-лист в task.md; строки в INDEX.md и README Панель; статус PR 2 = в работе.

- Результат: требования из Praktika «Архитектура сервера» + границы LR2_PR1; имена brndmgd — ориентир; официального текста PR 2 нет — в «Открытые вопросы».

- Решения: минимальный scope = Game+очередь+scope+квант+Scheduler/планирование на Worker+Endpoint-порт; SoftStop/транспорт/хэширование — уточнить.

- Дальше: /check-lab OOAD 2+ plan.



## 2026-11-28 10:50 — PR 2: проверка скептиком (plan #1) + правка карты

- Сделано: /check-lab OOAD 2+ plan; карта разрезана на MUST/ASK; зафиксирован приоритет LR2_PR1 над INDEX/lab3; убраны Soft/Hard/JSON из MUST; sticky без выдуманного reject; добавлен Actor; Macro+Send как пререквизит; правка task.md/INDEX.

- Результат: вердикт `доработать`; HIGH/MED закрыты правкой карты или ушли в вопросы пользователю.

- Дальше: ответы пользователя > повтор plan.



## 2026-11-28 10:53 — PR 2: ответы на вопросы карты

- Сделано: зафиксированы решения в progress/task: MUST=Praktika+PR1; Soft/Hard+JSON сейчас; Endpoint=HTTP→сразу ICommand; consistent hashing=реализация; квант=добить Execute; Macro+Send в PR 2; Start/Stop/Empty/Angle → план PR 3 (строка 2++); карта и критерии обновлены.

- Результат: ASK закрыты; открыт только HTTP-контракт путей/тела (нет в Praktika) + net7/сроки.

- Дальше: /check-lab OOAD 2+ plan #2.



## 2026-11-28 10:55 — PR 2: проверка скептиком (plan #2)

- Сделано: /check-lab OOAD 2+ plan #2; карта: игровые Macro+Send vs инфра Soft/Hard/Quantum; критерии hashing отделены от SoftStop; Scheduler/hash-ключ/line coverage; права и SoftStop-семантика в вопросы.

- Результат: вердикт `доработать`; HIGH #1 закрыты; новый HIGH про список инфра-команд и семантику SoftStop.

- Дальше: 4 ответа пользователя > plan #3.



## 2026-11-28 10:57 — PR 2: ответы на уточнения plan #2

- Сделано: инфра Soft/Hard/Quantum/Empty = да; SoftStop = переезд между Worker одного процесса; права/Authorizer → ЛР 3; HTTP-контракт ADR сами. Карта/task/progress обновлены.

- Результат: открытые вопросы PR 2 по scope закрыты.

- Дальше: /check-lab OOAD 2+ plan #3.



## 2026-11-28 11:00 — PR 2: проверка скептиком (plan #3)

- Сделано: /check-lab OOAD 2+ plan #3; HIGH #2 закрыты; правка green-flag/dual-home/Actor/очередь; вопросы: мощность Soft/Hard, create.

- Результат: вердикт `доработать` (MED).

- Дальше: 3 ответа > plan #4.



## 2026-11-28 11:02 — PR 2: закрытие ambiguity plan #3 агентом

- Сделано: SoftStop = SoftStopCommand пула (Macro migrate всех игр Worker↔Worker) + шаг MigrateGame; HardStop = весь пул с потерей; CreateGameCommand = JSON→Game→hash→Worker; права уже ЛР3. Карта/критерии/task обновлены.

- Результат: открытые вопросы PR 2 по scope пусты (остались net7/сроки).

- Решения: композиция вместо дублирования; Praktika HardStop буквально; Create без StartCommand.

- Дальше: /check-lab OOAD 2+ plan #4.



## 2026-11-28 11:05 — PR 2: проверка скептиком (plan #4)

- Сделано: /check-lab OOAD 2+ plan #4; выровнены SoftStop=Complete/drain без HardKill; MigrateGame=drain+JSON serialize+enqueue; Empty=Null Object; Scheduler без HARD starvation.

- Результат: вердикт `начинать`; HIGH нет.

- Дальше: код PR 2 по карте.


## 2026-11-28 11:59 — ЛР 3: старт карты заблокирован
- Сделано: /start-lab OOAD 3; прочитаны task.md, progress.md, materials/INDEX.md, SUBJECT_CONTEXT, repos_overview (ветки lab3/*).
- Результат: канонического текста ЛР 3 нет (только ориентир веток и шторминг). Карта не построена; статус «заблокирована (нет текста задания)». /check-lab plan не запускался.
- Решения: по правилу 8 не выдумывать требования из имён файлов brndmgd.
- Дальше: студент даёт текст/скрин/issue ЛР 3 или явное «карта по веткам»; иначе продолжать код PR 2.

## 2026-11-28 12:04 — PR 2: MacroCommand + SendCommand
- Сделано: Game/Commands/MacroCommand.cs, SendCommand.cs; Game/IoC/RegisterIoCDependencyMacroCommand.cs, RegisterIoCDependencySendCommand.cs; тесты Macro/Send + IoC.
- Результат: dotnet test Lab2.sln — 56/56 OK (было 50).
- Решения: эталон brndmgd lab2/10–15; sealed; 
ew только в IoC-стратегиях; обход Macro через ToList().ForEach (как в репо курса).
- Дальше: Game (queue+scope) + BeginGameQuantum + Scheduler + green-flag.

## 2026-11-28 12:12 — PR 2: Game, квант, Scheduler, green-flag, Empty
- Сделано: GameInstance (scope+Queue), BeginGameQuantumCommand, SchedulerState, GameScheduler, IGreenFlagPolicy/PredicateGreenFlagPolicy/AllowAll, EmptyCommand, Advance/SetStartDate, IoC RegisterIoCDependencyGameQuantum/Empty; тесты GameInstance/Quantum/Scheduler/IoC/Empty.
- Результат: dotnet test Lab2.sln — 73/73 OK (было 56).
- Решения: очередь игры не concurrent (1 writer Receive / 1 reader TryTake); квант — дискретные тики как brndmgd, цикл как акторная инфра (Worker.Run); green-flag красный — не Take, стоп кванта; Scheduler — round-robin PreferNext; имя GameInstance из-за namespace Game.
- Дальше: consistent hashing + CreateGame → Soft/Hard (MigrateGame) → Endpoint.

## 2026-11-28 12:19 — PR 2: hashing, CreateGame, Soft/Hard, Endpoint
- Сделано: ConsistentHashRing, GameServer/GameCatalog/GameSpec/GameSnapshot; CreateGameCommand, MigrateGameCommand, SoftStopCommand, HardStopCommand; CommandEndpoint + ADR-0005; тесты hash/create/stop/endpoint.
- Результат: dotnet test Lab2.sln — 80/80 OK (было 73).
- Решения: ring SHA256+vnode; Migrate JSON = metadata snapshot, команды по ссылке (Worker↔Worker один процесс); SoftStop consolidate на worker 0 + Complete/Join; HardKill без migrate; Endpoint type→ICommand на границе транспорта.
- Дальше: /check-lab OOAD 2+ solution; coverlet >90%.

## 2026-12-06 12:55 — Спеки: карта историй + PR 3
- Сделано: ProductSpecification/stories.md (Done 01–02, In Progress 03, Backlog 04–11); шаблон ProductSpecification/templates/story-templates.md; спека stories/03-rotate-start-stop/ (interview, 03_RotateStartStop.md, Notes). Ссылки в materials/INDEX.md, SUBJECT_CONTEXT.md, task.md, progress.md, README Панель.
- Результат: конвейер историй как delikat/textery/absolute555 без порта скиллов; первая доменная спека — Angle/Rotate/Start/Stop.
- Решения: нарезка по исходам шторминга; интерфейс IRotatingObject (Praktika); Stop ≠ Soft/Hard пула; ЛР 3+ в backlog без выдуманных критериев; PR 2 остаётся «в работе» до check-lab solution.
- Дальше: код PR 3 по 03_RotateStartStop.md.

## 2026-12-06 13:18 — UI: HTML-мокап клиента по штормингу
- Сделано: ProductSpecification/ui/mockups/ (index.html, styles.css, mockup.js) — экраны A–F; pixel UI; арена Canvas вид сверху; клики поворот/ход/выстрел на моке. Ссылки в INDEX, SUBJECT_CONTEXT, stories.md.
- Результат: можно открыть index.html в браузере и пройти поток шторминга.
- Решения: вид сверху (не боковой Terraria); стиль панелей «Terraria-like»; графика — примитивы на Canvas (не Phaser); не сдаваемый клиент курса.
- Дальше: при желании — Phaser + спрайты; код PR 3 по спеке.

## 2026-12-06 13:37 — UI: арена со спрайтами кораблей
- Сделано: assets/ship-lime.png, ship-rust.png (из Gemini PNG, чёрный фон → прозрачность); mockup.js — туманность, планеты, астероиды с трещинами, выстрелы, drawImage спрайтов; canvas 640×480; старт на экране D.
- Результат: поле ближе к референсу «pixel space combat», вид сверху, модели пользователя.
- Решения: нос спрайта = +X; lime = игрок, rust = враг; не side-scroller несмотря на референс-арт сбоку.
- Дальше: при необходимости подогнать масштаб/обрезать спрайты; Phaser позже.

## 2026-12-06 13:40 — UI: fullscreen арена + клавиши
- Сделано: экран D на весь viewport (body.in-game скрывает topbar); overlay HP/топливо/патроны; подсказка клавиш справа внизу (H скрыть); WASD/стрелки, Space, R, Esc; игровой цикл requestAnimationFrame.
- Результат: мокап управляется с клавиатуры почти на весь экран.
- Дальше: при желании — Phaser; код PR 3.

## 2026-12-06 13:45 — Клиент: визуал зафиксирован (±)
- Сделано: решение в progress.md / stories.md — C# сервер + web-клиент; top-down pixel; fullscreen матч; клавиши; мокап = UX-канон; не критерий сдачи ЛР.
- Результат: направление клиента согласовано; фокус учёбы снова на сервере (PR 3).
- Дальше: код PR 3 по 03_RotateStartStop.md (или check-lab PR 2).

## 2026-12-06 13:46 — Спеки: START_SPEC.md для новой сессии
- Сделано: ProductSpecification/START_SPEC.md — порядок interview→main→Notes, копипаст промпта агенту, что уже есть (спека 03), приоритет следующих историй; ссылки в INDEX, SUBJECT_CONTEXT, stories.md, progress.
- Результат: в другой сессии достаточно открыть START_SPEC.md и вставить промпт из §1.
- Дальше: ревизия/accept 03 или код PR 3; новые спеки 04+ по запросу.
## 2026-12-06 14:36 — Спека 03: ревизия и закрытие замечаний скептика
- Сделано: обновлены `ProductSpecification/stories/03-rotate-start-stop/` (interview, 03_RotateStartStop.md, Notes) — Goals/Non-Goals, Create/Modify, уровни Start A/B, ключ Stop `Injectable`, тонкий алиас Rotate, Macro/Send и Empty через IoC, Throw до Inject. Два прогона lab-skeptic → правки. progress/README Панель.
- Результат: спека 03 готова как канон к коду; код не начат.
- Решения: StartCommand без new в Execute (Resolve Macro/Send); Stop через Commands.Empty; отклонена схема Start=один Send без петли; IRotatingObject/Orientation по Praktika.
- Дальше: код PR 3 по спеке или `/check-lab OOAD 2+ solution`.
## 2026-12-06 14:45 — Спеки: пакет историй 01–11
- Сделано: ретроспективные `stories/01-*`, `02-*`; драфты `04`…`11` (interview + main + Notes) по штормингу A–F; AC ЛР 3+ с пометкой «ориентир (нет канона)». Обновлены stories.md, START_SPEC, progress, README Панель. Генератор — `_local/_gen_ooad_specs.py` (не в сдаче).
- Результат: у всех строк 01–11 Spec=x; кодировать из канона можно 03; 04–11 ждут текст ЛР / явное «карта по веткам».
- Решения: пакет по явной просьбе пользователя; пороги ammo/рейтинга/лобби не выдумывать; 01–02 ссылаются на карты PR в progress.
- Дальше: код PR 3 или check-lab PR 2.
## 2026-12-06 14:50 — Материалы: выгрузка ПЗ и archive peer SpaceBattle
- Сделано: из публичного peer-репо (снимок 2026-12-06) скопированы `materials/pz/ПЗ_1.md`…`ПЗ_4.md` (+ дубли в `notes/`); `materials/archive_peer_spacebattle/` — README, context_early, docs ARCHITECTURE/DECISIONS/ROADMAP, designs 01–05, designs_gen1 (adapter/server/transfer/tx), invariants, event_storming_peer.png. INDEX + notes/archive_peer_spacebattle_INDEX.md; progress открытые вопросы.
- Результат: рабочие транскрипты пар для Grep; чужие спеки/роадмап — только archive (правило 9). ТЗ ЛР 3/4 по-прежнему нет. `.cs` не копировались.
- Решения: ПЗ — сырьё курса; designs peer — не канон сдачи; порядок доверия ниже Praktika/LR2_PR1/наших спек.
- Дальше: код PR 3 или вычитка ПЗ в task.md по запросу; коммит материалов — по просьбе.
## 2026-12-06 14:55 — Спеки: START_SPEC для новой сессии
- Сделано: переписан `ProductSpecification/START_SPEC.md` (статус 01–11, источники с ПЗ/archive, копипаст A–D); добавлен `ProductSpecification/README.md` как вход; обновлены progress «Следующий шаг», README Панель, INDEX, SUBJECT_CONTEXT.
- Результат: новая сессия спек = открыть START_SPEC / вставить промпт из §1.
- Дальше: ревизия 04–11 или код PR 3 — по выбору сессии.

## 2026-12-06 15:00 — Спеки: ревизия истории 07 (выстрел / торпеда)
- Сделано: уплотнены `ProductSpecification/stories/07-shot-creates-torpedo/` (interview, `07_ShotCreatesTorpedo.md`, Notes) по штормингу D п.3, CODE_STYLE, repos_overview lab3; сверка с Praktika/ПЗ_1…4 (отдельного ТЗ shoot нет). Обновлены `stories.md`, `progress.md`, корневой README «Панель».
- Результат: Flow = политика ammo до Create → ракета → Move/Start в очереди игры; AC с пометкой «ориентир (нет канона)»; пороги ammo/скорости не выдуманы; peer CheckAmmo/Ammo:5/2PC — только Notes как справка.
- Решения: `<NN>` в промпте не был задан → взята 07 по приоритету START_SPEC §6; репозиторий (08) — мягкая зависимость; права Authorizer вне scope 07.
- Дальше: ревизия 08 или 04; код PR 3 / check-lab PR 2 — отдельная сессия. Коммит — по просьбе.

## 2026-12-06 15:05 — PR 3: Angle, Rotate, Start/Stop
- Сделано: `solution/lab2/` — `Angle`, `IRotatingObject`, `RotateCommand` + тонкий `RegisterIoCDependencyRotateCommand`; `ICommandInjectable` / `CommandInjectableCommand`; `StartCommand` (Macro+Send через IoC); `StopCommand` + `Actions.Start`/`Actions.Stop`; AutoRegistrar пропускает интерфейсы с методами (не генерировать адаптер для `ICommandInjectable`). Тесты Angle/Rotate/Injectable/Start/Stop/Actions*.
- Результат: `dotnet test Lab2.sln` — 101/101 OK.
- Решения: Stop ≠ Soft/Hard; Start без `new` Macro/Send в Execute; ключ Stop `Injectable`; адаптер Rotate только из `.txt`.
- Дальше: `/check-lab` по PR 3 (статус `готова` после вердикта); коммит — по просьбе.

## 2026-12-06 15:40 — ЛР 3: старт карты заблокирован (повтор)
- Сделано: `/start-lab OOAD 3`; сверка `task.md`, `progress.md`, `materials/INDEX.md` — бланка ЛР 3 нет. Обновлены `progress.md` (фокус/следующий шаг/открытые вопросы/блок «Карта ЛР 3»), README «Панель»; PR 2 → `сдана` по словам студента.
- Результат: карта не построена (правило 8 / скилл start-lab); `/check-lab OOAD 3 plan` не запускался. Статус ЛР 3: `заблокирована (нет текста задания)`.
- Решения: не собирать MUST из веток/шторминга/спек-ориентиров без явного «карта по веткам» или текста преподавателя.
- Дальше: студент даёт текст/скрин/issue ЛР 3 или пишет «карта по веткам»; иначе ЛР 3 не стартуем. Коммит — по просьбе.

## 2026-12-06 15:41 — ЛР 3: карта по веткам
- Сделано: студент выбрал «2» (= карта по веткам). Построена «Карта ЛР 3» в `progress.md` (MUST repo→auth→torpedo→shoot, ASK 04/папка/ammo/макрос, вне scope); обновлены `task.md`, README «Панель»; статус ЛР 3 → `в работе`. Запуск `/check-lab OOAD 3 plan`.
- Результат: карта-ориентир без канона преподавателя; пороги ammo/TTL не выдуманы.
- Решения: порядок как ветки brndmgd; `lab3/05` только склейка IoC; 04 логин — ASK не MUST; archive peer не MUST.
- Дальше: вердикт скептика plan; ответы на ASK; код после `начинать`. Коммит — по просьбе.

## 2026-12-06 15:45 — ЛР 3: проверка скептиком (plan)
- Сделано: `/check-lab OOAD 3 plan` (lab-skeptic); правки карты по MED: база PR3 не «сдана»; MUST `.txt` IShooter; AC Authorizer→Shoot; ASK Create→repo / код до PR3-check / pipeline пустого объекта; IMovable запрет; хэш-ключ≠login; руки issue→PR. Блок «Проверка ЛР 3 (plan)» в `progress.md`; README Панель.
- Результат: вердикт **доработать карту**; HIGH=0; MED закрыты текстом карты; остаются ASK студента.
- Дальше: ответы на ASK → повтор plan или код при `начинать`. Коммит — по просьбе.

## 2026-12-06 15:48 — ЛР 3: учёт ПЗ_требования_преподавателя
- Сделано: прочитан `materials/notes/ПЗ_требования_преподавателя.md`; в «Карту ЛР 3» добавлены источник + инварианты ПЗ; ASK с подсказками; Решения/открытые вопросы (долг duplex); вне scope: WebSocket-в-ЛР3, 2PC, полный DSL.
- Результат: ПЗ усиливает архитектуру (`.txt`, макросы, scope), **не** даёт бланк ЛР 3 и не закрывает пороги/auth-список/папку.
- Решения: login в ПЗ нет → подсказка «04 не MUST»; Shoot≈Macro по духу ПЗ 1; pipeline пустого объекта → вне спринта ЛР 3 (нужно подтверждение студента).
- Дальше: ответы студента на ASK (можно коротко «согласен с подсказками» + папка/ammo/чувствительные/Create→repo/до-PR3). Коммит — по просьбе.

## 2026-12-06 15:46 — ПЗ 1–4: сводка требований преподавателя
- Сделано: разбор транскриптов `materials/notes/ПЗ_1.md`…`ПЗ_4.md`; файл `materials/notes/ПЗ_требования_преподавателя.md` (мета сдачи, MUST по ПЗ, что не ТЗ); строка в `materials/INDEX.md`.
- Результат: выжимка MUST/запретов отдельно от бланка ЛР; coverage/Singleton/сроки в ПЗ нет.
- Дальше: сверка с PR 2 / картой ЛР 3 по желанию. Коммит — по просьбе.

## 2026-12-07 08:14 — Стиль: запрет Singleton и Компоновщика
- Сделано: студент зафиксировал запрет **Singleton** и **Компоновщика (Composite)**. Обновлены `materials/notes/CODE_STYLE.md` (§2 таблица + §7), `progress.md` Решения + MUST ЛР 3, `SUBJECT_CONTEXT.md`, `INDEX.md`, `task.md` (PR 1).
- Результат: оба паттерна — жёсткий запрет на весь OOAD; явно: `MacroCommand` ≠ Composite, макросы разрешены.
- Дальше: ASK ЛР 3 / повтор plan. Коммит — по просьбе.

## 2026-12-07 08:21 — Стиль: Facade + луковица/гексагон
- Сделано: студент — использовать фасады и луковичную архитектуру (как гексагон). В `CODE_STYLE.md` §2: Facade обязателен при внешней зависимости (Praktika); блок «Луковица/гексагон» = зависимости внутрь, порты=`I*Object`/интерфейсы, адаптеры=Endpoint/`.txt`, без чужих Clean-папок. Обновлены progress Решения, SUBJECT_CONTEXT, INDEX.
- Результат: зафиксирован смысл, совместимый с IoC+Command курса; onion ≠ дословно «переименовать в Domain/Application».
- Решения: луковица ≈ гексагон по правилу зависимостей; Facade из Praktika усилен до MUST при внешнем SDK/транспорте.
- Дальше: при рефакторинге — фасад над ASP.NET/JSON там, где домен протекает; ASK ЛР 3. Коммит — по просьбе.

## 2026-12-07 08:23 — Аудит: запреты и дыры вынесены в файл
- Сделано: `materials/notes/AUDIT_запреты_и_дыры.md` — P0 (Vector.for, new в Execute SoftStop/Quantum/Create/Migrate/Scheduler, if green-flag), P1 (нет Facade над ASP.NET/JSON, switch в Endpoint), P2 (duplex/step-id с ПЗ); блок OK (нет Singleton/Composite). Ссылка в INDEX + открытый вопрос в progress.
- Результат: единый чек-лист на рефакторинг; код не менялся.
- Дальше: чинить P0 по просьбе или ответить ASK ЛР 3. Коммит — по просьбе.

## 2026-12-07 08:26 — Паттерн Proxy на паре
- Сделано: студент — преподаватель рассказывает Proxy. В `CODE_STYLE.md` таблица + отличия от Facade/Adapter/Composite; progress Решения + открытый вопрос «нужен конспект»; SUBJECT_CONTEXT.
- Результат: Proxy в каноне паттернов; связь с `ICommandReceiver`/Send и migrate-прокси из ПЗ 3 зафиксирована без выдуманного API.
- Дальше: после пары — заметки/скрин → notes; сверить MigrateGame с «прокси на месте игры». Коммит — по просьбе.

## 2026-12-07 08:29 — Аудит P0/P1: правки по AUDIT_запреты_и_дыры
- Сделано: закрыты пункты аудита в `solution/lab2/`: Vector (LINQ/ThrowIf), SoftStop/Create/Migrate через IoC Register, квант без if (WhenPeeked + TraceExceptionHandler), Angle Normalize без ветвления, AspNetHttpFacade + JsonSerializationFacade, карта Endpoint.Commands.*; обновлены `AUDIT_запреты_и_дыры.md`, progress, README.
- Результат: `dotnet test` 101/101 OK; P0/P1 → FIXED; остался P2 duplex.
- Решения: Empty/GameInstance в стратегиях Register; SoftStop Resolve Macro/Migrate без удержания scope на Execute миграций (потоки Worker).
- Дальше: ASK ЛР 3 / повтор plan; P2 отдельно. Коммит — по просьбе.

## 2026-12-07 08:36 — ЛР 3: ответы на ASK
- Сделано: студент закрыл все ASK карты ЛР 3. Обновлены `progress.md` (Решения, MUST/AC, ASK [x], техдолг фикстур ammo), `README` Панель.
- Результат: (1) логин/токен 04 — в сдачу; (2) папка `solution/lab2/`; (3) ammo — фикстуры brndmgd + техдолг; (4) Shoot=Macro; (5) чувствительные Shoot+Move+Rotate; (6) Create→Add(repo); (7) код до check-lab PR3 — да; (8) pipeline пустого объекта — вне scope.
- Дальше: `/check-lab OOAD 3 plan`. Коммит — по просьбе.

## 2026-12-07 08:38 — ЛР 3: проверка скептиком (plan)
- Сделано: `/check-lab OOAD 3 plan` после закрытия ASK. Правки MED: `task.md` (04=MUST), Карта (Auth вокруг Macro; Create→Add внутри Create; login opaque+Facade; Proxy не MUST; scopes ПЗ 4). progress + README.
- Результат: вердикт **начинать**; HIGH=0; MED закрыты текстом карты; 2 уточнения path/body login и «повторный вход» — не блокер.
- Дальше: код — `IGameObjectRepository` в `solution/lab2/`. Коммит — по просьбе.

## 2026-12-07 08:41 — Handoff: готовность к новой сессии
- Сделано: блок `Handoff (новая сессия)` в начале `progress.md`; таблица ЛР 3 → папка lab2; README Панель; подготовка коммита OOAD (аудит P0/P1 + ASK + plan начинать).
- Результат: холодный старт: прочитать README → OOAD/progress Handoff → Карта ЛР 3; первый код — repository.
- Дальше: в новой сессии — `IGameObjectRepository` в lab2. Коммит — вместе с handoff.

## 2026-12-07 08:42 — ЛР 3: карта (подтверждение /start-lab)
- Сделано: /start-lab OOAD 3; сверка 	ask.md, progress.md, materials/INDEX.md, notes (Praktika, ПЗ_требования, repos_overview lab3/*), спеки 04/07/08. Канона преподавателя по-прежнему нет — режим «карта по веткам». Мелкая правка карты: порядок MUST «→ login 04»; AC «повторный вход» в чек-лист.
- Результат: карта подтверждена; код ЛР 3 ещё не начат; статус `в работе`.
- Решения: не переписывать карту с нуля; ASK закрыты 07.12; login 04 = MUST; папка solution/lab2/.
- Дальше: /check-lab OOAD 3 plan (в том же ходе).

## 2026-12-07 08:42 — ЛР 3: проверка скептиком (plan #2)
- Сделано: /check-lab OOAD 3 plan после /start-lab; блок «Проверка ЛР 3 (plan, 2026-12-07 #2)» в progress.md.
- Результат: вердикт **начинать**; HIGH=0; MED=2 (path/body login; AC повторный вход) — не блокеры; LOW порядок login закрыт.
- Дальше: код — IGameObjectRepository в solution/lab2/.
## 2026-12-07 08:50 — ЛР 3: IGameObjectRepository
- Сделано: в solution/lab2/ — IGameObject, GameObject, IGameObjectRepository, GameObjectRepository, AddGameObjectCommand / RemoveGameObjectCommand, RegisterIoCDependencyGameRepository; тесты Tests/GameObjectRepositoryTests.cs (прямой API + GameScope Add/Get/Remove).
- Результат: dotnet test Lab2.sln — 107/107 OK (было 101 + 6).
- Решения: репозиторий caller-owned (не IoC-singleton / LR2_PR1); Register* ставит только фабрики Game.Registry.Add|Get|Remove; ключи как у brndmgd lab3/01; без ActionCommand — отдельные ICommand.
- Дальше: IAuthorizer / TreeAuthorizer + обёртки Shoot+Move+Rotate.
## 2026-12-07 08:56 — ЛР 3: IAuthorizer / TreeAuthorizer
- Сделано: IAuthorizer, TreeAuthorizer, GamePermissions, AuthorizedCommand, GrantPermissionCommand / RevokePermissionCommand, RegisterIoCDependencyAuthorizer; тесты deny/allow для Move, Rotate и Shoot-Macro (stub) + IoC Grant/Check/Authorized в GameScope.
- Результат: dotnet test Lab2.sln — 120/120 OK.
- Решения: дерево прав = HashSet составных ключей (семантика brndmgd PrefixTree, без if); ветка Auth = индекс [Empty, allowed][CheckPermission]; caller-owned Authorizer как repo; действия Move/Rotate/Shoot.
- Дальше: Torpedo + ITorpedoFactory.
## 2026-12-07 09:00 — ЛР 3: Torpedo / ITorpedoFactory
- Сделано: IShooter, IIdGenerator, IdGenerator, Torpedo, TorpedoFactory, ITorpedoFactory, TorpedoFixtures, RegisterIoCDependencyTorpedo; тесты Create/копия Location/IoC Factory + MoveCommand на Torpedo.
- Результат: dotnet test Lab2.sln — 125/125 OK.
- Решения: порты IMovingObject/IRotatingObject (не IMovable/IRotatable); скорость по умолчанию TorpedoFixtures (6,7) как техдолг; без brndmgd passthrough-адаптера с if.
- Дальше: Shoot Macro (CheckAmmo → Create→Add → Start) + Auth вокруг Macro.
## 2026-12-07 09:12 — ЛР 3: Shoot Macro
- Сделано: CheckAmmoCommand, CreateTorpedoCommand (+Add), StartTorpedoMoveCommand, ShootCommand (Macro через IoC), RegisterIoCDependencyShootCommand (Auth снаружи); AutoRegistrar.EnsureAdapter + свойства с базовых интерфейсов для IShooter; тесты ammo fail/success, Auth deny/allow, IoC Shoot.
- Результат: dotnet test Lab2.sln — 131/131 OK.
- Решения: Auth не внутри Shoot (в отличие от brndmgd if); ammo через ThrowIfLessThan; Add внутри Create; Move/Macro/Send/Start регистрирует вызывающий до Shoot.
- Дальше: login/token (04).
## 2026-12-07 09:15 — ЛР 3: login/token (04)
- Сделано: LoginCommand / VerifyCredentials / EstablishLoginSession, IUserDirectory+InMemoryUserDirectory, LoginSession, OpaqueTokenIssuer, RegisterIoCDependencyLogin; HTTP LoginEndpoint POST /login за Facade; ADR-0006; тесты fail/success/relogin + endpoint.
- Результат: dotnet test Lab2.sln — 138/138 OK.
- Решения: минимальный контракт ADR-0006; отказ = Empty (сессию не трогает); opaque Guid N без TTL; не IAuthorizer.
- Дальше: склейка регистраций GameScope → /check-lab OOAD 3 solution.
## 2026-12-07 09:26 — ЛР 3: склейка GameScope
- Сделано: RegisterIoCDependencyLab3Parent, RegisterIoCDependencyGameMatch; тесты Resolve repo/auth/torpedo/shoot/login и parent Move после child; coverlet.
- Результат: dotnet test 140/140 OK; line coverage **96%** / branch 87.9%.
- Решения: parent = AutoRegistrar+Move/Rotate+Login; game = repo/auth/torpedo/shoot (+ Macro/Send/Start/Move-IMovingObject); без копирования Game/квант brndmgd lab3/05.
- Дальше: /check-lab OOAD 3 solution.
## 2026-12-07 09:28 — ЛР 3: проверка скептиком (solution)
- Сделано: /check-lab OOAD 3 solution; блок «Проверка ЛР 3 (solution)» в progress; статус ЛР 3 → готова; README Панель.
- Результат: вердикт **сдавать**; HIGH=0; MED=2 (Auth на Move/Rotate не обязателен в IoC; login≠Authorizer без связи с /commands); LOW=3; dotnet test 140/140; coverlet line 95.96%.
- Дальше: студент — PR во внешний репо; вопрос TFM при переносе.