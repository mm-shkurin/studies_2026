using Game.Models;

namespace Tests;

public class AngleTests
{
    [Fact]
    public void Add_WrapsAroundDenominator()
    {
        Assert.Equal(new Angle(4), new Angle(5) + new Angle(7));
    }

    [Fact]
    public void Ctor_Negative_Normalizes()
    {
        Assert.Equal(new Angle(3), new Angle(-5));
    }

    [Fact]
    public void Equals_CongruentNumerators_AreEqual()
    {
        Assert.True(new Angle(15).Equals(new Angle(23)));
        Assert.True(new Angle(15) == new Angle(23));
        Assert.Equal(new Angle(15).GetHashCode(), new Angle(23).GetHashCode());
    }

    [Fact]
    public void Equals_Different_AreNotEqual_DifferentHash()
    {
        Assert.False(new Angle(1).Equals(new Angle(2)));
        Assert.True(new Angle(1) != new Angle(2));
        Assert.NotEqual(new Angle(1).GetHashCode(), new Angle(2).GetHashCode());
    }

    [Fact]
    public void ImplicitDouble_CosSin_AngleZero()
    {
        Angle angle = new Angle(0);
        Assert.True(Math.Abs(Math.Cos(angle) - 1.0) < 1e-9);
        Assert.True(Math.Abs(Math.Sin(angle)) < 1e-9);
    }

    [Fact]
    public void Equals_ReferenceAndNonAngle()
    {
        var a = new Angle(1);
        Assert.True(a.Equals(a));
        Assert.False(a.Equals("not-angle"));
        Assert.False(a.Equals(null));
    }

    [Fact]
    public void EqualityOperators_WithNull()
    {
        Angle? a = new Angle(1);
        Angle? b = null;
        Angle? c = null;

        Assert.True(b == c);
        Assert.False(a == b);
        Assert.True(a != b);
        Assert.False(b != c);
    }
}
