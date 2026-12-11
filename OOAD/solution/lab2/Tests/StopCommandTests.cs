using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.IoC;
using Moq;

namespace Tests;

public class StopCommandTests
{
    public StopCommandTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void Execute_InjectsEmpty_ThenDomainBodyNotRun()
    {
        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyEmptyCommand().Execute();

            var domain = new Mock<ICommand>();
            var injectable = new CommandInjectableCommand();
            injectable.Inject(domain.Object);

            new StopCommand(injectable).Execute();

            injectable.Execute();
            domain.Verify(c => c.Execute(), Times.Never);
        }
    }
}
