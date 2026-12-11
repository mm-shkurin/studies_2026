namespace Game.Interfaces;

/// <summary>
/// Исход «кто кого» при геометрическом столкновении — отдельно от CollisionData/trie (MED 11.12).
/// </summary>
public interface ICollisionOutcomeRules
{
    /// <summary>true — применять уничтожение к объекту с данным id.</summary>
    IReadOnlyList<string> ObjectsToDestroy(ICollidable left, ICollidable right);
}
