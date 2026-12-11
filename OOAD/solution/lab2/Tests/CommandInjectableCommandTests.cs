using App;
using Game.Commands;
using Moq;

namespace Tests;

public class CommandInjectableCommandTests
{
    [Fact]
    public void Execute_BeforeInject_Throws()
    {
        var injectable = new CommandInjectableCommand();
        Assert.Throws<InvalidOperationException>(() => injectable.Execute());
    }

    [Fact]
    public void Execute_AfterInject_RunsInner()
    {
        var inner = new Mock<ICommand>();
        var injectable = new CommandInjectableCommand();
        injectable.Inject(inner.Object);
        injectable.Execute();
        inner.Verify(c => c.Execute(), Times.Once);
    }

    [Fact]
    public void Inject_Null_Throws()
    {
        var injectable = new CommandInjectableCommand();
        Assert.Throws<ArgumentNullException>(() => injectable.Inject(null!));
    }
}
