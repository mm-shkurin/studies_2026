using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Game.Models;
using Moq;

namespace Tests;

/// <summary>
/// Добивает непокрытые ветки/строки (цель — 100% line coverage пакета Game).
/// </summary>
public class CoverageBoostTests
{
    public CoverageBoostTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void Vector_EmptyOrNullCoordinates_Throws()
    {
        Assert.ThrowsAny<ArgumentException>(() => new Vector());
        Assert.ThrowsAny<ArgumentException>(() => new Vector((int[])null!));
    }

    [Fact]
    public void Vector_Equals_ReferenceAndNonVector()
    {
        var a = new Vector(1, 2);
        Assert.True(a.Equals(a));
        Assert.False(a.Equals("not-a-vector"));
        Assert.False(a.Equals(null));
    }

    [Fact]
    public void Vector_EqualityOperators_WithNull()
    {
        Vector? a = new Vector(1);
        Vector? b = null;
        Vector? c = null;

        Assert.True(b == c);
        Assert.False(a == b);
        Assert.True(a != b);
        Assert.False(b != c);
    }

    [Fact]
    public void WorkerOptions_InvalidJson_Throws()
    {
        Assert.ThrowsAny<ArgumentException>(() => WorkerOptions.FromJson("null"));
        Assert.Throws<ArgumentOutOfRangeException>(() =>
            WorkerOptions.FromJson("""{ "WorkerCount": 0, "QueueCapacity": 8 }"""));
        Assert.Throws<ArgumentOutOfRangeException>(() =>
            WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 0 }"""));
        Assert.ThrowsAny<ArgumentException>(() => WorkerOptions.FromJson(" "));
    }

    [Fact]
    public void Worker_InvalidCapacity_Throws()
    {
        Assert.Throws<ArgumentOutOfRangeException>(() => new Worker(0));
    }

    [Fact]
    public void Worker_SecondStart_IsNoOp_JoinBeforeStart_ReturnsTrue()
    {
        using var worker = new Worker(4);
        Assert.True(worker.Join(TimeSpan.FromMilliseconds(1)));
        worker.Start();
        worker.Start();
        worker.Complete();
        Assert.True(worker.Join(TimeSpan.FromSeconds(2)));
    }

    [Fact]
    public void WorkerPool_BadIndex_Throws_DoubleDispose_IsSafe()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 4 }""");
        var pool = new WorkerPool(options);
        pool.Start();

        Assert.Throws<ArgumentOutOfRangeException>(() => pool.TrySend(-1, new NoOpCommand()));
        Assert.Throws<ArgumentOutOfRangeException>(() => pool.TrySend(1, new NoOpCommand()));
        Assert.Throws<ArgumentOutOfRangeException>(() => pool.GetWorker(-1));
        Assert.Throws<ArgumentOutOfRangeException>(() => pool.GetWorker(1));

