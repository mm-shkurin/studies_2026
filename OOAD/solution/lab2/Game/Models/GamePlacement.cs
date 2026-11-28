namespace Game.Models;

public sealed class GamePlacement
{
    public required string GameId { get; init; }

    public required GameInstance Game { get; init; }

    public required int WorkerIndex { get; set; }

    public required SchedulerState Scheduler { get; init; }
}
