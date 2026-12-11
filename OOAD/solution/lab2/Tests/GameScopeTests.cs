using App;
using App.Scopes;
using Game.Infrastructure;

namespace Tests;

public class GameScopeTests
{
    public GameScopeTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void Register_EachResolve_CreatesNewInstance()
    {
        using var scope = new GameScope();
        var n = 0;
        scope.Register("test.counter", _ => ++n);

        using (scope.Activate())
        {
            Assert.Equal(1, Ioc.Resolve<int>("test.counter"));
            Assert.Equal(2, Ioc.Resolve<int>("test.counter"));
        }
    }

    [Fact]
    public void RegisterOwned_DisposesCreatedDisposables()
    {
        var disposed = 0;
        using (var scope = new GameScope())
        {
            scope.RegisterOwned("test.disp", _ => new TrackingDisposable(() => disposed++));

            using (scope.Activate())
            {
                _ = Ioc.Resolve<TrackingDisposable>("test.disp");
                _ = Ioc.Resolve<TrackingDisposable>("test.disp");
            }
        }

        Assert.Equal(2, disposed);
    }

    [Fact]
    public void ScopedCommand_RestoresScope_AfterException()
    {
        using var scope = new GameScope();
        object? before = Ioc.Resolve<object>("IoC.Scope.Current");

        var failing = new FailingCommand();
        Assert.Throws<InvalidOperationException>(() => new ScopedCommand(scope, failing).Execute());

        Assert.Same(before, Ioc.Resolve<object>("IoC.Scope.Current"));
    }

    [Fact]
    public void Activate_OnAnotherThread_WhileActive_Throws()
    {
        using var scope = new GameScope();
        using var lease = scope.Activate();

        Exception? error = null;
        var t = new Thread(() =>
        {
            try
            {
                scope.Activate().Dispose();
            }
            catch (Exception ex)
            {
                error = ex;
            }
        });
        t.Start();
        t.Join();

        Assert.IsType<InvalidOperationException>(error);
    }

    [Fact]
    public void Activate_AfterLeaseClosed_CanActivateOnOtherThread()
    {
        using var scope = new GameScope();
        scope.Activate().Dispose();

        Exception? error = null;
        var activated = new ManualResetEventSlim(false);
        var t = new Thread(() =>
        {
            try
            {
                using (scope.Activate())
                    activated.Set();
            }
            catch (Exception ex)
            {
                error = ex;
            }
        });
        t.Start();
        Assert.True(activated.Wait(TimeSpan.FromSeconds(2)));
        t.Join();
        Assert.Null(error);
    }

    [Fact]
    public void Activate_NestedLeases_MustDisposeLifo()
    {
        using var scope = new GameScope();
        var outer = scope.Activate();
        var inner = scope.Activate();

        Assert.Throws<InvalidOperationException>(() => outer.Dispose());
        inner.Dispose();
        outer.Dispose();
    }

    [Fact]
    public void RegisterOwned_DisposeErrors_AggregateException()
    {
        using var scope = new GameScope();
        scope.RegisterOwned("test.bad", _ => new ThrowingDisposable());

        using (scope.Activate())
            _ = Ioc.Resolve<ThrowingDisposable>("test.bad");

        var ex = Assert.Throws<AggregateException>(() => scope.Dispose());
        Assert.NotEmpty(ex.InnerExceptions);
    }

    private sealed class TrackingDisposable(Action onDispose) : IDisposable
    {
        public void Dispose() => onDispose();
    }

    private sealed class ThrowingDisposable : IDisposable
    {
        public void Dispose() => throw new InvalidOperationException("dispose failed");
    }

    private sealed class FailingCommand : ICommand
    {
        public void Execute() => throw new InvalidOperationException("boom");
    }
}
