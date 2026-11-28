using App;
using Game.Interfaces;

namespace Game.Commands;

/// <summary>
/// Прокси: передать команду получателю (Worker / актор). lab2/14; LR2_PR1 — ICommandReceiver.
/// </summary>
public sealed class SendCommand(ICommand command, ICommandReceiver receiver) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(command);
        ArgumentNullException.ThrowIfNull(receiver);
        receiver.Receive(command);
    }
}
