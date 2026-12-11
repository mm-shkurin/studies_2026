using App;
using Game.Commands;
using Game.Models;
using Moq;

namespace Tests;

public class GameSchedulerTests
{
    [Fact]
    public void PreferNext_RoundRobin_AmongGamesWithWork()
    {
        using var a = new GameInstance("a");
        using var b = new GameInstance("b");
        a.Receive(new Mock<ICommand>().Object);
        b.Receive(new Mock<ICommand>().Object);
        b.Receive(new Mock<ICommand>().Object);

        var scheduler = new GameScheduler();
        scheduler.Add(a);
        scheduler.Add(b);

        var first = scheduler.PreferNext();
        var second = scheduler.PreferNext();

        Assert.Same(a, first);
        Assert.Same(b, second);
    }

    [Fact]
    public void PreferNext_SkipsEmptyGames()
    {
        using var empty = new GameInstance("empty");
        using var busy = new GameInstance("busy");
        busy.Receive(new Mock<ICommand>().Object);

        var scheduler = new GameScheduler();
        scheduler.Add(empty);
        scheduler.Add(busy);

        Assert.Same(busy, scheduler.PreferNext());
    }

    [Fact]
    public void PreferNext_NoWork_ReturnsNull()
    {
        using var empty = new GameInstance("empty");
        var scheduler = new GameScheduler();
        scheduler.Add(empty);

        Assert.Null(scheduler.PreferNext());
    }

    [Fact]
    public void CreateQuantumForPreferred_RunsPreferredGame()
    {
        using var game = new GameInstance("g1");
        var cmd = new Mock<ICommand>();
        game.Receive(cmd.Object);

        var scheduler = new GameScheduler();
        scheduler.Add(game);

        var state = new SchedulerState { Quantum = 5 };
        scheduler.CreateQuantumForPreferred(state, new AllowAllGreenFlagPolicy()).Execute();

        cmd.Verify(c => c.Execute(), Times.Once);
    }

    [Fact]
    public void CreateQuantumForPreferred_NoWork_IsEmptyCommand()
    {
        var scheduler = new GameScheduler();
        var state = new SchedulerState();
        var quantum = scheduler.CreateQuantumForPreferred(state, new AllowAllGreenFlagPolicy());
        Assert.IsType<EmptyCommand>(quantum);
        quantum.Execute();
    }
}
