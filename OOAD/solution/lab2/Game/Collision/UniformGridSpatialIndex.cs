using Game.Interfaces;
using Game.Models;

namespace Game.Collision;

/// <summary>
/// Две смещённые сетки против проскакивания (Speakr id 14).
/// </summary>
public sealed class UniformGridSpatialIndex(int cellSize, Vector secondGridOffset) : ISpatialIndex
{
    private readonly Dictionary<(int Qx, int Qy), List<ICollidable>> _gridA = new();
    private readonly Dictionary<(int Qx, int Qy), List<ICollidable>> _gridB = new();

    public void Clear()
    {
        _gridA.Clear();
        _gridB.Clear();
    }

    public void Insert(ICollidable collidable)
    {
        ArgumentNullException.ThrowIfNull(collidable);
        InsertInto(_gridA, Cell(collidable.Location, new Vector(0, 0)), collidable);
        InsertInto(_gridB, Cell(collidable.Location, secondGridOffset), collidable);
    }

    public IReadOnlyList<(ICollidable Left, ICollidable Right)> CandidatePairs()
    {
        var seen = new HashSet<string>(StringComparer.Ordinal);
        return _gridA.Values
            .Concat(_gridB.Values)
            .SelectMany(SameCellPairs)
            .Where(pair => seen.Add(PairKey(pair.Left.Id, pair.Right.Id)))
            .ToList();
    }

    private static IEnumerable<(ICollidable Left, ICollidable Right)> SameCellPairs(
        List<ICollidable> cell)
    {
        return cell
            .SelectMany((left, i) => cell.Skip(i + 1).Select(right => (Left: left, Right: right)));
    }

    private (int Qx, int Qy) Cell(Vector location, Vector offset)
    {
        var shifted = location.Add(offset);
        return (FloorDiv(shifted.Coordinates[0], cellSize), FloorDiv(shifted.Coordinates[1], cellSize));
    }

    private static void InsertInto(
        Dictionary<(int Qx, int Qy), List<ICollidable>> grid,
        (int Qx, int Qy) cell,
        ICollidable collidable)
    {
        if (!grid.TryGetValue(cell, out var list))
        {
            list = [];
            grid[cell] = list;
        }

        list.Add(collidable);
    }

    private static int FloorDiv(int value, int divisor)
    {
        var q = value / divisor;
        var r = value % divisor;
        return r < 0 ? q - 1 : q;
    }

    private static string PairKey(string a, string b)
    {
        var ordered = string.CompareOrdinal(a, b) <= 0 ? (a, b) : (b, a);
        return ordered.Item1 + "|" + ordered.Item2;
    }
}
