using App;
using Game.Interfaces;

namespace Game.Commands;

/// <summary>
/// Политика боеприпасов до Create (спека 07 / CODE_STYLE: отдельная команда-проверка).
/// Нехватка ammo → исключение; Create в Macro не вызывается.
/// </summary>
public sealed class CheckAmmoCommand(IShooter shooter, int cost) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(shooter);
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(cost);
        ArgumentOutOfRangeException.ThrowIfLessThan(shooter.Ammo, cost);
        shooter.Ammo -= cost;
    }
}
