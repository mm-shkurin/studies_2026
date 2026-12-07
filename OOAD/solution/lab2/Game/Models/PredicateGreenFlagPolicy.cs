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

    public ICommand WhenPeeked(ICommand next, ICommand whenAdmitted, ICommand whenDenied)
    {
        ArgumentNullException.ThrowIfNull(next);
        ArgumentNullException.ThrowIfNull(whenAdmitted);
        ArgumentNullException.ThrowIfNull(whenDenied);

        // Ветвление — ответственность политики (стратегия), не кванта.
        return Allows(next) ? whenAdmitted : whenDenied;
    }
}
