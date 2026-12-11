using App;

namespace Game.Interfaces;

public interface ICommandInjectable
{
    void Inject(ICommand command);
}
