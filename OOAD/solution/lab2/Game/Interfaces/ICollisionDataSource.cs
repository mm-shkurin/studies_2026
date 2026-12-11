namespace Game.Interfaces;

/// <summary>Источник ситуаций коллизии (4 числа); реализация — Facade над ФС.</summary>
public interface ICollisionDataSource
{
    /// <summary>Ситуации для пары типов (порядок типов нормализован внутри).</summary>
    IReadOnlyList<(int X, int Y, int Dx, int Dy)> LoadSituations(string typeA, string typeB);
}
