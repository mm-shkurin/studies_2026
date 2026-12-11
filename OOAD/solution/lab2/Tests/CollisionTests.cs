using App;
using App.Scopes;
using Game.Collision;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Game.Models;

namespace Tests;

public class CollisionTests
{
    public CollisionTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void CheckCollision_WithoutRule_LeavesObjectsInRepo()
    {
        var repository = new GameObjectRepository();
        var ship = new CollidableBody("s1", CollisionTypes.Ship, new Vector(0, 0), new Vector(0, 0));
        var torpedo = new Torpedo("t1", new Vector(0, 0), new Vector(0, 0), new Angle(0));
        repository.Add(ship.Id, ship);
        repository.Add(torpedo.Id, torpedo);

        var data = new InMemoryCollisionDataSource();
        data.Add(CollisionTypes.Ship, CollisionTypes.Torpedo, 0, 0, 0, 0);
        var checker = new PrecomputedCollisionChecker(data);
        var outcomes = new CollisionOutcomeTable(); // no rules
        var index = new UniformGridSpatialIndex(
            CollisionFixtures.CellSize,
            CollisionFixtures.SecondGridOffset);

        new UpdateSpatialIndexCommand(repository, index).Execute();
        new CheckCollisionCommand(index, checker, outcomes, repository).Execute();

        Assert.Same(ship, repository.Get("s1"));
        Assert.Same(torpedo, repository.Get("t1"));
    }

    [Fact]
    public void CheckCollision_WithRule_RemovesViaRegistry()
    {
        var repository = new GameObjectRepository();
        var ship = new CollidableBody("s1", CollisionTypes.Ship, new Vector(0, 0), new Vector(0, 0));
        var torpedo = new Torpedo("t1", new Vector(0, 0), new Vector(0, 0), new Angle(0));
        repository.Add(ship.Id, ship);
        repository.Add(torpedo.Id, torpedo);

        var data = new InMemoryCollisionDataSource();
        data.Add(CollisionTypes.Ship, CollisionTypes.Torpedo, 0, 0, 0, 0);
        var checker = new PrecomputedCollisionChecker(data);
        var outcomes = new CollisionOutcomeTable();
        outcomes.SetDestroyBoth(CollisionTypes.Ship, CollisionTypes.Torpedo);
        var index = new UniformGridSpatialIndex(
            CollisionFixtures.CellSize,
            CollisionFixtures.SecondGridOffset);

        new UpdateSpatialIndexCommand(repository, index).Execute();
        new CheckCollisionCommand(index, checker, outcomes, repository).Execute();

        Assert.ThrowsAny<Exception>(() => repository.Get("s1"));
        Assert.ThrowsAny<Exception>(() => repository.Get("t1"));
    }

    [Fact]
    public void MoveCommand_DoesNotKnowCollisionData()
    {
        var body = new CollidableBody("s1", CollisionTypes.Ship, new Vector(1, 1), new Vector(2, 3));
        new MoveCommand(body).Execute();
        Assert.Equal(new Vector(3, 4), body.Location);
    }

    [Fact]
    public void MoveAndCollide_Macro_MovesThenDestroysOnHit()
    {
        var repository = new GameObjectRepository();
        var ship = new CollidableBody("s1", CollisionTypes.Ship, new Vector(0, 0), new Vector(1, 0));
        var torpedo = new Torpedo("t1", new Vector(1, 0), new Vector(0, 0), new Angle(0));
        repository.Add(ship.Id, ship);
        repository.Add(torpedo.Id, torpedo);

        // After Move: ship at (1,0), relative torpedo-ship = (0,0), relVel = (0,0)-(1,0)=(-1,0)
        // Wait: Collides uses right - left. Order in pair from index is arbitrary.
        // Relative of torpedo from ship: (1,0)-(1,0)=(0,0) after move if ship moved onto torpedo.
        // Before move ship 0,0 vel 1,0; torpedo 1,0 vel 0,0.
        // After Move(ship): ship 1,0; relative torpedo-ship = 0,0; relVel = 0-1 = -1,0 for (torpedo as right)?
        // left=ship right=torpedo: relLoc = t-s = 0,0; relVel = 0-1 = -1,0 → need situation 0 0 -1 0
        // left=torpedo right=ship: relLoc = s-t = 0,0; relVel = 1-0 = 1,0 → need 0 0 1 0
        var data = new InMemoryCollisionDataSource();
        data.Add(CollisionTypes.Ship, CollisionTypes.Torpedo, 0, 0, -1, 0);
        data.Add(CollisionTypes.Ship, CollisionTypes.Torpedo, 0, 0, 1, 0);
        var checker = new PrecomputedCollisionChecker(data);
        var outcomes = new CollisionOutcomeTable();
        outcomes.SetDestroyBoth(CollisionTypes.Ship, CollisionTypes.Torpedo);
        var index = new UniformGridSpatialIndex(
            CollisionFixtures.CellSize,
            CollisionFixtures.SecondGridOffset);

        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyMacroCommand().Execute();
            new MoveAndCollideCommand(ship, repository, index, checker, outcomes).Execute();
        }

