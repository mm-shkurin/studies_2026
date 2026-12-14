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



## 2026-12-07 09:41 — Материалы: конспект пары Proxy / Visitor / отложенные



- Сделано: студент принёс записи с пары. Оформлены в `materials/notes/пара_07.12_Proxy_Visitor_отложенные.md`; строка в `materials/INDEX.md`; ссылки в `CODE_STYLE.md`, `SUBJECT_CONTEXT.md`; закрыт открытый вопрос про конспект Proxy в `progress.md`.



- Результат: Proxy на паре = умный указатель + refcount + LSP; Visitor (IDE); отложенные вычисления — пример `(A*C+B)[0][1]` без полной развёртки.



- Дальше: при скрине доски — дописать развёртку отложенных вычислений; сверить migrate-прокси с ПЗ 3.







## 2026-12-07 09:45 — Пара: отложенные вычисления на C#



- Сделано: студент — вопрос/домашка по отложенным вычислениям на **C#**. Дописано в `пара_07.12_Proxy_Visitor_отложенные.md` (ориентир формы IMatrix/Sum/Product + At) и открытый вопрос в progress.



- Результат: C++ smart_ptr с пары = иллюстрация Proxy/LSP; сдавать/компилировать — C#.



- Дальше: ждать текст/скрин задания → набросать варианты и прогнать `dotnet`.







## 2026-12-07 09:52 — Пара: на доске IMatrix + Sum



