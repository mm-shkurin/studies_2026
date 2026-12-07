using App;
using Game.Commands;
using Game.Infrastructure;

namespace Game.IoC;

public sealed class RegisterIoCDependencySoftStop(GameServer server) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(server);

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.SoftStop",
            (object[] args) =>
            {
                var timeout = args.Length > 0 && args[0] is TimeSpan ts ? ts : (TimeSpan?)null;
                return new SoftStopCommand(server, timeout);
            }
        ).Execute();
    }
}
