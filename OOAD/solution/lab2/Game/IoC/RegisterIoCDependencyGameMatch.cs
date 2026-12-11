using App;
using Game.Commands;
using Game.Interfaces;

namespace Game.IoC;

/// <summary>
/// Склейка ЛР 3 в активном GameScope (ориентир lab3/05 — только регистрации).
/// Repo / Authorizer / Torpedo / Shoot + Macro/Send/Start/Empty и Move для <see cref="IMovingObject"/>.
/// Не копирует Game/квант/Scheduler (PR 2). Login и property-bag Move/Rotate — parent scope.
/// </summary>
public sealed class RegisterIoCDependencyGameMatch(
    IGameObjectRepository repository,
    IAuthorizer authorizer) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(repository);
        ArgumentNullException.ThrowIfNull(authorizer);

        new RegisterIoCDependencyEmptyCommand().Execute();
        new RegisterIoCDependencyMacroCommand().Execute();
        new RegisterIoCDependencySendCommand().Execute();
        new RegisterIoCDependencyActionsStart().Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Move",
            (object[] args) => new MoveCommand((IMovingObject)args[0])
        ).Execute();

        new RegisterIoCDependencyGameRepository(repository).Execute();
        new RegisterIoCDependencyAuthorizer(authorizer).Execute();
        new RegisterIoCDependencyTorpedo().Execute();
        new RegisterIoCDependencyShootCommand(authorizer, repository).Execute();
        // Collision — отдельный RegisterIoCDependencyCollision после подготовки index/checker
        // (тесты ЛР 4 / CreateDefault), чтобы не требовать CollisionData в каждом матче ЛР 3.
    }
}
