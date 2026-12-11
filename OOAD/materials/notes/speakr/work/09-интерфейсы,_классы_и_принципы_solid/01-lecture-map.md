# Карта пары — id 9

Сначала структура, потом сжатие. Метка функции — что делает кусок, не «часть 1».

| Секция | Якорь (summary § / raw) | Функция | Must preserve |
|---|---|---|---|
| Программа и роль C# | summary §1; raw ~7–13 | frames | программа = конечная последовательность символов / отображение; C# — инструмент, не цель курса |
| Интерфейс vs класс | summary §2; raw ~18–26, 150–151 | defines / contrasts | интерфейс — контракт без реализации; класс — реализация; разные ключевые слова |
| IStack, generics, нельзя `new` интерфейса | summary §3; raw ~28–46 | defines / forbids / example | `push`/`pop`; темплейты vs динамический полиморфизм; интерфейс не инстанцируется |
| ArrayStack / LinkedList / ThreadSafe | summary §4–5; raw ~59–95 | example / procedure | разные реализации одного контракта; race condition; цена потокобезопасности |
| Алгоритм скобок без смены кода | summary §6; raw ~108–146 | example / contrasts | смена реализации стека (в т.ч. ThreadSafe) не меняет алгоритм-потребитель |
| Модельная флотилия и подсистемы | summary §7; raw ~153–187 | frames | движение без деформации/ускорения; коллизия → выход; сервер/плеер/клиент; не Unity/Unreal |
| Черновик интерфейса Ship | summary §8–10; raw ~195–308 | procedure / example | поля angle/velocity/position/fuel/ammunition/health; ввод с сервера (JSON), не Console; единого мнения нет |
| SOLID как фильтр; SRP и абстракция | summary §11–12; raw ~309–411 | defines / frames | пять принципов; SRP-формулировка и критика; одна абстракция на предметную область; перечисление vs обобщение |
| OCP, LSP, ISP, DIP (после обрыва summary) | raw ~425–545 | defines / forbids | OCP: открыты для расширения / закрыты для модификации; LSP; ISP — много узких интерфейсов; DIP — зависимость на абстракциях |
| Дробление Ship → iMoving / iRotating + Adapter | raw ~554–872 | procedure / example / forbids | избыточный «толстый» Ship; `iMovingObject`/`iRotatingObject`; адаптер к словарю; адаптер вручную не писать (ЛР кодогенерации) |

Функции: `frames` · `defines` · `procedure` · `example` · `contrasts` · `forbids` · `recap` · `aside`.

**Замечание к карте:** summary обрывается на примере прямоугольных треугольников (SRP); в raw пара продолжается через OCP–DIP, редизайн интерфейсов и Adapter — якоря этих секций только по Grep raw.
