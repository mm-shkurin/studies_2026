# Паттерны и термины — id 16

| Термин | Смысл на паре | class | Якорь |
|---|---|---|---|
| атомарное действие | элементарная команда: двигаться, поворачиваться | example / definition | C1; raw «атомарное действие» |
| repeat command | составная («хитрая») команда повтора | definition | C2; raw «repeat command» |
| SendCommand | команда отправки; по заданию — два параметра; конструктор: `iCommand`, `iCommandReceiver` + отправляемая команда | factual | C3; raw «Send command» |
| iCommand / iCommandReceiver | интерфейсы/типы, принимаемые в конструктор SendCommand | factual | C3; raw «iCommand и iCommandReceiver» |
| макрокоманда | составная команда; для создания нужен список уже инстанцированных команд | factual | C5; raw «Макрокоманды» / «список команд» |
| циклическая зависимость | макрокоманда ↔ SendCommand при инстанцировании: нет ссылки на макрокоманду до создания SendCommand | factual | C5; raw «циклической зависимости» |
| Injectable | слот-объект, на который ссылается SendCommand до появления макрокоманды | procedural | C6; raw «Injectable» |
| Inject | метод инъекции команды (в т.ч. ссылки на макрокоманду) в Injectable | procedural | C6; raw «метода Inject» |
| execute | вызов, при котором выполняется «закидывание» Injectable | procedural | C7; raw «вызывать execute» |
| StopCommand | команда остановки, помещаемая в Injectable; уточнение: пустая | definition | C8; raw «stop command» / «пустая» |
| поле actions / move / rotate | поле объекта, куда кладётся Injectable для O(1)-стопа | procedural | C10; raw «actions, move actions» |
| остановка длительной операции | inject stop + удаление ссылки у объекта | procedural | C11; raw «длительной операции» |
