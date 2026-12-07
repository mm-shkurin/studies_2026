using App;
using Game.Commands;
using Game.Infrastructure;

namespace Game.IoC;

public sealed class RegisterIoCDependencyHardStop(GameServer server) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(server);

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.HardStop",
            (object[] _) => new HardStopCommand(server)
        ).Execute();
    }
}
