using App;
using Game.Interfaces;

namespace Game.Commands;

public sealed class MoveCommand(IMovingObject movingObject) : ICommand
{
    public void Execute()
    {
        movingObject.Location += movingObject.Velocity;
    }
}
