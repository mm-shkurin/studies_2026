using System.Diagnostics;
using App;
using Game.Infrastructure;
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

        new SetSchedulerStartDateCommand(state, state.CurrentDate).Execute();
        new ScopedCommand(game.Scope, new RunQuantumStepsCommand(game, state, greenFlag, errorHandler)).Execute();
    }

    /// <summary>Внутренний шаг кванта внутри уже активного scope.</summary>
    private sealed class RunQuantumStepsCommand(
        GameInstance game,
        SchedulerState state,
        IGreenFlagPolicy greenFlag,
        IExceptionHandler? errorHandler) : ICommand
    {
        public void Execute()
        {
            // Акторный цикл: читать очередь, пока квант позволяет стартовать новые команды.
            while (state.HasQuantumBudget && game.TryPeek(out var next) && next is not null)
            {
                // Красный флаг — не стартуем команду, оставляем в очереди, квант заканчиваем.
                if (!greenFlag.Allows(next))
                    return;

                _ = game.TryTake(out var command);
                ArgumentNullException.ThrowIfNull(command);

                try
                {
                    command.Execute();
                }
                catch (Exception ex)
                {
                    HandleError(command, ex);
                }

                new AdvanceSchedulerDateCommand(state).Execute();
            }
        }

        private void HandleError(ICommand command, Exception ex)
        {
            try
            {
                if (errorHandler is not null)
                    errorHandler.Handle(command, ex);
                else
                    Trace.TraceError(ex.ToString());
            }
            catch (Exception handlerEx)
            {
                Trace.TraceError(handlerEx.ToString());
            }
        }
    }
}
