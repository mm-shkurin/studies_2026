using App;
using Game.Commands;
using Game.Infrastructure;

namespace Game.IoC;

public sealed class RegisterIoCDependencyCreateGame(GameServer server) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(server);

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.CreateGame",
            (object[] args) => new CreateGameCommand((string)args[0], server)
        ).Execute();
    }
}
