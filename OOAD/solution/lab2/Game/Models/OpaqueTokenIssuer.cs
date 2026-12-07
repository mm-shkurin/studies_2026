using Game.Interfaces;

namespace Game.Models;

public sealed class OpaqueTokenIssuer : ITokenIssuer
{
    public string Issue() => Guid.NewGuid().ToString("N");
}
