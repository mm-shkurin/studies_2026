namespace Game.Models;

public sealed class Vector
{
    public int[] Coordinates { get; }

    public int Dimension => Coordinates.Length;

    public Vector(params int[] coordinates)
    {
        ArgumentNullException.ThrowIfNull(coordinates);
        ArgumentOutOfRangeException.ThrowIfZero(coordinates.Length);

        Coordinates = (int[])coordinates.Clone();
    }

    public Vector Add(Vector other)
    {
        ArgumentNullException.ThrowIfNull(other);
        ArgumentOutOfRangeException.ThrowIfNotEqual(Dimension, other.Dimension);

        var sum = Coordinates
            .Zip(other.Coordinates, static (a, b) => a + b)
            .ToArray();

        return new Vector(sum);
    }

    public Vector Subtract(Vector other)
    {
        ArgumentNullException.ThrowIfNull(other);
        ArgumentOutOfRangeException.ThrowIfNotEqual(Dimension, other.Dimension);

        var diff = Coordinates
            .Zip(other.Coordinates, static (a, b) => a - b)
            .ToArray();

        return new Vector(diff);
    }

    public static Vector operator +(Vector left, Vector right) => left.Add(right);

    public static Vector operator -(Vector left, Vector right) => left.Subtract(right);

    public override bool Equals(object? obj) =>
        obj is Vector other && Coordinates.SequenceEqual(other.Coordinates);

    public static bool operator ==(Vector? left, Vector? right) => Equals(left, right);

    public static bool operator !=(Vector? left, Vector? right) => !Equals(left, right);

    public override int GetHashCode()
    {
        unchecked
        {
            return Coordinates.Aggregate(17, (hash, coord) => hash * 23 + coord.GetHashCode());
        }
    }
}
