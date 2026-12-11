using App;
using App.Scopes;
using Game.Commands;
using Game.Models;

namespace Tests;

public class TorpedoMoveTests
{
    public TorpedoMoveTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void MoveCommand_Torpedo_UpdatesLocation()
    {
        var torpedo = new Torpedo("t1", new Vector(0, 0), new Vector(6, 7), new Angle(2));

        new MoveCommand(torpedo).Execute();

        Assert.Equal(new Vector(6, 7), torpedo.Location);
    }

    [Fact]
    public void MoveCommand_Torpedo_AddsVelocityToLocation()
    {
        var torpedo = new Torpedo("t1", new Vector(4, 3), new Vector(2, 4), new Angle(2));

        new MoveCommand(torpedo).Execute();

        Assert.Equal(new Vector(6, 7), torpedo.Location);
    }
}
