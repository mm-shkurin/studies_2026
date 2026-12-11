using Game.Interfaces;

namespace Game.Collision;

/// <summary>
/// Lookup по 4 числам (относительные x,y,Δx,Δy) через trie словарей (id 17).
/// Межтиковое пересечение = запись в таблице ситуаций.
/// </summary>
public sealed class PrecomputedCollisionChecker(ICollisionDataSource dataSource) : ICollisionChecker
{
    private readonly Dictionary<string, SituationTrie> _tries = new(StringComparer.Ordinal);

    public bool Collides(ICollidable left, ICollidable right)
    {
        ArgumentNullException.ThrowIfNull(left);
        ArgumentNullException.ThrowIfNull(right);

        var relativeLocation = right.Location.Subtract(left.Location);
        var relativeVelocity = right.Velocity.Subtract(left.Velocity);
        var key = PairKey(left.CollisionType, right.CollisionType);
        var trie = _tries.TryGetValue(key, out var cached)
            ? cached
            : _tries[key] = BuildTrie(left.CollisionType, right.CollisionType);

        return trie.Contains(
            relativeLocation.Coordinates[0],
            relativeLocation.Coordinates[1],
            relativeVelocity.Coordinates[0],
            relativeVelocity.Coordinates[1]);
    }

    private SituationTrie BuildTrie(string typeA, string typeB)
    {
        var trie = new SituationTrie();
        dataSource.LoadSituations(typeA, typeB)
            .ToList()
            .ForEach(s => trie.Add(s.X, s.Y, s.Dx, s.Dy));
        return trie;
    }

    private static string PairKey(string a, string b)
    {
        var ordered = string.CompareOrdinal(a, b) <= 0 ? (a, b) : (b, a);
        return ordered.Item1 + "|" + ordered.Item2;
    }

    private sealed class SituationTrie
    {
        private readonly Dictionary<int, Dictionary<int, Dictionary<int, HashSet<int>>>> _root = new();

        public void Add(int x, int y, int dx, int dy)
        {
            if (!_root.TryGetValue(x, out var yLevel))
            {
                yLevel = new Dictionary<int, Dictionary<int, HashSet<int>>>();
                _root[x] = yLevel;
            }

            if (!yLevel.TryGetValue(y, out var dxLevel))
            {
                dxLevel = new Dictionary<int, HashSet<int>>();
                yLevel[y] = dxLevel;
            }

            if (!dxLevel.TryGetValue(dx, out var dySet))
            {
                dySet = [];
                dxLevel[dx] = dySet;
            }

            dySet.Add(dy);
        }

        public bool Contains(int x, int y, int dx, int dy)
            => _root.TryGetValue(x, out var yLevel)
               && yLevel.TryGetValue(y, out var dxLevel)
               && dxLevel.TryGetValue(dx, out var dySet)
               && dySet.Contains(dy);
    }
}
