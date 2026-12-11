using App;
using Game.Interfaces;

namespace Game.Models;

public sealed class AllowAllGreenFlagPolicy : IGreenFlagPolicy
{
    public bool Allows(ICommand command) => true;

    public ICommand WhenPeeked(ICommand next, ICommand whenAdmitted, ICommand whenDenied)
    {
        ArgumentNullException.ThrowIfNull(whenAdmitted);
        return whenAdmitted;
    }
}
