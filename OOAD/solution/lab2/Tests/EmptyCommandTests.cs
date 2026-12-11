using Game.Commands;

namespace Tests;

public class EmptyCommandTests
{
    [Fact]
    public void Execute_DoesNothing()
    {
        new EmptyCommand().Execute();
    }
}
