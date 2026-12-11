using App;
using Game.Commands;
using Game.Infrastructure;

namespace Game.IoC;

/// <summary>
/// Тонкий алиас Commands.Rotate → FQN-фабрика AutoRegistrar (как Move / ADR-0004).
/// </summary>
public sealed class RegisterIoCDependencyRotateCommand : ICommand
{
    public void Execute()
    {
        var fqnKey = AutoRegistrar.CommandDependencyKey(typeof(RotateCommand));
        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Rotate",
            (object[] args) => Ioc.Resolve<object>(fqnKey, args)
        ).Execute();
    }
}
