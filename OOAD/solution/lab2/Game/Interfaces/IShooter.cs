namespace Game.Interfaces;

/// <summary>
/// Порт стрелка (lab3/03–04). Интерфейс руками; адаптер — только `.txt` (карта ЛР 3).
/// Не путать с IMovable из brndmgd — канон курса: IMovingObject / IRotatingObject.
/// </summary>
public interface IShooter : IMovingObject, IRotatingObject
{
    int Ammo { get; set; }
}
