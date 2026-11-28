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
/// HTTP → сразу ICommand. Контракт: ADR-0005.
/// POST /commands, header X-Game-Id, JSON body { "type": "...", ... }.
/// </summary>
public static class CommandEndpoint
{
    public const string Path = "/commands";
    public const string GameIdHeader = "X-Game-Id";

    public static RouteHandlerBuilder MapCommandEndpoint(this WebApplication app, GameServer server)
    {
        ArgumentNullException.ThrowIfNull(app);
        ArgumentNullException.ThrowIfNull(server);

        return app.MapPost(Path, async (HttpRequest request) =>
        {
            ArgumentOutOfRangeException.ThrowIfEqual(server.IsAccepting ? 1 : 0, 0);

            var gameId = request.Headers[GameIdHeader].ToString();
            ArgumentException.ThrowIfNullOrEmpty(gameId);

            using var doc = await JsonDocument.ParseAsync(request.Body);
            var type = doc.RootElement.TryGetProperty("type", out var typeEl)
                ? typeEl.GetString()
                : null;
            ArgumentException.ThrowIfNullOrEmpty(type);

            var command = ResolveCommand(type, doc.RootElement, gameId, server);
            Dispatch(command, gameId, server);
            return Results.Accepted();
        });
    }

    internal static ICommand ResolveCommand(string type, JsonElement body, string gameId, GameServer server) =>
        type switch
        {
            "create" => new CreateGameCommand(BuildCreateJson(body, gameId), server),
            "empty" => new EmptyCommand(),
            "soft-stop" => new SoftStopCommand(server),
            "hard-stop" => new HardStopCommand(server),
            _ => throw new InvalidOperationException($"Unknown command type '{type}'.")
        };

    internal static void Dispatch(ICommand command, string gameId, GameServer server)
    {
        switch (command)
        {
            case SoftStopCommand:
            case HardStopCommand:
                command.Execute();
                return;
            case CreateGameCommand:
                server.Pool.GetWorker(server.ResolveWorkerIndex(gameId)).Receive(command);
                return;
            default:
                server.Pool.GetWorker(server.Catalog.GetRequired(gameId).WorkerIndex).Receive(command);
                return;
        }
    }

    private static string BuildCreateJson(JsonElement body, string gameId)
    {
        var quantum = body.TryGetProperty("quantum", out var q) ? q.GetInt32() : 100;
        return new GameSpec { GameId = gameId, Quantum = quantum }.ToJson();
    }
}
