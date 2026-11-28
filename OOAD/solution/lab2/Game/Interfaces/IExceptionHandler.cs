using App;

namespace Game.Interfaces;

public interface IExceptionHandler
{
    void Handle(ICommand failedCommand, Exception exception);
}
