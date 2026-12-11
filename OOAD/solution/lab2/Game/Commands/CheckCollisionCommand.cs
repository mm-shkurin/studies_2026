using App;
using Game.Interfaces;

namespace Game.Commands;

/// <summary>
/// Кандидаты из индекса → геометрическая проверка → исход → Remove (без мёртвых объектов).
/// </summary>
public sealed class CheckCollisionCommand(
    ISpatialIndex spatialIndex,
    ICollisionChecker checker,
    ICollisionOutcomeRules outcomes,
    IGameObjectRepository repository) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(spatialIndex);
        ArgumentNullException.ThrowIfNull(checker);
        ArgumentNullException.ThrowIfNull(outcomes);
        ArgumentNullException.ThrowIfNull(repository);

        spatialIndex.CandidatePairs()
            .Where(pair => checker.Collides(pair.Left, pair.Right))
            .SelectMany(pair => outcomes.ObjectsToDestroy(pair.Left, pair.Right))
            .Distinct(StringComparer.Ordinal)
            .ToList()
            .ForEach(id => repository.Remove(id));
    }
}