        Assert.Equal(new Vector(1, 0), ship.Location);
        Assert.ThrowsAny<Exception>(() => repository.Get("s1"));
        Assert.ThrowsAny<Exception>(() => repository.Get("t1"));
    }

    [Fact]
    public void IoC_MoveAndCollide_Resolves_WithoutReplacingCommandsMove()
    {
        var repository = new GameObjectRepository();
        var ship = new CollidableBody("s1", CollisionTypes.Ship, new Vector(0, 0), new Vector(0, 0));
        repository.Add(ship.Id, ship);

        var data = new InMemoryCollisionDataSource();
        var checker = new PrecomputedCollisionChecker(data);
        var outcomes = new CollisionOutcomeTable();
        var index = new UniformGridSpatialIndex(
            CollisionFixtures.CellSize,
            CollisionFixtures.SecondGridOffset);

        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyEmptyCommand().Execute();
            new RegisterIoCDependencyMacroCommand().Execute();
            AutoRegistrar.RegisterAll(typeof(MoveCommand).Assembly);

            Ioc.Resolve<ICommand>(
                "IoC.Register",
                "Commands.Move",
                (object[] args) => new MoveCommand((IMovingObject)args[0])
            ).Execute();

            new RegisterIoCDependencyCollision(repository, index, checker, outcomes).Execute();

            var move = Ioc.Resolve<ICommand>("Commands.Move", ship);
            Assert.IsType<MoveCommand>(move);

            var moveAndCollide = Ioc.Resolve<ICommand>("Commands.MoveAndCollide", ship);
            Assert.IsType<MoveAndCollideCommand>(moveAndCollide);
        }
    }

    [Fact]
    public void DualGrid_CatchesSwapPassThrough_AsCandidatePair()
    {
        // Objects that exchange cells on one grid stay co-located on the offset grid.
        var cell = CollisionFixtures.CellSize;
        var a = new CollidableBody(
            "a",
            CollisionTypes.Ship,
            new Vector(cell - 1, 0),
            new Vector(0, 0));
        var b = new CollidableBody(
            "b",
            CollisionTypes.Ship,
            new Vector(cell + 1, 0),
            new Vector(0, 0));

        var index = new UniformGridSpatialIndex(
            CollisionFixtures.CellSize,
            CollisionFixtures.SecondGridOffset);
        index.Insert(a);
        index.Insert(b);

        var pairs = index.CandidatePairs();
        Assert.Contains(pairs, p =>
            (p.Left.Id == "a" && p.Right.Id == "b") ||
            (p.Left.Id == "b" && p.Right.Id == "a"));
    }

    [Fact]
    public void FileFacade_LoadsShipTorpedoSituations()
    {
        var dir = FindCollisionDataDir();
        var facade = new FileCollisionDataFacade(dir);
        var rows = facade.LoadSituations(CollisionTypes.Ship, CollisionTypes.Torpedo);
        Assert.NotEmpty(rows);
    }

    [Fact]
    public void EnsureAdapter_ICollidable_RegistersWithoutHandWrittenAdapterType()
    {
        using var scope = new GameScope();
        using (scope.Activate())
        {
            AutoRegistrar.EnsureAdapter(typeof(ICollidable));
            var key = AutoRegistrar.AdapterDependencyKey(typeof(ICollidable));

            var handwritten = typeof(MoveAndCollideCommand).Assembly.GetTypes()
                .Where(t => t.Name.Contains("Collidable", StringComparison.Ordinal)
                            && t.Name.Contains("Adapter", StringComparison.Ordinal)
                            && t.Namespace?.StartsWith("Game.Generated", StringComparison.Ordinal) != true);

            Assert.DoesNotContain(handwritten, t => t.IsClass);
            Assert.NotNull(key);

            var bag = new DictCollidableBag();
            bag.Set("Id", "bag-1");
            bag.Set("CollisionType", CollisionTypes.Ship);
            bag.Set("Location", new Vector(0, 0));
            bag.Set("Velocity", new Vector(0, 0));

            Ioc.Resolve<ICommand>("IoC.Register", "Properties.Id",
                (object[] args) => ((DictCollidableBag)args[0]).Get<string>("Id")).Execute();
            Ioc.Resolve<ICommand>("IoC.Register", "Properties.CollisionType",
                (object[] args) => ((DictCollidableBag)args[0]).Get<string>("CollisionType")).Execute();
            Ioc.Resolve<ICommand>("IoC.Register", "Properties.Location",
                (object[] args) => ((DictCollidableBag)args[0]).Get<Vector>("Location")).Execute();
            Ioc.Resolve<ICommand>("IoC.Register", "Properties.Velocity",
                (object[] args) => ((DictCollidableBag)args[0]).Get<Vector>("Velocity")).Execute();

            var adapted = Ioc.Resolve<ICollidable>(key, bag);
            Assert.Equal("bag-1", adapted.Id);
            Assert.Equal(CollisionTypes.Ship, adapted.CollisionType);
            Assert.Equal(new Vector(0, 0), adapted.Location);
        }
    }

    [Fact]
    public void CreateDefault_FileFacade_DestroysShipTorpedoOnOverlap()
    {
        var repository = new GameObjectRepository();
        var ship = new CollidableBody("s1", CollisionTypes.Ship, new Vector(0, 0), new Vector(0, 0));
        var torpedo = new Torpedo("t1", new Vector(0, 0), new Vector(0, 0), new Angle(0));
        repository.Add(ship.Id, ship);
        repository.Add(torpedo.Id, torpedo);

        var register = RegisterIoCDependencyCollision.CreateDefault(
            repository,
            FindCollisionDataDir());

        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyMacroCommand().Execute();
            register.Execute();

            Ioc.Resolve<ICommand>("Commands.UpdateSpatialIndex").Execute();
            Ioc.Resolve<ICommand>("Commands.CheckCollision").Execute();
        }

        Assert.ThrowsAny<Exception>(() => repository.Get("s1"));
        Assert.ThrowsAny<Exception>(() => repository.Get("t1"));
    }

    [Fact]
    public void OutcomeTable_DestroyLeftRight_AndReversedTypeOrder()
    {
        var ship = new CollidableBody("shp", CollisionTypes.Ship, new Vector(0, 0), new Vector(0, 0));
        var torpedo = new CollidableBody("torp", CollisionTypes.Torpedo, new Vector(0, 0), new Vector(0, 0));

        var destroyLeft = new CollisionOutcomeTable();
        destroyLeft.SetDestroyLeft(CollisionTypes.Ship, CollisionTypes.Torpedo);
        Assert.Equal(["shp"], destroyLeft.ObjectsToDestroy(ship, torpedo));
        Assert.Equal(["shp"], destroyLeft.ObjectsToDestroy(torpedo, ship)); // Align reverse

        var destroyRight = new CollisionOutcomeTable();
        destroyRight.SetDestroyRight(CollisionTypes.Ship, CollisionTypes.Torpedo);
        Assert.Equal(["torp"], destroyRight.ObjectsToDestroy(ship, torpedo));
        Assert.Equal(["torp"], destroyRight.ObjectsToDestroy(torpedo, ship));
    }

    [Fact]
    public void Checker_CachesTrie_Misses_AndReversedPairKey()
    {
        var data = new InMemoryCollisionDataSource();
        data.Add(CollisionTypes.Ship, CollisionTypes.Torpedo, 1, 2, 3, 4);
        data.Add(CollisionTypes.Ship, CollisionTypes.Torpedo, 1, 2, 3, 5); // same x,y,dx → existing dx branch
        data.Add(CollisionTypes.Torpedo, CollisionTypes.Ship, -1, -2, -3, -4); // reverse relative
        var checker = new PrecomputedCollisionChecker(data);

        var ship = new CollidableBody("s", CollisionTypes.Ship, new Vector(0, 0), new Vector(0, 0));
        var torpedo = new Torpedo("t", new Vector(1, 2), new Vector(3, 4), new Angle(0));

        Assert.True(checker.Collides(ship, torpedo));
        Assert.True(checker.Collides(ship, torpedo)); // cache hit
        Assert.True(checker.Collides(torpedo, ship)); // reverse args + PairKey order
        Assert.False(checker.Collides(
            ship,
            new Torpedo("miss", new Vector(9, 9), new Vector(0, 0), new Angle(0))));
    }

    [Fact]
    public void InMemory_EmptyKey_AndReversedTypes()
    {
        var data = new InMemoryCollisionDataSource();
        Assert.Empty(data.LoadSituations(CollisionTypes.Point, CollisionTypes.Ship));
        data.Add(CollisionTypes.Torpedo, CollisionTypes.Ship, 0, 0, 0, 0);
        Assert.Single(data.LoadSituations(CollisionTypes.Ship, CollisionTypes.Torpedo));
    }

    [Fact]
    public void FileFacade_EmptyLines_ReversedTypes_FallbackSameFile()
    {
        var dir = Path.Combine(Path.GetTempPath(), "collision-facade-" + Guid.NewGuid().ToString("N"));
        Directory.CreateDirectory(dir);
        try
        {
            File.WriteAllText(
                Path.Combine(dir, "point.txt"),
                "# comment\n\n  \n0 0 0 0\n");
            var facade = new FileCollisionDataFacade(dir);
            Assert.Single(facade.LoadSituations(CollisionTypes.Point, CollisionTypes.Point));
            // no point_ship.txt → fallback point.txt; reverse type order
            Assert.Single(facade.LoadSituations(CollisionTypes.Ship, CollisionTypes.Point));
        }
        finally
        {
            Directory.Delete(dir, recursive: true);
        }
    }

    [Fact]
    public void SpatialIndex_NegativeCoords_AndReversedIdPairKey()
    {
        var index = new UniformGridSpatialIndex(10, new Vector(5, 5));
        var a = new CollidableBody("z-id", CollisionTypes.Ship, new Vector(-3, -4), new Vector(0, 0));
        var b = new CollidableBody("a-id", CollisionTypes.Ship, new Vector(-3, -4), new Vector(0, 0));
        index.Insert(a);
        index.Insert(b);
        var pairs = index.CandidatePairs();
        Assert.Contains(pairs, p =>
            (p.Left.Id == "z-id" && p.Right.Id == "a-id") ||
            (p.Left.Id == "a-id" && p.Right.Id == "z-id"));
    }

    private static string FindCollisionDataDir()
    {
        var start = new DirectoryInfo(AppContext.BaseDirectory);
        var dir = start;
        while (dir is not null)
        {
            var candidate = Path.Combine(dir.FullName, "CollisionData");
            if (Directory.Exists(candidate) && File.Exists(Path.Combine(candidate, "ship_torpedo.txt")))
                return candidate;
            dir = dir.Parent;
        }

        throw new DirectoryNotFoundException("CollisionData not found from " + AppContext.BaseDirectory);
    }

    private sealed class DictCollidableBag
    {
        private readonly Dictionary<string, object> _props = new();

        public void Set(string name, object value) => _props[name] = value;

        public T Get<T>(string name) => (T)_props[name];
    }
}
