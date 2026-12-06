using App;
using Game.Interfaces;

namespace Game.Commands;

/// <summary>
/// Остановка долгой операции: Inject(Empty) в injectable.
/// Не путать с SoftStop/HardStop пула.
/// </summary>
public sealed class StopCommand(ICommandInjectable injectable) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(injectable);
        var empty = Ioc.Resolve<ICommand>("Commands.Empty");
        injectable.Inject(empty);
    }
}
