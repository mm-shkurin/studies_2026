using Game.Interfaces;

namespace Game.Models;

/// <summary>Ракета: движется и имеет ориентацию (ориентир lab3/03; порты курса).</summary>
public sealed class Torpedo(string id, Vector location, Vector velocity, Angle orientation)
    : IGameObject, IMovingObject, IRotatingObject
{
    public string Id { get; } = ValidateId(id);

    public Vector Location { get; set; } = location;

    public Vector Velocity { get; } = velocity;

    public Angle Orientation { get; set; } = orientation;

    public Angle AngularSpeed { get; } = new(0);

    private static string ValidateId(string value)
    {
        ArgumentException.ThrowIfNullOrEmpty(value);
        return value;
    }
}
