using App;
using Game.Interfaces;

namespace Game.Commands;

public sealed class RotateCommand(IRotatingObject rotatingObject) : ICommand
{
    public void Execute()
    {
        rotatingObject.Orientation += rotatingObject.AngularSpeed;
    }
}
