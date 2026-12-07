using App;
using Game.Interfaces;

namespace Game.Commands;

/// <summary>
/// Обёртка чувствительной команды: при праве — allowed, иначе denied (по умолчанию Empty).
/// Выбор ветки без if/?: — индекс по CheckPermission (карта ЛР 3 / спека 08).
/// Для Shoot — оборачивать Macro целиком; для Move/Rotate — свою команду.
/// </summary>
public sealed class AuthorizedCommand : ICommand
{
    private readonly ICommand _selected;

    public AuthorizedCommand(
        IAuthorizer authorizer,
        string userId,
        string objectId,
        string action,
        ICommand allowed,
        ICommand? denied = null)
    {
        ArgumentNullException.ThrowIfNull(authorizer);
        ArgumentNullException.ThrowIfNull(allowed);
        ArgumentException.ThrowIfNullOrEmpty(userId);
        ArgumentException.ThrowIfNullOrEmpty(objectId);
        ArgumentException.ThrowIfNullOrEmpty(action);

        ICommand[] branch = [denied ?? new EmptyCommand(), allowed];
        _selected = branch[Convert.ToInt32(authorizer.CheckPermission(userId, objectId, action))];
    }

    public void Execute() => _selected.Execute();
}
