using App;
using Game.Interfaces;
using Game.Models;

namespace Game.Commands;

/// <summary>
/// Вход: проверить credentials → при успехе выдать opaque token (спека 04).
/// Отказ не трогает уже установленную сессию (повторный вход с неверными данными).
/// </summary>
public sealed class LoginCommand(
    string userId,
    string secret,
    IUserDirectory directory,
    LoginSession session,
    ITokenIssuer issuer,
    LoginAttemptResult attempt) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(directory);
        ArgumentNullException.ThrowIfNull(session);
        ArgumentNullException.ThrowIfNull(issuer);
        ArgumentNullException.ThrowIfNull(attempt);

        var check = new CredentialCheckResult();
        new VerifyCredentialsCommand(directory, userId, secret, check).Execute();

        ICommand[] branch =
        [
            new EmptyCommand(),
            new EstablishLoginSessionCommand(session, issuer, attempt)
        ];
        branch[Convert.ToInt32(check.Accepted)].Execute();
    }
}
