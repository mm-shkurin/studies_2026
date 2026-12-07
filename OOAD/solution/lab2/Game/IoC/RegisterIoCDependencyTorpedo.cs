using App;
using Game.Interfaces;
using Game.Models;

namespace Game.IoC;

/// <summary>
/// Регистрация IdGenerator + TorpedoFactory (lab3/03).
/// Без passthrough-адаптера IMovable: Torpedo сам реализует IMovingObject.
/// </summary>
public sealed class RegisterIoCDependencyTorpedo : ICommand
{
    public void Execute()
    {
        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Generators.Id",
            (object[] _) => new IdGenerator()
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Game.Torpedo.Factory",
            (object[] _) => new TorpedoFactory(Ioc.Resolve<IIdGenerator>("Generators.Id"))
        ).Execute();
    }
}
