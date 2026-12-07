using App;
using Game.Commands;
using Game.Interfaces;
using Game.Models;

namespace Game.IoC;

/// <summary>
/// Resolve <c>Commands.Login</c>(userId, secret) → <see cref="LoginAttemptResult"/> (сразу выполняет вход).
/// Не IAuthorizer.
/// </summary>
public sealed class RegisterIoCDependencyLogin(
    IUserDirectory directory,
    LoginSession session,
    ITokenIssuer issuer) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(directory);
        ArgumentNullException.ThrowIfNull(session);
        ArgumentNullException.ThrowIfNull(issuer);

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Login",
            (object[] args) =>
            {
                var attempt = new LoginAttemptResult();
                new LoginCommand(
                    (string)args[0],
                    (string)args[1],
                    directory,
                    session,
                    issuer,
                    attempt).Execute();
                return attempt;
            }
        ).Execute();
    }
}
