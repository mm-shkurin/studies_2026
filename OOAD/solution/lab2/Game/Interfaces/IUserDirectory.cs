namespace Game.Interfaces;

/// <summary>Проверка учётных данных (спека 04). Не путать с <see cref="IAuthorizer"/>.</summary>
public interface IUserDirectory
{
    bool Accepts(string userId, string secret);
}
