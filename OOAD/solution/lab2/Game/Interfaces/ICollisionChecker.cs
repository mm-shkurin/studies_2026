namespace Game.Interfaces;

/// <summary>Предвычисленная проверка пары (trie / 4 числа — id 17).</summary>
public interface ICollisionChecker
{
    bool Collides(ICollidable left, ICollidable right);
}
