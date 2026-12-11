using App;
using Game.Commands;
using Game.Interfaces;

namespace Game.IoC;

/// <summary>
/// Регистрирует Add/Get/Remove поверх caller-owned репозитория.
/// Экземпляр репозитория не кладётся в IoC как «один на scope» (запрет Singleton / LR2_PR1).
/// </summary>
public sealed class RegisterIoCDependencyGameRepository(IGameObjectRepository repository) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(repository);

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Game.Registry.Add",
            (object[] args) => new AddGameObjectCommand(
                repository,
                (string)args[0],
                args[1])
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Game.Registry.Get",
            (object[] args) => repository.Get((string)args[0])
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Game.Registry.Remove",
            (object[] args) => new RemoveGameObjectCommand(
                repository,
                (string)args[0])
        ).Execute();
    }
}
