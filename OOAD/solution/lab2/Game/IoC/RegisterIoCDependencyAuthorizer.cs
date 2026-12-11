using App;
using Game.Commands;
using Game.Interfaces;

namespace Game.IoC;

/// <summary>
/// Регистрирует Grant/Revoke/Check/Authorized поверх caller-owned <see cref="IAuthorizer"/>.
/// Не IoC-singleton (LR2_PR1 / карта ЛР 3).
/// </summary>
public sealed class RegisterIoCDependencyAuthorizer(IAuthorizer authorizer) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(authorizer);

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Game.Authorizer.Grant",
            (object[] args) => new GrantPermissionCommand(
                authorizer,
                (string)args[0],
                (string)args[1],
                (string)args[2])
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Game.Authorizer.Revoke",
            (object[] args) => new RevokePermissionCommand(
                authorizer,
                (string)args[0],
                (string)args[1],
                (string)args[2])
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Game.Authorizer.Check",
            (object[] args) => (object)authorizer.CheckPermission(
                (string)args[0],
                (string)args[1],
                (string)args[2])
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Authorized",
            (object[] args) => new AuthorizedCommand(
                authorizer,
                (string)args[0],
                (string)args[1],
                (string)args[2],
                (ICommand)args[3])
        ).Execute();
    }
}
