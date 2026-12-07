namespace Game.Interfaces;

/// <summary>Выдача opaque-токена (спека 04; без TTL/JWT).</summary>
public interface ITokenIssuer
{
    string Issue();
}
