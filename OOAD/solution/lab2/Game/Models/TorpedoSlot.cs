using Game.Interfaces;

namespace Game.Models;

/// <summary>Слот результата Create в Shoot Macro (связь Create → Start без if).</summary>
public sealed class TorpedoSlot
{
    public IGameObject? Value { get; set; }
}
