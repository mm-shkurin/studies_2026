# Паттерны и термины — id 6

| Термин | Смысл на паре | class | Якорь |
|---|---|---|---|
| `ICommand` | Единый интерфейс примитивов и композиций | definition | C1 |
| Макрокоманда / `SimpleMacroCommand` | Последовательный прогон списка команд | definition | C2, C6 |
| Композиция команд | Сборка операции (Move+fuel+…) под `ICommand` | definition | C1–C3 |
| TDD / AAA | тест → код; Arrange–Act–Assert | procedural | C4 |
| mock + `verify` | проверка вызовов `execute` без реальных команд | procedural | C4 |
| Прерывание по исключению | хвост после throw не выполняется | procedural | C7 |
| Пустая макрокоманда | пустой список — валидно | factual | C8 |
| Пул объектов | reuse вместо `new` (торпеды, DB) | example | C9 |
| OCP | дописывать, не переписывать call-site | factual / ban | C9–C10 |
| IoC-контейнер | обобщить способ создания одной строкой | procedural | C11–C12 |
| `Resolve(имя, args)` | статический вход; тип + аргументы | procedural | C12 |
| Register / Init | зарегистрировать стратегию; инициализировать скопы | procedural | C12 |
| Стратегия резолва | подмена поведения контейнера | procedural | C12 |
| Singleton | антипаттерн курса; lifecycle через IoC/замыкание | ban | C14 |
| GoF порождающие | Factory Method, Abstract Factory, Builder, Prototype | aside | C16 |
