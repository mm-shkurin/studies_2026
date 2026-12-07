using System.Text.Json;
using App;
using Game.Commands;
using Game.Infrastructure;
using Game.Models;
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Routing;

namespace Game.Endpoint;

/// <summary>
/// HTTP → ICommand. Контракт: ADR-0005.
/// POST /commands, header X-Game-Id, JSON body { "type": "...", ... }.
/// Транспорт — за AspNetHttpFacade; type→команда — словарь фабрик через IoC сервера.
/// </summary>
public static class CommandEndpoint
{
    public const string Path = "/commands";
    public const string GameIdHeader = "X-Game-Id";

    public static RouteHandlerBuilder MapCommandEndpoint(this WebApplication app, GameServer server)
    {
        ArgumentNullException.ThrowIfNull(app);
        ArgumentNullException.ThrowIfNull(server);

        server.EnsureServerCommandsRegistered();
        EnsureEndpointCommandMap(server);

        return AspNetHttpFacade.MapPost(app, Path, async request =>
        {
            ArgumentOutOfRangeException.ThrowIfEqual(server.IsAccepting ? 1 : 0, 0);

            var gameId = AspNetHttpFacade.Header(request, GameIdHeader);
            ArgumentException.ThrowIfNullOrEmpty(gameId);

            using var doc = await JsonDocument.ParseAsync(AspNetHttpFacade.Body(request));
            var type = doc.RootElement.TryGetProperty("type", out var typeEl)
                ? typeEl.GetString()
                : null;
            ArgumentException.ThrowIfNullOrEmpty(type);

            var command = ResolveCommand(type, doc.RootElement, gameId, server);
            Dispatch(command, gameId, server);
            return AspNetHttpFacade.Accepted();
        });
    }

    /// <summary>
    /// Карта type → фабрика в IoC (без switch по классам команд).
    /// </summary>
    internal static void EnsureEndpointCommandMap(GameServer server)
    {
        using (server.Scope.Activate())
        {
            Ioc.Resolve<ICommand>(
                "IoC.Register",
                "Endpoint.Commands.create",
                (object[] args) =>
                {
                    var body = (JsonElement)args[0];
                    var gameId = (string)args[1];
                    return Ioc.Resolve<ICommand>("Commands.CreateGame", BuildCreateJson(body, gameId));
                }
            ).Execute();

            Ioc.Resolve<ICommand>(
                "IoC.Register",
                "Endpoint.Commands.empty",
                (object[] _) => Ioc.Resolve<ICommand>("Commands.Empty")
            ).Execute();

            Ioc.Resolve<ICommand>(
                "IoC.Register",
                "Endpoint.Commands.soft-stop",
                (object[] _) => Ioc.Resolve<ICommand>("Commands.SoftStop")
            ).Execute();

            Ioc.Resolve<ICommand>(
                "IoC.Register",
                "Endpoint.Commands.hard-stop",
                (object[] _) => Ioc.Resolve<ICommand>("Commands.HardStop")
            ).Execute();
        }
    }

    internal static ICommand ResolveCommand(string type, JsonElement body, string gameId, GameServer server)
    {
        using (server.Scope.Activate())
        {
            var key = "Endpoint.Commands." + type;
            return Ioc.Resolve<ICommand>(key, body, gameId);
        }
    }

    internal static void Dispatch(ICommand command, string gameId, GameServer server)
    {
        var syncStops = new HashSet<Type> { typeof(SoftStopCommand), typeof(HardStopCommand) };
        var createTypes = new HashSet<Type> { typeof(CreateGameCommand) };

        syncStops
            .Where(t => t.IsInstanceOfType(command))
            .ToList()
            .ForEach(_ => command.Execute());

        createTypes
            .Where(t => t.IsInstanceOfType(command))
            .ToList()
            .ForEach(_ => server.Pool.GetWorker(server.ResolveWorkerIndex(gameId)).Receive(command));

        new object[] { command }
            .Where(c => !syncStops.Any(t => t.IsInstanceOfType(c)) && !createTypes.Any(t => t.IsInstanceOfType(c)))
            .Cast<ICommand>()
            .ToList()
            .ForEach(c => server.Pool.GetWorker(server.Catalog.GetRequired(gameId).WorkerIndex).Receive(c));
    }

    private static string BuildCreateJson(JsonElement body, string gameId)
    {
        var quantum = body.TryGetProperty("quantum", out var q) ? q.GetInt32() : 100;
        return JsonSerializationFacade.SerializeGameSpec(new GameSpec { GameId = gameId, Quantum = quantum });
    }
}
