using App;
using Game.Interfaces;

namespace Game.Commands;

/// <summary>
/// Долгая операция: Execute тела + Send себя на receiver (петля).
/// Macro/Send — через IoC (CODE_STYLE), не new.
/// </summary>
public sealed class StartCommand(ICommand longOperation, ICommandReceiver receiver) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(longOperation);
        ArgumentNullException.ThrowIfNull(receiver);

        var sendSelf = Ioc.Resolve<ICommand>("Commands.Send", this, receiver);
        var children = new ICommand[] { longOperation, sendSelf };
        Ioc.Resolve<ICommand>("Commands.Macro", new object[] { children }).Execute();
    }
}
