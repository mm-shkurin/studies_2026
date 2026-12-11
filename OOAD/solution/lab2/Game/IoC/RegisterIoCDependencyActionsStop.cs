using App;
using Game.Commands;
using Game.Interfaces;

namespace Game.IoC;

/// <summary>
/// Actions.Stop(order): ключ Injectable (PascalCase) → StopCommand.
/// </summary>
public sealed class RegisterIoCDependencyActionsStop : ICommand
{
    public void Execute()
    {
        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Actions.Stop",
            (object[] args) =>
            {
                var order = (IDictionary<string, object>)args[0];
                var injectable = (ICommandInjectable)order["Injectable"];
                return new StopCommand(injectable);
            }
        ).Execute();
    }
}
