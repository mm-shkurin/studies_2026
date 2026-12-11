using App;
using Game.Commands;

namespace Game.IoC;

public sealed class RegisterIoCDependencyEmptyCommand : ICommand
{
    public void Execute()
    {
        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Empty",
            (object[] _) => new EmptyCommand()
        ).Execute();
    }
}
