using App;

namespace Game.Commands;

/// <summary>Null Object для ICommand (инфра PR 2).</summary>
public sealed class EmptyCommand : ICommand
{
    public void Execute()
    {
    }
}
