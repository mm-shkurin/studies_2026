using App;
using Game.Interfaces;
using Game.Models;

namespace Game.Commands;

/// <summary>
/// Выстрел = Macro: CheckAmmo → Create(+Add) → Start (карта ЛР 3).
/// Auth — снаружи через <see cref="AuthorizedCommand"/>, не внутри.
/// </summary>
public sealed class ShootCommand : ICommand
{
    private readonly ICommand[] _steps;

    public ShootCommand(
        IShooter shooter,
        Vector initialVelocity,
        ITorpedoFactory factory,
        IGameObjectRepository repository,
        ICommandReceiver receiver,
        int ammoCost)
    {
        ArgumentNullException.ThrowIfNull(shooter);
        ArgumentNullException.ThrowIfNull(initialVelocity);
        ArgumentNullException.ThrowIfNull(factory);
        ArgumentNullException.ThrowIfNull(repository);
        ArgumentNullException.ThrowIfNull(receiver);

        var slot = new TorpedoSlot();
        _steps =
        [
            new CheckAmmoCommand(shooter, ammoCost),
            new CreateTorpedoCommand(shooter, initialVelocity, factory, repository, slot),
            new StartTorpedoMoveCommand(slot, receiver)
        ];
    }

    public void Execute()
    {
        Ioc.Resolve<ICommand>("Commands.Macro", new object[] { _steps }).Execute();
    }
}
