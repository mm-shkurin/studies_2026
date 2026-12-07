namespace Game.Models;

/// <summary>Снимок игры для MigrateGame (JSON снаружи — через JsonSerializationFacade).</summary>
public sealed class GameSnapshot
{
    public string GameId { get; init; } = "";

    public int Quantum { get; init; } = 100;

    public int PendingCount { get; init; }
}
