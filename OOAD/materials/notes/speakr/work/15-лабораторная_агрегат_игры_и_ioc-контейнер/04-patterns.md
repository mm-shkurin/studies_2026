# Паттерны и термины — id 15

| Термин | Смысл на паре | class | Якорь |
|---|---|---|---|
| User story / value | роль + функция + ценность | frames | C1 |
| Агрегат «Игра» | сбор длительных/атомарных + вычисление | definition | C10 |
| UUID 128 бит | id объекта/игры | factual | C4 |
| Репозиторий | create/delete/(change) | definition | C7 |
| `gameObject.get` / Store | зависимость вместо словаря | procedural | C5, C6 |
| DIP / инверсия зависимостей | интерфейсы + реализовать зависимости | procedural | C18 |
| Fire/shoot command | позиция+угол → торпеда → move | procedural | C8 |
| Атомарная / длительная | нет/есть наблюдаемого промежуточного | definition | C9 |
| Планировщик / FIFO | очередь команд | procedural | C11 |
| `IReceiver` | интерфейс приёма; адаптер очереди | procedural | C12 |
| Макрокоманда / Game command | длительная операция как команда | definition | C14 |
| IoC scopes | разный resolve в разных играх | procedural | C15, C16 |
| Root scope | после init; не засорять | ban | C16, C19 |
| `nice` / micro-macro tasks | аналогии приоритетов | aside | C11 |
