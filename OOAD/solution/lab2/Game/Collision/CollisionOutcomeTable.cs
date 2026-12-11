using Game.Interfaces;

namespace Game.Collision;

/// <summary>
/// Таблица исходов по парам CollisionType (данные, не if в Move).
/// Правило: при столкновении — список id к Remove.
/// </summary>
public sealed class CollisionOutcomeTable : ICollisionOutcomeRules
{
    private readonly Dictionary<string, Func<ICollidable, ICollidable, IReadOnlyList<string>>> _rules =
        new(StringComparer.Ordinal);

    public void SetDestroyBoth(string typeA, string typeB)
    {
        _rules[PairKey(typeA, typeB)] = static (left, right) => [left.Id, right.Id];
    }

    public void SetDestroyLeft(string typeA, string typeB)
    {
        _rules[PairKey(typeA, typeB)] = static (left, _) => [left.Id];
    }

    public void SetDestroyRight(string typeA, string typeB)
    {
        _rules[PairKey(typeA, typeB)] = static (_, right) => [right.Id];
    }

    public IReadOnlyList<string> ObjectsToDestroy(ICollidable left, ICollidable right)
    {
        ArgumentNullException.ThrowIfNull(left);
        ArgumentNullException.ThrowIfNull(right);

        return _rules.TryGetValue(PairKey(left.CollisionType, right.CollisionType), out var rule)
            ? Align(rule, left, right)
            : [];
    }

    private static IReadOnlyList<string> Align(
        Func<ICollidable, ICollidable, IReadOnlyList<string>> rule,
        ICollidable left,
        ICollidable right)
    {
        var keyLeftFirst = string.CompareOrdinal(left.CollisionType, right.CollisionType) <= 0;
        return keyLeftFirst ? rule(left, right) : rule(right, left);
    }

    private static string PairKey(string a, string b)
    {
        var ordered = string.CompareOrdinal(a, b) <= 0 ? (a, b) : (b, a);
        return ordered.Item1 + "|" + ordered.Item2;
    }
}
