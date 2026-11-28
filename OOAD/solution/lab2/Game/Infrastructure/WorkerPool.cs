using App;

namespace Game.Infrastructure;

public sealed class WorkerPool : IDisposable
{
    private readonly Worker[] _workers;
    private readonly Action<ICommand, Exception>? _onError;
    private int _started;
    private bool _disposed;
    private int _hardKilled;

    public WorkerPool(WorkerOptions options, Action<ICommand, Exception>? onError = null)
    {
        ArgumentNullException.ThrowIfNull(options);

        _onError = onError;
        _workers = new Worker[options.WorkerCount];
        for (var i = 0; i < options.WorkerCount; i++)
            _workers[i] = new Worker(options.QueueCapacity, onError);
    }

    public int WorkerCount => _workers.Length;

    public bool IsHardKilled => _hardKilled == 1;

    public void Start()
    {
        ObjectDisposedException.ThrowIf(_disposed, this);

        if (Interlocked.Exchange(ref _started, 1) == 1)
            return;

        foreach (var worker in _workers)
            worker.Start();
    }

    public bool TrySend(int workerIndex, ICommand command)
    {
        ObjectDisposedException.ThrowIf(_disposed, this);

        if (workerIndex < 0 || workerIndex >= _workers.Length)
            throw new ArgumentOutOfRangeException(nameof(workerIndex));

        return _workers[workerIndex].TrySend(command);
    }

    public Worker GetWorker(int workerIndex)
    {
        if (workerIndex < 0 || workerIndex >= _workers.Length)
            throw new ArgumentOutOfRangeException(nameof(workerIndex));

        return _workers[workerIndex];
    }

    public void Complete()
    {
        foreach (var worker in _workers)
            worker.Complete();
    }

    public bool Join(TimeSpan timeout)
    {
        var deadline = DateTime.UtcNow + timeout;
        foreach (var worker in _workers)
        {
            var remaining = deadline - DateTime.UtcNow;
            if (remaining < TimeSpan.Zero)
                remaining = TimeSpan.Zero;

            if (!worker.Join(remaining))
                return false;
        }

        return true;
    }

    /// <summary>
    /// HardStop: закрыть приём и бросить очереди с потерей данных (без ожидания drain команд).
    /// </summary>
    public void HardKill()
    {
        ObjectDisposedException.ThrowIf(_disposed, this);
        _ = Interlocked.Exchange(ref _hardKilled, 1);
        Complete();
    }

    public void Dispose()
    {
        if (_disposed)
            return;

        // LR2_PR1: Dispose запускает ещё не стартовавшие Worker, затем ждёт очередь.
        if (Interlocked.Exchange(ref _started, 1) == 0)
        {
            foreach (var worker in _workers)
                worker.Start();
        }

        Complete();
        foreach (var worker in _workers)
            worker.Dispose();

        _disposed = true;
    }
}
