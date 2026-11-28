using App;
using Game.Infrastructure;

namespace Game.Commands;

/// <summary>
/// HardStop: убить весь пул с потерей данных игр (без migrate).
/// </summary>
public sealed class HardStopCommand(GameServer server) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(server);

        server.CloseExternalAccept();
        server.Catalog.Clear();
        server.Pool.HardKill();
    }
}
