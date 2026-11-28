namespace Game.Models;

public sealed class Vector
{
    public int[] Coordinates { get; }

    public int Dimension => Coordinates.Length;

    public Vector(params int[] coordinates)
    {
        if (coordinates is null || coordinates.Length == 0)
            throw new ArgumentException("Vector must have at least one coordinate.", nameof(coordinates));

        Coordinates = (int[])coordinates.Clone();
    }

    public Vector Add(Vector other)
    {
        ArgumentNullException.ThrowIfNull(other);

        if (Dimension != other.Dimension)
            throw new ArgumentException(
                $"Cannot add vectors of different dimensions: {Dimension} != {other.Dimension}.");

        var result = new int[Dimension];
        for (var i = 0; i < Dimension; i++)
            result[i] = Coordinates[i] + other.Coordinates[i];

        return new Vector(result);
    }

    public static Vector operator +(Vector left, Vector right) => left.Add(right);

    public override bool Equals(object? obj)
    {
        if (ReferenceEquals(this, obj))
            return true;

        return obj is Vector other && Coordinates.SequenceEqual(other.Coordinates);
    }

    public static bool operator ==(Vector? left, Vector? right)
    {
        if (left is null)
            return right is null;
        return left.Equals(right);
    }

    public static bool operator !=(Vector? left, Vector? right) => !(left == right);

    public override int GetHashCode()
    {
        unchecked
        {
            return Coordinates.Aggregate(17, (hash, coord) => hash * 23 + coord.GetHashCode());
        }
    }
}
