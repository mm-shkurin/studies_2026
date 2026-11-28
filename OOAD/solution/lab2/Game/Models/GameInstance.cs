using App;
using Game.Infrastructure;
using Game.Interfaces;

namespace Game.Models;

/// <summary>
/// Игра = scope + очередь команд (Praktika). Очередь не concurrent: контракт 1 writer / 1 reader.
/// Writer — <see cref="Receive"/>; reader — только квант (<see cref="TryTake"/>).
/// </summary>
public sealed class GameInstance : ICommandReceiver, IDisposable
{
    private readonly Queue<ICommand> _queue = new();
    private readonly GameScope _scope = new();
    private bool _disposed;

    public GameInstance(string gameId)
    {
        ArgumentException.ThrowIfNullOrEmpty(gameId);
        GameId = gameId;
    }

    public string GameId { get; }

    public GameScope Scope => _scope;

    public int PendingCount => _queue.Count;

    /// <summary>Тип очереди — обычный <see cref="Queue{T}"/> (не потокобезопасный).</summary>
    public Type QueueType => _queue.GetType();

    public void Receive(ICommand command)
    {
        ObjectDisposedException.ThrowIf(_disposed, this);
        ArgumentNullException.ThrowIfNull(command);
        _queue.Enqueue(command);
    }

    public bool TryPeek(out ICommand? command)
    {
        ObjectDisposedException.ThrowIf(_disposed, this);
        var has = _queue.Count > 0;
        command = has ? _queue.Peek() : null;
        return has;
    }

    public bool TryTake(out ICommand? command)
    {
        ObjectDisposedException.ThrowIf(_disposed, this);
        var has = _queue.Count > 0;
        command = has ? _queue.Dequeue() : null;
        return has;
    }

    /// <summary>Слить очередь (для MigrateGame); после drain игра пуста.</summary>
    public ICommand[] Drain()
    {
        ObjectDisposedException.ThrowIf(_disposed, this);
        var drained = _queue.ToArray();
        _queue.Clear();
        return drained;
    }

    public GameSnapshot ToSnapshot(SchedulerState scheduler) => new()
    {
        GameId = GameId,
        Quantum = scheduler.Quantum,
        PendingCount = PendingCount
    };

    public void Dispose()
    {
        _disposed = true;
        _scope.Dispose();
    }
}
