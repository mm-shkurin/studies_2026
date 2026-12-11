using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Game.Models;

namespace Tests;

public class LoginCommandTests
{
    public LoginCommandTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void Execute_ValidCredentials_IssuesTokenAndAuthorizes()
    {
        var directory = new InMemoryUserDirectory();
        directory.Register("alice", "secret");
        var session = new LoginSession();
        var attempt = new LoginAttemptResult();

        new LoginCommand(
            "alice",
            "secret",
            directory,
            session,
            new OpaqueTokenIssuer(),
            attempt).Execute();

        Assert.True(attempt.Succeeded);
        Assert.False(string.IsNullOrWhiteSpace(attempt.Token));
        Assert.True(session.IsAuthorized);
        Assert.Equal(attempt.Token, session.Token);
    }

    [Fact]
    public void Execute_InvalidCredentials_NoToken()
    {
        var directory = new InMemoryUserDirectory();
        directory.Register("alice", "secret");
        var session = new LoginSession();
        var attempt = new LoginAttemptResult();

        new LoginCommand(
            "alice",
            "wrong",
            directory,
            session,
            new OpaqueTokenIssuer(),
            attempt).Execute();

        Assert.False(attempt.Succeeded);
        Assert.Null(attempt.Token);
        Assert.False(session.IsAuthorized);
        Assert.Null(session.Token);
    }

    [Fact]
    public void Execute_FailedRelogin_KeepsExistingSession()
    {
        var directory = new InMemoryUserDirectory();
        directory.Register("alice", "secret");
        var session = new LoginSession();
        var issuer = new OpaqueTokenIssuer();

        var first = new LoginAttemptResult();
        new LoginCommand("alice", "secret", directory, session, issuer, first).Execute();
        var kept = session.Token;

        var second = new LoginAttemptResult();
        new LoginCommand("alice", "wrong", directory, session, issuer, second).Execute();

        Assert.False(second.Succeeded);
        Assert.Null(second.Token);
        Assert.True(session.IsAuthorized);
        Assert.Equal(kept, session.Token);
    }

    [Fact]
    public void GameScope_RegisterLogin_ResolvesAttempt()
    {
        var directory = new InMemoryUserDirectory();
        directory.Register("bob", "pwd");
        var session = new LoginSession();

        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyLogin(directory, session, new OpaqueTokenIssuer()).Execute();

            var attempt = Ioc.Resolve<LoginAttemptResult>("Commands.Login", "bob", "pwd");

            Assert.True(attempt.Succeeded);
            Assert.False(string.IsNullOrWhiteSpace(attempt.Token));
            Assert.Equal(attempt.Token, session.Token);
        }
    }
}
