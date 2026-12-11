# ADR-0003: WorkerPool на System.Threading.Channels

## Status
Accepted

## Context
PR 1 требует пул воркеров: ограниченная FIFO-очередь, неблокирующий `TrySend`, `Complete` / `Dispose` / `Join`, ошибки команд → handler (иначе Trace), воркер не умирает. Одна игровая сессия не должна попадать на разные Worker (правило на будущее, PR 2).

## Decision
- `Worker`: один поток + `Channel<ICommand>` (`BoundedChannelFullMode.Wait` + `TryWrite` → неблокирующий отказ при полной очереди).
- `WorkerPool`: массив Worker по `WorkerOptions` (`FromJson`: WorkerCount, QueueCapacity); `Start` идемпотентен; `Dispose` стартует ещё не запущенные Worker и дренирует очередь.
- `Worker` реализует `ICommandReceiver` (`Receive` → исключение при отказе `TrySend`).

## Alternatives Considered
- **BlockingCollection / ConcurrentQueue + ManualResetEvent** — больше кода синхронизации, легко ошибиться в Complete/Dispose.
- **Task/ThreadPool вместо выделенных потоков** — расходится с моделью «1 Worker = 1 поток» из ТЗ.
- **Блокирующий Send** — запрещён: нужен non-blocking TrySend.

## Consequences
- Positive: простая семантика full→false; предсказуемое завершение.
- Negative: пакет Channels — «вне курса» (помечено в Карте ЛР); нет в методичке.
- Risks: забытый Complete/Join при Dispose scope.

## Revisit When
- PR 2: привязка игровой сессии к конкретному Worker / Endpoint.
