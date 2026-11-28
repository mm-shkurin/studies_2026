using System.Buffers.Binary;
using System.Security.Cryptography;
using System.Text;

namespace Game.Infrastructure;

/// <summary>
/// Consistent hashing: ключ (game-id) → стабильный индекс Worker.
/// Кольцо с виртуальными нодами. В материалах алгоритма нет — источник: классическое hash ring.
/// </summary>
public sealed class ConsistentHashRing
{
    private readonly SortedDictionary<uint, int> _ring = new();

    public ConsistentHashRing(int workerCount, int virtualNodesPerWorker = 64)
    {
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(workerCount);
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(virtualNodesPerWorker);

        WorkerCount = workerCount;
        Enumerable.Range(0, workerCount)
            .SelectMany(worker => Enumerable.Range(0, virtualNodesPerWorker)
                .Select(vnode => (Hash: Hash($"worker-{worker}-vnode-{vnode}"), Worker: worker)))
            .ToList()
            .ForEach(node => _ring[node.Hash] = node.Worker);
    }

    public int WorkerCount { get; }

    public int GetWorkerIndex(string key)
    {
        ArgumentException.ThrowIfNullOrEmpty(key);
        var hash = Hash(key);
        return _ring
            .SkipWhile(kv => kv.Key < hash)
            .Concat(_ring)
            .First()
            .Value;
    }

    private static uint Hash(string value)
    {
        var bytes = SHA256.HashData(Encoding.UTF8.GetBytes(value));
        return BinaryPrimitives.ReadUInt32BigEndian(bytes);
    }
}
