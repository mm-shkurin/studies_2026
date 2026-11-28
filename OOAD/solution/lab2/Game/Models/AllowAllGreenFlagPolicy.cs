using App;
using Game.Interfaces;

namespace Game.Models;

public sealed class AllowAllGreenFlagPolicy : IGreenFlagPolicy
{
    public bool Allows(ICommand command) => true;
}
