using Game.Models;

namespace Tests;

public class VectorTests
{
    [Fact]
    public void Add_SameDimension_ReturnsSum()
    {
        var a = new Vector(1, -1, 2);
        var b = new Vector(-1, 1, -2);

        Assert.Equal(new Vector(0, 0, 0), a + b);
    }

    [Fact]
    public void Add_DifferentDimensions_LeftLonger_Throws()
    {
        Assert.ThrowsAny<ArgumentException>(() => new Vector(1, 2, 3) + new Vector(1, 2));
    }

    [Fact]
    public void Add_DifferentDimensions_RightLonger_Throws()
    {
        Assert.ThrowsAny<ArgumentException>(() => new Vector(1, 2) + new Vector(1, 2, 3));
    }

    [Fact]
    public void Equals_SameCoordinates_DifferentInstances_AreEqual()
    {
        var a = new Vector(1, 2);
        var b = new Vector(1, 2);

        Assert.True(a.Equals(b));
        Assert.True(a == b);
    }

    [Fact]
    public void Equals_DifferentCoordinates_AreNotEqual()
    {
        var a = new Vector(1, 2);
        var b = new Vector(2, 1);

        Assert.False(a.Equals(b));
        Assert.True(a != b);
    }

    [Fact]
    public void GetHashCode_SameCoordinates_Equal()
    {
        Assert.Equal(new Vector(1, 2).GetHashCode(), new Vector(1, 2).GetHashCode());
    }
}
