using App;
using Game.Interfaces;
using Game.Models;

namespace Game.Commands;

/// <summary>Ставит движение ракеты через Actions.Start → Commands.Move (спека 07).</summary>
public sealed class StartTorpedoMoveCommand(TorpedoSlot slot, ICommandReceiver receiver) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(slot);
        ArgumentNullException.ThrowIfNull(receiver);
        ArgumentNullException.ThrowIfNull(slot.Value);

        IDictionary<string, object> order = new Dictionary<string, object>
        {
            ["target"] = slot.Value,
            ["command"] = "Commands.Move",
            ["receiver"] = receiver
        };

        Ioc.Resolve<ICommand>("Actions.Start", order).Execute();
    }
}
