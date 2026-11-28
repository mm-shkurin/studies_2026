using System.Collections.Concurrent;
using System.Reflection;
using System.Runtime.Loader;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;

namespace Game.Infrastructure;

/// <summary>
/// Компиляция исходников из .txt-шаблонов в делегаты. Кэш — только фабрики, не результаты Resolve.
/// </summary>
internal static class RuntimeCompiler
{
    private static readonly ConcurrentDictionary<string, Func<object[], object>> FactoryCache = new();
    private static readonly ConcurrentDictionary<string, Type> TypeCache = new();
    private static readonly object EmitGate = new();
    private static AssemblyLoadContext? _context;
    private static int _assemblySeq;

    public static Func<object[], object> GetOrCompileFactory(string cacheKey, string source, string factoryTypeName)
    {
        return FactoryCache.GetOrAdd(cacheKey, _ =>
        {
            var asm = Compile(source);
            var type = asm.GetType(factoryTypeName)
                ?? throw new InvalidOperationException($"Type not found: {factoryTypeName}");
            var method = type.GetMethod("Create", BindingFlags.Public | BindingFlags.Static)
                ?? throw new InvalidOperationException($"Create not found on {factoryTypeName}");

            return (Func<object[], object>)Delegate.CreateDelegate(typeof(Func<object[], object>), method);
        });
    }

    public static Type GetOrCompileType(string cacheKey, string source, string typeName)
    {
        return TypeCache.GetOrAdd(cacheKey, _ =>
        {
            var asm = Compile(source);
            return asm.GetType(typeName)
                ?? throw new InvalidOperationException($"Type not found: {typeName}");
        });
    }

    private static Assembly Compile(string source)
    {
        lock (EmitGate)
        {
            _context ??= new AssemblyLoadContext("GameGenerated", isCollectible: true);

            var tree = CSharpSyntaxTree.ParseText(source);
            var refs = BuildReferences();
            var compilation = CSharpCompilation.Create(
                $"GameGenerated_{Interlocked.Increment(ref _assemblySeq)}",
                [tree],
                refs,
                new CSharpCompilationOptions(OutputKind.DynamicallyLinkedLibrary));

            using var pe = new MemoryStream();
            var emit = compilation.Emit(pe);
            if (!emit.Success)
            {
                var errors = string.Join(Environment.NewLine,
                    emit.Diagnostics.Where(d => d.Severity == DiagnosticSeverity.Error));
                throw new InvalidOperationException("Template compilation failed:" + Environment.NewLine + errors);
            }

            pe.Position = 0;
            return _context.LoadFromStream(pe);
        }
    }

    private static List<MetadataReference> BuildReferences()
    {
        var result = new List<MetadataReference>();
        var seen = new HashSet<string>(StringComparer.OrdinalIgnoreCase);

        void Add(Assembly asm)
        {
            if (string.IsNullOrEmpty(asm.Location))
                return;
            if (!seen.Add(asm.Location))
                return;
            result.Add(MetadataReference.CreateFromFile(asm.Location));
        }

        Add(typeof(object).Assembly);
        Add(typeof(object).Assembly); // повтор — ветка duplicate Location
        Add(typeof(Console).Assembly);
        Add(typeof(Enumerable).Assembly);
        Add(typeof(App.ICommand).Assembly);
        Add(typeof(App.Scopes.InitCommand).Assembly);
        Add(typeof(Game.Commands.MoveCommand).Assembly);

        // Динамические сборки (пустой Location) — ветка early-return в Add.
        foreach (var asm in AppDomain.CurrentDomain.GetAssemblies())
        {
            if (string.IsNullOrEmpty(asm.Location))
                Add(asm);
        }

        var trusted = ((string?)AppContext.GetData("TRUSTED_PLATFORM_ASSEMBLIES"))?.Split(Path.PathSeparator)
            ?? Array.Empty<string>();
        foreach (var path in trusted)
        {
            var name = Path.GetFileNameWithoutExtension(path);
            if (name is "System.Runtime" or "netstandard" or "System.Collections"
                or "System.Linq" or "System.Private.CoreLib" or "System.Console")
            {
                if (seen.Add(path))
                    result.Add(MetadataReference.CreateFromFile(path));
            }
        }

        return result;
    }
}
