using App;
using Game.Commands;
using Game.Models;

namespace Game.Infrastructure;

/// <summary>
/// Хост сервера: пул + каталог игр + consistent hash + внешний приём.
/// </summary>
public sealed class GameServer : IDisposable
{
    private readonly WorkerPool _pool;
    private readonly ConsistentHashRing _ring;
    private readonly GameCatalog _catalog = new();
    private int _accepting = 1;
    private bool _disposed;

    public GameServer(WorkerOptions options, Action<ICommand, Exception>? onError = null)
    {
        ArgumentNullException.ThrowIfNull(options);
        _pool = new WorkerPool(options, onError);
        _ring = new ConsistentHashRing(options.WorkerCount);
    }

    public WorkerPool Pool => _pool;

    public ConsistentHashRing Ring => _ring;

    public GameCatalog Catalog => _catalog;

    public bool IsAccepting => _accepting == 1;

    public void Start() => _pool.Start();

    public void CloseExternalAccept() => Interlocked.Exchange(ref _accepting, 0);

    public int ResolveWorkerIndex(string gameId) => _ring.GetWorkerIndex(gameId);

    public bool TrySendToGameWorker(string gameId, ICommand command)
    {
        ObjectDisposedException.ThrowIf(_disposed, this);
        ArgumentException.ThrowIfNullOrEmpty(gameId);
        ArgumentNullException.ThrowIfNull(command);

        ArgumentOutOfRangeException.ThrowIfEqual(_accepting, 0);

        var placement = _catalog.GetRequired(gameId);
        return _pool.TrySend(placement.WorkerIndex, command);
    }

    public void Dispose()
    {
        if (_disposed)
            return;

        _disposed = true;
        CloseExternalAccept();
        _catalog.All.ToList().ForEach(p => p.Game.Dispose());
        _catalog.Clear();
        _pool.Dispose();
    }
}
