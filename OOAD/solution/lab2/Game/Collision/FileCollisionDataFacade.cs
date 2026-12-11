using Game.Interfaces;

namespace Game.Collision;

/// <summary>
/// Facade чтения CollisionData/*.txt с диска (CODE_STYLE: внешняя зависимость ФС).
/// Формат строки: x y dx dy (техдолг до канона brndmgd/препода).
/// Файл пары: для одинаковых типов — {type}.txt; для разных — lexicographic {a}_{b}.txt,
/// с запасным чтением первого типа, если парного файла нет.
/// </summary>
public sealed class FileCollisionDataFacade(string dataDirectory) : ICollisionDataSource
{
    public IReadOnlyList<(int X, int Y, int Dx, int Dy)> LoadSituations(string typeA, string typeB)
    {
        ArgumentException.ThrowIfNullOrEmpty(typeA);
        ArgumentException.ThrowIfNullOrEmpty(typeB);

        var path = ResolvePath(typeA, typeB);
        return File.ReadAllLines(path)
            .Select(static line => line.Trim())
            .Where(static line => line.Length > 0 && !line.StartsWith("#", StringComparison.Ordinal))
            .Select(ParseLine)
            .ToList();
    }

    private string ResolvePath(string typeA, string typeB)
    {
        var ordered = string.CompareOrdinal(typeA, typeB) <= 0
            ? (typeA, typeB)
            : (typeB, typeA);

        var same = Path.Combine(dataDirectory, ordered.Item1 + ".txt");
        var pair = Path.Combine(dataDirectory, ordered.Item1 + "_" + ordered.Item2 + ".txt");

        return new[] { pair, same }
            .First(File.Exists);
    }

    private static (int X, int Y, int Dx, int Dy) ParseLine(string line)
    {
        var parts = line.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
        ArgumentOutOfRangeException.ThrowIfNotEqual(parts.Length, 4);
        return (int.Parse(parts[0]), int.Parse(parts[1]), int.Parse(parts[2]), int.Parse(parts[3]));
    }
}
