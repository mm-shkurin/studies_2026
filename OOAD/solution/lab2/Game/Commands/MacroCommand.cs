using App;

namespace Game.Commands;

/// <summary>
/// Последовательность команд (lab2/10). Обход — LINQ ForEach, без for/foreach в исходнике.
/// </summary>
public sealed class MacroCommand(ICommand[] commands) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(commands);
        commands.ToList().ForEach(c => c.Execute());
    }
}
