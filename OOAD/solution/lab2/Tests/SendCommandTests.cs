using App;
using Game.Commands;
using Game.Interfaces;
using Moq;

namespace Tests;

public class SendCommandTests
{
    [Fact]
    public void Execute_PassesCommandToReceiver()
    {
        var command = new Mock<ICommand>();
        var receiver = new Mock<ICommandReceiver>();

        new SendCommand(command.Object, receiver.Object).Execute();

        receiver.Verify(r => r.Receive(command.Object), Times.Once);
    }

    [Fact]
    public void Execute_WhenReceiverRejects_PropagatesException()
    {
        var command = new Mock<ICommand>();
        var receiver = new Mock<ICommandReceiver>();
        var expected = new InvalidOperationException("Receiver unavailable");
        receiver.Setup(r => r.Receive(It.IsAny<ICommand>())).Throws(expected);

        var actual = Assert.Throws<InvalidOperationException>(
            () => new SendCommand(command.Object, receiver.Object).Execute());

        Assert.Same(expected, actual);
    }
}
