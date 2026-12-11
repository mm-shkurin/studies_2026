# Claims — id 16

Каждый юнит — одно утверждение. `inferred: yes` только для связок, которых лектор явно не сказал.

## C1

- **claim:** Атомарные действия на паре иллюстрируются примерами «двигаться», «поворачиваться».
- **class:** example
- **source_location:** summary §1 / raw Grep «Двигаться»
- **quote:** «Двигаться, поворачиваться.» / «Какое-то атомарное действие.»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C2

- **claim:** Составной уровень — «хитрая» `repeat command` либо `send command`.
- **class:** definition
- **source_location:** summary §1 / raw Grep «repeat command»
- **quote:** «А вторая будет представлять из себя вот эту хитрую repeat command.» / «Или send command.»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C3

- **claim:** По заданию `SendCommand` принимает два параметра; в конструктор получает `iCommand` и `iCommandReceiver`; также нужна команда, которую отправляют.
- **class:** factual
- **source_location:** summary §1 / raw Grep «Send command» / «iCommand»
- **quote:** «Send command, если посмотреть по заданию, она принимает два параметра.» / «В конструктор получает iCommand и iCommandReceiver.» / «И также нам нужна команда, которую мы будем отправлять.»
- **condition_or_exception:** формулировка «по заданию» — опора на бланк вне Speakr; детали сигнатуры в записи не раскрыты полностью (фраза «Первый параметр это» обрывается)
- **inferred:** no
- **support:** partial

## C4

- **claim:** Проблема возникает ещё до вызова экзекьютора — на этапе создания объектов команд.
- **class:** factual
- **source_location:** summary §2 / raw Grep «экзекьютора»
- **quote:** «При вызове экзекьютора, что ли?» / «А мы еще не дойдем даже до экзекьютора.»
- **condition_or_exception:** риторический вопрос лектора; диаризация STT может путать, кто именно предложил гипотезу про экзекьютор
- **inferred:** no
- **support:** supported

## C5

- **claim:** Чтобы создать макрокоманду, нужен уже инстанцированный список команд; чтобы инстанцировать `SendCommand`, тоже нужна команда — возникает циклическая зависимость, и ссылки на макрокоманду ещё нет.
- **class:** factual
- **source_location:** summary §2 / raw Grep «циклической зависимости»
- **quote:** «Нужен список команд уже, то есть уже инстанцированные команды.» / «А SendCommand для того, чтобы инстанцироваться, нужна тоже команда.» / «Вот это у нас будет, но ввиду циклической зависимости у нас не будет ссылки еще на макрокоманду.» / «Потому что, чтобы ее создать, нужно SendCommand создать.»
- **condition_or_exception:** цикл именно на инстанцировании, не на `execute`
- **inferred:** no
- **support:** supported

## C6

- **claim:** Разрыв цикла: создаётся `Injectable`; `SendCommand` ссылается на него; макрокоманда содержит действие и `SendCommand` на `Injectable`; в `Injectable` методом `Inject` кладётся ссылка на макрокоманду.
- **class:** procedural
- **source_location:** summary §3 / raw Grep «Injectable» / «Inject»
- **quote:** «Мы делаем Injectable.» / «И создаем вот этот вот SendCommand, который будет ссылаться на вот этот вот Injectable.» / «Дальше, получается, создаем макрокоманду, в которой будет лежать действие, будет лежать SendCommand, которая будет ссылаться на Injectable.» / «И вот в этот вот Injectable закинем ссылку на вот эту вот макрокоманду.» / «С помощью метода Inject мы можем туда инжектить команду.»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C7

- **claim:** При вызове `execute` выполняется часть, связанная с «закидыванием» `Injectable` (инъекция команды в слот).
- **class:** procedural
- **source_location:** summary §3 / raw Grep «execute»
- **quote:** «когда мы будем вызывать execute, будет происходить следующее.» / «Выполнилась эта часть, которая из себя будет представлять закидывание этого injectable вот сюда.»
- **condition_or_exception:** конкретный порядок шагов `execute` на доске в аудио не детализирован («богадельню… закинем вот сюда»)
- **inferred:** no
- **support:** partial

## C8

- **claim:** Для стопа в `Injectable` помещается `StopCommand`, и это пустая команда.
- **class:** definition
- **source_location:** summary §4 / raw Grep «stop command» / «пустая»
- **quote:** «В injectable, да, stop command.» / «Прошу прощения, пустая.»
- **condition_or_exception:** «пустая» — уточнение сразу после «stop command» (лектор поправил себя)
- **inferred:** no
- **support:** supported

## C9

- **claim:** Остановку для объекта нужно определять за константное время.
- **class:** factual
- **source_location:** summary §4 / raw Grep «константное время»
- **quote:** «И нам нужно за константное время определять для объекта вот эту остановку.»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C10

- **claim:** Константное время достигается тем, что объекту в поле (`actions`, `move actions`, `rotate` и т.п.) присваивается `Injectable`; по приказу стопа объект находится по ID, в поле виден `Injectable`, в него делается `inject stop`.
- **class:** procedural
- **source_location:** summary §4 / raw Grep «actions» / «inject stop»
- **quote:** «Это достигается за счет того, что в объект присваивается поле...» / «actions, move actions, еще что-нибудь, rotate.» / «Будет присваиваться вот этот injectable, и когда нам придет приказ на остановку объекта с определенным ID, мы доставим этот объект, видим в нем вот этот actions move, а это будет не что иное, как injectable, и в него inject stop.»
- **condition_or_exception:** `[STT]` «доставим» → нормализованный смысл: «достанем / найдём» объект по ID
- **inferred:** no
- **support:** supported

## C11

- **claim:** После инъекции stop ссылка у объекта удаляется; это в явном виде соответствует остановке длительной операции.
- **class:** procedural
- **source_location:** summary §4 / raw Grep «удаляем» / «длительной операции»
- **quote:** «Ну и удаляем у объекта вот этот ссылку.» / «Это будет в явном виде соответствовать остановке длительной операции.»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C12

- **claim:** SPEAKER_01 начал уточнение по условию задания, но фраза не завершена.
- **class:** factual
- **source_location:** summary «Important Additional Notes» / raw Grep «в условии»
- **quote:** «Просто там в условии»
- **condition_or_exception:** содержание условия в записи отсутствует
- **inferred:** no
- **support:** supported (факт обрыва); содержание условия — нет
