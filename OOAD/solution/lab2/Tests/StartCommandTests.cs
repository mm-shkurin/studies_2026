using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Moq;

namespace Tests;

public class StartCommandTests
{
    public StartCommandTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void Execute_RunsBodyOnce_AndReceivesSameStart()
    {
        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyMacroCommand().Execute();
            new RegisterIoCDependencySendCommand().Execute();

            var body = new Mock<ICommand>();
            var receiver = new Mock<ICommandReceiver>();
            ICommand? received = null;
            receiver.Setup(r => r.Receive(It.IsAny<ICommand>()))
                .Callback<ICommand>(c => received = c);

            var start = new StartCommand(body.Object, receiver.Object);
            start.Execute();

            body.Verify(c => c.Execute(), Times.Once);
            receiver.Verify(r => r.Receive(It.IsAny<ICommand>()), Times.Once);
            Assert.Same(start, received);
        }
    }
}
