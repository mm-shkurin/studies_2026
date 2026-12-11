using Game.Interfaces;

namespace Game.Collision;

/// <summary>Источник ситуаций для тестов без ФС.</summary>
public sealed class InMemoryCollisionDataSource : ICollisionDataSource
{
    private readonly Dictionary<string, List<(int X, int Y, int Dx, int Dy)>> _data =
        new(StringComparer.Ordinal);

    public void Add(string typeA, string typeB, int x, int y, int dx, int dy)
    {
        var key = PairKey(typeA, typeB);
        if (!_data.TryGetValue(key, out var list))
        {
            list = [];
            _data[key] = list;
        }

        list.Add((x, y, dx, dy));
    }

    public IReadOnlyList<(int X, int Y, int Dx, int Dy)> LoadSituations(string typeA, string typeB)
        => _data.TryGetValue(PairKey(typeA, typeB), out var list) ? list : [];

    private static string PairKey(string a, string b)
    {
        var ordered = string.CompareOrdinal(a, b) <= 0 ? (a, b) : (b, a);
        return ordered.Item1 + "|" + ordered.Item2;
    }
}
