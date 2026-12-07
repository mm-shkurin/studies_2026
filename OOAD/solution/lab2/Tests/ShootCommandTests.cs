using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Game.Models;
using Moq;

namespace Tests;

public class ShootCommandTests
{
    public ShootCommandTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void Execute_WithAmmo_CreatesTorpedoAddsAndStartsMove()
    {
        var shooter = new FakeShooter
        {
            Location = new Vector(0, 0),
            Orientation = new Angle(0),
            Ammo = 2
        };

        var torpedo = new Torpedo("torpedo-1", new Vector(0, 0), new Vector(-5, 12), new Angle(0));
        var factory = new Mock<ITorpedoFactory>();
        factory.Setup(f => f.Create(shooter, It.IsAny<Vector>())).Returns(torpedo);

        var repository = new Mock<IGameObjectRepository>();
        var moveBody = new Mock<ICommand>();
        var receiver = new Mock<ICommandReceiver>();

        using var scope = new GameScope();
        using (scope.Activate())
        {
            RegisterShootRuntime(moveBody.Object);

            new ShootCommand(
                shooter,
                new Vector(-5, 12),
                factory.Object,
                repository.Object,
                receiver.Object,
                TorpedoFixtures.AmmoCost).Execute();
        }

        Assert.Equal(1, shooter.Ammo);
        factory.Verify(f => f.Create(shooter, new Vector(-5, 12)), Times.Once);
        repository.Verify(r => r.Add("torpedo-1", torpedo), Times.Once);
        moveBody.Verify(m => m.Execute(), Times.Once);
        receiver.Verify(r => r.Receive(It.IsAny<ICommand>()), Times.Once);
    }

    [Fact]
    public void Execute_NoAmmo_DoesNotCreateOrAdd()
    {
        var shooter = new FakeShooter { Ammo = 0 };
        var factory = new Mock<ITorpedoFactory>();
        var repository = new Mock<IGameObjectRepository>();

        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyMacroCommand().Execute();

            Assert.ThrowsAny<ArgumentOutOfRangeException>(() =>
                new ShootCommand(
                    shooter,
                    TorpedoFixtures.DefaultInitialVelocity,
                    factory.Object,
                    repository.Object,
                    Mock.Of<ICommandReceiver>(),
                    TorpedoFixtures.AmmoCost).Execute());
        }

