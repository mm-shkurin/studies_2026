using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Moq;

namespace Tests;

public class ActionsStartStopIoCTests
{
    public ActionsStartStopIoCTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void ActionsStart_LevelA_ExecutesBody_AndReceivesStart()
    {
        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyMacroCommand().Execute();
            new RegisterIoCDependencySendCommand().Execute();
            new RegisterIoCDependencyActionsStart().Execute();

            var body = new Mock<ICommand>();
            Ioc.Resolve<ICommand>("IoC.Register", "Commands.TestBody",
                (object[] _) => body.Object).Execute();

            var receiver = new Mock<ICommandReceiver>();
            ICommand? received = null;
            receiver.Setup(r => r.Receive(It.IsAny<ICommand>()))
                .Callback<ICommand>(c => received = c);

            var order = new Dictionary<string, object>
            {
                ["target"] = new object(),
                ["command"] = "Commands.TestBody",
                ["receiver"] = receiver.Object,
            };

            var start = Ioc.Resolve<ICommand>("Actions.Start", order);
            start.Execute();

            Assert.IsType<StartCommand>(start);
            body.Verify(c => c.Execute(), Times.Once);
            receiver.Verify(r => r.Receive(It.IsAny<ICommand>()), Times.Once);
            Assert.Same(start, received);
        }
    }

    [Fact]
    public void ActionsStop_LevelB_InjectsEmpty_SameInjectable()
    {
        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyEmptyCommand().Execute();
            new RegisterIoCDependencyMacroCommand().Execute();
            new RegisterIoCDependencySendCommand().Execute();
            new RegisterIoCDependencyCommandInjectableCommand().Execute();
            new RegisterIoCDependencyActionsStop().Execute();

            var domain = new Mock<ICommand>();
            var injectable = (CommandInjectableCommand)Ioc.Resolve<ICommand>("Commands.CommandInjectable");
            injectable.Inject(domain.Object);

            var receiver = new Mock<ICommandReceiver>();
            var start = new StartCommand(injectable, receiver.Object);
            start.Execute();
            domain.Verify(c => c.Execute(), Times.Once);
            receiver.Verify(r => r.Receive(start), Times.Once);

            var order = new Dictionary<string, object>
            {
                ["Injectable"] = injectable,
            };

            var stop = Ioc.Resolve<ICommand>("Actions.Stop", order);
            stop.Execute();

            Assert.IsType<StopCommand>(stop);
            injectable.Execute();
            domain.Verify(c => c.Execute(), Times.Once);
        }
    }

    [Fact]
    public void IoC_Smoke_ActionsStart_Stop_CommandInjectable()
    {
        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyEmptyCommand().Execute();
            new RegisterIoCDependencyMacroCommand().Execute();
            new RegisterIoCDependencySendCommand().Execute();
            new RegisterIoCDependencyCommandInjectableCommand().Execute();
            new RegisterIoCDependencyActionsStart().Execute();
            new RegisterIoCDependencyActionsStop().Execute();

            var injectable = Ioc.Resolve<ICommand>("Commands.CommandInjectable");
            Assert.NotNull(injectable);

            var receiver = new Mock<ICommandReceiver>();
            Ioc.Resolve<ICommand>("IoC.Register", "Commands.SmokeBody",
                (object[] _) => new EmptyCommand()).Execute();

            var startOrder = new Dictionary<string, object>
            {
                ["target"] = new object(),
                ["command"] = "Commands.SmokeBody",
                ["receiver"] = receiver.Object,
            };
            Assert.NotNull(Ioc.Resolve<ICommand>("Actions.Start", startOrder));

            var stopOrder = new Dictionary<string, object>
            {
                ["Injectable"] = injectable,
            };
            Assert.NotNull(Ioc.Resolve<ICommand>("Actions.Stop", stopOrder));
        }
    }
}
