using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.IoC;
using Game.Models;
using Moq;

namespace Tests;

public class GameQuantumIoCTests
{
    public GameQuantumIoCTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void Register_ThenResolve_CommandsGame_RunsQuantum()
    {
        using var game = new GameInstance("g");
        var state = new SchedulerState { Quantum = 10 };
        var cmd = new Mock<ICommand>();
        game.Receive(cmd.Object);

        using (game.Scope.Activate())
        {
            new RegisterIoCDependencyGameQuantum(game, state).Execute();
            Ioc.Resolve<ICommand>("Commands.Game").Execute();
        }

        cmd.Verify(c => c.Execute(), Times.Once);
    }

    [Fact]
    public void RegisterEmpty_ResolvesNullObject()
    {
        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyEmptyCommand().Execute();
            var empty = Ioc.Resolve<ICommand>("Commands.Empty");
            Assert.IsType<EmptyCommand>(empty);
            empty.Execute();
        }
    }
}
