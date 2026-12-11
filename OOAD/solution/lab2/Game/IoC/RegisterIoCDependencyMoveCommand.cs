using App;
using Game.Commands;
using Game.Infrastructure;

namespace Game.IoC;

/// <summary>
/// Тонкая команда issue 2.6: только алиас Commands.Move → FQN-фабрика AutoRegistrar.
/// </summary>
public sealed class RegisterIoCDependencyMoveCommand : ICommand
{
    public void Execute()
    {
        var fqnKey = AutoRegistrar.CommandDependencyKey(typeof(MoveCommand));
        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Move",
            (object[] args) => Ioc.Resolve<object>(fqnKey, args)
        ).Execute();
    }
}
