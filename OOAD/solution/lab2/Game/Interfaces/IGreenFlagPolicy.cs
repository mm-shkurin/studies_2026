using App;

namespace Game.Interfaces;

/// <summary>
/// Политика «зелёного флага»: каким командам можно дать ход в текущем кванте (Praktika real-time).
/// Не путать с выбором игры планировщиком.
/// </summary>
public interface IGreenFlagPolicy
{
    bool Allows(ICommand command);
}
