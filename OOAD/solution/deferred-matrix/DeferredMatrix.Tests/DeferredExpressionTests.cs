using DeferredMatrix;

namespace DeferredMatrix.Tests;

/// <summary>
/// Цель: выражения вида (A+B)[0][1] и (A*B)[0][1] должны компилироваться и давать верный элемент.
/// Фикстуры 2×2 подобраны так, чтобы [0][1] отличался у суммы и произведения.
/// </summary>
public class DeferredExpressionTests
{
    // A = [[1, 2], [3, 4]]
    // B = [[5, 6], [7, 8]]
    // C = [[9, 1], [2, 3]]
    // D = [[4, 5], [6, 7]]
    private readonly Matrix A = Matrix.FromRows(new[] { 1, 2 }, new[] { 3, 4 });
    private readonly Matrix B = Matrix.FromRows(new[] { 5, 6 }, new[] { 7, 8 });
    private readonly Matrix C = Matrix.FromRows(new[] { 9, 1 }, new[] { 2, 3 });
    private readonly Matrix D = Matrix.FromRows(new[] { 4, 5 }, new[] { 6, 7 });

    [Fact]
    public void Sum_A_plus_B_at_0_1()
    {
        // (A+B)[0][1] = 2+6 = 8
        Assert.Equal(8, (A + B)[0][1]);
    }

    [Fact]
    public void Sum_nested_right_A_plus_B_plus_C()
    {
        // (A+(B+C))[0][1] = 2+(6+1) = 9
        Assert.Equal(9, (A + (B + C))[0][1]);
    }

    [Fact]
    public void Sum_nested_left_A_plus_B_plus_C()
    {
        // ((A+B)+C)[0][1] = (2+6)+1 = 9
        Assert.Equal(9, ((A + B) + C)[0][1]);
    }

    [Fact]
    public void Sum_of_two_sums()
    {
        // ((A+B)+(C+D))[0][1] = (2+6)+(1+5) = 14
        Assert.Equal(14, ((A + B) + (C + D))[0][1]);
    }

    [Fact]
    public void Product_A_times_B_at_0_1()
    {
        // (A*B)[0][1] = 1*6 + 2*8 = 22
        Assert.Equal(22, (A * B)[0][1]);
    }

    [Fact]
    public void Product_nested_left()
    {
        // ((A*B)*C)[0][1] = row0(A*B)·col1(C)
        // A*B = [[19,22],[43,50]]; ((A*B)*C)[0][1] = 19*1 + 22*3 = 85
        Assert.Equal(85, ((A * B) * C)[0][1]);
    }

    [Fact]
    public void Product_nested_right()
    {
        // (A*(B*C))[0][1]
        // B*C = [[57,23],[79,31]]; A*(B*C)[0][1] = 1*23 + 2*31 = 85
        Assert.Equal(85, (A * (B * C))[0][1]);
    }

    [Fact]
    public void Product_of_two_products()
    {
        // ((A*B)*(C*D))[0][1]
        // A*B = [[19,22],[43,50]]; C*D = [[42,52],[26,31]]
        // ((A*B)*(C*D))[0][1] = 19*52 + 22*31 = 988 + 682 = 1670
        Assert.Equal(1670, ((A * B) * (C * D))[0][1]);
    }

    [Fact]
    public void Mixed_sum_then_product()
    {
        // ((A+B)*C)[0][1]
        // A+B = [[6,8],[10,12]]; ((A+B)*C)[0][1] = 6*1 + 8*3 = 30
        Assert.Equal(30, ((A + B) * C)[0][1]);
    }

    [Fact]
    public void Mixed_product_then_sum()
    {
        // ((A*B)+C)[0][1] = 22 + 1 = 23
        Assert.Equal(23, ((A * B) + C)[0][1]);
    }
}
