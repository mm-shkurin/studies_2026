using System.Text.Json;
using Game.Models;

namespace Game.Infrastructure;

/// <summary>
/// Facade над System.Text.Json: модели/опции не импортируют сериализатор напрямую (CODE_STYLE / луковица).
/// </summary>
public static class JsonSerializationFacade
{
    private static readonly JsonSerializerOptions CaseInsensitive = new()
    {
        PropertyNameCaseInsensitive = true
    };

    private static readonly JsonSerializerOptions CamelCaseWrite = new()
    {
        PropertyNamingPolicy = JsonNamingPolicy.CamelCase
    };

    public static GameSpec DeserializeGameSpec(string json)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(json);

        var spec = JsonSerializer.Deserialize<GameSpec>(json, CaseInsensitive);
        ArgumentNullException.ThrowIfNull(spec);
        ArgumentException.ThrowIfNullOrEmpty(spec.GameId);
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(spec.Quantum);
        return spec;
    }

    public static string SerializeGameSpec(GameSpec spec)
    {
        ArgumentNullException.ThrowIfNull(spec);
        return JsonSerializer.Serialize(spec);
    }

    public static GameSnapshot DeserializeGameSnapshot(string json)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(json);
        var snap = JsonSerializer.Deserialize<GameSnapshot>(json, CaseInsensitive);
        ArgumentNullException.ThrowIfNull(snap);
        return snap;
    }

    public static string SerializeGameSnapshot(GameSnapshot snapshot)
    {
        ArgumentNullException.ThrowIfNull(snapshot);
        return JsonSerializer.Serialize(snapshot);
    }

    public static WorkerOptions DeserializeWorkerOptions(string json)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(json);

        var options = JsonSerializer.Deserialize<WorkerOptions>(json, CaseInsensitive);
        ArgumentNullException.ThrowIfNull(options);
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(options.WorkerCount);
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(options.QueueCapacity);
        return options;
    }

    public static string SerializeWorkerOptions(WorkerOptions options)
    {
        ArgumentNullException.ThrowIfNull(options);
        return JsonSerializer.Serialize(options);
    }

    public static LoginRequest DeserializeLoginRequest(string json)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(json);
        var request = JsonSerializer.Deserialize<LoginRequest>(json, CaseInsensitive);
        ArgumentNullException.ThrowIfNull(request);
        ArgumentException.ThrowIfNullOrEmpty(request.UserId);
        ArgumentException.ThrowIfNullOrEmpty(request.Secret);
        return request;
    }

    public static async Task<LoginRequest> DeserializeLoginRequestAsync(Stream body)
    {
        ArgumentNullException.ThrowIfNull(body);
        var request = await JsonSerializer.DeserializeAsync<LoginRequest>(body, CaseInsensitive);
        ArgumentNullException.ThrowIfNull(request);
        ArgumentException.ThrowIfNullOrEmpty(request.UserId);
        ArgumentException.ThrowIfNullOrEmpty(request.Secret);
        return request;
    }

    public static string SerializeLoginTokenResponse(LoginTokenResponse response)
    {
        ArgumentNullException.ThrowIfNull(response);
        ArgumentException.ThrowIfNullOrEmpty(response.Token);
        return JsonSerializer.Serialize(response, CamelCaseWrite);
    }
}
