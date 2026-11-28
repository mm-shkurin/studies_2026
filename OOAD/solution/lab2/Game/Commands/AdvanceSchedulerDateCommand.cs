using App;
using Game.Models;

namespace Game.Commands;

public sealed class AdvanceSchedulerDateCommand(SchedulerState state) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(state);
        state.CurrentDate++;
    }
}
