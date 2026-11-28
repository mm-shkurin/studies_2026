using App;
using Game.Commands;
using Game.Interfaces;
using Game.Models;
using Moq;

namespace Tests;

public class BeginGameQuantumTests
{
    [Fact]
    public void Quantum_ExecutesQueuedCommands_AndFinishesEachExecute()
    {
        using var game = new GameInstance("g");
        var state = new SchedulerState { Quantum = 10 };
        var cmd1 = new Mock<ICommand>();
        var cmd2 = new Mock<ICommand>();
        game.Receive(cmd1.Object);
        game.Receive(cmd2.Object);

        new BeginGameQuantumCommand(game, state, new AllowAllGreenFlagPolicy()).Execute();

        cmd1.Verify(c => c.Execute(), Times.Once);
        cmd2.Verify(c => c.Execute(), Times.Once);
        Assert.Equal(0, game.PendingCount);
        Assert.Equal(2, state.CurrentDate); // StartDate=0, два тика Advance
    }

    [Fact]
    public void Quantum_Exhausted_DoesNotStartRemainingCommands()
    {
        using var game = new GameInstance("g");
        var state = new SchedulerState { Quantum = 1 };
        var cmd1 = new Mock<ICommand>();
        var cmd2 = new Mock<ICommand>();
        game.Receive(cmd1.Object);
        game.Receive(cmd2.Object);

        new BeginGameQuantumCommand(game, state, new AllowAllGreenFlagPolicy()).Execute();

        cmd1.Verify(c => c.Execute(), Times.Once);
        cmd2.Verify(c => c.Execute(), Times.Never);
        Assert.Equal(1, game.PendingCount);
    }

    [Fact]
    public void Quantum_LongExecute_IsNotInterrupted_ThenStopsStartingNew()
    {
        using var game = new GameInstance("g");
        var state = new SchedulerState { Quantum = 1 };
        var started = 0;
        var finished = 0;
        var longCmd = new CountingCommand(() => { started++; System.Threading.Thread.Sleep(20); finished++; });
        var nextCmd = new Mock<ICommand>();
        game.Receive(longCmd);
        game.Receive(nextCmd.Object);

        new BeginGameQuantumCommand(game, state, new AllowAllGreenFlagPolicy()).Execute();

        Assert.Equal(1, started);
        Assert.Equal(1, finished);
        nextCmd.Verify(c => c.Execute(), Times.Never);
    }

    [Fact]
    public void GreenFlag_RedNext_LeavesCommandInQueue_DoesNotStart()
    {
        using var game = new GameInstance("g");
        var state = new SchedulerState { Quantum = 10 };
        var allowed = new Mock<ICommand>();
        var blocked = new Mock<ICommand>();
        game.Receive(allowed.Object);
        game.Receive(blocked.Object);

        var policy = new PredicateGreenFlagPolicy(c => ReferenceEquals(c, allowed.Object));

        new BeginGameQuantumCommand(game, state, policy).Execute();

        allowed.Verify(c => c.Execute(), Times.Once);
        blocked.Verify(c => c.Execute(), Times.Never);
        Assert.Equal(1, game.PendingCount);
    }

    [Fact]
    public void Quantum_WhenCommandThrows_InvokesHandler_AndContinues()
    {
        using var game = new GameInstance("g");
        var state = new SchedulerState { Quantum = 10 };
        var handler = new Mock<IExceptionHandler>();
        var failing = new Mock<ICommand>();
        failing.Setup(c => c.Execute()).Throws<InvalidOperationException>();
        var ok = new Mock<ICommand>();
        game.Receive(failing.Object);
        game.Receive(ok.Object);

        new BeginGameQuantumCommand(game, state, new AllowAllGreenFlagPolicy(), handler.Object).Execute();

        failing.Verify(c => c.Execute(), Times.Once);
        ok.Verify(c => c.Execute(), Times.Once);
        handler.Verify(h => h.Handle(failing.Object, It.IsAny<Exception>()), Times.Once);
    }

    private sealed class CountingCommand(Action body) : ICommand
    {
        public void Execute() => body();
    }
}
