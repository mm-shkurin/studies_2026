using App;
using App.Scopes;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Game.Models;
using Moq;

namespace Tests;

public class TorpedoFactoryTests
{
    public TorpedoFactoryTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void Create_ReturnsTorpedoWithShooterPoseAndVelocity()
    {
        var shooter = new Mock<IShooter>();
        shooter.SetupGet(s => s.Location).Returns(new Vector(13, 17));
        shooter.SetupGet(s => s.Orientation).Returns(new Angle(2));

        var ids = new Mock<IIdGenerator>();
        ids.Setup(g => g.GetId()).Returns("torpedo-67");

        var factory = new TorpedoFactory(ids.Object);
        var velocity = TorpedoFixtures.DefaultInitialVelocity;

        var created = factory.Create(shooter.Object, velocity);
        var torpedo = Assert.IsType<Torpedo>(created);

        Assert.Equal("torpedo-67", torpedo.Id);
        Assert.Equal(new Vector(13, 17), torpedo.Location);
        Assert.Equal(new Angle(2), torpedo.Orientation);
        Assert.Equal(velocity, torpedo.Velocity);
        ids.Verify(g => g.GetId(), Times.Once);
    }

    [Fact]
    public void Create_CopiesLocation_DoesNotShareVectorInstance()
    {
        var location = new Vector(1, 2);
        var shooter = new Mock<IShooter>();
        shooter.SetupGet(s => s.Location).Returns(location);
        shooter.SetupGet(s => s.Orientation).Returns(new Angle(2));

        var torpedo = (Torpedo)new TorpedoFactory(new IdGenerator())
            .Create(shooter.Object, new Vector(1, 0));

        torpedo.Location = new Vector(9, 9);

        Assert.Equal(new Vector(1, 2), location);
    }

    [Fact]
    public void GameScope_Register_ResolvesFactoryAndCreatesTorpedo()
    {
        var shooter = new Mock<IShooter>();
        shooter.SetupGet(s => s.Location).Returns(new Vector(13, 17));
        shooter.SetupGet(s => s.Orientation).Returns(new Angle(2));

        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyTorpedo().Execute();

            var factory = Ioc.Resolve<ITorpedoFactory>("Game.Torpedo.Factory");
            var torpedo = Assert.IsType<Torpedo>(
                factory.Create(shooter.Object, new Vector(-5, 12)));

            Assert.Equal(new Vector(-5, 12), torpedo.Velocity);
            Assert.Equal(new Angle(2), torpedo.Orientation);
            Assert.False(string.IsNullOrWhiteSpace(torpedo.Id));
        }
    }
}
