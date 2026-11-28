using System.Text.Json;

namespace Game.Models;

/// <summary>Снимок игры для MigrateGame (JSON metadata; команды в том же процессе переносятся по ссылке).</summary>
public sealed class GameSnapshot
{
    public string GameId { get; init; } = "";

    public int Quantum { get; init; } = 100;

    public int PendingCount { get; init; }

    public string ToJson() => JsonSerializer.Serialize(this);

    public static GameSnapshot FromJson(string json)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(json);
        var snap = JsonSerializer.Deserialize<GameSnapshot>(json, new JsonSerializerOptions
        {
            PropertyNameCaseInsensitive = true
        });
        ArgumentNullException.ThrowIfNull(snap);
        return snap;
    }
}
