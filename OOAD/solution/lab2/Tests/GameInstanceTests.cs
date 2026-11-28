using App;
using Game.Models;
using Moq;

namespace Tests;

public class GameInstanceTests
{
    [Fact]
    public void Queue_IsNonConcurrentQueueType()
    {
        using var game = new GameInstance("g");
        Assert.Equal(typeof(Queue<ICommand>), game.QueueType);
    }

    [Fact]
    public void Receive_ThenTryTake_OneWriterOneReaderContract()
    {
        using var game = new GameInstance("g");
        var cmd = new Mock<ICommand>();

        game.Receive(cmd.Object);

        Assert.Equal(1, game.PendingCount);
        Assert.True(game.TryTake(out var taken));
        Assert.Same(cmd.Object, taken);
        Assert.Equal(0, game.PendingCount);
    }

    [Fact]
    public void TryTake_Empty_ReturnsFalse()
    {
        using var game = new GameInstance("g");
        Assert.False(game.TryTake(out var cmd));
        Assert.Null(cmd);
    }

    [Fact]
    public void HasOwnScope()
    {
        using var game = new GameInstance("g");
        Assert.NotNull(game.Scope);
    }
}
