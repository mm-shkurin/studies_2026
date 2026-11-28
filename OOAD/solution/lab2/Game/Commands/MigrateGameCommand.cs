using App;
using Game.Infrastructure;
using Game.Models;

namespace Game.Commands;

/// <summary>
/// Drain + JSON-снимок + смена WorkerIndex (Worker↔Worker одного процесса); без dual-home.
/// Команды очереди в том же процессе переносятся по ссылке после serialize metadata.
/// </summary>
public sealed class MigrateGameCommand(string gameId, int targetWorkerIndex, GameServer server) : ICommand
{
    public void Execute()
    {
        ArgumentException.ThrowIfNullOrEmpty(gameId);
        ArgumentNullException.ThrowIfNull(server);
        ArgumentOutOfRangeException.ThrowIfNegative(targetWorkerIndex);
        ArgumentOutOfRangeException.ThrowIfGreaterThanOrEqual(targetWorkerIndex, server.Pool.WorkerCount);

        var placement = server.Catalog.GetRequired(gameId);
        ArgumentOutOfRangeException.ThrowIfEqual(placement.WorkerIndex, targetWorkerIndex);

        var snapshotJson = placement.Game.ToSnapshot(placement.Scheduler).ToJson();
        _ = GameSnapshot.FromJson(snapshotJson); // проверка JSON round-trip (Praktika)

        var drained = placement.Game.Drain();
        placement.WorkerIndex = targetWorkerIndex; // атомарно относительно каталога: один индекс

        drained.ToList().ForEach(placement.Game.Receive);

        _ = server.Pool.TrySend(targetWorkerIndex, new EmptyCommand())
            ? true
            : throw new InvalidOperationException(
                $"Cannot enqueue migrate marker on worker {targetWorkerIndex}.");
    }
}
