namespace Game.Models;

/// <summary>Описание игры (JSON снаружи — через JsonSerializationFacade).</summary>
public sealed class GameSpec
{
    public string GameId { get; init; } = "";

    public int Quantum { get; init; } = 100;
}
