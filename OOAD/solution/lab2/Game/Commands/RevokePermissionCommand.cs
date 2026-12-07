using App;
using Game.Interfaces;

namespace Game.Commands;

public sealed class RevokePermissionCommand(
    IAuthorizer authorizer,
    string userId,
    string objectId,
    string action) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(authorizer);
        authorizer.Revoke(userId, objectId, action);
    }
}
