using Game.Interfaces;

namespace Game.Models;

public sealed class IdGenerator : IIdGenerator
{
    public string GetId() => Guid.NewGuid().ToString("N");
}
