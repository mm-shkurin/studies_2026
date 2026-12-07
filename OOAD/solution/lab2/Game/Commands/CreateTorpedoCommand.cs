using App;
using Game.Interfaces;
using Game.Models;

namespace Game.Commands;

/// <summary>Create ракеты + Add в repo (карта: Add внутри Create).</summary>
public sealed class CreateTorpedoCommand(
    IShooter shooter,
    Vector initialVelocity,
    ITorpedoFactory factory,
    IGameObjectRepository repository,
    TorpedoSlot slot) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(shooter);
        ArgumentNullException.ThrowIfNull(initialVelocity);
        ArgumentNullException.ThrowIfNull(factory);
        ArgumentNullException.ThrowIfNull(repository);
        ArgumentNullException.ThrowIfNull(slot);

        var torpedo = factory.Create(shooter, initialVelocity);
        repository.Add(torpedo.Id, torpedo);
        slot.Value = torpedo;
    }
}
