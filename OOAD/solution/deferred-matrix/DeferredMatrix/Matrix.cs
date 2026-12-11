namespace DeferredMatrix;

/// <summary>
/// Матричное выражение (данные или прокси). С доски — контракт get_ij + size;
/// abstract class, а не interface: в C# операторы +/* удобно вешать на тип с indexer.
/// </summary>
public abstract class Matrix
{
    public abstract int Size { get; }

    public abstract int GetIj(int i, int j);

    /// <summary>Прокси строки: m[i][j] → сначала Row, затем элемент.</summary>
    public Row this[int i] => new(this, i);

    public static Sum operator +(Matrix a, Matrix b) => new(a, b);

    public static Product operator *(Matrix a, Matrix b) => new(a, b);

    public static Matrix FromRows(params int[][] rows)
    {
        var n = rows.Length;
        var data = new int[n, n];
        for (var i = 0; i < n; i++)
        {
            for (var j = 0; j < n; j++)
                data[i, j] = rows[i][j];
        }

        return new ArrayMatrix(data);
    }
}
