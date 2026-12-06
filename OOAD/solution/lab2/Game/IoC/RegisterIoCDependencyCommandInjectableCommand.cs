using App;
using Game.Commands;

namespace Game.IoC;

public sealed class RegisterIoCDependencyCommandInjectableCommand : ICommand
{
    public void Execute()
    {
        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.CommandInjectable",
            (object[] _) => new CommandInjectableCommand()
        ).Execute();
    }
}