        factory.Verify(f => f.Create(It.IsAny<IShooter>(), It.IsAny<Vector>()), Times.Never);
        repository.Verify(r => r.Add(It.IsAny<string>(), It.IsAny<object>()), Times.Never);
    }

    [Fact]
    public void Authorized_Deny_DoesNotCreateTorpedo()
    {
        var authorizer = new TreeAuthorizer();
        var factory = new Mock<ITorpedoFactory>();
        var repository = new Mock<IGameObjectRepository>();
        var shooter = new FakeShooter { Ammo = 5 };

        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyMacroCommand().Execute();

            var shoot = new ShootCommand(
                shooter,
                TorpedoFixtures.DefaultInitialVelocity,
                factory.Object,
                repository.Object,
                Mock.Of<ICommandReceiver>(),
                TorpedoFixtures.AmmoCost);

            new AuthorizedCommand(
                authorizer,
                "user-1",
                "ship-1",
                GamePermissions.Shoot,
                shoot).Execute();
        }

        factory.Verify(f => f.Create(It.IsAny<IShooter>(), It.IsAny<Vector>()), Times.Never);
        Assert.Equal(5, shooter.Ammo);
    }

    [Fact]
    public void GameScope_RegisterShoot_Authorized_CreatesAndMoves()
    {
        var authorizer = new TreeAuthorizer();
        authorizer.Grant("user-1", "ship-1", GamePermissions.Shoot);
        var added = new List<object>();
        var repository = new Mock<IGameObjectRepository>();
        repository.Setup(r => r.Add(It.IsAny<string>(), It.IsAny<object>()))
            .Callback<string, object>((_, obj) => added.Add(obj));
        var shooter = new FakeShooter
        {
            Location = new Vector(1, 2),
            Orientation = new Angle(1),
            Ammo = 3
        };
        var receiver = new Mock<ICommandReceiver>();
        var moveBody = new Mock<ICommand>();

        using var scope = new GameScope();
        using (scope.Activate())
        {
            RegisterShootRuntime(moveBody.Object);
            new RegisterIoCDependencyTorpedo().Execute();
            new RegisterIoCDependencyShootCommand(authorizer, repository.Object).Execute();

            Ioc.Resolve<ICommand>(
                "Commands.Shoot",
                "user-1",
                "ship-1",
                shooter,
                new Vector(-5, 12),
                receiver.Object).Execute();
        }

        Assert.Equal(2, shooter.Ammo);
        Assert.Single(added);
        Assert.IsType<Torpedo>(added[0]);
        moveBody.Verify(m => m.Execute(), Times.Once);
        receiver.Verify(r => r.Receive(It.IsAny<ICommand>()), Times.Once);
    }

    [Fact]
    public void GameScope_RegisterShoot_Deny_NoSideEffects()
    {
        var authorizer = new TreeAuthorizer();
        var repository = new GameObjectRepository();
        var shooter = new FakeShooter { Ammo = 3 };
        var factoryCalls = 0;

        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyMacroCommand().Execute();
            new RegisterIoCDependencySendCommand().Execute();
            new RegisterIoCDependencyActionsStart().Execute();
            Ioc.Resolve<ICommand>(
                "IoC.Register",
                "Game.Torpedo.Factory",
                (object[] _) => new CountingFactory(() => factoryCalls++)
            ).Execute();
            new RegisterIoCDependencyShootCommand(authorizer, repository).Execute();

            Ioc.Resolve<ICommand>(
                "Commands.Shoot",
                "user-1",
                "ship-1",
                shooter,
                TorpedoFixtures.DefaultInitialVelocity,
                Mock.Of<ICommandReceiver>()).Execute();
        }

        Assert.Equal(0, factoryCalls);
        Assert.Equal(3, shooter.Ammo);
        Assert.Throws<KeyNotFoundException>(() => repository.Get("x"));
    }

    [Fact]
    public void EnsureAdapter_IShooter_RegistersWithoutHandWrittenAdapterType()
    {
        using var scope = new GameScope();
        using (scope.Activate())
        {
            AutoRegistrar.EnsureAdapter(typeof(IShooter));
            var key = AutoRegistrar.AdapterDependencyKey(typeof(IShooter));

            var handwritten = typeof(ShootCommand).Assembly.GetTypes()
                .Where(t => t.Name.Contains("Shooter", StringComparison.Ordinal)
                            && t.Name.Contains("Adapter", StringComparison.Ordinal)
                            && t.Namespace?.StartsWith("Game.Generated", StringComparison.Ordinal) != true);

            Assert.DoesNotContain(handwritten, t => t.IsClass);
            Assert.NotNull(key);
        }
    }

    private static void RegisterShootRuntime(ICommand moveOperation)
    {
        new RegisterIoCDependencyMacroCommand().Execute();
        new RegisterIoCDependencySendCommand().Execute();
        new RegisterIoCDependencyActionsStart().Execute();
        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Move",
            (object[] _) => moveOperation
        ).Execute();
    }

    private sealed class FakeShooter : IShooter
    {
        public Vector Location { get; set; } = new(0, 0);
        public Vector Velocity { get; } = new(0, 0);
        public Angle Orientation { get; set; } = new(0);
        public Angle AngularSpeed { get; } = new(0);
        public int Ammo { get; set; }
    }

    private sealed class CountingFactory(Action onCreate) : ITorpedoFactory
    {
        public IGameObject Create(IShooter shooter, Vector initialVelocity)
        {
            onCreate();
            return new Torpedo("t", new Vector(0, 0), initialVelocity, new Angle(0));
        }
    }
}
