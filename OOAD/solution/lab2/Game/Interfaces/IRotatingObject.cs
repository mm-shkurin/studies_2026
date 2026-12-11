using Game.Models;

namespace Game.Interfaces;

/// <summary>
/// Поворачиваемый объект (Praktika: IRotatingObject).
/// </summary>
public interface IRotatingObject
{
    Angle Orientation { get; set; }

    Angle AngularSpeed { get; }
}
