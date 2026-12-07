using Game.Interfaces;

namespace Game.Models;

/// <summary>Создаёт ракету из позиции/ориентации стрелка (ориентир lab3/03).</summary>
public sealed class TorpedoFactory(IIdGenerator idGenerator) : ITorpedoFactory
{
    public IGameObject Create(IShooter shooter, Vector initialVelocity)
    {
        ArgumentNullException.ThrowIfNull(idGenerator);
        ArgumentNullException.ThrowIfNull(shooter);
        ArgumentNullException.ThrowIfNull(initialVelocity);

        return new Torpedo(
            idGenerator.GetId(),
            new Vector(shooter.Location.Coordinates),
            initialVelocity,
            shooter.Orientation);
    }
}
