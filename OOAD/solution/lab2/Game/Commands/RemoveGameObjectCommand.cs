using App;
using Game.Interfaces;

namespace Game.Commands;

public sealed class RemoveGameObjectCommand(
    IGameObjectRepository repository,
    string objectId) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(repository);
        repository.Remove(objectId);
    }
}
