using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.IoC;
using Moq;

namespace Tests;

public class MacroIoCTests
{
    public MacroIoCTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void Register_ThenResolve_CommandsMacro_ExecutesChildren()
    {
        using var scope = new GameScope();
        using (scope.Activate())
        {
            var cmd1 = new Mock<ICommand>();
            var cmd2 = new Mock<ICommand>();
            var commands = new ICommand[] { cmd1.Object, cmd2.Object };

            new RegisterIoCDependencyMacroCommand().Execute();

            var macro = Ioc.Resolve<ICommand>("Commands.Macro", new object[] { commands });
            macro.Execute();

            Assert.IsType<MacroCommand>(macro);
            cmd1.Verify(c => c.Execute(), Times.Once);
            cmd2.Verify(c => c.Execute(), Times.Once);
        }
    }
}
