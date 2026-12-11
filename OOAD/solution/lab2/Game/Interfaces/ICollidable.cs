using Game.Models;

namespace Game.Interfaces;

/// <summary>
/// Порт сталкиваемого объекта (ветка lab4/collision; тип — ключ CollisionData, не класс Ship).
/// </summary>
public interface ICollidable
{
    string Id { get; }

    /// <summary>Ключ геометрии: point / ship / torpedo.</summary>
    string CollisionType { get; }

    Vector Location { get; }

    Vector Velocity { get; }
}
