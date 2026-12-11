# Паттерны и термины — id 5

| Термин | Смысл на паре | class | Якорь |
|---|---|---|---|
| SRP | Множество объектов ПрО → ровно одна абстракция | definition | C2 |
| Абстракция | Слово / последовательность символов формального языка (интерфейс, класс) | definition | C3 |
| OCP | Дописывать код, не переписывать; иначе экспоненциальная сложность | definition | C4 |
| Идеологические vs инструментальные SOLID | SRP+OCP идеология; LSP/ISP/DIP — «подстановка»/проверка | factual | C5 |
| LSP | Единообразная обработка по ссылке на базовый тип; аналогия «воронка» | definition | C6, C13 |
| ISP | Много маленьких интерфейсов; `NotImplemented` = запах нарушения | ban | C7 |
| DIP | Верхний уровень не зависит от нижнего; корабли ≠ детали БД | definition | C8 |
| Карточный домик | Один нарушенный SOLID валит остальные | factual | C9 |
| Ресурс | Объект с ограниченным временем жизни (данные / соединение) | definition | C10 |
| `Closeable` / `IDisposable` | Протокол освобождения (Java close / C# Dispose) | definition | C10 |
| Лесенка catch | Catch по конкретным типам исключений разных Concrete | ban | C12–C15 |
| Единый handler | `catch (Exception)` → делегирование handler | procedural | C16 |
| `finally` | Гарантированное выполнение освобождения, в т.ч. до `return` | procedural | C17 |
| Расходящиеся изменения | Следствие дублирования (отсылка к Fowler) | factual | C17 |
| Обратный порядок Dispose | R2 затем R1 при создании R1→R2 | procedural | C18 |
| OOM на втором ресурсе | Исключение до `finally` → утечка первого ресурса | example | C19 |
| RAII | Захват ресурса = инициализация; протокол входа/выхода | definition | C21 |
| `using` / try-with-resources / ContextManager | Языковой сахар RAII | procedural | C22 |
| Умные указатели | C++: ctor/dtor (auto_ptr) привязывают lifetime к стеку | procedural | C22, C23 |
| Command (`iCommand`) | Атомарные действия игры; очередь + возможная генерация команд | procedural | C25 |
| Event Loop | Пока нет стопа: dequeue → execute | procedural | C25, C26 |
| Exception handler / register | По (тип команды, тип исключения) → команда-фикс; IoC-подобная регистрация | procedural | C26, C27 |
| Default / отложенная стратегия | Fallback handler; «подождать и повторить» | procedural | C27 |
| `RepeatCommand` | Пример команды, возвращаемой handler'ом в очередь | example | C28 |
| Инвариант класса | Проверяется конструктором (aside про положительные числа) | definition | C30 |
