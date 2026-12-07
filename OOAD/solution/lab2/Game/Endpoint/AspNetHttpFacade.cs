using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Routing;

namespace Game.Endpoint;

/// <summary>
/// Facade над ASP.NET Minimal API / Kestrel: снаружи курса — «принять HTTP → обработать»,
/// детали WebApplication/HttpRequest остаются внутри (CODE_STYLE / Praktika Facade).
/// </summary>
public static class AspNetHttpFacade
{
    public static RouteHandlerBuilder MapPost(
        WebApplication app,
        string path,
        Func<HttpRequest, Task<IResult>> handler)
    {
        ArgumentNullException.ThrowIfNull(app);
        ArgumentException.ThrowIfNullOrEmpty(path);
        ArgumentNullException.ThrowIfNull(handler);
        return app.MapPost(path, handler);
    }

    public static string Header(HttpRequest request, string name)
    {
        ArgumentNullException.ThrowIfNull(request);
        ArgumentException.ThrowIfNullOrEmpty(name);
        return request.Headers[name].ToString();
    }

    public static Stream Body(HttpRequest request)
    {
        ArgumentNullException.ThrowIfNull(request);
        return request.Body;
    }

    public static IResult Accepted() => Results.Accepted();

    public static IResult JsonOk(string json) =>
        Results.Content(json, "application/json", statusCode: StatusCodes.Status200OK);

    public static IResult Unauthorized() => Results.Unauthorized();
}
