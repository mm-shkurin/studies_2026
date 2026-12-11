using App;
using Game.Models;

namespace Game.Commands;

public sealed class SetSchedulerStartDateCommand(SchedulerState state, int startDate) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(state);
        state.StartDate = startDate;
        state.CurrentDate = startDate;
    }
}
