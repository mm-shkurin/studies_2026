namespace DeferredMatrix;

/// <summary>Прокси умножения: GetIj считает только одну клетку (свёртка по k).</summary>
public sealed class Product(Matrix a, Matrix b) : Matrix
{
    public override int Size => a.Size;

    public override int GetIj(int i, int j)
    {
        var sum = 0;
        for (var k = 0; k < a.Size; k++)
            sum += a.GetIj(i, k) * b.GetIj(k, j);
        return sum;
    }
}
