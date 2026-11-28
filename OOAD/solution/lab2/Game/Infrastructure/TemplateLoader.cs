using System.Reflection;

namespace Game.Infrastructure;

internal static class TemplateLoader
{
    private static readonly Assembly Assembly = typeof(TemplateLoader).Assembly;

    public static string Load(string fileName)
    {
        var resourceName = Assembly.GetManifestResourceNames()
            .FirstOrDefault(n => n.EndsWith(fileName, StringComparison.OrdinalIgnoreCase));

        if (resourceName is null)
        {
            var path = Path.Combine(AppContext.BaseDirectory, "Templates", fileName);
            if (File.Exists(path))
                return File.ReadAllText(path);

            throw new FileNotFoundException($"Template not found: {fileName}");
        }

        using var stream = Assembly.GetManifestResourceStream(resourceName)
            ?? throw new FileNotFoundException($"Template stream missing: {fileName}");
        using var reader = new StreamReader(stream);
        return reader.ReadToEnd();
    }
}
