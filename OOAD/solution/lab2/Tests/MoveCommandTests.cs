using Game.Commands;
using Game.Interfaces;
using Game.Models;
using Moq;

namespace Tests;

public class MoveCommandTests
{
    [Fact]
    public void Execute_KnownLocationAndVelocity_Moves()
    {
        var moving = new Mock<IMovingObject>();
        moving.SetupGet(x => x.Location).Returns(new Vector(12, 5));
        moving.SetupGet(x => x.Velocity).Returns(new Vector(-4, 1));

        Vector? updated = null;
        moving.SetupSet(x => x.Location = It.IsAny<Vector>())
            .Callback<Vector>(v => updated = v);

        new MoveCommand(moving.Object).Execute();

        Assert.Equal(new Vector(8, 6), updated);
    }

    [Fact]
    public void Execute_NoLocation_Throws()
    {
        var moving = new Mock<IMovingObject>();
        moving.SetupGet(x => x.Location).Throws<InvalidOperationException>();
        moving.SetupGet(x => x.Velocity).Returns(new Vector(-4, 1));

        Assert.Throws<InvalidOperationException>(() => new MoveCommand(moving.Object).Execute());
    }

    [Fact]
    public void Execute_NoVelocity_Throws()
    {
        var moving = new Mock<IMovingObject>();
        moving.SetupGet(x => x.Location).Returns(new Vector(12, 5));
        moving.SetupGet(x => x.Velocity).Throws<InvalidOperationException>();

        Assert.Throws<InvalidOperationException>(() => new MoveCommand(moving.Object).Execute());
    }

    [Fact]
    public void Execute_LocationCannotBeSet_Throws()
    {
        var moving = new Mock<IMovingObject>();
        moving.SetupGet(x => x.Location).Returns(new Vector(12, 5));
        moving.SetupGet(x => x.Velocity).Returns(new Vector(-4, 1));
        moving.SetupSet(x => x.Location = It.IsAny<Vector>()).Throws<InvalidOperationException>();

        Assert.Throws<InvalidOperationException>(() => new MoveCommand(moving.Object).Execute());
    }
}
