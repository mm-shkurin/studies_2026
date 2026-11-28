using System.Diagnostics;
using System.Threading.Channels;
using App;
using Game.Interfaces;

namespace Game.Infrastructure;

public sealed class Worker : ICommandReceiver, IDisposable
{
    private readonly Channel<ICommand> _queue;
    private readonly Action<ICommand, Exception>? _onError;
    private Thread? _thread;
    private volatile bool _accepting = true;
    private int _started;

    public Worker(int queueCapacity, Action<ICommand, Exception>? onError = null)
    {
        if (queueCapacity <= 0)
            throw new ArgumentOutOfRangeException(nameof(queueCapacity));

        _onError = onError;
        // Wait + TryWrite: при полной очереди TryWrite возвращает false (неблокирующий TrySend).
        _queue = Channel.CreateBounded<ICommand>(new BoundedChannelOptions(queueCapacity)
        {
            FullMode = BoundedChannelFullMode.Wait,
            SingleReader = true,
            SingleWriter = false,
            AllowSynchronousContinuations = false
        });
    }

    public void Start()
    {
        if (Interlocked.Exchange(ref _started, 1) == 1)
            return;

        _thread = new Thread(Run)
        {
            IsBackground = true,
            Name = "GameWorker"
        };
        _thread.Start();
    }

    public bool TrySend(ICommand command)
    {
        ArgumentNullException.ThrowIfNull(command);

        if (!_accepting)
            return false;

        return _queue.Writer.TryWrite(command);
    }

    public void Receive(ICommand command)
    {
        if (!TrySend(command))
            throw new InvalidOperationException("Worker queue is full or closed.");
    }

    public void Complete()
    {
        _accepting = false;
        _queue.Writer.TryComplete();
    }

    public bool Join(TimeSpan timeout)
    {
        var thread = _thread;
        if (thread is null)
            return true;

        return thread.Join(timeout);
    }

    public void Dispose()
    {
        if (_started == 0)
            Start();

        Complete();
        _thread?.Join();
    }

    private void Run()
    {
        while (_queue.Reader.WaitToReadAsync().AsTask().GetAwaiter().GetResult())
        {
            while (_queue.Reader.TryRead(out var command))
            {
                try
                {
                    command.Execute();
                }
                catch (Exception ex)
                {
                    try
                    {
                        if (_onError is not null)
                            _onError(command, ex);
                        else
                            Trace.TraceError(ex.ToString());
                    }
                    catch (Exception handlerEx)
                    {
                        Trace.TraceError(handlerEx.ToString());
                    }
                }
            }
        }
    }
}
