using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.IoC;

namespace Tests;

public class CommandInjectableIoCTests
{
    public CommandInjectableIoCTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void Register_ThenResolve_CommandsCommandInjectable()
    {
        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyCommandInjectableCommand().Execute();

            var a = Ioc.Resolve<ICommand>("Commands.CommandInjectable");
            var b = Ioc.Resolve<ICommand>("Commands.CommandInjectable");

            Assert.IsType<CommandInjectableCommand>(a);
            Assert.IsType<CommandInjectableCommand>(b);
            Assert.NotSame(a, b);
        }
    }
}
