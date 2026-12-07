using App;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.Models;

namespace Game.IoC;

/// <summary>
/// Регистрации parent-scope для ЛР 3: AutoRegistrar + Move/Rotate aliases + Login.
/// Вызывать до активации дочернего GameScope матча (ПЗ 4).
/// </summary>
public sealed class RegisterIoCDependencyLab3Parent(
    IUserDirectory directory,
    LoginSession session,
    ITokenIssuer issuer) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(directory);
        ArgumentNullException.ThrowIfNull(session);
        ArgumentNullException.ThrowIfNull(issuer);

        AutoRegistrar.RegisterAll(typeof(MoveCommand).Assembly);
        new RegisterIoCDependencyMoveCommand().Execute();
        new RegisterIoCDependencyRotateCommand().Execute();
        new RegisterIoCDependencyLogin(directory, session, issuer).Execute();
    }
}
