using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Game.Models;

namespace Tests;

public class RotateIoCTests
{
    public RotateIoCTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void RegisterAll_ThenAlias_ResolvesRotateCommand()
    {
        using var gameScope = new GameScope();
        using (gameScope.Activate())
        {
            AutoRegistrar.RegisterAll(typeof(RotateCommand).Assembly);
            new RegisterIoCDependencyRotateCommand().Execute();

            var obj = new DictGameObject();
            obj.Set("Orientation", new Angle(1));
            obj.Set("AngularSpeed", new Angle(1));

            Ioc.Resolve<ICommand>("IoC.Register", "Properties.Orientation",
                (object[] args) => ((DictGameObject)args[0]).Get<Angle>("Orientation")).Execute();
            Ioc.Resolve<ICommand>("IoC.Register", "Properties.Orientation.Set",
                (object[] args) => new SetPropertyCommand((DictGameObject)args[0], "Orientation", args[1])).Execute();
            Ioc.Resolve<ICommand>("IoC.Register", "Properties.AngularSpeed",
                (object[] args) => ((DictGameObject)args[0]).Get<Angle>("AngularSpeed")).Execute();

            var viaAlias = Ioc.Resolve<ICommand>("Commands.Rotate", obj);
            viaAlias.Execute();
            Assert.Equal(new Angle(2), obj.Get<Angle>("Orientation"));
        }
    }

    [Fact]
    public void Adapter_IsNotHandWrittenTypeInGameAssembly()
    {
        var handwritten = typeof(RotateCommand).Assembly.GetTypes()
            .Where(t => t.Name.Contains("Adapter", StringComparison.Ordinal)
                        && t.Namespace?.StartsWith("Game.Generated", StringComparison.Ordinal) != true);

        Assert.DoesNotContain(handwritten, t => typeof(IRotatingObject).IsAssignableFrom(t) && t.IsClass);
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
