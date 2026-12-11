# Карта пары — id 16

Сначала структура, потом сжатие. Метка функции — что делает кусок, не «часть 1».
Запись очень короткая (~3,5 мин): фрагмент обсуждения реализации, не полная лекция.

| Секция | Якорь (summary § / raw) | Функция | Must preserve |
|---|---|---|---|
| Контекст: атомарные vs составные команды | summary §1; raw: SendCommand, repeat | frames | Два уровня: атомарные действия (двигаться, поворачиваться) и макрокоманды (repeat / send) |
| Контракт SendCommand | summary §1; raw: iCommand, iCommandReceiver | defines | В конструктор — `iCommand` и `iCommandReceiver`, плюс команда к отправке (по формулировке задания на паре) |
| Циклическая зависимость при создании | summary §2; raw: макрокоманда, SendCommand, экзекьютор | contrasts | Макрокоманда и SendCommand требуют друг друга уже на инстанцировании, не на вызове executor |
| Разрыв цикла через Injectable | summary §3; raw: Injectable, Inject | procedure | SendCommand → Injectable; макрокоманда содержит действие + SendCommand; Inject кладёт ссылку на макрокоманду |
| Остановка: StopCommand в Injectable | summary §4; raw: StopCommand, stop, actions | procedure | В Injectable кладётся пустой StopCommand; стоп за константное время через поле объекта |
| Остановка: удаление ссылки | summary §4; raw: ссылка, удаляется | defines | После Inject stop ссылка у объекта снимается — модель остановки длительной операции |
| Незавершённое уточнение по условию | summary «Important Additional Notes»; raw: «в условии» | aside | SPEAKER_01 начал фразу про условие задания и не закончил |

Функции: `frames` · `defines` · `procedure` · `example` · `contrasts` · `forbids` · `recap` · `aside`.
