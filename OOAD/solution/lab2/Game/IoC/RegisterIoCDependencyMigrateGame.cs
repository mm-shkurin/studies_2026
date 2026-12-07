using App;
using Game.Commands;
using Game.Infrastructure;

namespace Game.IoC;

public sealed class RegisterIoCDependencyMigrateGame(GameServer server) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(server);

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Migrate",
            (object[] args) => new MigrateGameCommand(
                (string)args[0],
                (int)args[1],
                server,
                new EmptyCommand())
        ).Execute();
    }
}
