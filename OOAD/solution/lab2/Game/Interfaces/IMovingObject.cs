using Game.Models;

namespace Game.Interfaces;

/// <summary>
/// Движимый объект (Praktika: IMovingObject). Location/Velocity — добавка к контракту ПЗ.
/// </summary>
public interface IMovingObject
{
    Vector Location { get; set; }

    Vector Velocity { get; }
}
