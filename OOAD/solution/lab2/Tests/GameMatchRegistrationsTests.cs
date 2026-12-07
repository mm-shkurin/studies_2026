using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Game.Models;
using Moq;

namespace Tests;

public class GameMatchRegistrationsTests
{
    public GameMatchRegistrationsTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void GameScope_AfterMatchRegister_ResolvesRepoAuthTorpedoShoot()
    {
        var directory = new InMemoryUserDirectory();
        directory.Register("u", "p");
        var loginSession = new LoginSession();
        var repository = new GameObjectRepository();
        var authorizer = new TreeAuthorizer();
        authorizer.Grant("user-1", "ship-1", GamePermissions.Shoot);

        var shooter = new FakeShooter
        {
            Location = new Vector(0, 0),
            Orientation = new Angle(0),
            Ammo = 2
        };
        var receiver = new Mock<ICommandReceiver>();

        using var parent = new GameScope();
        using (parent.Activate())
        {
            new RegisterIoCDependencyLab3Parent(
                directory,
                loginSession,
                new OpaqueTokenIssuer()).Execute();

            var login = Ioc.Resolve<LoginAttemptResult>("Commands.Login", "u", "p");
            Assert.True(login.Succeeded);

            using var game = new GameScope();
            using (game.Activate())
            {
                new RegisterIoCDependencyGameMatch(repository, authorizer).Execute();

                Ioc.Resolve<ICommand>("Game.Registry.Add", "ship-1", shooter).Execute();
                Assert.Same(shooter, Ioc.Resolve<object>("Game.Registry.Get", "ship-1"));

                Assert.True(Ioc.Resolve<bool>(
                    "Game.Authorizer.Check",
                    "user-1",
                    "ship-1",
                    GamePermissions.Shoot));

                var factory = Ioc.Resolve<ITorpedoFactory>("Game.Torpedo.Factory");
                Assert.NotNull(factory);

                Ioc.Resolve<ICommand>(
                    "Commands.Shoot",
                    "user-1",
                    "ship-1",
                    shooter,
                    TorpedoFixtures.DefaultInitialVelocity,
                    receiver.Object).Execute();

                Assert.Equal(1, shooter.Ammo);
                receiver.Verify(r => r.Receive(It.IsAny<ICommand>()), Times.Once);
            }
        }
    }

    [Fact]
    public void Parent_MoveRotate_RemainAvailable_AfterChildDispose()
    {
        var directory = new InMemoryUserDirectory();
        directory.Register("u", "p");

        using var parent = new GameScope();
        using (parent.Activate())
        {
            new RegisterIoCDependencyLab3Parent(
                directory,
                new LoginSession(),
                new OpaqueTokenIssuer()).Execute();

            using (var game = new GameScope())
            {
                using (game.Activate())
                {
                    new RegisterIoCDependencyGameMatch(
                        new GameObjectRepository(),
                        new TreeAuthorizer()).Execute();
                }
            }

            var obj = new DictBag();
            obj.Set("Location", new Vector(1, 1));
            obj.Set("Velocity", new Vector(1, 0));

            Ioc.Resolve<ICommand>("IoC.Register", "Properties.Location",
                (object[] args) => ((DictBag)args[0]).Get<Vector>("Location")).Execute();
            Ioc.Resolve<ICommand>("IoC.Register", "Properties.Location.Set",
                (object[] args) => new SetProp((DictBag)args[0], "Location", args[1])).Execute();
            Ioc.Resolve<ICommand>("IoC.Register", "Properties.Velocity",
                (object[] args) => ((DictBag)args[0]).Get<Vector>("Velocity")).Execute();

            Ioc.Resolve<ICommand>("Commands.Move", obj).Execute();
            Assert.Equal(new Vector(2, 1), obj.Get<Vector>("Location"));
        }
    }

    private sealed class FakeShooter : IShooter
    {
        public Vector Location { get; set; } = new(0, 0);
        public Vector Velocity { get; } = new(0, 0);
        public Angle Orientation { get; set; } = new(0);
        public Angle AngularSpeed { get; } = new(0);
        public int Ammo { get; set; }
    }

    private sealed class DictBag
    {
        private readonly Dictionary<string, object> _props = new();
        public void Set(string name, object value) => _props[name] = value;
        public T Get<T>(string name) => (T)_props[name];
    }

    private sealed class SetProp(DictBag obj, string name, object value) : ICommand
    {
        public void Execute() => obj.Set(name, value);
    }
}
