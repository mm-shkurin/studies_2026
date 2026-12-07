using Game.Models;

namespace Game.Interfaces;

public interface ITorpedoFactory
{
    IGameObject Create(IShooter shooter, Vector initialVelocity);
}
