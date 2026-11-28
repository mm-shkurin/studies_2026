using System.Text.Json;

namespace Game.Infrastructure;

public sealed class WorkerOptions
{
    public int WorkerCount { get; init; }

    public int QueueCapacity { get; init; }

    public static WorkerOptions FromJson(string json)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(json);

        var options = JsonSerializer.Deserialize<WorkerOptions>(json, new JsonSerializerOptions
        {
            PropertyNameCaseInsensitive = true
        });

        if (options is null)
            throw new ArgumentException("Invalid WorkerOptions JSON.", nameof(json));

        if (options.WorkerCount <= 0)
            throw new ArgumentOutOfRangeException(nameof(options.WorkerCount));

        if (options.QueueCapacity <= 0)
            throw new ArgumentOutOfRangeException(nameof(options.QueueCapacity));

        return options;
    }
}
