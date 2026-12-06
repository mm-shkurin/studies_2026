namespace Game.Models;

/// <summary>
/// Угол на плоскости как рациональное n/Denominator (issue 2.7).
/// </summary>
public sealed class Angle
{
    public static int Denominator { get; } = 8;

    private readonly int _numerator;

    public Angle(int numerator)
    {
        _numerator = Normalize(numerator);
    }

    public static Angle operator +(Angle left, Angle right)
    {
        ArgumentNullException.ThrowIfNull(left);
        ArgumentNullException.ThrowIfNull(right);
        return new Angle(left._numerator + right._numerator);
    }

    public static implicit operator double(Angle angle)
    {
        ArgumentNullException.ThrowIfNull(angle);
        return 2.0 * Math.PI * angle._numerator / Denominator;
    }

    public override bool Equals(object? obj)
    {
        if (ReferenceEquals(this, obj))
            return true;

        return obj is Angle other && _numerator == other._numerator;
    }

    public static bool operator ==(Angle? left, Angle? right)
    {
        if (left is null)
            return right is null;
        return left.Equals(right);
    }

    public static bool operator !=(Angle? left, Angle? right) => !(left == right);

    public override int GetHashCode() => _numerator.GetHashCode();

    private static int Normalize(int numerator)
    {
        var mod = numerator % Denominator;
        return mod < 0 ? mod + Denominator : mod;
    }
}
