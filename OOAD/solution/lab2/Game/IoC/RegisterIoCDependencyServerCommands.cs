using App;
using Game.Infrastructure;

namespace Game.IoC;

/// <summary>
/// Регистрация инфра-команд сервера в активном scope (Empty/Macro/Migrate/Create/Soft/Hard).
/// <c>new</c> — только в стратегиях Register.
/// </summary>
public sealed class RegisterIoCDependencyServerCommands(GameServer server) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(server);

        new RegisterIoCDependencyEmptyCommand().Execute();
        new RegisterIoCDependencyMacroCommand().Execute();
        new RegisterIoCDependencyMigrateGame(server).Execute();
        new RegisterIoCDependencyCreateGame(server).Execute();
        new RegisterIoCDependencySoftStop(server).Execute();
        new RegisterIoCDependencyHardStop(server).Execute();
    }
}
