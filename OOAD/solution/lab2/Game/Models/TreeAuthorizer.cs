using Game.Interfaces;

namespace Game.Models;

/// <summary>
/// Дерево прав user → object → action (ориентир brndmgd PrefixTreeAuthorizer / lab3/02).
/// Хранение — плоский набор ключей (семантика дерева; без if в Grant/Revoke — CODE_STYLE).
/// </summary>
public sealed class TreeAuthorizer : IAuthorizer
{
    private static readonly StringComparer Comparer = StringComparer.Ordinal;

    private readonly HashSet<string> _grants = new(Comparer);

    public void Grant(string userId, string objectId, string action)
    {
        _grants.Add(PermissionKey(userId, objectId, action));
    }

    public void Revoke(string userId, string objectId, string action)
    {
        _grants.Remove(PermissionKey(userId, objectId, action));
    }

    public bool CheckPermission(string userId, string objectId, string action) =>
        _grants.Contains(PermissionKey(userId, objectId, action));

    private static string PermissionKey(string userId, string objectId, string action)
    {
        ArgumentException.ThrowIfNullOrEmpty(userId);
        ArgumentException.ThrowIfNullOrEmpty(objectId);
        ArgumentException.ThrowIfNullOrEmpty(action);
        return string.Join('\u001f', userId, objectId, action);
    }
}
