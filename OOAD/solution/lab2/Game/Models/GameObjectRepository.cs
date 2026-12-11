using Game.Interfaces;

namespace Game.Models;

/// <summary>In-memory репозиторий объектов игры (ориентир brndmgd lab3/01).</summary>
public sealed class GameObjectRepository : IGameObjectRepository
{
    private readonly Dictionary<string, object> _objects = new();

    public void Add(string objectId, object gameObject)
    {
        ArgumentException.ThrowIfNullOrEmpty(objectId);
        ArgumentNullException.ThrowIfNull(gameObject);
        _objects[objectId] = gameObject;
    }

    public object Get(string objectId)
    {
        ArgumentException.ThrowIfNullOrEmpty(objectId);
        return _objects[objectId];
    }

    public void Remove(string objectId)
    {
        ArgumentException.ThrowIfNullOrEmpty(objectId);
        _objects.Remove(objectId);
    }

    public IReadOnlyList<object> GetAll() => _objects.Values.ToList();
}