- Сделано: студент — преподаватель пишет интерфейс матрицы и класс суммы (C#). Заготовка под дословный код в `пара_07.12_Proxy_Visitor_отложенные.md`.



- Результат: гипотеза Proxy-выражений подтверждается ходом пары (Sum первым).



- Дальше: дождаться кода с доски → вставить в notes → собрать/дописать по заданию.







## 2026-12-07 10:13 — Материалы: доска Matrix/Sum/Row/operator+



- Сделано: студент прислал продолжение пары. В `пара_07.12_Proxy_Visitor_отложенные.md`: идея дерева разбора → объекты; `Matrix` + `Sum` + прокси `Row` + `operator+`; INDEX/CODE_STYLE/SUBJECT_CONTEXT/progress.



- Результат: зафиксирован код занятия по отложенным вычислениям (C#); дыры — Product/`*`, хранилище, компилируемый пример.



- Дальше: дописывать с доски (`*`, indexer) или собрать минимальный пример по просьбе.







## 2026-12-07 10:16 — Отложенные матрицы: C# + тесты



- Сделано: `OOAD/solution/deferred-matrix/` — `Matrix` (abstract) + `ArrayMatrix`/`Sum`/`Product`/`Row` + `+`/`*`; xUnit на все выражения из списка студента; README; notes/INDEX/progress.



- Результат: `dotnet test DeferredMatrix.Tests` — **10/10** OK. `interface Matrix` с доски заменён на abstract class ради операторов и `[i][j]`.



- Решения: квадратные матрицы; произведение — свёртка в `GetIj` без полной материализации.



- Дальше: сверить с доской (имена get_ij / interface), при отличии — подогнать.







## 2026-12-07 10:45 — ЛР 3: перенос и PR во внешний репо



- Сделано: синхрон `solution/lab2/` → `Desktop/OOAnD_course` (ветка `lab3/auth-shoot-login` от main с PR1); добиты ветки coverage (CoverageBoostTests); issue #2 и PR #3 в mm-shkurin/ooand_spaceship; progress/README.



- Результат: локально `dotnet test` **145/145**; line **96.3%** / branch **93.2%**; format OK; TFM net10 (как CI курса 10.0.x). PR: https://github.com/mm-shkurin/ooand_spaceship/pull/3



- Решения: в один PR уехали ЛР 3 + накопленные PR2/PR3 (в ooand_spaceship после PR1 их не было); порог CI 90/90 — branch поднят с ~89%.



- Дальше: дождаться зелёного CI на PR #3.







## 2026-12-07 10:47 — ЛР 3: CI зелёный на PR #3



- Сделано: проверка `gh pr checks` / Actions run 47751430879 на mm-shkurin/ooand_spaceship PR #3; progress + README.



- Результат: job `test-and-coverage` **pass** (47s); conclusion success.



- Дальше: скинуть URL PR преподавателю.







## 2026-12-07 10:58 — ЛР 4: старт заблокирован (нет бланка)



- Сделано: /start-lab OOAD 4 по скиллу; сверка task.md, INDEX, progress — канона ЛР 4 нет (только ориентир lab4/collision + спека 09). Карту не строили (правило 8). Открытый вопрос + README/progress.



- Результат: стоп до текста/скрина или явного «карта по веткам».



- Дальше: студент даёт бланк или разрешение как на ЛР 3.







## 2026-12-07 11:00 — ЛР 4: карта (по веткам)



- Сделано: студент — вариант 2 «карта по веткам lab4/collision». Блок «Карта ЛР 4» в progress.md; чек-лист в task.md; Handoff/таблица/README; статус ЛР 4 → в работе. Канона преподавателя нет.



- Результат: MUST-ориентир (ICollidable, spatial index, precomputed checker, CollisionData, Check/Update commands, IoC); 5 ASK открыты; вне scope — астероиды/рейтинг/реплей/IMovable.



- Решения: режим как ЛР 3; имена brndmgd — ориентир, не acceptance.



- Дальше: /check-lab OOAD 4 plan; параллельно студент может закрыть ASK.







## 2026-12-07 11:02 — ЛР 4: проверка скептиком (plan)



- Сделано: /check-lab OOAD 4 plan; блок «Проверка ЛР 4 (plan)» в progress; README.



- Результат: вердикт **доработать карту**; HIGH=открытые ASK; MED=адаптер ICollidable, Destroy семантика, порядок Update→Check, Facade на CollisionData, Proxy не MUST, point≠planet.



- Дальше: студент закрывает ASK → правка карты → снова plan.







## 2026-12-07 11:10 — Материалы: Visitor и State в конспект пары



- Сделано: в `materials/notes/пара_07.12_Proxy_Visitor_отложенные.md` — §2 Visitor (`FormulaVisitor`, компилятор↔Sum/Mul/Row, SAX); §4 State (`Next()`, цикл while, набросок State1); связи с operator+/∗. INDEX, CODE_STYLE, SUBJECT_CONTEXT, progress.



- Результат: конспект пары 07.12 закрывает Proxy + Visitor + State + отложенные матрицы.



- Дальше: ASK ЛР 4 (или скрин доски State/Visitor при отличии).







## 2026-12-11 21:29 — Материалы: Speakr-транскрипты пар (2026-12-03)



- Сделано: архив `speakr-transcripts-2026-12-03.7z` → `materials/speakr/` (31 запись: `*_raw.txt`, `*_summary.md`, `manifest.json`); копии для Grep в `materials/notes/speakr/` + каталог `notes/speakr/README.md`; строка в `materials/INDEX.md`.



- Результат: полный пакет расшифровок пар ООАиП (SOLID, IoC, Command/Macro, сервер/акторы, auth+коллизии id 14, префиксное дерево id 17, паттерны). Не бланк ЛР; есть вероятные дубли summary. Рядом остаются `pz/ПЗ_1`…`4` как отдельный источник.



- Дальше: для ЛР 4 — разобрать id 14 и 17 → закрыть ASK карты / ответы студента; затем снова `/check-lab OOAD 4 plan`.







## 2026-12-11 21:33 — Материалы: Speakr digest ids 14, 17 (smoke `/digest-lectures`)



- Сделано: прогон `/digest-lectures OOAD 14,17` — digests `notes/speakr/digests/14-*.md`, `17-*.md`; скептик сначала `доработать` → правки (якорь топлива §7, overlap 14↔17, MUST 17 разбит, STT); `DIGEST_AUDIT.md`; code-map `notes/speakr/CODE_MAP.md` (24 строки); блок «Предложения Speakr → ЛР 4» в `progress.md`. ASK/MUST карты не закрывались.



- Результат: digests `accepted`; collision-кода в `solution/lab2/` нет; конфликт id 14 «шаг в Move» vs карта «отдельная CheckCollision»; Authorizer есть (HashSet, не trie).



- Дальше: ответы студента на вопросы в «Предложения Speakr → ЛР 4» → правка карты → `/check-lab OOAD 4 plan`.







## 2026-12-11 21:40 — Скилл digest-lectures: work/NN-slug + best practices



- Сделано: артефакты скилла → `materials/notes/speakr/work/` (папка на id: `00`–`07`); миграция 14 и 17; канон `work/CODE_MAP.md`, `work/DIGEST_AUDIT.md`; обновлены SKILL, агенты, templates, `BEST_PRACTICES.md`; INDEX/README speakr; указатели в `digests/`.



- Результат: map-before-MUST, claim units (class/support/STT), defense cues; Speakr по-прежнему не бланк ЛР.



- Дальше: ответы на «Предложения Speakr → ЛР 4»; новые id — сразу в `work/`.







## 2026-12-11 21:45 — Speakr handoff: HANDOFF.md + флаг



- Сделано: `materials/notes/speakr/work/HANDOFF.md` (done 14/17, pending, волна A=15,6,11, вопросы ЛР 4); блок «Speakr digests» в `progress.md`; скилл — флаг `handoff` / standalone.



- Дальше: ASK ЛР 4 или `/digest-lectures OOAD 15,6,11 handoff`.







## 2026-12-11 21:37 — ЛР 4: Speakr → code map (id 14, 17)



- Сделано: lecture-code-mapper по digest 14 и 17; создан `materials/notes/speakr/CODE_MAP.md` (23 строки таблицы); блок «Предложения Speakr → ЛР 4» в `progress.md` (ASK не закрыты, MUST карты не тронуты).



- Результат: collision-код в `solution/lab2/` отсутствует (Grep); ЛР 3 auth/move/torpedo/repo — есть; конфликты: шаг коллизии в Move (Speakr) vs отдельная команда (карта); trie прав (лекция) vs `HashSet` в `TreeAuthorizer`.



- Дальше: ответы студента на `questions_to_user` в progress → закрытие ASK → `/check-lab OOAD 4 plan`.







## 2026-12-11 21:52 — Материалы: Speakr digest ids 15, 6, 11 (волна A)







- Сделано: /digest-lectures OOAD 15,6,11 (batch-nonstop) — папки materials/notes/speakr/work/15-*, work/06-*, work/11-* (файлы 00–07); skeptic сначала доработать (HIGH DIP без claim на id 15) → правки C18/C19 → принять; work/DIGEST_AUDIT.md; code-map work/CODE_MAP.md (+26 строк; 14/17 сохранены); блок «Предложения Speakr → инфра / PR2–3» в progress.md; work/HANDOFF.md.



- Результат: accepted 6, 11, 14, 15, 17. Волна A = Game/Macro/IoC (контекст PR2–3), не бланк коллизий; новых ASK ЛР 4 нет; конфликт «коллизия в Move» (6/15) дублирует открытый вопрос блока 14/17. Id 20 ≈ дубль 11 (stub не создавался).



- Дальше: ответы студента на «Предложения Speakr → ЛР 4» → /check-lab OOAD 4 plan. Очередь Speakr: волна B 3,4,28 или /digest-lectures OOAD handoff.







## 2026-12-11 21:52 — Материалы: Speakr digest ids 3, 4, 28 (волна B)







- Сделано: /digest-lectures OOAD 3,4,28 (batch-nonstop) — папки materials/notes/speakr/work/3-*, work/4-*, work/28-* (файлы 00–07); skeptic сначала **доработать** (MED: overlap 4↔28, leak в defense cues id 4) → правки → **принять**; stub work/27-* (duplicate_of 3); work/DIGEST_AUDIT.md; code-map (+строки 3/4/28); блок «Предложения Speakr → PR 2 / сервер» в progress.md; work/HANDOFF.md.



- Результат: accepted **3, 4, 6, 11, 14, 15, 17, 28** (+ stub **27→3**). Волна B = планировщик / акторы / pipeline сообщений (контекст PR 2), не бланк коллизий; новых ASK ЛР 4 нет. Pending 22 id; следующая волна C: **7, 8, 9**.



- Дальше: ответы студента на «Предложения Speakr → ЛР 4» → /check-lab OOAD 4 plan. Очередь Speakr: /digest-lectures OOAD 7,8,9.







## 2026-12-11 21:53 — Speakr → code map (ids 3, 4, 28; PR 2 / сервер)



- Сделано: lecture-code-mapper по accepted work/3-*, work/4-*, work/28-*; **27** stub duplicate_of 3 — отдельно не маппили. Дописаны строки в materials/notes/speakr/work/CODE_MAP.md (14/17/15/6/11 сохранены); указатель notes/speakr/CODE_MAP.md без изменений. Блок «Предложения Speakr → PR 2 / сервер» в progress.md. Карта ЛР 4 MUST/ASK не тронуты.



- Результат: сверка Grep solution/lab2/ — Scheduler/GameInstance/SoftHard/Migrate/Endpoint/hash/TrySend в основном **есть**; мультисервер/клиентский hash/50 мс — **нет**; t1+t2 — **конфликт**/не AC. Новых ASK ЛР 4 нет.



- Дальше: ответы студента на «Предложения Speakr → ЛР 4»; опционально 2 вопроса долга duplex/hash из блока PR 2 (не блокер plan).







## 2026-12-11 21:54 — Материалы: Speakr handoff







- Сделано: /digest-lectures OOAD handoff — перескан work/*/00-meta.md; перезаписан materials/notes/speakr/work/HANDOFF.md; синхронизированы блок «Speakr digests» и Handoff в progress.md; панель README; строка в 



otes/speakr/README.md.



- Результат: accepted **3, 4, 6, 11, 14, 15, 17, 28** (+ stub **27→3**); pending **22** id; волны A/B done; следующая волна C: **7, 8, 9**. Digester/skeptic не запускались.



- Дальше: ответы на «Предложения Speakr → ЛР 4» → /check-lab OOAD 4 plan; очередь Speakr — /digest-lectures OOAD 7,8,9.











## 2026-12-11 21:56 — Материалы: Speakr handoff







- Сделано: /digest-lectures OOAD handoff — перескан work/*/00-meta.md; перезаписан materials/notes/speakr/work/HANDOFF.md; синхронизированы блок «Speakr digests» и дата в progress.md (Следующий шаг ЛР 4 не трогали; панель README без смены). Digester/skeptic не запускались.



- Результат: accepted **3, 4, 6, 11, 14, 15, 17, 28** (+ stub **27→3**); drafts —; pending **22** id; следующая волна C: **7, 8, 9**.



- Дальше: ответы на «Предложения Speakr → ЛР 4» → /check-lab OOAD 4 plan; очередь Speakr — /digest-lectures OOAD 7,8,9.







## 2026-12-11 22:04 — Материалы: Speakr digest ids 29, 30, 32 (волна D)



- Сделано: /digest-lectures OOAD 29,30,32 (batch-nonstop) — папки materials/notes/speakr/work/29-*, work/30-*, work/32-* (файлы 00–07); skeptic сначала **доработать** (MED: overlap_detail id 29 ↔ 32) → правка meta → **принять**; work/DIGEST_AUDIT.md; code-map (+15 строк Builder/Bridge/Prototype); блок «Предложения Speakr → паттерны / Builder·Bridge·Prototype» в progress.md; work/HANDOFF.md; панель README.

- Результат: accepted **3, 4, 6, 7, 8, 9, 11, 14, 15, 17, 28, 29, 30, 32** (+ stub **27→3**). Волна D = Builder / мост / порождающие (язык защиты; Singleton/Composite в solution запрещены). Новых ASK ЛР 4 нет. Pending **16** id; следующая волна E: **18, 23, 25**.

- Дальше: ответы студента на «Предложения Speakr → ЛР 4» → /check-lab OOAD 4 plan. Очередь Speakr: /digest-lectures OOAD 18,23,25.



## 2026-12-11 22:04 — Материалы: Speakr digest ids 7, 8, 9 (волна C)



- Сделано: /digest-lectures OOAD 7,8,9 (batch-nonstop) — папки materials/notes/speakr/work/07-*, work/08-*, work/09-* (файлы 00–07); skeptic сначала **доработать** (MED: overlap id 8; FORBIDDEN enumeration id 9) → правки → **принять**; work/DIGEST_AUDIT.md; code-map (+19 строк Command/TDD/SOLID); блок «Предложения Speakr → Command / TDD / SOLID» в progress.md; work/HANDOFF.md; панель README.

- Результат: accepted **7, 8, 9** (полный список вместе с волной D: **3, 4, 6, 7, 8, 9, 11, 14, 15, 17, 28, 29, 30, 32** + stub **27→3**). Волна C = Command / TDD / SOLID (стиль), не бланк коллизий; новых ASK ЛР 4 нет. Pending **16** id; следующая волна E: **18, 23, 25**.

- Дальше: ответы студента на «Предложения Speakr → ЛР 4» → /check-lab OOAD 4 plan. Очередь Speakr: /digest-lectures OOAD 18,23,25.



## 2026-12-11 22:08 — Материалы: Speakr stubs ids 19, 20, 21, 22, 24



- Сделано: /digest-lectures OOAD 19,20,21,22,24 — только 00-meta (duplicate_of): 19→2, 20→11, 21→12, 22→13, 24→10; DIGEST_AUDIT; строки-заглушки в CODE_MAP; HANDOFF + progress Speakr + README.

- Результат: stubs приняты; code-map/claims не строились. Pending **11** id (E 18/23/25 + 1,2,5,10,12,13,16,31). Каноны 2/10/12/13 ещё не digested.

- Дальше: ответы на «Предложения Speakr → ЛР 4»; не дублировать E; иначе /digest-lectures OOAD 5,12,2.



## 2026-12-11 22:14 — Speakr → code map (ids 18, 23, 25)



- Сделано: lecture-code-mapper по accepted `work/18-*`, `work/23-*`, `work/25-*` — +16 строк в `materials/notes/speakr/work/CODE_MAP.md`; блок «Предложения Speakr → теория / сложность / серверы» в `progress.md` (блоки «→ ЛР 4» и др. не затирались); указатель `notes/speakr/CODE_MAP.md` без изменений (уже pointer). ASK ЛР 4 / Soft·Hard не трогались.

- Результат: procedural-фокус — обобщение портов (18), выбор структур/ban «серебряной пули» (23), очередь игры+cross-ref 3/4/28 (25); C21 spatial — только вопрос. Новых collision MUST нет.

- Дальше: ответы студента на «Предложения Speakr → ЛР 4»; очередь Speakr — `/digest-lectures OOAD 5,12,2` (+ handoff при необходимости).


## 2026-12-11 22:15 — Материалы: Speakr digest ids 18, 23, 25 (волна E)

- Сделано: /digest-lectures OOAD 18,23,25 (batch-nonstop) — папки materials/notes/speakr/work/18-*, work/23-*, work/25-* (файлы 00–07); skeptic сначала **доработать** (MED: «закон Брукса» в patterns id 23; устаревший overlap id 25) → правки → **принять**; work/DIGEST_AUDIT.md; code-map (+16 строк теория/сложность/серверы); блок «Предложения Speakr → теория / сложность / серверы» в progress.md; work/HANDOFF.md; панель README.
- Результат: accepted **18, 23, 25** (волна E). На диске также accepted 13/16/31 + stubs дублей (параллельные прогоны). Pending **5** id: **1, 2, 5, 10, 12** (drafts 2/5/12). Новых ASK ЛР 4 нет; Soft/Hard из 25 не invent.
- Дальше: ответы студента на «Предложения Speakr → ЛР 4» → /check-lab OOAD 4 plan. Очередь Speakr: /digest-lectures OOAD 5,12,2.

## 2026-12-11 22:17 — Материалы: Speakr digest ids 16, 31, 13

- Сделано: /digest-lectures OOAD 16,31,13 (batch-nonstop) — папки materials/notes/speakr/work/16-*, work/31-*, work/13-* (файлы 00–07); skeptic сначала **доработать** (MED: FORBIDDEN gloss id 13; soft-ask/scrubbing/cue id 31) → правки → **принять**; stub 22→13 уже был; work/DIGEST_AUDIT.md; code-map (+~19 строк Macro/Stop, защита, агент); блоки «Предложения Speakr → Macro / Stop», «→ защита / вклад», «→ изолированный агент» в progress.md; work/HANDOFF.md; панель README.
- Результат: accepted **16, 31, 13** (не бланк коллизий). Новых ASK ЛР 4 нет. По диску pending **2** id: **1, 10** (волна F 5/12/2 уже accepted параллельно).
- Дальше: ответы студента на «Предложения Speakr → ЛР 4» → /check-lab OOAD 4 plan. Очередь Speakr: /digest-lectures OOAD 10,1.

## 2026-12-11 22:17 — Материалы: Speakr digest ids 5, 12, 2 (волна F)

- Сделано: /digest-lectures OOAD 5,12,2 (batch-nonstop) — папки work/5-*, work/12-*, work/2-* (00–07); skeptic **принять** (+ housekeeping stubs 19/21, overlap 7/8↔5); CODE_MAP (+~21 строк); блок «Предложения Speakr → исключения / FQN / генерация» в progress.md; DIGEST_AUDIT; HANDOFF.
- Результат: accepted **5, 12, 2** (каноны stubs 20 уже 11; 19→2, 21→12 обновлены). Новых ASK ЛР 4 нет. Pending **1, 10**.
- Дальше: ответы на «Предложения Speakr → ЛР 4»; очередь Speakr — /digest-lectures OOAD 10,1.

## 2026-12-11 22:19 — Материалы: Speakr handoff

- Сделано: /digest-lectures OOAD handoff — сверка work/*/00-meta.md с manifest; обновлены work/HANDOFF.md и блок Speakr/Handoff в progress.md (без digester/skeptic).
- Результат: accepted **23** id; stubs **6**; drafts **0**; pending **2** id (**1, 10**). Следующая волна: /digest-lectures OOAD 10,1. Приоритет курса: ASK ЛР 4.
- Дальше: ответы на «Предложения Speakr → ЛР 4» → /check-lab OOAD 4 plan; при свободной очереди — 10,1.

## 2026-12-11 22:24 — Материалы: Speakr code-map ids 10, 1 (волна G)

- Сделано: lecture-code-mapper для accepted work/10-* и work/1-*; stub 24→10 не маппить отдельно. Обновлены materials/notes/speakr/work/CODE_MAP.md (+12 строк, stub 24 → канон 10), блоки «Предложения Speakr → IoC / Macro (id 10)» и «→ рамка курса / ИИ (id 1)» в progress.md (без замены ЛР 4 / других Speakr), work/HANDOFF.md (pending пусто).
- Результат: overlap 10 с 6/11/15/16 — Resolve/Macro есть; Move+fuel/config — нет; новых collision ASK нет. Id 1 — теория/политика (не бланк ЛР 4). Карта MUST не трогалась.
- Дальше: ответы студента на «Предложения Speakr → ЛР 4» → /check-lab OOAD 4 plan.

## 2026-12-11 22:26 — Материалы: Speakr digest ids 10, 1 (волна G)

- Сделано: /digest-lectures OOAD 10,1 (batch-nonstop) — папки work/10-*, work/1-* (00–07); skeptic сначала **доработать** (MED: автоматы без claim id 1; LOW: STT/gap/stub 24/композиция) → правки → **принять**; stub 24 path → work/10-*; DIGEST_AUDIT; CODE_MAP (+~13 строк); блоки «→ IoC / Macro (id 10)» и «→ рамка курса / ИИ (id 1)» в progress; HANDOFF.
- Результат: accepted **10, 1**. Очередь Speakr **пуста** (25 accepted + 6 stubs). Новых ASK ЛР 4 нет. Вопрос вне ЛР 4: STT «Гучев/гуща» vs Буч.
- Дальше: ответы студента на «Предложения Speakr → ЛР 4» → /check-lab OOAD 4 plan.

## 2026-12-11 22:33 — ЛР 4: закрытие ASK (пакет Speakr + пары/ПЗ)

- Сделано: студент «согласен» на пакет ответов; обновлены OOAD/progress.md (Handoff, Решения, Карта ЛР 4 MUST/ASK/критерии/вне scope, блок «Предложения Speakr → ЛР 4»), materials/notes/speakr/work/HANDOFF.md, панель README.md.
- Результат / решения: (1) папка `solution/lab2/`; (2) CollisionData = brndmgd + техдолг + ноутбук id 17; (3) Macro Move→UpdateSpatial→CheckCollision, без врезки в MoveCommand, hooks в квант не MUST; (4) проскакивание = две смещённые сетки; (5) ICollidable на существующих, Ship не обязателен; (6) point.txt = геометрия точки, не планета.
- Дальше: /check-lab OOAD 4 plan → при начинать — код collision.

## 2026-12-11 22:35 — ЛР 4: проверка скептиком (plan)

- Сделано: /check-lab OOAD 4 plan (lab-skeptic, fresh); блок «Проверка ЛР 4 (plan, 2026-12-11)» в progress.md; Handoff/следующий шаг/README; log.
- Результат: вердикт **начинать**. HIGH=0. MED=7 (из них 3 questions_to_user: адаптер ICollidable; Destroy=Remove vs мёртвый; ключ Macro Move vs MoveAndCollide). Сняты HIGH/ASK от 07.12.
- Дальше: ответы студента на 3 MED → код collision в solution/lab2/.

## 2026-12-11 22:37 — Материалы: аудит PR ↔ Speakr

- Сделано: сверка внешних PR `mm-shkurin/ooand_spaceship` (#1 merged, #3 open) и `solution/lab2/` с `work/*/03-must-should-forbidden.md` + `CODE_MAP.md` + ПЗ; файл `materials/notes/AUDIT_PR_vs_Speakr_2026-12-11.md` (вердикт, матрица PR, решения A–M, чеклист §5); ссылки в progress Handoff/Открытые вопросы и панель README.
- Результат: ядро архитектуры — OK; P0 — упаковка «PR2 сдан» без отдельного PR, CI body #3, ЛР4 после 3 MED; P1 — duplex/throughput/docs/exception-registry/check-lab PR3; P2 — clear Stop, UUID, fuel, Matrix/агент. Осознанные отклонения (SoftStop Worker↔Worker, HTTP, HashSet прав, collision вне Move) — зафиксированы как OK с формулировками защиты.
- Дальше: студент — §5 аудита (ASK A1–A3 + 3 MED ЛР 4) → правки / код collision.

## 2026-12-11 22:39 — ЛР 4: закрытие MED + старт кода collision

- Сделано: студент «давай» (= рекомендации агента / ПЗ); MED в progress (Решения, Проверка plan 11.12, Handoff); старт реализации collision в solution/lab2/.
- Результат / решения MED: (1) ICollidable + `.txt`/AutoRegistrar; (2) Destroy = только Registry.Remove; (3) ключ `Commands.MoveAndCollide`, Move не трогать; (4) Facade для CollisionData FS; (5) геометрия/trie ≠ матрица исходов.
- Дальше: код → dotnet test → /check-lab OOAD 4 solution.

## 2026-12-11 22:43 — ЛР 4: каркас collision (код + тесты)

- Сделано: порты ICollidable/ISpatialIndex/ICollisionChecker/ICollisionOutcomeRules/ICollisionDataSource; Collision/* (UniformGrid две сетки, Precomputed trie, FileFacade, OutcomeTable, InMemory); Commands UpdateSpatial/CheckCollision/MoveAndCollide; RegisterIoCDependencyCollision; CollidableBody; Torpedo:ICollidable; repo.GetAll; CollisionData/*.txt + notebooks/generate_collision_tables.py; Tests/CollisionTests.cs (7); Vector.Subtract.
- Результат: `dotnet test Lab2.sln` — **152** пройдено, 0 fail. CollisionData — техдолг-сэмпл (не байты brndmgd). GameMatch без авто-подключения collision (отдельный Register).
- Дальше: /check-lab OOAD 4 solution; coverage перед внешним PR.

## 2026-12-11 22:45 — ЛР 4: проверка скептиком (solution)

- Сделано: /check-lab OOAD 4 solution (lab-skeptic); блок «Проверка ЛР 4 (solution, 2026-12-11)» в progress; статус ЛР 4 → **готова**; Handoff/README/log.
- Результат: вердикт **сдавать**. HIGH=0. MED=5 (CODE_STYLE if/ForEach; нет теста .txt-адаптера ICollidable; CreateDefault E2E; CollisionData сэмпл). Acceptance: test+coverage+карта met; внешний PR unmet (руками). Line coverage ~95.6%.
- Дальше: студент — внешний PR → `сдана`; опционально MED до PR.

## 2026-12-11 23:01 — ЛР 4: сдача (внешний PR)

- Сделано: MED-тесты EnsureAdapter ICollidable + CreateDefault E2E; синк `solution/lab2/` → `Desktop/OOAnD_course` ветка `lab4/collision` (от lab3/auth-shoot-login); issue #4 + PR #5 в mm-shkurin/ooand_spaceship; статус ЛР 4 → **сдана**; progress/README/HANDOFF/log.
- Результат: локально `dotnet test` **154/154** (Studies и OOAnD_course). PR: https://github.com/mm-shkurin/ooand_spaceship/pull/5 ; issue: https://github.com/mm-shkurin/ooand_spaceship/issues/4 . CI net10.0.x — запущен.
- Решения: CI = net10 (как PR1/ЛР3); `сдана` после внешнего PR; ForEach оставлен как у MacroCommand.
- Дальше: дождаться зелёного CI на PR #5.

## 2026-12-11 23:03 — ЛР 4: CI зелёный на PR #5

- Сделано: проверка `gh pr checks` / Actions run 48831612839 на mm-shkurin/ooand_spaceship PR #5; progress + README; тег `ooad-lab4-submitted` запушен.
- Результат: CI **success** (test-and-coverage pass, ~50s).
- Дальше: `/defense OOAD 4` перед защитой.

## 2026-12-11 23:26 — ЛР 4: поднять branch coverage Game

- Сделано: тесты веток collision (Outcome Left/Right, trie cache/miss, FileFacade empty/#, negative FloorDiv, SoftStop IoC без timeout) в OOAnD_course + sync в `solution/lab2/Tests`; push `lab4/collision` → PR #5.
- Результат: локально Game line **96.8%** / branch **95.2%** (217/228); порог CI 90/90.
- Дальше: дождаться CI на обновлённом PR #5.

## 2026-12-12 10:28 — ЛР 3: чистый PR без сервера ЛР 2

- Сделано: в `ooand_spaceship` выделен сервер ЛР 2 в ветку `lab2/server-stack` (77 файлов от `main`); поверх неё ветка `lab3/auth-shoot-only` только с файлами ЛР 3 (repo/Authorizer/Shoot/login); открыт PR #6 base=`lab2/server-stack`. Обновлены `OOAD/progress.md` (ссылки PR #6 / #3).
- Результат: [PR #6](https://github.com/mm-shkurin/ooand_spaceship/pull/6) — **57** файлов (+2036/−37); локально `dotnet test` **145/145**. Старый [PR #3](https://github.com/mm-shkurin/ooand_spaceship/pull/3) в `main` — 132 файла (ЛР 3 + накопленный сервер).
- Решения: сервер SoftStop/квант/Endpoint/Rotate не входит в diff ЛР 3 — для преподавателя смотреть PR #6, не #3.
- Дальше: скинуть URL PR #6; при необходимости закрыть/прокомментировать PR #3; дождаться CI на #6.

## 2026-12-12 10:30 — ЛР 3: PR сервера + комментарии

- Сделано: открыт [PR #7](https://github.com/mm-shkurin/ooand_spaceship/pull/7) `lab2/server-stack` → `main` (77 файлов, без ЛР 3); комментарии на PR #3 (указатель на #6) и #6 (про CI только на `main`); панель README обновлена.
- Результат: открыты #7 (сервер), #6 (чистая ЛР 3, 57 файлов), старый #3 (132 файла) и #5 (ЛР 4).
- Решения: CI workflow срабатывает только на `pull_request` → `main`; чтобы #6 получил CI — сначала merge #7, затем сменить base #6 на `main`.
- Дальше: merge #7 → retarget #6 на `main` → CI; преподавателю ссылка на #6 (или на #7+#6 по порядку).

## 2026-12-12 10:35 — ЛР 4: чистый PR без ЛР 3/сервера

- Сделано: ветка `lab4/collision-only` от `lab3/auth-shoot-only` только с файлами коллизий (32); [PR #8](https://github.com/mm-shkurin/ooand_spaceship/pull/8); комментарий на старом [PR #5](https://github.com/mm-shkurin/ooand_spaceship/pull/5); progress/README.
- Результат: PR #8 — **32** файла (+1014/−14); локально `dotnet test` **160/160**. Старый PR #5 в `main` — 155 файлов.
- Решения: тот же стек, что у ЛР 3 — база = предыдущая чистая ветка, не `main`.
- Дальше: после merge #7→#6 сменить base #8 на `main` для CI; преподавателю URL #8.

## 2026-12-13 12:18 — Синхронизация с EduCab (контактная работа)

- Сделано: сверка ленты заданий EduCab ФИТ-242 со снимком в `_educab_sync/`; актуализированы progress/task/INDEX/панель README где были расхождения.
- Результат: см. корневой `log.md` и `_educab_sync/SUMMARY.md`.
- Дальше: по «Следующий шаг» в progress.md предмета.
