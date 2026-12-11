using App;
using Game.Interfaces;
using Game.Models;

namespace Game.Commands;

public sealed class VerifyCredentialsCommand(
    IUserDirectory directory,
    string userId,
    string secret,
    CredentialCheckResult result) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(directory);
        ArgumentNullException.ThrowIfNull(result);
        ArgumentException.ThrowIfNullOrEmpty(userId);
        ArgumentException.ThrowIfNullOrEmpty(secret);
        result.Accepted = directory.Accepts(userId, secret);
    }
}
