using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Game.Models;

namespace Tests;

public class GameObjectRepositoryTests
{
    public GameObjectRepositoryTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void Add_ThenGet_ReturnsSameObject()
    {
        IGameObjectRepository repository = new GameObjectRepository();
        var item = new GameObject("ship-1");

        repository.Add(item.Id, item);

        Assert.Same(item, repository.Get(item.Id));
    }

    [Fact]
    public void Get_UnknownId_Throws()
    {
        IGameObjectRepository repository = new GameObjectRepository();

        Assert.Throws<KeyNotFoundException>(() => repository.Get("missing"));
    }

    [Fact]
    public void Remove_Existing_GetThrows()
    {
        IGameObjectRepository repository = new GameObjectRepository();
        var item = new GameObject("ship-2");
        repository.Add(item.Id, item);

        repository.Remove(item.Id);

        Assert.Throws<KeyNotFoundException>(() => repository.Get(item.Id));
    }

    [Fact]
    public void GameScope_Register_AddGet_SameInstance()
    {
        IGameObjectRepository repository = new GameObjectRepository();
        var item = new GameObject("6767");

        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyGameRepository(repository).Execute();

            Ioc.Resolve<ICommand>("Game.Registry.Add", item.Id, item).Execute();
            var loaded = Ioc.Resolve<object>("Game.Registry.Get", item.Id);

            Assert.Same(item, loaded);
        }
    }

    [Fact]
    public void GameScope_Remove_ThenGet_Throws()
    {
        IGameObjectRepository repository = new GameObjectRepository();
        var item = new GameObject("6767");

        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyGameRepository(repository).Execute();

            Ioc.Resolve<ICommand>("Game.Registry.Add", item.Id, item).Execute();
            Ioc.Resolve<ICommand>("Game.Registry.Remove", item.Id).Execute();

            Assert.Throws<KeyNotFoundException>(
                () => Ioc.Resolve<object>("Game.Registry.Get", item.Id));
        }
    }

    [Fact]
    public void AddGameObjectCommand_AddsViaRepository()
    {
        IGameObjectRepository repository = new GameObjectRepository();
        var item = new GameObject("cmd-1");

        new AddGameObjectCommand(repository, item.Id, item).Execute();

        Assert.Same(item, repository.Get(item.Id));
    }
}
