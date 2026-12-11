using System.Net;
using System.Net.Http.Json;
using System.Text;
using Game.Endpoint;
using Game.Infrastructure;
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.TestHost;

namespace Tests;

public class CommandEndpointTests
{
    [Fact]
    public async Task PostCommands_Create_Accepted_AndCatalogHasGame()
    {
        var options = WorkerOptions.FromJson("""{ "WorkerCount": 2, "QueueCapacity": 16 }""");
        using var server = new GameServer(options);
        server.Start();

        var builder = WebApplication.CreateBuilder();
        builder.WebHost.UseTestServer();
        await using var app = builder.Build();
        app.MapCommandEndpoint(server);
        await app.StartAsync();

        var client = app.GetTestClient();
        using var request = new HttpRequestMessage(HttpMethod.Post, CommandEndpoint.Path)
        {
            Content = new StringContent("""{"type":"create","quantum":20}""", Encoding.UTF8, "application/json")
        };
        request.Headers.Add(CommandEndpoint.GameIdHeader, "ep-1");

        var response = await client.SendAsync(request);

        Assert.Equal(HttpStatusCode.Accepted, response.StatusCode);

        // CreateGame выполняется на Worker — подождать маркер
        var deadline = DateTime.UtcNow + TimeSpan.FromSeconds(2);
        while (DateTime.UtcNow < deadline && server.Catalog.Count == 0)
            await Task.Delay(20);

        Assert.True(server.Catalog.TryGet("ep-1", out var placement));
        Assert.Equal(20, placement!.Scheduler.Quantum);
    }
}
