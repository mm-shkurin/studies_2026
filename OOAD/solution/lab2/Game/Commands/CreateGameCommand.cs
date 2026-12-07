using App;
using Game.Infrastructure;
using Game.Models;

namespace Game.Commands;

/// <summary>
/// Инфра: JSON → GameInstance(scope+queue) → consistent hash → регистрация на Worker (не StartCommand).
/// Empty/Game/Scheduler приходят из IoC-стратегии Register (не <c>new</c> в Execute).
/// </summary>
public sealed class CreateGameCommand(
    string json,
    GameServer server,
    ICommand emptyMarker,
    Func<string, GameInstance> gameFactory,
    Func<int, SchedulerState> schedulerFactory) : ICommand
{
    public void Execute()
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(json);
        ArgumentNullException.ThrowIfNull(server);
        ArgumentNullException.ThrowIfNull(emptyMarker);
        ArgumentNullException.ThrowIfNull(gameFactory);
        ArgumentNullException.ThrowIfNull(schedulerFactory);

        var spec = JsonSerializationFacade.DeserializeGameSpec(json);
        var workerIndex = server.ResolveWorkerIndex(spec.GameId);
        var game = gameFactory(spec.GameId);
        var scheduler = schedulerFactory(spec.Quantum);

        server.Catalog.Add(new GamePlacement
        {
            GameId = spec.GameId,
            Game = game,
            WorkerIndex = workerIndex,
            Scheduler = scheduler
        });

        ArgumentOutOfRangeException.ThrowIfEqual(
            server.Pool.TrySend(workerIndex, emptyMarker),
            false);
    }
}
