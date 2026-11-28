using Game.Infrastructure;

namespace Tests;

public class ConsistentHashRingTests
{
    [Fact]
    public void SameKey_StableWorkerIndex()
    {
        var ring = new ConsistentHashRing(4);
        var a = ring.GetWorkerIndex("game-42");
        var b = ring.GetWorkerIndex("game-42");
        Assert.Equal(a, b);
        Assert.InRange(a, 0, 3);
    }

    [Fact]
    public void DifferentKeys_CanMapToDifferentWorkers()
    {
        var ring = new ConsistentHashRing(8);
        var indexes = Enumerable.Range(0, 40)
            .Select(i => ring.GetWorkerIndex($"game-{i}"))
            .Distinct()
            .Count();

        Assert.True(indexes > 1);
    }
}
