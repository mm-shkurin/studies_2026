using Game.Commands;
using Game.Infrastructure;
using Game.Interfaces;
using Game.Models;
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Routing;

namespace Game.Endpoint;

/// <summary>
/// POST /login → LoginCommand. Контракт: ADR-0006. Транспорт за AspNetHttpFacade.
/// </summary>
public static class LoginEndpoint
{
    public const string Path = "/login";

    public static RouteHandlerBuilder MapLoginEndpoint(
        this WebApplication app,
        IUserDirectory directory,
        LoginSession session,
        ITokenIssuer issuer)
    {
        ArgumentNullException.ThrowIfNull(app);
        ArgumentNullException.ThrowIfNull(directory);
        ArgumentNullException.ThrowIfNull(session);
        ArgumentNullException.ThrowIfNull(issuer);

        return AspNetHttpFacade.MapPost(app, Path, async request =>
        {
            var body = await JsonSerializationFacade.DeserializeLoginRequestAsync(
                AspNetHttpFacade.Body(request));

            var attempt = new LoginAttemptResult();
            new LoginCommand(
                body.UserId,
                body.Secret,
                directory,
                session,
                issuer,
                attempt).Execute();

            Func<LoginAttemptResult, IResult>[] responses =
            [
                _ => AspNetHttpFacade.Unauthorized(),
                r => AspNetHttpFacade.JsonOk(
                    JsonSerializationFacade.SerializeLoginTokenResponse(
                        new LoginTokenResponse { Token = r.Token! }))
            ];

            return responses[Convert.ToInt32(attempt.Succeeded)](attempt);
        });
    }
}
