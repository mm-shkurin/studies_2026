using App;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.Models;

namespace Game.IoC;

/// <summary>
/// Commands.Shoot = Authorized(Shoot Macro). Адаптер IShooter из `.txt`.
/// Commands.Move / Actions.Start / Macro / Send / Torpedo.Factory — регистрировать до Shoot.
/// </summary>
public sealed class RegisterIoCDependencyShootCommand(
    IAuthorizer authorizer,
    IGameObjectRepository repository) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(authorizer);
        ArgumentNullException.ThrowIfNull(repository);

        AutoRegistrar.EnsureAdapter(typeof(IShooter));

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Shoot",
            (object[] args) =>
            {
                var userId = (string)args[0];
                var shipId = (string)args[1];
                // IShooter руками / mock; `.txt`-адаптер — для property-bag отдельно.
                var shooter = (IShooter)args[2];
                var velocity = (Vector)args[3];
                var receiver = (ICommandReceiver)args[4];
                var factory = Ioc.Resolve<ITorpedoFactory>("Game.Torpedo.Factory");

                var shoot = new ShootCommand(
                    shooter,
                    velocity,
                    factory,
                    repository,
                    receiver,
                    TorpedoFixtures.AmmoCost);

                return new AuthorizedCommand(
                    authorizer,
                    userId,
                    shipId,
                    GamePermissions.Shoot,
                    shoot);
            }
        ).Execute();
    }
}
