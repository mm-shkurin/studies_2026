namespace Game.Models;

/// <summary>
/// Дискретное время кванта (как в brndmgd): тик после каждой стартовавшей команды.
/// </summary>
public sealed class SchedulerState
{
    public int StartDate { get; set; }

    public int CurrentDate { get; set; }

    public int Quantum { get; set; } = 100;

    public bool HasQuantumBudget => CurrentDate - StartDate < Quantum;
}
