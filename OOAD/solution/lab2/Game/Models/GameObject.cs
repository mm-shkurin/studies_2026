using Game.Interfaces;

namespace Game.Models;

/// <summary>Базовый объект матча с id (карта ЛР 3).</summary>
public sealed class GameObject(string id) : IGameObject
{
    public string Id { get; } = ValidateId(id);

    private static string ValidateId(string id)
    {
        ArgumentException.ThrowIfNullOrEmpty(id);
        return id;
    }
}
