using App;
using Game.Interfaces;

namespace Game.Commands;

public sealed class AddGameObjectCommand(
    IGameObjectRepository repository,
    string objectId,
    object gameObject) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(repository);
        repository.Add(objectId, gameObject);
    }
}
