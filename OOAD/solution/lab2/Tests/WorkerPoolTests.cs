using System.Diagnostics;
using App;
using App.Scopes;
using Game.Infrastructure;

namespace Tests;

public class WorkerPoolTests
{
    [Fact]
    public void TrySend_ExecutesCommandOnWorker()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 16 }""");
        using var pool = new WorkerPool(options);
        pool.Start();

        var done = new ManualResetEventSlim(false);
        Assert.True(pool.TrySend(0, new CallbackCommand(() => done.Set())));

        Assert.True(done.Wait(TimeSpan.FromSeconds(2)));
    }

    [Fact]
    public void TrySend_WhenQueueFull_ReturnsFalse()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 1 }""");
        using var pool = new WorkerPool(options);
        // не Start — очередь ещё не читается; один слот, второй TrySend = false
        Assert.True(pool.TrySend(0, new CallbackCommand(() => { })));
        Assert.False(pool.TrySend(0, new CallbackCommand(() => { })));
    }

    [Fact]
    public void SecondStart_DoesNotThrow()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 8 }""");
        using var pool = new WorkerPool(options);
        pool.Start();
        pool.Start();
    }

    [Fact]
    public void Complete_ThenTrySend_ReturnsFalse()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 8 }""");
        using var pool = new WorkerPool(options);
        pool.Start();
        pool.Complete();

        Assert.False(pool.TrySend(0, new CallbackCommand(() => { })));
    }

    [Fact]
    public void Join_AfterComplete_ReturnsTrue()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 8 }""");
        using var pool = new WorkerPool(options);
        pool.Start();

        var done = new ManualResetEventSlim(false);
        Assert.True(pool.TrySend(0, new CallbackCommand(() => done.Set())));
        Assert.True(done.Wait(TimeSpan.FromSeconds(2)));

        pool.Complete();
        Assert.True(pool.Join(TimeSpan.FromSeconds(2)));
    }

    [Fact]
    public void CommandError_InvokesHandler_WorkerContinues()
    {
        Exception? seen = null;
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 8 }""");
        using var pool = new WorkerPool(options, (_, ex) => seen = ex);
        pool.Start();

        Assert.True(pool.TrySend(0, new FailingCommand()));

        var continued = new ManualResetEventSlim(false);
        Assert.True(pool.TrySend(0, new CallbackCommand(() => continued.Set())));
        Assert.True(continued.Wait(TimeSpan.FromSeconds(2)));
        Assert.NotNull(seen);
    }

    [Fact]
    public void HandlerError_DoesNotKillWorker()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 8 }""");
        using var pool = new WorkerPool(options, (_, _) => throw new InvalidOperationException("handler boom"));
        pool.Start();

        Assert.True(pool.TrySend(0, new FailingCommand()));

        var continued = new ManualResetEventSlim(false);
        Assert.True(pool.TrySend(0, new CallbackCommand(() => continued.Set())));
        Assert.True(continued.Wait(TimeSpan.FromSeconds(2)));
    }

    [Fact]
    public void HandlerError_IsWrittenToTrace()
    {
        var listener = new CollectingTraceListener();
        Trace.Listeners.Add(listener);
        try
        {
            var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 8 }""");
            using var pool = new WorkerPool(options, (_, _) => throw new InvalidOperationException("handler boom"));
            pool.Start();

            var continued = new ManualResetEventSlim(false);
            Assert.True(pool.TrySend(0, new FailingCommand()));
            Assert.True(pool.TrySend(0, new CallbackCommand(() => continued.Set())));
            Assert.True(continued.Wait(TimeSpan.FromSeconds(2)));

            Assert.Contains(listener.Messages, m => m.Contains("handler boom", StringComparison.Ordinal));
        }
        finally
        {
            Trace.Listeners.Remove(listener);
        }
    }

    [Fact]
    public void CommandError_WithoutHandler_IsWrittenToTrace()
    {
        var listener = new CollectingTraceListener();
        Trace.Listeners.Add(listener);
        try
        {
            var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 8 }""");
            using var pool = new WorkerPool(options);
            pool.Start();

            var continued = new ManualResetEventSlim(false);
            Assert.True(pool.TrySend(0, new FailingCommand()));
            Assert.True(pool.TrySend(0, new CallbackCommand(() => continued.Set())));
            Assert.True(continued.Wait(TimeSpan.FromSeconds(2)));

            Assert.Contains(listener.Messages, m => m.Contains("command boom", StringComparison.Ordinal));
        }
        finally
        {
            Trace.Listeners.Remove(listener);
        }
    }

    [Fact]
    public void Receive_WhenQueueFull_Throws()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 1 }""");
        using var pool = new WorkerPool(options);
        var worker = pool.GetWorker(0);

        Assert.True(worker.TrySend(new CallbackCommand(() => { })));
        Assert.Throws<InvalidOperationException>(() => worker.Receive(new CallbackCommand(() => { })));
    }

    [Fact]
    public void Dispose_StartsPendingWorkers_AndDrainsQueue()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 8 }""");
        var executed = new ManualResetEventSlim(false);
        var pool = new WorkerPool(options);
        Assert.True(pool.TrySend(0, new CallbackCommand(() => executed.Set())));
        pool.Dispose();
        Assert.True(executed.Wait(TimeSpan.FromSeconds(2)));
    }

    [Fact]
    public void Start_TwoWorkers_BothAcceptCommands()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 2, "QueueCapacity": 8 }""");
        using var pool = new WorkerPool(options);
        pool.Start();

        var done0 = new ManualResetEventSlim(false);
        var done1 = new ManualResetEventSlim(false);
        Assert.True(pool.TrySend(0, new CallbackCommand(() => done0.Set())));
        Assert.True(pool.TrySend(1, new CallbackCommand(() => done1.Set())));
        Assert.True(done0.Wait(TimeSpan.FromSeconds(2)));
        Assert.True(done1.Wait(TimeSpan.FromSeconds(2)));
    }

    [Fact]
    public void TrySend_ScopedCommand_RunsInsideGameScope()
    {
        new InitCommand().Execute();
        using var scope = new GameScope();
        scope.Register("test.marker", _ => "scoped-ok");

        var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 8 }""");
        using var pool = new WorkerPool(options);
        pool.Start();

        string? resolved = null;
        var done = new ManualResetEventSlim(false);
        Assert.True(pool.TrySend(0, new ScopedCommand(scope, new CallbackCommand(() =>
        {
            resolved = Ioc.Resolve<string>("test.marker");
            done.Set();
        }))));

        Assert.True(done.Wait(TimeSpan.FromSeconds(2)));
        Assert.Equal("scoped-ok", resolved);
    }

    private sealed class CallbackCommand(Action action) : ICommand
    {
        public void Execute() => action();
    }

    private sealed class FailingCommand : ICommand
    {
        public void Execute() => throw new InvalidOperationException("command boom");
    }

    private sealed class CollectingTraceListener : TraceListener
    {
        public List<string> Messages { get; } = new();

        public override void Write(string? message)
        {
            if (message is not null)
                Messages.Add(message);
        }

        public override void WriteLine(string? message)
        {
            if (message is not null)
                Messages.Add(message);
        }
    }
}
