using App;
using Game.Commands;
using Game.Infrastructure;
using Game.Models;

namespace Game.IoC;

public sealed class RegisterIoCDependencyCreateGame(GameServer server) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(server);

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.CreateGame",
            (object[] args) => new CreateGameCommand(
                (string)args[0],
                server,
                new EmptyCommand(),
                static id => new GameInstance(id),
                static quantum => new SchedulerState { Quantum = quantum })
        ).Execute();
    }
}
