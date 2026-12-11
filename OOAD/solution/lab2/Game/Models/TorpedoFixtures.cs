namespace Game.Models;

/// <summary>
/// Временные числа из фикстур brndmgd (техдолг карты ЛР 3) — не канон преподавателя.
/// </summary>
public static class TorpedoFixtures
{
    public static Vector DefaultInitialVelocity { get; } = new(6, 7);

    /// <summary>Расход ammo за выстрел (ориентир peer/brndmgd; техдолг).</summary>
    public static int AmmoCost { get; } = 1;
}
