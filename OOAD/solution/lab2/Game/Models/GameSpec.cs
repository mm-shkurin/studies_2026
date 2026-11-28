using System.Text.Json;

namespace Game.Models;

/// <summary>JSON-описание игры (Praktika: игра как JSON).</summary>
public sealed class GameSpec
{
    public string GameId { get; init; } = "";

    public int Quantum { get; init; } = 100;

    public static GameSpec FromJson(string json)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(json);

        var spec = JsonSerializer.Deserialize<GameSpec>(json, new JsonSerializerOptions
        {
            PropertyNameCaseInsensitive = true
        });

        ArgumentNullException.ThrowIfNull(spec);
        ArgumentException.ThrowIfNullOrEmpty(spec.GameId);
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(spec.Quantum);
        return spec;
    }

    public string ToJson() => JsonSerializer.Serialize(this);
}
