using System.Collections.Concurrent;

namespace Game.Models;

/// <summary>
/// Реестр игр: одна сессия → один WorkerIndex (без dual-home).
/// </summary>
public sealed class GameCatalog
{
    private readonly ConcurrentDictionary<string, GamePlacement> _games = new(StringComparer.Ordinal);

    public int Count => _games.Count;

    public IReadOnlyCollection<GamePlacement> All => _games.Values.ToArray();

    public void Add(GamePlacement placement)
    {
        ArgumentNullException.ThrowIfNull(placement);
        ArgumentException.ThrowIfNullOrEmpty(placement.GameId);

        _ = _games.TryAdd(placement.GameId, placement)
            ? true
            : throw new InvalidOperationException($"Game '{placement.GameId}' already exists.");
    }

    public bool TryGet(string gameId, out GamePlacement? placement) =>
        _games.TryGetValue(gameId, out placement);

    public GamePlacement GetRequired(string gameId) =>
        TryGet(gameId, out var placement)
            ? placement!
            : throw new KeyNotFoundException($"Game '{gameId}' not found.");

    public void Remove(string gameId) => _games.TryRemove(gameId, out _);

    public void Clear() => _games.Clear();
}
