using App;
using Game.Infrastructure;
using Game.Models;

namespace Game.Commands;

/// <summary>
/// Инфра: JSON → GameInstance(scope+queue) → consistent hash → регистрация на Worker (не StartCommand).
/// </summary>
public sealed class CreateGameCommand(string json, GameServer server) : ICommand
{
    public void Execute()
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(json);
        ArgumentNullException.ThrowIfNull(server);

        var spec = GameSpec.FromJson(json);
        var workerIndex = server.ResolveWorkerIndex(spec.GameId);
        var game = new GameInstance(spec.GameId);
        var scheduler = new SchedulerState { Quantum = spec.Quantum };

        server.Catalog.Add(new GamePlacement
        {
            GameId = spec.GameId,
            Game = game,
            WorkerIndex = workerIndex,
            Scheduler = scheduler
        });

        // Постановка на Worker: Empty как маркер «игра создана» (без dual-home).
        _ = server.Pool.TrySend(workerIndex, new EmptyCommand())
            ? true
            : throw new InvalidOperationException(
                $"Cannot enqueue CreateGame marker on worker {workerIndex}.");
    }
}
