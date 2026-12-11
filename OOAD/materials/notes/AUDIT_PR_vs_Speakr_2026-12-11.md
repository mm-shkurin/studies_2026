# Аудит: PR SpaceBattle ↔ Speakr / требования с пар

Дата: **2026-12-11 22:37**  
Код: `OOAD/solution/lab2/` + внешний репо [mm-shkurin/ooand_spaceship](https://github.com/mm-shkurin/ooand_spaceship)  
Источники: `materials/notes/speakr/work/CODE_MAP.md`, `work/*/03-must-should-forbidden.md`, `ПЗ_требования_преподавателя.md`, `progress.md`  
Связанный аудит стиля: [AUDIT_запреты_и_дыры.md](AUDIT_запреты_и_дыры.md)

**Назначение файла:** пройтись новой сессией, отметить решения, внести правки по чеклисту внизу.  
**Не бланк ЛР.** Speakr / ПЗ не подменяют Карту ЛР; пункты с пометкой «не поднимать в MUST» — не тащить в acceptance без явного решения.

Легенда приоритета:

| Приоритет | Смысл |
|---|---|
| **P0** | Риск на защите / сдаче или расхождение учёта с GitHub — закрыть до следующего внешнего шага |
| **P1** | Долг курса (ПЗ / SHOULD Speakr) — план и срок, не блокер текущего кода ЛР 4 |
| **P2** | Косметика / опционально / практика вне SpaceBattle |
| **OK** | Совпадает с парой / осознанное отклонение уже в Решениях |
| **ASK** | Нужен явный ответ студента (не invent) |

Статусы правок: `todo` · `doing` · `done` · `wontfix` (с причиной).

---

## 0. Как пользоваться в новой сессии

1. Прочитать этот файл целиком (или §1–3 + §5).
2. Пройти **§5 Чеклист правок**: ответить на ASK, выставить `done`/`wontfix`.
3. По решениям — править код / docs / PR; после каждого значимого шага — `OOAD/log.md` + `progress.md` (+ коммит по правилам репо, если просят).
4. Не открывать заново ASK ЛР 4 по коллизиям (закрыты 11.12) — кроме 3 MED скептика в `progress` («Проверка ЛР 4 (plan, 2026-12-11)»).
5. Карта кода по тезисам: `materials/notes/speakr/work/CODE_MAP.md`.

Фраза агенту: «Открой `AUDIT_PR_vs_Speakr_2026-12-11.md` — идём по чеклисту §5».

---

## 1. Вердикт

**Ядро архитектуры курса в PR совпадает с расшифровками хорошо.**  
Command · IoC · AutoRegistrar/`.txt` · `IMovingObject` · Macro · scopes · Game=очередь+квант · Soft/Hard · hashing · Endpoint→Resolve · Shoot Macro · Authorizer≠Login — закрыты.

Расхождения в основном:

1. **Осознанные** (уже в Решениях `progress`) — SoftStop Worker↔Worker; HTTP вместо duplex; HashSet прав вместо trie; коллизия **не** внутри `MoveCommand`.
2. **Упаковка сдачи** — в учёте «PR 2 сдан», на GitHub отдельного PR2 нет (всё в open PR #3).
3. **Долги ПЗ / SHOULD** — duplex, throughput, exception-registry, clear после Stop, roadmap/`agents.md`.
4. **ЛР 4** — collision в коде ещё нет (ожидаемо); plan **начинать**; перед кодом — 3 MED.

Speakr **не** выдавать за бланк ЛР при правках.

---

## 2. GitHub vs учёт Studies

| Сдача | `progress.md` | GitHub `ooand_spaceship` (снимок 11.12) |
|---|---|---|
| PR 1 инфра | готова | **#1 merged** 2026-11-28 |
| PR 2 сервер | сдана (студент 06.12) | **отдельного PR нет** |
| PR 3 Rotate/Start/Stop | в работе (нет check-lab solution) | **отдельного PR нет** |
| ЛР 3 auth/shoot/login | сдана (код) | **#3 open** (`lab3/auth-shoot-login`) — внутри PR2+PR3+ЛР3 |
| ЛР 4 collision | в работе, код TBD | в PR#3 **файлов Collision/Spatial нет** |

Ветки: `main` (после PR1), `lab2/pr1_infrastructure`, `lab3/auth-shoot-login`.

**Вывод:** преподаватель на GitHub видит merged PR1 и один большой open PR#3. Фраза «PR2 сдан» без отдельного PR / issue — риск недопонимания при проверке истории.

---

## 3. Сверка с Speakr / ПЗ (сводка)

### 3.1. OK — сильное совпадение (чинить не нужно)

| Тема | Speakr / ПЗ | Где |
|---|---|---|
| Адаптеры из `.txt`, не руками; `Moving`≠`Movable`; DI в ctor | id 11, 12; ПЗ 2 | PR1, `AutoRegistrar` |
| Macro, Resolve по имени, хвост после exception, запрет Singleton | id 6, 10 | PR2 / ЛР3 |
| Игра = очередь + scope; Activate в Execute; квант | id 3, 4, 15 | PR2 |
| Worker≠game queue; Soft/Hard; Create/Migrate; hash→Worker | id 3, 28 | PR2 |
| Endpoint → Resolve известных; ≠ Receiver | id 4, 28 | PR2 |
| Injectable + Start/Stop O(1) через Empty | id 4, 16, 30 | PR3 |
| Repo через IoC; Shoot Macro; Authorizer ≠ Login | id 14, 15 | PR#3 / ЛР3 |
| `catch(Exception)` → handler; parent vs game scope | id 5, 15; ПЗ 4 | есть |
| Нет `IMovable` / GoF Singleton / Composite / Bloom | bans | OK |

### 3.2. OK — осознанные отклонения (на защите объяснить одной фразой)

| Тема | Пара говорит | У нас | Защитная формулировка |
|---|---|---|---|
| Коллизия в Move | id 14/6/15 — шаг внутри движения | Отдельные `UpdateSpatial` + `CheckCollision` + Macro после Move (ASK 11.12) | OCP / Карта ЛР 4: Move не знает CollisionData |
| SoftStop | перенос между серверами / «змей-горыныч» | Worker↔Worker одного процесса | «Новый сервер» на курсе ≈ другой Worker; мультипроцесс — позже |
| Endpoint | duplex / тонкий read-loop | HTTP Minimal API `POST /commands` (+ login) | Долг ПЗ 3; домен сдаётся командами |
| Права | trie (SHOULD) | `TreeAuthorizer` = `HashSet` ключей | Семантика тройки субъект–объект–действие есть; trie — рефактор |
| Имя макро | `SimpleMacroCommand` (SHOULD) | `MacroCommand` | Один вид макро; имя без Simple |
| Ключи IoC | `Commons`… (partial) | `Commands.` / `Adapters.` | Канон AutoRegistrar / Praktika-алиасы |

### 3.3. Дыры vs лекции (кандидаты на правки)

| # | Дыра | Источник | Приоритет | В scope сейчас? |
|---|---|---|---|---|
| A | Нет отдельного PR/артефакта «PR2 сдан» | учёт vs GitHub | **P0** | да — процесс |
| B | PR3 без `/check-lab … solution` → статус не `готова` | progress | **P1** | да — параллель |
| C | Нет duplex (WebSocket и т.п.) | ПЗ 3 | **P1** | долг, не ЛР 4 |
| D | Нет теста throughput endpoint (t1+t2) | ПЗ 3, id 4 | **P1** | долг |
| E | Exception handler = только Trace; нет словаря команда×исключение→фикс | id 5 | **P1** | опционально до защиты |
| F | После Stop нет явного «удалить ссылку» у объекта | id 16 C11 | **P2** | мелкий fix |
| G | Нет UUID 128-bit | id 14/15 SHOULD | **P2** | wontfix до канона |
| H | Нет явного hash клиенту после migrate | id 28 SHOULD | **P2** / продукт | после клиента |
| I | Нет Move+fuel Macro | id 10, 14 | **P2** | вне ЛР 4 |
| J | Нет `agents.md` / roadmap задач в spaceship | ПЗ 3, id 31 | **P1** | процесс |
| K | Collision / spatial / CollisionData / notebook | id 14, 17 | **P0 для ЛР 4** | код после 3 MED |
| L | MatrixBuilder / Prototype / детский агент | id 29–32, 13 | **P2** | вне SpaceBattle |
| M | Open PR#3: CI checkboxes в body не отмечены | GitHub | **P0** | перед merge |

---

## 4. Решения: что исправить и как

Ниже — **рекомендации агента**. Статус менять по мере прохождения. Где **ASK** — без ответа студента код/политику не invent.

### A. Упаковка PR2 / история GitHub — P0

**Проблема:** в `progress` «PR 2 сдан», на GitHub только PR1 merged + PR#3 со всем сервером.

**Как исправить (выбрать один вариант):**

| Вариант | Действие | Когда |
|---|---|---|
| **A1 (рекомендуется)** | В описании PR#3 явно: «включает уже сданный PR2 (Game/Scheduler/SoftHard/Endpoint) + PR3 Rotate/StartStop + ЛР3». В `progress` / issue добавить ссылку. | сейчас |
| **A2** | Вырезать из ветки коммиты сервера в отдельный PR «lab2/pr2-server» от `main`, смержить, потом rebase lab3. | если преподаватель требует отдельные PR |
| **A3** | `wontfix`: считать сдачей устную/EduCab; в учёте пометить «внешний PR не заводили». | только если студент подтвердит |

**Статус:** `todo` · ASK: A1 / A2 / A3?

### B. PR 3 → check-lab solution — P1

**Проблема:** код Start/Stop/Angle есть, вердикта `сдавать` нет → статус «в работе».

**Как:** `/check-lab OOAD 2++ solution` (или как в task назван scope PR3) → при `сдавать` обновить таблицу работ + при желании влить в тот же PR#3 отдельным коммитом-описанием.

**Статус:** `todo`

### C. Duplex endpoint — P1 (долг)

**Проблема:** ПЗ 3 требует двусторонний обмен; у нас HTTP request/response.

**Как:**

1. Зафиксировать в `progress` / ProductSpecification историю «duplex Endpoint» (не MUST ЛР 4).
2. Реализация позже: WebSocket (или long-poll) за тем же Facade; read-model снимка мира агенту; не ломать `POST /commands` Resolve.
3. Не поднимать в Карту ЛР 4.

**Статус:** `todo` (история) · код — после ЛР 4, если студент скажет срок

### D. Throughput / тонкий Endpoint — P1

**Проблема:** пара ждёт разгрузку read-loop и синтетический тест msg/s.

**Как:** тест на `TrySend` / TestServer: N запросов, assert «очередь не блокирует» + ADR-дополнение. Метрики t1+t2 — не AC без чисел канона.

**Статус:** `todo` · не блокер collision

### E. Реестр exception handlers — P1

**Проблема:** id 5 MUST пары — стратегия команда×исключение→команда-фикс; сейчас `TraceExceptionHandler`.

**Как (минимально):**

1. Интерфейс оставить; добавить `Dictionary<(Type cmd, Type ex), Func<…, ICommand>>` или Resolve-ключи.
2. Зарегистрировать 1–2 стратегии (например Repeat / Empty) + тесты.
3. Не ломать квант: по-прежнему `catch (Exception)` → один вход.

**Статус:** `todo` · ASK: делать до защиты ЛР 3/4 или отложить?

### F. Clear ссылки после Stop — P2

**Проблема:** id 16 — после stop «удалить ссылку у объекта»; у нас Inject Empty, поле может остаться.

**Как:** в `StopCommand` / Actions.Stop после Inject Empty — `order.Remove("Injectable")` или эквивалент без `if`-леса (через команду RemoveKey / Null Object map). Тест: повторный Start создаёт новый injectable.

**Статус:** `todo`

### G. UUID 128-bit — P2

**Решение агента:** `wontfix` до канона преподавателя / клиента. Сейчас строки/`IdGenerator` достаточны для веток.

**Статус:** `wontfix` (причина: SHOULD, нет бланка)

### H. Hash клиенту после migrate — P2

**Как:** когда появится клиентский контракт — поле в ответе connect/migrate или заголовок; сейчас `X-Game-Id` + серверный ring.

**Статус:** `todo` (продукт) · не блокер серверных ЛР

### I. Move + fuel Macro — P2

**Решение:** не в ЛР 4. Отдельная история / демонстрация OCP на защите устно.

**Статус:** `wontfix` для текущего кода · опционально демо позже

### J. Docs в spaceship (roadmap / agents.md) — P1

**Проблема:** ПЗ 3 / id 31 ждут видимый процесс.

**Как:** в корне `ooand_spaceship` (или зеркало в Studies `ProductSpecification/`): короткий `ROADMAP.md` + `AGENTS.md` (задачи, что сдано, что долг duplex/collision). Без персональных данных одногруппников. Коммит в ветку PR#3.

**Статус:** `todo`

### K. ЛР 4 collision — P0 (следующий учебный шаг)

**Уже решено (11.12 ASK):** папка `lab2/`; CollisionData brndmgd+ноутбук; Macro Move→UpdateSpatial→Check; две сетки; без обязательного Ship; `point.txt` ≠ планета.

**Ещё ASK MED (скептик plan 11.12) — блокер первого коммита:**

1. Адаптер `ICollidable`: `.txt`/AutoRegistrar **vs** прямая реализация на существующих?
2. Destroy = `Game.Registry.Remove` **vs** «мёртвый» флаг **vs** иное?
3. Ключ Macro: подмена `Commands.Move` **vs** отдельный `MoveAndCollide` / только на Start?

**Как после ответов:** порты → `UniformGridSpatialIndex` → checker+`CollisionData` → UpdateSpatial → CheckCollision → IoC GameScope → тесты → склейка; **не** врезать checker в `MoveCommand`.

**Статус:** `todo` · ASK MED ×3

### L. MatrixBuilder / Prototype / агент детей — P2

**Решение:** вне `solution/lab2/`. Matrix — опционально рядом с `deferred-matrix/`; id 13 не тащить в SpaceBattle.

**Статус:** `wontfix` для lab2 · ASK отдельно, если нужна практика

### M. Чекбоксы CI в PR#3 — P0

**Как:** прогнать CI / отметить test plan в body PR; coverage > 90% как в Summary.

**Статус:** `todo`

---

## 5. Чеклист новой сессии (пройти сверху вниз)

### Блокер ЛР 4 (сначала)

- [ ] **K1** Ответ: адаптер `ICollidable` — AutoRegistrar / прямая реализация  
- [ ] **K2** Ответ: Destroy = Remove / мёртвый / иное  
- [ ] **K3** Ответ: ключ Macro Move vs отдельный  
- [ ] Вписать ответы в «Карту ЛР 4» + Решения `progress.md`  
- [ ] Код collision по порядку MUST карты  
- [ ] Ноутбук id 17 + `CollisionData` (brndmgd + техдолг)  
- [ ] `/check-lab OOAD 4 solution` перед статусом `готова`

### Процесс / GitHub

- [ ] **A** Выбрать A1/A2/A3 и оформить  
- [ ] **M** CI / coverage / body PR#3  
- [ ] **J** `ROADMAP.md` + `AGENTS.md` во внешнем репо (или зеркало)  
- [ ] **B** `/check-lab` solution для PR3

### Долги сервера (не смешивать с collision)

- [ ] **C** История duplex в учёте; срок или «без срока»  
- [ ] **D** Тест/ADR тонкого Endpoint (по желанию до защиты)  
- [ ] **E** Реестр exception handlers — да/нет до защиты  
- [ ] **F** Clear Injectable после Stop  

### Явно не делать в этой волне

- [ ] Не врезать collision в `MoveCommand`  
- [ ] Не invent Soft/Hard заново из id 25/16  
- [ ] Не тащить id 13 в lab2  
- [ ] Не поднимать MatrixBuilder в CheckCollision  
- [ ] Не маппить stubs Speakr отдельно от канонов  
- [ ] Не ставить `готова` ЛР 4 без вердикта скептика `сдавать`

---

## 6. Краткая матрица «PR ↔ лекции»

| PR / ЛР | Главные Speakr id | Совпадение | Главный остаток |
|---|---|---|---|
| PR1 | 11, 12, 2, 7–9 | высокое | — |
| PR2 | 3, 4, 28, 15, 6 | высокое | duplex, throughput, упаковка PR |
| PR3 | 16, 4, 30 | высокое | check-lab solution; clear после Stop |
| ЛР3 | 14 (auth), 15 (shoot/repo), 6 | высокое | trie SHOULD; fuel нет |
| ЛР4 | 14, 17 (+ spatial из 25 C21 фон) | кода нет | 3 MED → реализация |

---

## 7. Ссылки

- Handoff Speakr: `materials/notes/speakr/work/HANDOFF.md`  
- Code map: `materials/notes/speakr/work/CODE_MAP.md`  
- Progress / Карта ЛР 4 / MED: `OOAD/progress.md`  
- ПЗ сводка: `materials/notes/ПЗ_требования_преподавателя.md`  
- Стиль / запреты: `materials/notes/CODE_STYLE.md`, `AUDIT_запреты_и_дыры.md`  
- Внешний PR#3: https://github.com/mm-shkurin/ooand_spaceship/pull/3  

---

## 8. Журнал правок по этому аудиту

| Дата | Что закрыли | Статус пункта |
|---|---|---|
| 2026-12-11 22:37 | Файл аудита создан | — |

(Дописывать строки при закрытии пунктов чеклиста.)
