namespace Game.Models;

/// <summary>Исход попытки входа для транспорта (не состояние сессии).</summary>
public sealed class LoginAttemptResult
{
    public bool Succeeded { get; set; }

    public string? Token { get; set; }
}
