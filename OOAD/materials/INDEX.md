# Материалы — OOAD / ООАиП

Объектно-ориентированный анализ и проектирование (Тюменцев Е.А., Малицкий А.С.).  
По студенческим репозиториям и конспекту практики: предмет — **C# / .NET**, игровой сервер (космический корабль), TDD, IoC, команды, покрытие ≥ 90%. Это не UML-курс.

## Файлы

| Файл | Notes | Содержание | Когда нужен |
|---|---|---|---|
| — | [notes/SUBJECT_CONTEXT.md](notes/SUBJECT_CONTEXT.md) | **Контекст для любой сессии**: стек, зависимости, легенда и полный ход event storming, стыковка с ЛР/PR, генерация, порядок работы агента | читать первым после progress.md |
| `../ProductSpecification/START_SPEC.md` | [../ProductSpecification/README.md](../ProductSpecification/README.md); [stories.md](../ProductSpecification/stories.md) | **Старт сессии «пишем спеку»**: статус 01–11, копипаст промптов A–D, порядок доверия (ПЗ, archive) | читать первым при составлении спек |
| `../ProductSpecification/stories.md` | [../ProductSpecification/templates/story-templates.md](../ProductSpecification/templates/story-templates.md); истории в `../ProductSpecification/stories/` | Карта историй (Done/In Progress/Backlog) по штормингу + PR; спеки в стиле absolute555/textery/delikat | доменный backlog и спека перед кодом PR 3+ |
| `../ProductSpecification/ui/mockups/index.html` | styles.css, mockup.js | HTML-мокап клиента: экраны A–F шторминга, pixel UI «Terraria-like», поле сверху (Canvas) | визуал клиента / согласование UX до Phaser |
| `ООАиП кораблики.jpg` | [notes/SUBJECT_CONTEXT.md](notes/SUBJECT_CONTEXT.md) §3–4; превью `notes/event_storming_*.jpg` | Event storming доски: авторизация → лобби/поиск → игра → коллизии → рейтинг → реплей | домен на весь курс; для PR 2+ |
| — (чат, 27.11.2026) | [notes/LR2_PR1_infrastructure.md](notes/LR2_PR1_infrastructure.md) | **Задание ЛР 2 / PR 1**: GameScope, Register/RegisterOwned (singleton запрещён), Activate/ScopedCommand, AutoRegistrar, WorkerPool; адаптеры/команды — генерация по `.txt`-шаблонам | при старте ЛР 2 |
| `Практика.docx` | [notes/Praktika.md](notes/Praktika.md) | Конспект практики: IoC, адаптеры, сервер, паттерны (есть устаревший singleton — см. запрет в PR 1) | ориентир по парам; образцы для `.txt` |
| — (канон стиля, 28.11.2026; запреты 07.12) | [notes/CODE_STYLE.md](notes/CODE_STYLE.md) | Стилистика: без for/if в домене, LINQ + полиморфизм/команды; паттерны курса; **запрет Singleton и Компоновщика (Composite)**; Facade + луковица/порты; MacroCommand ≠ Composite; IoC; sprint-check | перед любым новым кодом OOAD |
| — (конспект пары, 07.12.2026) | [notes/пара_07.12_Proxy_Visitor_отложенные.md](notes/пара_07.12_Proxy_Visitor_отложенные.md); код [../solution/deferred-matrix/](../solution/deferred-matrix/) | Пара: Proxy/smart_ptr + LSP; **Visitor** (`FormulaVisitor` ↔ Sum/Mul/Row); **State** (`Next()`/автомат); C# отложенные матрицы `Sum`/`Product`/`Row` — тесты 10/10 | защита / упражнение с пары; не бланк ЛР SpaceBattle |
| — (аудит 07.12) | [notes/AUDIT_запреты_и_дыры.md](notes/AUDIT_запреты_и_дыры.md) | Что в `solution/lab2` слабо / нарушает запреты и ПЗ (P0 for/new, P1 Facade, P2 duplex) | перед рефакторингом и ЛР 3 |
| — | [notes/repos_overview.md](notes/repos_overview.md) | Выгрузка issues/веток своих репо курса (2026-11-27) | база для ЛР 2.1–2.7 и структуры |
| `../solution/lab2/Common/` | [../solution/lab2/Common/README.md](../solution/lab2/Common/README.md) | `core.dll`, `scopes.dll` (из mm-shkurin/OOAnD) | ссылка проектов ЛР 2 |
| `pz/ПЗ_1.md` … `ПЗ_4.md` | [notes/ПЗ_1.md](notes/ПЗ_1.md) … [ПЗ_4.md](notes/ПЗ_4.md); сводка [notes/ПЗ_требования_преподавателя.md](notes/ПЗ_требования_преподавателя.md) | **Транскрипты практических** (публичный peer SpaceBattle, ветка context, снимок 2026-12-06): IoC/Macro/OCP; стратегии движения; сервер/endpoint/архитектура; скоупы на игру. Не бланк «сдать ЛР N», но сырьё курса от преподавателя на паре. Сводка — выжимка MUST/запретов из ПЗ 1–4 | перед PR 2–3, ЛР 3+, защитой; Grep по notes; сводка — быстрый чек архитектуры |
| `speakr/` (выгрузка 2026-12-03) | [notes/speakr/README.md](notes/speakr/README.md); raw/summary; [manifest](notes/speakr/manifest.json); [work/HANDOFF.md](notes/speakr/work/HANDOFF.md); `work/NN-slug/`; [CODE_MAP](notes/speakr/work/CODE_MAP.md); BEST_PRACTICES в скилле | **31 Speakr-запись**; `/digest-lectures` (+ `handoff`, batch-nonstop). Не бланк ЛР | Новая сессия — HANDOFF; ЛР 4 — `work/14-*`, `17-*` |
| `archive_peer_spacebattle/` | [notes/archive_peer_spacebattle_INDEX.md](notes/archive_peer_spacebattle_INDEX.md); [README](archive_peer_spacebattle/README.md) | **Архив-справка** peer: early ROADMAP/PLAN; ARCHITECTURE/DECISIONS/ROADMAP; designs 01–05 + gen1 (adapter/server/transfer/tx); INV; png шторминга. Правило 9: не ТЗ | ориентир «что бывает дальше»; ловушки scopes.dll; не копировать `.cs` |

