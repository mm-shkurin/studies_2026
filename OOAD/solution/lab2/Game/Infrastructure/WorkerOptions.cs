namespace Game.Infrastructure;

public sealed class WorkerOptions
{
    public int WorkerCount { get; init; }

    public int QueueCapacity { get; init; }

    public static WorkerOptions FromJson(string json) =>
        JsonSerializationFacade.DeserializeWorkerOptions(json);
}
