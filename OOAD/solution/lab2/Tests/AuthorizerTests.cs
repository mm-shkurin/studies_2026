using App;
using App.Scopes;
using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.IoC;
using Game.Models;
using Moq;

namespace Tests;

public class AuthorizerTests
{
    public AuthorizerTests()
    {
        new InitCommand().Execute();
    }

    [Fact]
    public void CheckPermission_Granted_ReturnsTrue()
    {
        IAuthorizer authorizer = new TreeAuthorizer();
        authorizer.Grant("user-1", "ship-1", GamePermissions.Shoot);

        Assert.True(authorizer.CheckPermission("user-1", "ship-1", GamePermissions.Shoot));
    }

    [Fact]
    public void CheckPermission_NotGranted_ReturnsFalse()
    {
        IAuthorizer authorizer = new TreeAuthorizer();

        Assert.False(authorizer.CheckPermission("user-1", "ship-1", GamePermissions.Move));
    }

    [Fact]
    public void Revoke_Existing_RemovesPermission()
    {
        IAuthorizer authorizer = new TreeAuthorizer();
        authorizer.Grant("user-1", "ship-1", GamePermissions.Shoot);
        authorizer.Revoke("user-1", "ship-1", GamePermissions.Shoot);

        Assert.False(authorizer.CheckPermission("user-1", "ship-1", GamePermissions.Shoot));
    }

    [Fact]
    public void Revoke_Missing_DoesNotThrow()
    {
        IAuthorizer authorizer = new TreeAuthorizer();

        var error = Record.Exception(
            () => authorizer.Revoke("user-1", "ship-1", GamePermissions.Shoot));

        Assert.Null(error);
    }

    [Fact]
    public void Grant_SamePermission_IsIdempotent()
    {
        IAuthorizer authorizer = new TreeAuthorizer();
        authorizer.Grant("user-1", "ship-1", GamePermissions.Move);
        authorizer.Grant("user-1", "ship-1", GamePermissions.Move);

        Assert.True(authorizer.CheckPermission("user-1", "ship-1", GamePermissions.Move));
    }

    [Fact]
    public void CheckPermission_DifferentActions_Independent()
    {
        IAuthorizer authorizer = new TreeAuthorizer();
        authorizer.Grant("user-1", "ship-1", GamePermissions.Shoot);
        authorizer.Grant("user-1", "ship-1", GamePermissions.Move);

        Assert.True(authorizer.CheckPermission("user-1", "ship-1", GamePermissions.Shoot));
        Assert.True(authorizer.CheckPermission("user-1", "ship-1", GamePermissions.Move));
        Assert.False(authorizer.CheckPermission("user-1", "ship-1", GamePermissions.Rotate));
    }

    [Fact]
    public void Authorized_Deny_Move_DoesNotExecute()
    {
        IAuthorizer authorizer = new TreeAuthorizer();
        var move = new Mock<ICommand>();

        new AuthorizedCommand(
            authorizer,
            "user-1",
            "ship-1",
            GamePermissions.Move,
            move.Object).Execute();

        move.Verify(c => c.Execute(), Times.Never);
    }

    [Fact]
    public void Authorized_Allow_Move_Executes()
    {
        IAuthorizer authorizer = new TreeAuthorizer();
        authorizer.Grant("user-1", "ship-1", GamePermissions.Move);
        var move = new Mock<ICommand>();

        new AuthorizedCommand(
            authorizer,
            "user-1",
            "ship-1",
            GamePermissions.Move,
            move.Object).Execute();

        move.Verify(c => c.Execute(), Times.Once);
    }

    [Fact]
    public void Authorized_Deny_Rotate_DoesNotExecute()
    {
        IAuthorizer authorizer = new TreeAuthorizer();
        var rotate = new Mock<ICommand>();

        new AuthorizedCommand(
            authorizer,
            "user-1",
            "ship-1",
            GamePermissions.Rotate,
            rotate.Object).Execute();

        rotate.Verify(c => c.Execute(), Times.Never);
    }

    [Fact]
    public void Authorized_Allow_Rotate_Executes()
    {
        IAuthorizer authorizer = new TreeAuthorizer();
        authorizer.Grant("user-1", "ship-1", GamePermissions.Rotate);
        var rotate = new Mock<ICommand>();

        new AuthorizedCommand(
            authorizer,
            "user-1",
            "ship-1",
            GamePermissions.Rotate,
            rotate.Object).Execute();

        rotate.Verify(c => c.Execute(), Times.Once);
    }

    [Fact]
    public void Authorized_Deny_ShootMacro_DoesNotExecuteChildren()
    {
        IAuthorizer authorizer = new TreeAuthorizer();
        var checkAmmo = new Mock<ICommand>();
        var create = new Mock<ICommand>();
        var start = new Mock<ICommand>();
        var shootMacro = new MacroCommand([checkAmmo.Object, create.Object, start.Object]);

        new AuthorizedCommand(
            authorizer,
            "user-1",
            "ship-1",
            GamePermissions.Shoot,
            shootMacro).Execute();

        checkAmmo.Verify(c => c.Execute(), Times.Never);
        create.Verify(c => c.Execute(), Times.Never);
        start.Verify(c => c.Execute(), Times.Never);
    }

    [Fact]
    public void Authorized_Allow_ShootMacro_ExecutesChildren()
    {
        IAuthorizer authorizer = new TreeAuthorizer();
        authorizer.Grant("user-1", "ship-1", GamePermissions.Shoot);
        var checkAmmo = new Mock<ICommand>();
        var create = new Mock<ICommand>();
        var start = new Mock<ICommand>();
        var shootMacro = new MacroCommand([checkAmmo.Object, create.Object, start.Object]);

        new AuthorizedCommand(
            authorizer,
            "user-1",
            "ship-1",
            GamePermissions.Shoot,
            shootMacro).Execute();

        checkAmmo.Verify(c => c.Execute(), Times.Once);
        create.Verify(c => c.Execute(), Times.Once);
        start.Verify(c => c.Execute(), Times.Once);
    }

    [Fact]
    public void GameScope_Register_GrantCheckAuthorized_Works()
    {
        IAuthorizer authorizer = new TreeAuthorizer();
        var move = new Mock<ICommand>();

        using var scope = new GameScope();
        using (scope.Activate())
        {
            new RegisterIoCDependencyAuthorizer(authorizer).Execute();

            Ioc.Resolve<ICommand>(
                "Game.Authorizer.Grant",
                "user-1",
                "ship-1",
                GamePermissions.Move).Execute();

            Assert.True(Ioc.Resolve<bool>(
                "Game.Authorizer.Check",
                "user-1",
                "ship-1",
                GamePermissions.Move));

            Ioc.Resolve<ICommand>(
                "Commands.Authorized",
                "user-1",
                "ship-1",
                GamePermissions.Move,
                move.Object).Execute();
        }

        move.Verify(c => c.Execute(), Times.Once);
    }
}