## Свои репозитории курса (можно использовать / делать на основе)

| Репозиторий | Что это | Роль |
|---|---|---|
| [mm-shkurin/ooaip_space_ship2026](https://github.com/mm-shkurin/ooaip_space_ship2026) | Issues ЛР 2 (2.1–2.7) + ранний код | формулировки + старт |
| [mm-shkurin/space_ooaip](https://github.com/mm-shkurin/space_ooaip) | Issues + CI (.NET 7, coverage > 90%) | эталон CI |
| [mm-shkurin/OOAnD](https://github.com/mm-shkurin/OOAnD) | Common + решение | Common DLL |
| [brndmgd/OOAnD](https://github.com/brndmgd/OOAnD) | fork/коллаб: ветки `lab2/01`…`19`, `lab3/*`, `lab4/collision` | самый полный прогресс |

## Карта по работам (из issues + веток)

### ЛР 2 — PR 1 Инфраструктура (основное задание 2026)

См. [LR2_PR1_infrastructure.md](notes/LR2_PR1_infrastructure.md) и чек-лист в `task.md`.  
Суть: `GameScope` + `Register`/`RegisterOwned` (**без singleton**) + `ScopedCommand` + `WorkerPool`/`Worker` (`ICommandReceiver`, FIFO, `TrySend` non-blocking). Game/Scheduler/Endpoint — PR 2.

### ЛР 2 — PR 2 Сервер (Game / Scheduler / квант / Endpoint)

Отдельного файла ТЗ нет. Карта: `../progress.md` → «Карта PR 2». Опора: граница в LR2_PR1 + «Архитектура сервера» в [Praktika.md](notes/Praktika.md) + [CODE_STYLE.md](notes/CODE_STYLE.md). Ориентир имён — [repos_overview.md](notes/repos_overview.md) (brndmgd lab3).

### ЛР 2 — ранние шаги из своих issues (ooaip_space_ship / space_ooaip)

| Шаг | Тема | Критерии (кратко) |
|---|---|---|
| 2.1 | `.gitignore` | нет артефактов сборки в репо |
| 2.2 | GitHub CI | только на PR; build + test + coverage; **coverage > 90%**; без лишней пересборки |
| 2.3 | `ICommand` | базовый интерфейс команд, SOLID (часто уже в Common) |
| 2.4 | `Vector` | n-мерный целочисленный; `+`; Equals/`==`/`!=`; hash |
| 2.5 | `MoveCommand` | location += velocity за квант |
| 2.6 | IoC `Commands.Move` | регистрация через `RegisterIoCDependency…` |
| 2.7 | `Angle` | рациональный угол; `Math.Cos/Sin(angle)` |
| далее (ветки brndmgd) | Rotate, Macro, Send, injectable, Start | `lab2/08`…`19` |

### ЛР 3 — игра, авторизация, стрельба

По веткам: repository игровых объектов, authorizer, torpedo, `ShootCommand`.  
`Game` / квант / Soft/Hard в конспекте и ветках пересекаются с **PR 2**: для этапа сервера приоритет у границы LR2_PR1 («следующий этап»), не копировать lab3 целиком в PR 2.

### ЛР 4 — коллизии

Ветка `lab4/collision`: spatial index, precomputed collision checker, `CheckCollisionCommand`, данные `CollisionData/*`.

## Стек и процесс (из CI/кода)

- Язык: **C#**, .NET **7.x**
- Решение: `Game` + `Tests` + готовые DLL `Common/core.dll`, `Common/scopes.dll` (IoC/scopes с пар)
- Workflow: issue → ветка `labN/…` → PR → CI (format, restore, build, test, coverage ≥ 90%)
- Паттерны курса: Command, Adapter (генерируемый), IoC strategies, MacroCommand, Builder, Bridge, **Facade** (обязателен при внешней зависимости); позже — actors/queues. **Луковица/гексагон** = зависимости внутрь + порты (решение 07.12; не чужие Clean-папки). **Запрещены:** Singleton, Компоновщик (Composite). MacroCommand ≠ Composite.

## Сроки и баллы

В материалах **не найдены**. Нужна методика рейтингового контроля / EduCab.

## Замечания

- `Практика.docx` — конспект с пар (много опечаток при извлечении, есть рисунки без текста); опираться на issues для критериев приёмки.
- Репо mm-shkurin / brndmgd — **свои**; разработка в Studies `OOAD/solution/`, наружу — когда чисто.
- В README Studies раньше предполагалось «UML, не код» — по факту 2026 курс **про код на C#**.
- `pz/ПЗ_*.md` и `archive_peer_spacebattle/` — выгрузка из публичного peer-репо (2026-12-06). **Порядок доверия ниже** Praktika / LR2_PR1 / наших ProductSpecification. ПЗ — голос преподавателя на паре; archive designs — чужие спеки команды, не бланк сдачи. Код peer в materials не клали.
- По-прежнему **нет** отдельного файла ТЗ ЛР 3/4 от преподавателя; ПЗ его не заменяют.