        pool.Dispose();
        pool.Dispose();
    }

    [Fact]
    public void WorkerPool_Join_WhenTimeoutExpires_ReturnsFalse()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 1, "QueueCapacity": 4 }""");
        using var pool = new WorkerPool(options);
        pool.Start();

        var block = new ManualResetEventSlim(false);
        Assert.True(pool.TrySend(0, new CallbackCommand(() => block.Wait(TimeSpan.FromSeconds(5)))));

        Assert.False(pool.Join(TimeSpan.Zero));
        block.Set();
        pool.Complete();
        Assert.True(pool.Join(TimeSpan.FromSeconds(2)));
    }

    [Fact]
    public void TemplateLoader_MissingResource_FallsBackToFile_ThenThrows()
    {
        var templatesDir = Path.Combine(AppContext.BaseDirectory, "Templates");
        Directory.CreateDirectory(templatesDir);
        var fileName = "coverage_fallback_only.txt";
        var path = Path.Combine(templatesDir, fileName);
        File.WriteAllText(path, "fallback-ok");

        Assert.Equal("fallback-ok", TemplateLoader.Load(fileName));
        Assert.Throws<FileNotFoundException>(() => TemplateLoader.Load("definitely_missing_template_xyz.txt"));
    }

    [Fact]
    public void RuntimeCompiler_CompileFailure_Throws()
    {
        Assert.Throws<InvalidOperationException>(() =>
            RuntimeCompiler.GetOrCompileFactory(
                "bad:" + Guid.NewGuid(),
                "this is not valid C# {{{",
                "Game.Generated.Missing"));
    }

    [Fact]
    public void RuntimeCompiler_GetOrCompileType_ReturnsType()
    {
        var source = """
            namespace Game.Generated;
            public sealed class CoverageTypeProbe { public int Value => 42; }
            """;
        var type = RuntimeCompiler.GetOrCompileType(
            "type:" + Guid.NewGuid(),
            source,
            "Game.Generated.CoverageTypeProbe");
        Assert.Equal("CoverageTypeProbe", type.Name);
    }

    [Fact]
    public void RuntimeCompiler_TypeNotFound_Throws()
    {
        var source = """
            namespace Game.Generated;
            public sealed class CoverageOtherType { }
            """;
        Assert.Throws<InvalidOperationException>(() =>
            RuntimeCompiler.GetOrCompileType(
                "type-missing:" + Guid.NewGuid(),
                source,
                "Game.Generated.DoesNotExist"));
    }

    [Fact]
    public void AutoRegistrar_SkipsNonInterfaceCtorAndNonCommandName()
    {
        using var scope = new GameScope();
        using (scope.Activate())
        {
            AutoRegistrar.RegisterAll(typeof(CoverageBoostTests).Assembly);
        }
    }

    [Fact]
    public void GameScope_Dispose_Idempotent()
    {
        var scope = new GameScope();
        scope.Dispose();
        scope.Dispose();
    }

    [Fact]
    public void GameScope_EnsureInitialized_WhenInitThrows_IsSafe()
    {
        var previous = GameScope.InitializeRoot;
        GameScope.InitializeRoot = static () =>
            throw new InvalidOperationException("already initialized");
        try
        {
            GameScope.EnsureInitialized();
        }
        finally
        {
            GameScope.InitializeRoot = previous;
        }
    }

    [Fact]
    public void GameScope_Activate_WhenCurrentScopeThrows_UsesNullPrevious()
    {
        var previous = GameScope.ResolveCurrentScope;
        GameScope.ResolveCurrentScope = static () =>
            throw new InvalidOperationException("no current scope");
        try
        {
            using var scope = new GameScope();
            using (scope.Activate())
            {
                // активировались без текущего scope
            }
        }
        finally
        {
            GameScope.ResolveCurrentScope = previous;
        }
    }

    [Fact]
    public void Worker_Receive_Succeeds_And_DisposeStartsIfNeeded()
    {
        var worker = new Worker(4);
        worker.Receive(new NoOpCommand());
        worker.Dispose(); // _started == 0 → Start() внутри Dispose
    }

    [Fact]
    public void AutoRegistrar_FormatType_Generic_And_Nested()
    {
        var generic = AutoRegistrar.FormatType(typeof(IList<int>));
        Assert.Contains("IList", generic, StringComparison.Ordinal);
        Assert.Contains("Int32", generic, StringComparison.Ordinal);
        Assert.Contains('<', generic);

        var nested = AutoRegistrar.FormatType(typeof(NestedSample));
        Assert.DoesNotContain('+', nested);
        Assert.Contains("NestedSample", nested, StringComparison.Ordinal);
    }

    [Fact]
    public void GameCatalog_DuplicateAdd_And_MissingGet_Throw()
    {
        var catalog = new GameCatalog();
        using var game = new GameInstance("g1");
        var placement = new GamePlacement
        {
            GameId = "g1",
            Game = game,
            WorkerIndex = 0,
            Scheduler = new SchedulerState { Quantum = 1 },
        };
        catalog.Add(placement);
        Assert.Throws<InvalidOperationException>(() => catalog.Add(placement));
        Assert.Throws<KeyNotFoundException>(() => catalog.GetRequired("missing"));
    }

    [Fact]
    public void AuthorizedCommand_ExplicitDenied_IsSelectedOnDeny()
    {
        IAuthorizer authorizer = new TreeAuthorizer();
        var allowed = new Mock<ICommand>();
        var denied = new Mock<ICommand>();

        new AuthorizedCommand(
            authorizer,
            "u",
            "o",
            GamePermissions.Move,
            allowed.Object,
            denied.Object).Execute();

        denied.Verify(c => c.Execute(), Times.Once);
        allowed.Verify(c => c.Execute(), Times.Never);
    }

    [Fact]
    public void SoftStop_DefaultJoinTimeout_CompletesWithoutHardKill()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 2, "QueueCapacity": 8 }""");
        using var server = new GameServer(options);
        server.Start();

        using (server.Scope.Activate())
            Ioc.Resolve<ICommand>("Commands.CreateGame", """{ "GameId": "soft-default", "Quantum": 5 }""").Execute();

        new SoftStopCommand(server).Execute();

        Assert.False(server.Pool.IsHardKilled);
        Assert.False(server.IsAccepting);
    }

    [Fact]
    public void SoftStop_IoC_WithoutTimeoutArg_UsesNullTimeoutBranch()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 2, "QueueCapacity": 8 }""");
        using var server = new GameServer(options);
        server.Start();

        using (server.Scope.Activate())
        {
            Ioc.Resolve<ICommand>("Commands.CreateGame", """{ "GameId": "soft-null", "Quantum": 5 }""").Execute();
            Ioc.Resolve<ICommand>("Commands.SoftStop").Execute();
        }

        Assert.False(server.Pool.IsHardKilled);
        Assert.False(server.IsAccepting);
    }

    [Fact]
    public void AllowAllGreenFlag_Allows_ReturnsTrue()
    {
        Assert.True(new AllowAllGreenFlagPolicy().Allows(new EmptyCommand()));
    }

    [Fact]
    public void GameQuantum_Register_WithExplicitFlagAndHandler_CanContinueFalse()
    {
        using var game = new GameInstance("q");
        var state = new SchedulerState { Quantum = 10 }; // budget ok, очередь пуста → false
        var flag = new AllowAllGreenFlagPolicy();
        var handler = new TraceExceptionHandler();

        using (game.Scope.Activate())
        {
            new RegisterIoCDependencyGameQuantum(game, state, flag, handler).Execute();
            var canContinue = Ioc.Resolve<object>("Game.Scheduler.CanContinue");
            Assert.False((bool)canContinue);

            state.CurrentDate = state.StartDate + state.Quantum;
            Assert.False((bool)Ioc.Resolve<object>("Game.Scheduler.CanContinue"));
        }
    }

    // Типы в тестовой сборке: AutoRegistrar их увидит, но пропустит (не интерфейс / не *Command).
    public sealed class NotEndingInCmd : ICommand
    {
        public NotEndingInCmd(IDisposable _) { }
        public void Execute() { }
    }

    public sealed class ClassCtorCommand : ICommand
    {
        public ClassCtorCommand(CoverageBoostTests _) { }
        public void Execute() { }
    }

    public sealed class NestedSample;

    private sealed class NoOpCommand : ICommand
    {
        public void Execute() { }
    }

    private sealed class CallbackCommand(Action action) : ICommand
    {
        public void Execute() => action();
    }
}
