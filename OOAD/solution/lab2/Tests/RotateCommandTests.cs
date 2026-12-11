using Game.Commands;
using Game.Interfaces;
using Game.Models;
using Moq;

namespace Tests;

public class RotateCommandTests
{
    [Fact]
    public void Execute_AddsAngularSpeedToOrientation()
    {
        var rotating = new Mock<IRotatingObject>();
        rotating.SetupGet(x => x.Orientation).Returns(new Angle(1));
        rotating.SetupGet(x => x.AngularSpeed).Returns(new Angle(1));

        Angle? updated = null;
        rotating.SetupSet(x => x.Orientation = It.IsAny<Angle>())
            .Callback<Angle>(a => updated = a);

        new RotateCommand(rotating.Object).Execute();

        Assert.Equal(new Angle(2), updated);
    }

    [Fact]
    public void Execute_NoOrientation_Throws()
    {
        var rotating = new Mock<IRotatingObject>();
        rotating.SetupGet(x => x.Orientation).Throws<InvalidOperationException>();
        rotating.SetupGet(x => x.AngularSpeed).Returns(new Angle(1));

        Assert.Throws<InvalidOperationException>(() => new RotateCommand(rotating.Object).Execute());
    }

    [Fact]
    public void Execute_NoAngularSpeed_Throws()
    {
        var rotating = new Mock<IRotatingObject>();
        rotating.SetupGet(x => x.Orientation).Returns(new Angle(1));
        rotating.SetupGet(x => x.AngularSpeed).Throws<InvalidOperationException>();

        Assert.Throws<InvalidOperationException>(() => new RotateCommand(rotating.Object).Execute());
    }
}
