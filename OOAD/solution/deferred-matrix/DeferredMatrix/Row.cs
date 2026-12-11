namespace DeferredMatrix;

/// <summary>Прокси строки матрицы / выражения.</summary>
public sealed class Row(Matrix matrix, int row)
{
    public int this[int j] => matrix.GetIj(row, j);
}
