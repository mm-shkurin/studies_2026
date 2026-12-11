using System.Net;
using System.Text;
using System.Text.Json;
using Game.Endpoint;
using Game.Models;
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.TestHost;

namespace Tests;

public class LoginEndpointTests
{
    [Fact]
    public async Task PostLogin_Valid_ReturnsToken()
    {
        var directory = new InMemoryUserDirectory();
        directory.Register("alice", "secret");
        var session = new LoginSession();

        var builder = WebApplication.CreateBuilder();
        builder.WebHost.UseTestServer();
        await using var app = builder.Build();
        app.MapLoginEndpoint(directory, session, new OpaqueTokenIssuer());
        await app.StartAsync();

        var client = app.GetTestClient();
        using var response = await client.PostAsync(
            LoginEndpoint.Path,
            new StringContent("""{"userId":"alice","secret":"secret"}""", Encoding.UTF8, "application/json"));

        Assert.Equal(HttpStatusCode.OK, response.StatusCode);
        var json = await response.Content.ReadAsStringAsync();
        using var doc = JsonDocument.Parse(json);
        var token = doc.RootElement.GetProperty("token").GetString();
        Assert.False(string.IsNullOrWhiteSpace(token));
        Assert.Equal(token, session.Token);
        Assert.True(session.IsAuthorized);
    }

    [Fact]
    public async Task PostLogin_Invalid_Unauthorized_NoTokenBody()
    {
        var directory = new InMemoryUserDirectory();
        directory.Register("alice", "secret");
        var session = new LoginSession();

        var builder = WebApplication.CreateBuilder();
        builder.WebHost.UseTestServer();
        await using var app = builder.Build();
        app.MapLoginEndpoint(directory, session, new OpaqueTokenIssuer());
        await app.StartAsync();

        var client = app.GetTestClient();
        using var response = await client.PostAsync(
            LoginEndpoint.Path,
            new StringContent("""{"userId":"alice","secret":"nope"}""", Encoding.UTF8, "application/json"));

        Assert.Equal(HttpStatusCode.Unauthorized, response.StatusCode);
        var body = await response.Content.ReadAsStringAsync();
        Assert.DoesNotContain("token", body, StringComparison.OrdinalIgnoreCase);
        Assert.False(session.IsAuthorized);
    }

    [Fact]
    public async Task PostLogin_FailedRelogin_KeepsPriorToken()
    {
        var directory = new InMemoryUserDirectory();
        directory.Register("alice", "secret");
        var session = new LoginSession();
        var issuer = new OpaqueTokenIssuer();

        var builder = WebApplication.CreateBuilder();
        builder.WebHost.UseTestServer();
        await using var app = builder.Build();
        app.MapLoginEndpoint(directory, session, issuer);
        await app.StartAsync();

        var client = app.GetTestClient();
        using var ok = await client.PostAsync(
            LoginEndpoint.Path,
            new StringContent("""{"userId":"alice","secret":"secret"}""", Encoding.UTF8, "application/json"));
        Assert.Equal(HttpStatusCode.OK, ok.StatusCode);
        var kept = session.Token;

        using var bad = await client.PostAsync(
            LoginEndpoint.Path,
            new StringContent("""{"userId":"alice","secret":"bad"}""", Encoding.UTF8, "application/json"));

        Assert.Equal(HttpStatusCode.Unauthorized, bad.StatusCode);
        Assert.Equal(kept, session.Token);
        Assert.True(session.IsAuthorized);
    }
}
