using Game.Interfaces;

namespace Game.Models;

public sealed class InMemoryUserDirectory : IUserDirectory
{
    private static readonly StringComparer Comparer = StringComparer.Ordinal;

    private readonly HashSet<string> _credentials = new(Comparer);

    public void Register(string userId, string secret) =>
        _credentials.Add(Key(userId, secret));

    public bool Accepts(string userId, string secret) =>
        _credentials.Contains(Key(userId, secret));

    private static string Key(string userId, string secret)
    {
        ArgumentException.ThrowIfNullOrEmpty(userId);
        ArgumentException.ThrowIfNullOrEmpty(secret);
        return string.Join('\u001f', userId, secret);
    }
}
