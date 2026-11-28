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

Чек-лист (детали — «Карта PR 2»):

- [ ] Actor; Game queue+scope; квант; Scheduler (зелёный флаг)
- [ ] Consistent hashing; SoftStop/HardStop; JSON; Endpoint HTTP→ICommand
- [ ] Macro+Send; инфра Soft/Hard/Quantum
- [ ] CODE_STYLE; без auth/shoot/collision/Start/Stop/Angle

---

## ЛР 2 — ранние шаги из своих issues (2.1–2.7)

Могут быть пререквизитом/параллельными задачами к инфраструктуре (в ooaip_space_ship / space_ooaip шли до WorkerPool):

1. `.gitignore` — нет артефактов сборки
2. CI (только PR): build + test + coverage > 90% + комментарий в PR
3. `ICommand` (если ещё нет в Common — у нас уже есть в Common)
4. `Vector`, `MoveCommand`, IoC `Commands.Move`, `Angle` — см. issues

## ЛР 3–4 (ориентир по веткам brndmgd/OOAnD)

- ЛР 3: repository, authorization, torpedo, shoot, Game/scheduler
- ЛР 4: collision

## Открыто

- Как соотносятся «инфраструктура PR 1» и шаги 2.1–2.7?
- Сроки, баллы, методика рейтингового контроля?
