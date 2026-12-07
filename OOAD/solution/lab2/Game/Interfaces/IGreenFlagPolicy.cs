using App;

namespace Game.Interfaces;

/// <summary>
/// Политика «зелёного флага»: каким командам можно дать ход в текущем кванте (Praktika real-time).
/// Не путать с выбором игры планировщиком.
/// </summary>
public interface IGreenFlagPolicy
{
    bool Allows(ICommand command);

    /// <summary>
    /// Полиморфный выбор шага без <c>if</c> в кванте: admitted или denied.
    /// </summary>
    ICommand WhenPeeked(ICommand next, ICommand whenAdmitted, ICommand whenDenied);
}
