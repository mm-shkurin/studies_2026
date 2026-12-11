namespace DeferredMatrix;

/// <summary>Прокси сложения: дерево, не полная матрица-сумма.</summary>
public sealed class Sum(Matrix a, Matrix b) : Matrix
{
    public override int Size => a.Size;

    public override int GetIj(int i, int j) => a.GetIj(i, j) + b.GetIj(i, j);
}
