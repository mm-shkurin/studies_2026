using App;
using Game.Commands;
using Game.Interfaces;

namespace Game.IoC;

/// <summary>
/// Actions.Start(order): target, command, receiver → StartCommand(Resolve(command, target), receiver).
/// </summary>
public sealed class RegisterIoCDependencyActionsStart : ICommand
{
    public void Execute()
    {
        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Actions.Start",
            (object[] args) =>
            {
                var order = (IDictionary<string, object>)args[0];
                var target = order["target"];
                var commandKey = (string)order["command"];
                var receiver = (ICommandReceiver)order["receiver"];
                var longOperation = Ioc.Resolve<ICommand>(commandKey, target);
                return new StartCommand(longOperation, receiver);
            }
        ).Execute();
    }
}
