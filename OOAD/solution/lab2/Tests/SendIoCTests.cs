using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Moq;

namespace Tests;

public class SendIoCTests
{
    public SendIoCTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void Register_ThenResolve_CommandsSend_ReceivesCommand()
    {
        using var scope = new GameScope();
        using (scope.Activate())
        {
            var command = new Mock<ICommand>();
            var receiver = new Mock<ICommandReceiver>();

            new RegisterIoCDependencySendCommand().Execute();

            var send = Ioc.Resolve<ICommand>(
                "Commands.Send",
                command.Object,
                receiver.Object);
            send.Execute();

            Assert.IsType<SendCommand>(send);
            receiver.Verify(r => r.Receive(command.Object), Times.Once);
        }
    }
}
