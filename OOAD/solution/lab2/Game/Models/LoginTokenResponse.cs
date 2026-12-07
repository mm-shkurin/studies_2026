namespace Game.Models;

/// <summary>Ответ успеха логина: только opaque token.</summary>
public sealed class LoginTokenResponse
{
    public string Token { get; set; } = "";
}
