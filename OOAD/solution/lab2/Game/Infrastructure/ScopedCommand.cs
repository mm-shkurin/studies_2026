using App;

namespace Game.Infrastructure;

/// <summary>
/// Выполняет внутреннюю команду внутри Activate() области и восстанавливает предыдущий scope
/// даже после исключения (LR2_PR1).
/// </summary>
public sealed class ScopedCommand(GameScope scope, ICommand command) : ICommand
{
    public void Execute()
    {
        using (scope.Activate())
            command.Execute();
    }
}
