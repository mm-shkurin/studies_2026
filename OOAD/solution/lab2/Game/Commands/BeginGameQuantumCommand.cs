using App;
using Game.Interfaces;
using Game.Models;

namespace Game.Commands;

/// <summary>
/// Квант исполнения игры: пока есть бюджет и очередь — стартуем следующую команду;
/// текущий Execute добивается; после исчерпания кванта новые не стартуют (Praktika + решение 28.11).
/// Цикл — инфраструктура актора (как Worker.Run), не доменный обход списка.
/// </summary>
public sealed class BeginGameQuantumCommand(
    GameInstance game,
    SchedulerState state,
    IGreenFlagPolicy greenFlag,
    IExceptionHandler? errorHandler = null) : ICommand
{
    public void Execute()
    {
        ArgumentNullException.ThrowIfNull(game);
        ArgumentNullException.ThrowIfNull(state);
        ArgumentNullException.ThrowIfNull(greenFlag);

        state.StartDate = state.CurrentDate;
        var handler = errorHandler ?? new TraceExceptionHandler();

        using (game.Scope.Activate())
            new RunQuantumStepsCommand(game, state, greenFlag, handler).Execute();
    }

    /// <summary>Внутренний шаг кванта внутри уже активного scope.</summary>
    private sealed class RunQuantumStepsCommand(
        GameInstance game,
        SchedulerState state,
        IGreenFlagPolicy greenFlag,
        IExceptionHandler errorHandler) : ICommand
    {
        public void Execute()
        {
            var loop = new QuantumLoopControl();

            // Акторный цикл: читать очередь, пока квант позволяет стартовать новые команды.
            while (loop.Running && state.HasQuantumBudget && game.TryPeek(out var next) && next is not null)
            {
                var admitted = new ProcessQuantumStepCommand(game, state, errorHandler);
                var denied = new StopQuantumCommand(loop);
                greenFlag.WhenPeeked(next, admitted, denied).Execute();
            }
        }
    }

    private sealed class QuantumLoopControl
    {
        public bool Running { get; set; } = true;
    }

    private sealed class StopQuantumCommand(QuantumLoopControl loop) : ICommand
    {
        public void Execute() => loop.Running = false;
    }

    private sealed class ProcessQuantumStepCommand(
        GameInstance game,
        SchedulerState state,
        IExceptionHandler errorHandler) : ICommand
    {
        public void Execute()
        {
            _ = game.TryTake(out var command);
            ArgumentNullException.ThrowIfNull(command);

            try
            {
                command.Execute();
            }
            catch (Exception ex)
            {
                errorHandler.Handle(command, ex);
            }

            state.CurrentDate++;
        }
    }
}
