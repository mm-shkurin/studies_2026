# Карта пары — id 15

| Секция | Якорь | Функция | Must preserve |
|---|---|---|---|
| Орг / срок / «подарок» | summary §1 | frames / aside | ЛР 3 формат; не AC коллизий |
| User story + issue/PR | summary §2 | frames / procedure | сами режут задачи; ES → агрегат «игра» |
| JSON-протокол + UUID | summary §3 | defines / example | Action + objectId + gameId; UUID не 1,2,3 |
| Реестр / зависимости IoC | summary §3 | procedure / forbids | get/create/delete; не словарь «в лоб» |
| Fire/shoot command | summary §4 | procedure / example | позиция + угол → торпеда → движение |
| Атомарная vs длительная | summary §5 | defines / contrasts | нет наблюдаемого промежуточного vs есть |
| Игра = агрегат + очередь | summary §5–6 | defines / procedure | список команд; порождение новых; FIFO |
| IReceiver / while | summary §6 | procedure / forbids | адаптер очереди; не рекурсия |
| Игра = макрокоманда + scopes | summary §7 | procedure / defines | разный resolve в Game1/Game2; Scopes.Create |
| Многопоток / привязка игр | summary §7 | aside | обрыв; не AC |
