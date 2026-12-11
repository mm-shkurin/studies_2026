using System.Reflection;
using System.Text;
using App;

namespace Game.Infrastructure;

/// <summary>
/// Регистрация адаптеров и фабрик команд из .txt-шаблонов (Praktika + LR2_PR1).
/// </summary>
public static class AutoRegistrar
{
    public static void RegisterAll(Assembly assembly)
    {
        ArgumentNullException.ThrowIfNull(assembly);

        foreach (var commandType in assembly.GetTypes().Where(IsRegistrableCommand))
        {
            var ctor = commandType.GetConstructors().Single(c => c.GetParameters().Length == 1);
            var iface = ctor.GetParameters()[0].ParameterType;
            if (!iface.IsInterface)
                continue;

            EnsureAdapterRegistered(iface);
            EnsureCommandFactoryRegistered(commandType, iface);
        }
    }

    public static string CommandDependencyKey(Type commandType)
        => "Commands." + Underscore(commandType.FullName!);

    public static string AdapterDependencyKey(Type interfaceType)
        => "Adapters." + Underscore(interfaceType.FullName!);

    private static bool IsRegistrableCommand(Type type)
    {
        if (type.IsAbstract || type.IsInterface)
            return false;
        if (!typeof(ICommand).IsAssignableFrom(type))
            return false;
        if (!type.Name.EndsWith("Command", StringComparison.Ordinal))
            return false;

        var ctors = type.GetConstructors();
        var singleIfaceCtors = ctors.Where(c =>
        {
            var p = c.GetParameters();
            return p.Length == 1 && p[0].ParameterType.IsInterface;
        }).ToList();

        if (singleIfaceCtors.Count != 1)
            return false;

        // Адаптер из .txt — только property-bag (IMovingObject / IRotatingObject).
        // Интерфейсы с методами (ICommandInjectable.Inject) — вне AutoRegistrar.
        var iface = singleIfaceCtors[0].GetParameters()[0].ParameterType;
        return !iface.GetMethods(BindingFlags.Public | BindingFlags.Instance)
            .Any(m => !m.IsSpecialName);
    }

    /// <summary>Публичная регистрация адаптера интерфейса из `.txt` (для IShooter и т.п.).</summary>
    public static void EnsureAdapter(Type iface)
    {
        ArgumentNullException.ThrowIfNull(iface);
        EnsureAdapterRegistered(iface);
    }

    private static void EnsureAdapterRegistered(Type iface)
    {
        var adapterKey = AdapterDependencyKey(iface);
        var adapterClassName = Underscore(iface.FullName!) + "Adapter";

        var propBlocks = new StringBuilder();
        AllProperties(iface).ToList().ForEach(prop =>
        {
            var templateName = prop.CanWrite ? "adapter_property_getset.txt" : "adapter_property_get.txt";
            var block = TemplateLoader.Load(templateName)
                .Replace("{{PropertyType}}", FormatType(prop.PropertyType), StringComparison.Ordinal)
                .Replace("{{PropertyName}}", prop.Name, StringComparison.Ordinal);
            propBlocks.AppendLine(block);
        });

        var usings = CollectUsings(iface);
        var factoryClass = adapterClassName + "Factory";
        var combined = TemplateLoader.Load("adapter_with_factory.txt")
            .Replace("{{Usings}}", usings, StringComparison.Ordinal)
            .Replace("{{AdapterClassName}}", adapterClassName, StringComparison.Ordinal)
            .Replace("{{FactoryClassName}}", factoryClass, StringComparison.Ordinal)
            .Replace("{{InterfaceFullName}}", FormatType(iface), StringComparison.Ordinal)
            .Replace("{{Properties}}", propBlocks.ToString(), StringComparison.Ordinal);

        var factory = RuntimeCompiler.GetOrCompileFactory(
            "adapter:" + iface.FullName,
            combined,
            "Game.Generated." + factoryClass);

        Ioc.Resolve<ICommand>("IoC.Register", adapterKey, factory).Execute();
    }

    private static IEnumerable<PropertyInfo> AllProperties(Type iface) =>
        new[] { iface }
            .Concat(iface.GetInterfaces())
            .SelectMany(i => i.GetProperties())
            .GroupBy(p => p.Name, StringComparer.Ordinal)
            .Select(g => g.First());

    private static void EnsureCommandFactoryRegistered(Type commandType, Type iface)
    {
        var commandKey = CommandDependencyKey(commandType);
        var factoryClass = Underscore(commandType.FullName!) + "Factory";
        var usings = string.Join(Environment.NewLine,
            CollectUsingSet(commandType).Concat(CollectUsingSet(iface)).Distinct()
                .Select(u => "using " + u + ";"));

        var factorySource = TemplateLoader.Load("command_factory.txt")
            .Replace("{{Usings}}", usings, StringComparison.Ordinal)
            .Replace("{{FactoryClassName}}", factoryClass, StringComparison.Ordinal)
            .Replace("{{InterfaceFullName}}", FormatType(iface), StringComparison.Ordinal)
            .Replace("{{AdapterKey}}", AdapterDependencyKey(iface), StringComparison.Ordinal)
            .Replace("{{CommandFullName}}", FormatType(commandType), StringComparison.Ordinal);

        var factory = RuntimeCompiler.GetOrCompileFactory(
            "commandFactory:" + commandType.FullName,
            factorySource,
            "Game.Generated." + factoryClass);

        Ioc.Resolve<ICommand>("IoC.Register", commandKey, factory).Execute();
    }

    private static string CollectUsings(Type iface)
        => string.Join(Environment.NewLine, CollectUsingSet(iface).Select(u => "using " + u + ";"));

    private static IEnumerable<string> CollectUsingSet(Type type)
    {
        var set = new HashSet<string> { "App" };
        if (!string.IsNullOrEmpty(type.Namespace))
            set.Add(type.Namespace);

        AllProperties(type)
            .Select(p => p.PropertyType.Namespace)
            .Where(ns => !string.IsNullOrEmpty(ns))
            .ToList()
            .ForEach(ns => set.Add(ns!));

        type.GetInterfaces()
            .Select(i => i.Namespace)
            .Where(ns => !string.IsNullOrEmpty(ns))
            .ToList()
            .ForEach(ns => set.Add(ns!));

        return set;
    }

    private static string Underscore(string fullName)
        => fullName.Replace('.', '_').Replace('+', '_');

    internal static string FormatType(Type type)
    {
        if (!type.IsGenericType)
            return type.FullName!.Replace('+', '.');

        var name = type.GetGenericTypeDefinition().FullName!;
        name = name[..name.IndexOf('`')];
        var args = string.Join(", ", type.GetGenericArguments().Select(FormatType));
        return $"{name.Replace('+', '.')}<{args}>";
    }
}
