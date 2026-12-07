using App;
using Game.Infrastructure;

namespace Game.Commands;

/// <summary>
/// SoftStop пула: закрыть внешний приём → migrate всех игр на worker 0 → Complete/Join без HardKill.
/// Macro/Migrate — Resolve через IoC; Execute миграций уже без удержания scope (потоки Worker).
/// </summary>
public sealed class SoftStopCommand(GameServer server, TimeSpan? joinTimeout = null) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(server);

        server.CloseExternalAccept();

        var target = 0;
        ICommand macro;
        using (server.Scope.Activate())
        {
            var migrations = server.Catalog.All
                .Where(p => p.WorkerIndex != target)
                .Select(p => Ioc.Resolve<ICommand>("Commands.Migrate", p.GameId, target))
                .ToArray();

            macro = Ioc.Resolve<ICommand>("Commands.Macro", new object[] { migrations });
        }

        macro.Execute();

        server.Pool.Complete();
        _ = server.Pool.Join(joinTimeout ?? TimeSpan.FromSeconds(5));

        ArgumentOutOfRangeException.ThrowIfEqual(server.Pool.IsHardKilled, true);
    }
}
