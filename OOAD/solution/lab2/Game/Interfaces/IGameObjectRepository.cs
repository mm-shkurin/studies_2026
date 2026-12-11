namespace Game.Interfaces;

/// <summary>Репозиторий объектов матча в GameScope (ориентир lab3/01).</summary>
public interface IGameObjectRepository
{
    void Add(string objectId, object gameObject);

    object Get(string objectId);

    void Remove(string objectId);

    /// <summary>Снимок объектов для spatial/collision (ЛР 4).</summary>
    IReadOnlyList<object> GetAll();
}
