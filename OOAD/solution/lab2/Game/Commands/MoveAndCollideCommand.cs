using App;
using Game.Interfaces;

namespace Game.Commands;

/// <summary>
/// Операция движения с коллизией = Macro Move → UpdateSpatial → CheckCollision.
/// Ключ IoC: Commands.MoveAndCollide; Commands.Move не подменяется (MED 11.12).
/// </summary>
public sealed class MoveAndCollideCommand : ICommand
{
    private readonly ICommand[] _steps;

    public MoveAndCollideCommand(
        IMovingObject movingObject,
        IGameObjectRepository repository,
        ISpatialIndex spatialIndex,
        ICollisionChecker checker,
        ICollisionOutcomeRules outcomes)
    {
        ArgumentNullException.ThrowIfNull(movingObject);
        ArgumentNullException.ThrowIfNull(repository);
        ArgumentNullException.ThrowIfNull(spatialIndex);
        ArgumentNullException.ThrowIfNull(checker);
        ArgumentNullException.ThrowIfNull(outcomes);

        _steps =
        [
            new MoveCommand(movingObject),
            new UpdateSpatialIndexCommand(repository, spatialIndex),
            new CheckCollisionCommand(spatialIndex, checker, outcomes, repository)
        ];
    }

    public void Execute()
    {
        Ioc.Resolve<ICommand>("Commands.Macro", new object[] { _steps }).Execute();
    }
}
