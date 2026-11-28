using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Game.Models;

namespace Tests;

public class AutoRegistrarTests
{
    public AutoRegistrarTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void RegisterAll_ThenAlias_ResolvesMoveCommand()
    {
        using var gameScope = new GameScope();
        using (gameScope.Activate())
        {
            AutoRegistrar.RegisterAll(typeof(MoveCommand).Assembly);
            new RegisterIoCDependencyMoveCommand().Execute();

            var obj = new DictGameObject();
            obj.Set("Location", new Vector(12, 5));
            obj.Set("Velocity", new Vector(-4, 1));

            Ioc.Resolve<ICommand>("IoC.Register", "Properties.Location",
                (object[] args) => ((DictGameObject)args[0]).Get<Vector>("Location")).Execute();
            Ioc.Resolve<ICommand>("IoC.Register", "Properties.Location.Set",
                (object[] args) => new SetPropertyCommand((DictGameObject)args[0], "Location", args[1])).Execute();
            Ioc.Resolve<ICommand>("IoC.Register", "Properties.Velocity",
                (object[] args) => ((DictGameObject)args[0]).Get<Vector>("Velocity")).Execute();

            var fqnKey = AutoRegistrar.CommandDependencyKey(typeof(MoveCommand));
            var viaFqn = Ioc.Resolve<ICommand>(fqnKey, obj);
            viaFqn.Execute();
            Assert.Equal(new Vector(8, 6), obj.Get<Vector>("Location"));

            obj.Set("Location", new Vector(12, 5));
            var viaAlias = Ioc.Resolve<ICommand>("Commands.Move", obj);
            viaAlias.Execute();
            Assert.Equal(new Vector(8, 6), obj.Get<Vector>("Location"));
        }
    }

    [Fact]
    public void Adapter_IsNotHandWrittenTypeInGameAssembly()
    {
        var handwritten = typeof(MoveCommand).Assembly.GetTypes()
            .Where(t => t.Name.Contains("Adapter", StringComparison.Ordinal)
                        && t.Namespace?.StartsWith("Game.Generated", StringComparison.Ordinal) != true);

        Assert.DoesNotContain(handwritten, t => typeof(IMovingObject).IsAssignableFrom(t) && t.IsClass);
    }

    private sealed class DictGameObject
    {
        private readonly Dictionary<string, object> _props = new();

        public void Set(string name, object value) => _props[name] = value;

        public T Get<T>(string name) => (T)_props[name];
    }

    private sealed class SetPropertyCommand(DictGameObject obj, string name, object value) : ICommand
    {
        public void Execute() => obj.Set(name, value);
    }
}
