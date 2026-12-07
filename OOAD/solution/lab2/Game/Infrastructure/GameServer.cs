using App;
using Game.Commands;
using Game.IoC;
using Game.Models;

namespace Game.Infrastructure;

/// <summary>
/// Хост сервера: пул + каталог игр + consistent hash + внешний приём + root IoC scope для инфра-команд.
/// </summary>
public sealed class GameServer : IDisposable
{
    private readonly WorkerPool _pool;
    private readonly ConsistentHashRing _ring;
    private readonly GameCatalog _catalog = new();
    private readonly GameScope _scope = new();
    private int _accepting = 1;
    private bool _disposed;
    private bool _commandsRegistered;

    public GameServer(WorkerOptions options, Action<ICommand, Exception>? onError = null)
    {
        ArgumentNullException.ThrowIfNull(options);
        _pool = new WorkerPool(options, onError);
        _ring = new ConsistentHashRing(options.WorkerCount);
    }

    public WorkerPool Pool => _pool;

    public ConsistentHashRing Ring => _ring;

    public GameCatalog Catalog => _catalog;

    /// <summary>Root scope сервера: Empty/Macro/Migrate/Create/Soft/Hard.</summary>
    public GameScope Scope => _scope;

    public bool IsAccepting => _accepting == 1;

    public void Start()
    {
        EnsureServerCommandsRegistered();
        _pool.Start();
    }

    /// <summary>Регистрация IoC инфра-команд (идемпотентно для тестов до Start).</summary>
    public void EnsureServerCommandsRegistered()
    {
        ObjectDisposedException.ThrowIf(_disposed, this);
        if (_commandsRegistered)
            return;

        using (_scope.Activate())
        {
            new RegisterIoCDependencyServerCommands(this).Execute();
            _commandsRegistered = true;
        }
    }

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
        _scope.Dispose();
    }
}
