using App;
using Game.Commands;
using Game.Interfaces;
using Game.Models;

namespace Game.IoC;

/// <summary>
/// Регистрация ключей планировщика/кванта в текущем scope (ориентир brndmgd RegisterIoCDependencyGame).
/// </summary>
public sealed class RegisterIoCDependencyGameQuantum(
    GameInstance game,
    SchedulerState state,
    IGreenFlagPolicy? greenFlag = null,
    IExceptionHandler? errorHandler = null) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(game);
        ArgumentNullException.ThrowIfNull(state);

        var flag = greenFlag ?? new AllowAllGreenFlagPolicy();
        var handler = errorHandler ?? new TraceExceptionHandler();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Game.Instance",
            (object[] _) => game
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Game.Scheduler.State",
            (object[] _) => state
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Game.Scheduler.Quantum",
            (object[] _) => (object)state.Quantum
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Game.Scheduler.CanContinue",
            (object[] _) => (object)(state.HasQuantumBudget && game.PendingCount > 0)
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Game.Scheduler.BeginQuantum",
            (object[] _) => new BeginGameQuantumCommand(game, state, flag, handler)
        ).Execute();

        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Game",
            (object[] _) => new BeginGameQuantumCommand(game, state, flag, handler)
        ).Execute();
    }
}
