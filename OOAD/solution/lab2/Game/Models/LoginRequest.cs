namespace Game.Models;

/// <summary>Минимальное тело POST /login (ADR-0006).</summary>
public sealed class LoginRequest
{
    public string UserId { get; set; } = "";

    public string Secret { get; set; } = "";
}
