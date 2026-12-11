namespace Game.Interfaces;

/// <summary>Индекс кандидатов столкновений (две смещённые сетки — id 14).</summary>
public interface ISpatialIndex
{
    void Clear();

    void Insert(ICollidable collidable);

    IReadOnlyList<(ICollidable Left, ICollidable Right)> CandidatePairs();
}
