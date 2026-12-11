using App;
using Game.Collision;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.Models;

namespace Game.IoC;

/// <summary>
/// Регистрация collision в GameScope (карта ЛР 4). Caller передаёт index/checker/outcomes
/// или используются дефолты + Facade к dataDirectory.
/// </summary>
public sealed class RegisterIoCDependencyCollision(
    IGameObjectRepository repository,
    ISpatialIndex spatialIndex,
    ICollisionChecker checker,
    ICollisionOutcomeRules outcomes) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(repository);
        ArgumentNullException.ThrowIfNull(spatialIndex);
        ArgumentNullException.ThrowIfNull(checker);
        ArgumentNullException.ThrowIfNull(outcomes);

        AutoRegistrar.EnsureAdapter(typeof(ICollidable));

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.UpdateSpatialIndex",
            (object[] _) => new UpdateSpatialIndexCommand(repository, spatialIndex)
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.CheckCollision",
            (object[] _) => new CheckCollisionCommand(spatialIndex, checker, outcomes, repository)
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.MoveAndCollide",
            (object[] args) => new MoveAndCollideCommand(
                (IMovingObject)args[0],
                repository,
                spatialIndex,
                checker,
                outcomes)
        ).Execute();
    }

    /// <summary>Сборка по умолчанию: две сетки + Facade + destroy ship↔torpedo.</summary>
    public static RegisterIoCDependencyCollision CreateDefault(
        IGameObjectRepository repository,
        string collisionDataDirectory)
    {
        var index = new UniformGridSpatialIndex(
            CollisionFixtures.CellSize,
            CollisionFixtures.SecondGridOffset);
        var data = new FileCollisionDataFacade(collisionDataDirectory);
        var checker = new PrecomputedCollisionChecker(data);
        var outcomes = new CollisionOutcomeTable();
        outcomes.SetDestroyBoth(CollisionTypes.Ship, CollisionTypes.Torpedo);
        outcomes.SetDestroyBoth(CollisionTypes.Torpedo, CollisionTypes.Torpedo);
        outcomes.SetDestroyBoth(CollisionTypes.Ship, CollisionTypes.Ship);
        return new RegisterIoCDependencyCollision(repository, index, checker, outcomes);
    }
}
