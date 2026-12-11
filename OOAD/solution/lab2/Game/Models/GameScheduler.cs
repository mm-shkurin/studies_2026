using App;
using Game.Commands;
using Game.Interfaces;

namespace Game.Models;

/// <summary>
/// Планировщик игр: выбирает, какой игре отдать квант (Praktika). Round-robin среди игр с работой.
/// </summary>
public sealed class GameScheduler
{
    private readonly List<GameInstance> _games = new();
    private int _cursor;

    public int GameCount => _games.Count;

    public void Add(GameInstance game)
    {
        ArgumentNullException.ThrowIfNull(game);
        _games.Add(game);
    }

    /// <summary>Предпочитает следующую игру с непустой очередью (round-robin от курсора).</summary>
    public GameInstance? PreferNext()
    {
        var chosen = Enumerable.Range(0, _games.Count)
            .Select(offset => _games[(_cursor + offset) % _games.Count])
            .FirstOrDefault(g => g.PendingCount > 0);

        new GameInstance?[] { chosen }
            .Where(g => g is not null)
            .Select(g => g!)
            .ToList()
            .ForEach(g => _cursor = (_games.IndexOf(g) + 1) % _games.Count);

        return chosen;
    }

    /// <summary>Квант для предпочтённой игры; если работы нет — <see cref="EmptyCommand"/>.</summary>
    public ICommand CreateQuantumForPreferred(
        SchedulerState state,
        IGreenFlagPolicy greenFlag,
        IExceptionHandler? errorHandler = null)
    {
        ArgumentNullException.ThrowIfNull(state);
        ArgumentNullException.ThrowIfNull(greenFlag);

        // Без ?: — LINQ DefaultIfEmpty (CODE_STYLE). new Empty/Begin — только здесь как фабрика планировщика.
        return new GameInstance?[] { PreferNext() }
            .Where(g => g is not null)
            .Select(g => (ICommand)new BeginGameQuantumCommand(g!, state, greenFlag, errorHandler))
            .DefaultIfEmpty(new EmptyCommand())
            .First();
    }
}
