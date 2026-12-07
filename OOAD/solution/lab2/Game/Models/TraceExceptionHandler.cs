using System.Diagnostics;
using App;
using Game.Interfaces;

namespace Game.Models;

/// <summary>Null Object / default для ошибок кванта: пишет в Trace (как Worker без handler).</summary>
public sealed class TraceExceptionHandler : IExceptionHandler
{
    public void Handle(ICommand failedCommand, Exception exception)
    {
        ArgumentNullException.ThrowIfNull(failedCommand);
        ArgumentNullException.ThrowIfNull(exception);

        try
        {
            Trace.TraceError(exception.ToString());
        }
        catch (Exception handlerEx)
        {
            Trace.TraceError(handlerEx.ToString());
        }
    }
}
