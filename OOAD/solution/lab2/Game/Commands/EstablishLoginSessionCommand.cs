using App;
using Game.Interfaces;
using Game.Models;

namespace Game.Commands;

public sealed class EstablishLoginSessionCommand(
    LoginSession session,
    ITokenIssuer issuer,
    LoginAttemptResult attempt) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(session);
        ArgumentNullException.ThrowIfNull(issuer);
        ArgumentNullException.ThrowIfNull(attempt);

        var token = issuer.Issue();
        session.Establish(token);
        attempt.Succeeded = true;
        attempt.Token = token;
    }
}
