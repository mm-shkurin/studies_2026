using App;
using Game.Commands;
using Moq;

namespace Tests;

public class MacroCommandTests
{
    [Fact]
    public void Execute_RunsAllCommandsInOrder()
    {
        var cmd1 = new Mock<ICommand>(MockBehavior.Strict);
        var cmd2 = new Mock<ICommand>(MockBehavior.Strict);
        var seq = new MockSequence();
        cmd1.InSequence(seq).Setup(c => c.Execute());
        cmd2.InSequence(seq).Setup(c => c.Execute());

        new MacroCommand([cmd1.Object, cmd2.Object]).Execute();

        cmd1.Verify(c => c.Execute(), Times.Once);
        cmd2.Verify(c => c.Execute(), Times.Once);
    }

    [Fact]
    public void Execute_StopsOnException_DoesNotRunRest()
    {
        var cmd1 = new Mock<ICommand>();
        var cmd2 = new Mock<ICommand>();
        var cmd3 = new Mock<ICommand>();
        cmd2.Setup(c => c.Execute()).Throws<InvalidOperationException>();

        Assert.Throws<InvalidOperationException>(
            () => new MacroCommand([cmd1.Object, cmd2.Object, cmd3.Object]).Execute());

        cmd1.Verify(c => c.Execute(), Times.Once);
        cmd2.Verify(c => c.Execute(), Times.Once);
        cmd3.Verify(c => c.Execute(), Times.Never);
    }
}
