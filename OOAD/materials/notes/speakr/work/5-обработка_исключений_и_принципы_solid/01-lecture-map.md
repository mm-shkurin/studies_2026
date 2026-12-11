# Карта пары — id 5

Сначала структура, потом сжатие. Метка функции — что делает кусок, не «часть 1».
Длительность ~1:22; summary покрывает §1–10 (SOLID + ресурсы/RAII), но **обрывается рано**: в raw после RAII/C++ идут Optional/инварианты, Command + Event Loop и реестр exception-handler (до ~строки 705).

| Секция | Якорь (summary § / raw) | Функция | Must preserve |
|---|---|---|---|
| Вступление: исходный код библиотеки | summary §1; raw: интерполируется, пол-реквеста | aside | Ошибка в сообщении исключения (строка не интерполируется); шутка про PR с удалением файлов — не ядро пары |
| Рамка следующей ЛР / предметная область | summary §2; raw: лабораторной, кораблики, топливо | frames | Тема = обработка исключительных ситуаций через SOLID; домен — флотилии 3×3; примеры: нет топлива, столкновение, нельзя прочитать свойства |
| Повтор SOLID: SRP + абстракция | summary §3; raw: Single responsibility, одной абстракции | defines | Множество объектов ПрО → ровно одна абстракция; полнота гарантируется только при одном объекте в множестве; абстракция = слово/последовательность символов формального языка |
| Повтор SOLID: OCP как идеология | summary §3; raw: открытости-закрытости, дописывать | defines | Код лучше дописывать, не переписывать; иначе кривая сложности экспоненциальна (отсылка к лекции 1) |
| SRP/OCP vs LSP/ISP/DIP | summary §3; raw: идеологических, инструментальные | contrasts | SRP и OCP — идеологические; LSP/ISP/DIP — инструментальные («подстановка в тождество») |
| LSP: воронка | summary §3; raw: воронку, горлышко, носик | example | Аналогия: замена воронки допустима, если горлышко не уже и носик не шире |
| ISP: маленькие интерфейсы | summary §3; raw: маленьких интерфейсов, NotImplemented | forbids | Много маленьких лучше одного большого; `NotImplemented` / «не поддерживается» — признак нарушения |
| DIP: корабли vs БД | summary §3; raw: верхнеуровневая, Пасгрейска, Монгодибе | example | Логика движения не должна меняться при смене PostgreSQL→Mongo; абстракция через интерфейсы |
| Карточный домик | summary §3; raw: карточный домик | recap | Нарушение одного SOLID валит остальные |
| Антипример Base/MyMethod + catch x1/x2 | summary §4–5; raw: Concrete1, MyMethod, x1, x2 | example | Интерфейс `Base.f(R)`; catch по конкретным типам; проблемы: неустойчивость к новым исключениям; нет `Dispose` |
| Ресурс = ограниченное время жизни | summary §4; raw: ресурсом, Closable, iDisposable | defines | Большие данные / соединение с БД; Java `Closeable.close` / C# `IDisposable.Dispose` [STT: имена методов перепутаны в одной фразе] |
| Лесенка catch → OCP + LSP + инкапсуляция | summary §6; raw: лесенку, Concrete2, MongoDB | contrasts | Новые Concrete → правка лесенки (OCP); различение по типам исключений (LSP); заглядывание внутрь реализаций (инкапсуляция) [STT: «интерсуляция»] |
| Опасность иерархии исключений | summary §6; raw: x5 является наследником, лесенке | forbids | Если `x5 <: x1`, catch `x1` съест исключение Concrete2 как «как будто Concrete1» |
| Единообразный catch Exception + handler | summary §7; raw: базовый класс, exception, хендлер | procedure | Перехват по базовому `Exception` + единый handler; устройство handler — позже на паре |
| Dispose + дублирование → finally | summary §8; raw: дублирования, finally, Фауэра | procedure | Dispose и на успехе, и на ошибке; дублирование ⇒ SRP + расходящиеся изменения (Fowler); `finally` выполняется всегда, в т.ч. до `return` |
| Два ресурса: порядок и OOM | summary §9; raw: обратном порядке, out of memory | example | Dispose в обратном порядке создания; OOM на создании R2 → до `finally` не доходят → утечка R1 |
| Вложенные try как антипаттерн | summary §9; raw: лесенку двигать уже вправо | forbids | Ручная вложенность try/catch при N ресурсах нечитаема |
| RAII кросс-языково | summary §10; raw: Quision, using, try with resources, ContextManager | defines | Протокол входа/выхода; C# `using` / Java try-with-resources / Python ContextManager (`exit`) / C++ умные указатели |
| C++: стек vs куча, деструктор | summary §10; raw: стеке, Delete, деструктор, автоптр | procedure | `new`/`delete` + исключение между ними = фатальная утечка без GC; привязка к объекту на стеке (ctor/dtor / auto_ptr) |
| Почему handler нельзя зашить в низ | raw ~350–360 (нет в summary) | frames | Обработка зависит от конфигурации (очереди, messaging); иначе неустойчивость к новым типам исключений/вариантов обработки |
| Optional / monads (aside) | raw ~378–396 (нет в summary) | aside | Optional/Either как альтернатива null; не ядро про исключения SOLID, но связка «отсутствие значения» |
| Инвариант / положительные числа | raw ~435–478 (нет в summary) | aside | Конструктор проверяет инвариант класса; билдер/фабрика не заменяют инвариант |
| Command + очередь + Event Loop | raw ~495–531 (нет в summary) | frames | Игра = последовательность команд (`iCommand`); `blocking collection`; Event Loop: пока нет стопа — dequeue + execute; команда может докинуть команду |
| Exception handler как стратегия | raw ~537–643 (нет в summary) | procedure | Handler(command, exception) → команда-фикс; реестр стратегий (словарь тип команды → тип исключения → λ); IoC/exception-handler register; default / отложенная стратегия |
| Пример repeat handler | raw ~677–702 (нет в summary) | example | `MoveCommand` + `GetPositionException` → `RepeatCommand` обратно в очередь; [STT: «Event Club», «положить очередь 7 дней»] |

Функции: `frames` · `defines` · `procedure` · `example` · `contrasts` · `forbids` · `recap` · `aside`.
