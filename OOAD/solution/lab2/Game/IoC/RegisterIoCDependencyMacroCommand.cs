using App;
using Game.Commands;

namespace Game.IoC;

public sealed class RegisterIoCDependencyMacroCommand : ICommand
{
    public void Execute()
    {
        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Macro",
            (object[] args) => new MacroCommand((ICommand[])args[0])
        ).Execute();
    }
}
