namespace DeferredMatrix;

/// <summary>Хранилище клеток; единственное место с данными.</summary>
public sealed class ArrayMatrix(int[,] data) : Matrix
{
    public override int Size => data.GetLength(0);

    public override int GetIj(int i, int j) => data[i, j];
}
