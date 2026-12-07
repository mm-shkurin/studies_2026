using App;
using Game.Infrastructure;

namespace Game.Commands;

/// <summary>
/// Drain + JSON-снимок + смена WorkerIndex (Worker↔Worker одного процесса); без dual-home.
/// Empty-маркер — из стратегии Register (не <c>new</c> в Execute).
/// </summary>
public sealed class MigrateGameCommand(
    string gameId,
    int targetWorkerIndex,
    GameServer server,
    ICommand emptyMarker) : ICommand
{
    public void Execute()
    {
        ArgumentException.ThrowIfNullOrEmpty(gameId);
        ArgumentNullException.ThrowIfNull(server);
        ArgumentNullException.ThrowIfNull(emptyMarker);
        ArgumentOutOfRangeException.ThrowIfNegative(targetWorkerIndex);
        ArgumentOutOfRangeException.ThrowIfGreaterThanOrEqual(targetWorkerIndex, server.Pool.WorkerCount);

        var placement = server.Catalog.GetRequired(gameId);
        ArgumentOutOfRangeException.ThrowIfEqual(placement.WorkerIndex, targetWorkerIndex);

        var snapshotJson = JsonSerializationFacade.SerializeGameSnapshot(
            placement.Game.ToSnapshot(placement.Scheduler));
        _ = JsonSerializationFacade.DeserializeGameSnapshot(snapshotJson);

        var drained = placement.Game.Drain();
        placement.WorkerIndex = targetWorkerIndex;

        drained.ToList().ForEach(placement.Game.Receive);

        ArgumentOutOfRangeException.ThrowIfEqual(
            server.Pool.TrySend(targetWorkerIndex, emptyMarker),
            false);
    }
}
