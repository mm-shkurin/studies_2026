namespace Game.Models;

/// <summary>Сессия логина: авторизован + opaque token (спека 04).</summary>
public sealed class LoginSession
{
    public string? Token { get; private set; }

    public bool IsAuthorized => Token != null;

    public void Establish(string token)
    {
        ArgumentException.ThrowIfNullOrEmpty(token);
        Token = token;
    }
}
