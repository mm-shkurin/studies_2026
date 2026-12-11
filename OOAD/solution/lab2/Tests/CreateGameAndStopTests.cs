using App;
using Game.Commands;
using Game.Infrastructure;
using Game.Models;

namespace Tests;

public class CreateGameAndStopTests
{
    [Fact]
    public void CreateGame_RegistersOnHashedWorker_NoDualHome()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 4, "QueueCapacity": 16 }""");
        using var server = new GameServer(options);
        server.Start();

        var json = """{ "GameId": "alpha", "Quantum": 50 }""";
        ResolveCreate(server, json).Execute();

        var placement = server.Catalog.GetRequired("alpha");
        Assert.Equal(server.ResolveWorkerIndex("alpha"), placement.WorkerIndex);
        Assert.Equal(50, placement.Scheduler.Quantum);
        Assert.Equal(1, server.Catalog.Count);
    }

    [Fact]
    public void MigrateGame_MovesWorkerIndex_PreservesQueue_JsonSnapshot()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 3, "QueueCapacity": 16 }""");
        using var server = new GameServer(options);
        server.Start();

        ResolveCreate(server, """{ "GameId": "m1", "Quantum": 10 }""").Execute();
        var placement = server.Catalog.GetRequired("m1");
        var from = placement.WorkerIndex;
        var to = (from + 1) % 3;

        var marker = new EmptyCommand();
        placement.Game.Receive(marker);

        ResolveMigrate(server, "m1", to).Execute();

        Assert.Equal(to, placement.WorkerIndex);
        Assert.Equal(1, placement.Game.PendingCount);
        Assert.True(placement.Game.TryTake(out var cmd));
        Assert.Same(marker, cmd);
    }

    [Fact]
    public void SoftStop_ClosesAccept_MigratesToWorker0_NoHardKill()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 3, "QueueCapacity": 16 }""");
        using var server = new GameServer(options);
        server.Start();

        ResolveCreate(server, """{ "GameId": "s1", "Quantum": 10 }""").Execute();
        ResolveCreate(server, """{ "GameId": "s2", "Quantum": 10 }""").Execute();

        using (server.Scope.Activate())
            Ioc.Resolve<ICommand>("Commands.SoftStop", TimeSpan.FromSeconds(2)).Execute();

        Assert.False(server.IsAccepting);
        Assert.False(server.Pool.IsHardKilled);
        Assert.All(server.Catalog.All, p => Assert.Equal(0, p.WorkerIndex));
        Assert.ThrowsAny<Exception>(() => server.TrySendToGameWorker("s1", new EmptyCommand()));
    }

    [Fact]
    public void HardStop_KillsPool_ClearsCatalog_LosesData()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 2, "QueueCapacity": 16 }""");
        using var server = new GameServer(options);
        server.Start();

        ResolveCreate(server, """{ "GameId": "h1", "Quantum": 10 }""").Execute();
        new HardStopCommand(server).Execute();

        Assert.True(server.Pool.IsHardKilled);
        Assert.Equal(0, server.Catalog.Count);
        Assert.False(server.IsAccepting);
    }

    private static ICommand ResolveCreate(GameServer server, string json)
    {
        using (server.Scope.Activate())
            return Ioc.Resolve<ICommand>("Commands.CreateGame", json);
    }

    private static ICommand ResolveMigrate(GameServer server, string gameId, int target)
    {
        using (server.Scope.Activate())
            return Ioc.Resolve<ICommand>("Commands.Migrate", gameId, target);
    }
}
