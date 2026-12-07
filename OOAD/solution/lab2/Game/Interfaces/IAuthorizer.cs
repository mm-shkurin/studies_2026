namespace Game.Interfaces;

/// <summary>Права в матче (Praktika / спека 08). Не путать с логином (04).</summary>
public interface IAuthorizer
{
    void Grant(string userId, string objectId, string action);

    void Revoke(string userId, string objectId, string action);

    bool CheckPermission(string userId, string objectId, string action);
}
