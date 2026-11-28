using App;
using Game.Infrastructure;
using Game.Models;

namespace Game.Commands;

/// <summary>
/// SoftStop пула: закрыть внешний приём → migrate всех игр на worker 0 → Complete/Join без HardKill.
/// </summary>
public sealed class SoftStopCommand(GameServer server, TimeSpan? joinTimeout = null) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(server);

        server.CloseExternalAccept();

        var target = 0;
        var migrations = server.Catalog.All
            .Where(p => p.WorkerIndex != target)
            .Select(p => (ICommand)new MigrateGameCommand(p.GameId, target, server))
            .ToArray();

        new MacroCommand(migrations).Execute();

        server.Pool.Complete();
        _ = server.Pool.Join(joinTimeout ?? TimeSpan.FromSeconds(5));

        ArgumentOutOfRangeException.ThrowIfEqual(server.Pool.IsHardKilled, true);
    }
}
