using App;
using Game.Interfaces;

namespace Game.Commands;

public sealed class CommandInjectableCommand : ICommand, ICommandInjectable
{
    private ICommand? _inner;

    public void Inject(ICommand command)
    {
        ArgumentNullException.ThrowIfNull(command);
        _inner = command;
    }

    public void Execute()
    {
        var inner = _inner
            ?? throw new InvalidOperationException("Command was not injected.");
        inner.Execute();
    }
}
