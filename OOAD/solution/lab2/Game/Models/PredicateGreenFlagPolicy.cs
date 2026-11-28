using App;
using Game.Interfaces;

namespace Game.Models;

public sealed class PredicateGreenFlagPolicy(Func<ICommand, bool> predicate) : IGreenFlagPolicy
{
    public bool Allows(ICommand command)
    {
        ArgumentNullException.ThrowIfNull(command);
        return predicate(command);
    }
}
