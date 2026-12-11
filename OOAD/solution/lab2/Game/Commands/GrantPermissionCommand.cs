using App;
using Game.Interfaces;

namespace Game.Commands;

public sealed class GrantPermissionCommand(
    IAuthorizer authorizer,
    string userId,
    string objectId,
    string action) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(authorizer);
        authorizer.Grant(userId, objectId, action);
    }
}
