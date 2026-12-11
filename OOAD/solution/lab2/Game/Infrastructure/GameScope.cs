using System.Collections.Concurrent;
using App;
using App.Scopes;

namespace Game.Infrastructure;

/// <summary>
/// Дочерняя область IoC относительно текущего scope (LR2_PR1).
/// </summary>
public sealed class GameScope : IDisposable
{
    private readonly object _scope;
    private readonly object _gate = new();
    private readonly List<IDisposable> _owned = new();
    private readonly ConcurrentStack<ScopeLease> _leases = new();

    private int? _activeThreadId;
    private bool _disposed;

    /// <summary>Тестовый шов: подмена Resolve текущего scope (по умолчанию IoC).</summary>
    internal static Func<object> ResolveCurrentScope { get; set; } =
        static () => Ioc.Resolve<object>("IoC.Scope.Current");

    /// <summary>Тестовый шов: инициализация корня IoC (по умолчанию InitCommand).</summary>
    internal static Action InitializeRoot { get; set; } =
        static () => new InitCommand().Execute();

    static GameScope() => EnsureInitialized();

    /// <summary>Идемпотентная инициализация корня IoC (Common scopes).</summary>
    internal static void EnsureInitialized()
    {
        try
        {
            InitializeRoot();
        }
        catch
        {
            // уже инициализировано
        }
    }

    public GameScope()
    {
        _scope = Ioc.Resolve<object>("IoC.Scope.Create");
    }

    /// <summary>Параметризованная фабрика: каждый Resolve — новый экземпляр; владелец — вызывающий.</summary>
    public void Register(string key, Func<object[], object> factory)
    {
        ObjectDisposedException.ThrowIf(_disposed, this);
        ArgumentException.ThrowIfNullOrEmpty(key);
        ArgumentNullException.ThrowIfNull(factory);

        using (Activate())
        {
            Ioc.Resolve<ICommand>("IoC.Register", key, factory).Execute();
        }
    }

    /// <summary>Как Register, но IDisposable освобождаются при Dispose области.</summary>
    public void RegisterOwned(string key, Func<object[], object> factory)
    {
        ObjectDisposedException.ThrowIf(_disposed, this);
        ArgumentException.ThrowIfNullOrEmpty(key);
        ArgumentNullException.ThrowIfNull(factory);

        Register(key, args =>
        {
            var instance = factory(args);
            if (instance is IDisposable disposable)
            {
                lock (_owned)
                    _owned.Add(disposable);
            }

            return instance;
        });
    }

    public ScopeLease Activate()
    {
        ObjectDisposedException.ThrowIf(_disposed, this);

        lock (_gate)
        {
            var threadId = Environment.CurrentManagedThreadId;
            if (_activeThreadId is int active && active != threadId)
                throw new InvalidOperationException(
                    "GameScope is already activated on another thread.");

            object? previous = null;
            try
            {
                previous = ResolveCurrentScope();
            }
            catch
            {
                // нет текущего — Init уже создал root; Current должен быть
                previous = null;
            }

            Ioc.Resolve<ICommand>("IoC.Scope.Current.Set", _scope).Execute();
            _activeThreadId = threadId;

            var lease = new ScopeLease(this, previous);
            _leases.Push(lease);
            return lease;
        }
    }

    internal void Release(ScopeLease lease, object? previousScope)
    {
        lock (_gate)
        {
            if (!_leases.TryPeek(out var top) || !ReferenceEquals(top, lease))
                throw new InvalidOperationException("Scope leases must be disposed in LIFO order.");

            _leases.TryPop(out _);

            if (previousScope is not null)
                Ioc.Resolve<ICommand>("IoC.Scope.Current.Set", previousScope).Execute();

            if (_leases.IsEmpty)
                _activeThreadId = null;
        }
    }

    public void Dispose()
    {
        if (_disposed)
            return;

        _disposed = true;

        List<Exception> errors = new();
        lock (_owned)
        {
            for (var i = _owned.Count - 1; i >= 0; i--)
            {
                try
                {
                    _owned[i].Dispose();
                }
                catch (Exception ex)
                {
                    errors.Add(ex);
                }
            }

            _owned.Clear();
        }

        if (errors.Count > 0)
            throw new AggregateException(errors);
    }
}

public sealed class ScopeLease : IDisposable
{
    private readonly GameScope _owner;
    private readonly object? _previousScope;
    private bool _disposed;

    internal ScopeLease(GameScope owner, object? previousScope)
    {
        _owner = owner;
        _previousScope = previousScope;
    }

    public void Dispose()
    {
        if (_disposed)
            return;

        _disposed = true;
        _owner.Release(this, _previousScope);
    }
}
