namespace Game.Models;

/// <summary>
/// Параметры сеток / скоростей (id 14: ~2× max speed). Техдолг до канона преподавателя.
/// </summary>
public static class CollisionFixtures
{
    /// <summary>Макс. |компонента| скорости (TorpedoFixtures 6,7 → 7).</summary>
    public static int MaxSpeedComponent { get; } = 7;

    public static int CellSize { get; } = 2 * MaxSpeedComponent;

    /// <summary>Смещение второй сетки (пример пары 5,5; здесь половина ячейки).</summary>
    public static Vector SecondGridOffset { get; } = new(CellSize / 2, CellSize / 2);
}
