using App;
using Game.Interfaces;

namespace Game.Commands;

/// <summary>Пересобрать spatial index из объектов репозитория, реализующих ICollidable.</summary>
public sealed class UpdateSpatialIndexCommand(
    IGameObjectRepository repository,
    ISpatialIndex spatialIndex) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(repository);
        ArgumentNullException.ThrowIfNull(spatialIndex);

        spatialIndex.Clear();
        repository.GetAll()
            .OfType<ICollidable>()
            .ToList()
            .ForEach(spatialIndex.Insert);
    }
}
