using Game.Interfaces;

namespace Game.Models;

/// <summary>
/// Сталкиваемое тело без класса Ship: тип коллизии — строка (ship/point/…).
/// </summary>
public sealed class CollidableBody(
    string id,
    string collisionType,
    Vector location,
    Vector velocity) : IGameObject, ICollidable, IMovingObject
{
    public string Id { get; } = ValidateId(id);

    public string CollisionType { get; } = ValidateType(collisionType);

    public Vector Location { get; set; } = location;

    public Vector Velocity { get; } = velocity;

    private static string ValidateId(string value)
    {
        ArgumentException.ThrowIfNullOrEmpty(value);
        return value;
    }

    private static string ValidateType(string value)
    {
        ArgumentException.ThrowIfNullOrEmpty(value);
        return value;
    }
}
