# Карта пары — id 6

| Секция | Якорь | Функция | Must preserve |
|---|---|---|---|
| Оргблок / задолженности | summary §1 | aside | не по теме Macro/IoC |
| Повтор Command + композиция | summary §2; raw ~26–28 | frames | все композиции = `ICommand`; раннеру безразлично |
| Мотивация Macro (топливо / коллизии) | summary §3; raw ~44–57 | defines / example | состав Move зависит от правил игры |
| TDD MacroCommandTest (AAA, mocks) | summary §4; raw ~62–131 | procedure / example | verify execute; порядок — открытый вопрос |
| Реализация Macro / SimpleMacro | summary §5–6; raw ~136–198 | procedure | массив → последовательный `execute`; имя `SimpleMacroCommand` |
| Исключение прерывает хвост | summary §7; raw ~202–221 | procedure | cmd2 throws → cmd3 не вызывается |
| Пустой набор команд | summary §8; raw ~231–272 | factual | пустой список — нормально, без исключения |
| Итог Macro vs примитивы | summary §9; raw ~251–258 | contrasts / recap | простые vs составные; сборка при конструировании игры |
| IoC-мотивация / пул / OCP | summary §10; raw ~278–339 | frames / forbids | `new`→пул ломает OCP; константная скорость разработки |
| GoF порождающие + критика | summary §10; raw ~341–352 | aside / contrasts | не догма; composition over inheritance |
| IoC Resolve / Register / Init | raw ~358–575 (summary обрезан) | procedure | `Resolve(имя, args)`; Register + Init; клиент без класса Macro |
| Singleton как антипаттерн | raw ~643–651 | forbids | Singleton плох; lifecycle ≠ Singleton |
