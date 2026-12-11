# Claims — id 15

## C1

- **claim:** Формулировка ЛР — user story (роль, функциональность, value); задачи режут сами → issue + PR.
- **class:** procedural
- **source_location:** summary §2 / raw ~65–72
- **quote:** «формулировка в виде пользовательской истории»; «ценность бизнеса, value»; «оформляете как issue, и к этим issue подкрепляете pull request»
- **condition_or_exception:** про ЛР 3 на паре; не бланк ЛР 4
- **inferred:** no
- **support:** supported

## C2

- **claim:** Реализовать агрегат «игра» (+ команды/правила событий) из Event Storming (ЛР 1).
- **class:** procedural
- **source_location:** summary §2 / raw ~74–76
- **quote:** «реализовать агрегат игру»; «команды и некоторые правила для этого агрегата»
- **condition_or_exception:** scope пары = Game/инфра; вне collision MUST ЛР 4
- **inferred:** no
- **support:** supported

## C3

- **claim:** Внешний протокол (далее JSON): имя действия (`Action.StartMove`), id объекта и id игры (UUID), доп. аргументы не фиксированы.
- **class:** example
- **source_location:** summary §3 / raw ~87
- **quote:** «Action.StartMove»; «идентификатор игрового объекта»; «несколько игр может быть на сервере»
- **condition_or_exception:** «в следующем семестре — JSON» (summary); формат пакета — пример на паре
- **inferred:** no
- **support:** supported

## C4

- **claim:** UUID = 128 бит; низкая вероятность коллизии id; v4 — случайная; не обязателен порядок 1,2,3.
- **class:** factual
- **source_location:** summary §3 / raw ~93–96
- **quote:** «Представляет из себя 128 бит»; «супер низкая вероятность того, что будет какая-то коллизия»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C5

- **claim:** JSON → `resolve` команды; объект достают через зависимость реестра (`gameRegistry.get` / `gameObject.get`); тип к конкретному приводить не обязательно.
- **class:** procedural
- **source_location:** summary §3 / raw ~103–114
- **quote:** [STT «по титулу resolve»] → resolve; «gameRegistry.get»; «gameObject.get»; «не нужно его приводить к какому-то типу»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C6

- **claim:** Реестр «словариком в лоб» нельзя: распределённая/многопоточная синхронизация сложна; закрыть Store/другой зависимостью; моки ок.
- **class:** ban
- **source_location:** summary §3 / raw ~120–134
- **quote:** «использовать словарик здесь… не совсем корректно»; «потребность в распределенном словаре»; «Используйте Моки»; «зависимость по типу Store»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C7

- **claim:** Репозиторий — сущность create / delete / при необходимости change.
- **class:** definition
- **source_location:** summary §3 / raw ~142–143
- **quote:** «Репозитория – сущность, в которой можно объекты создавать, удалять, если нужно, изменить»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C8

- **claim:** Fire/shoot: позиция + угол корабля → создать фотонную торпеду в точке → скорость/направление → запустить движение; создание через реестр.
- **class:** procedural
- **source_location:** summary §4 / raw ~149–182
- **quote:** «выпустить фотонную торпеду»; «fire-command или shoot-command»; «угол корабля здесь понадобится»; «создаете эту торпеду и дальше ее запускаете»
- **condition_or_exception:** shoot/torpedo — вне collision MUST ЛР 4; пересекается с уже сданной ЛР 3
- **inferred:** no
- **support:** supported

## C9

- **claim:** Атомарная операция = стрелка без наблюдаемого промежуточного состояния; длительная = последовательность с видимыми промежуточными.
- **class:** definition
- **source_location:** summary §5 / raw ~200–215
- **quote:** «внутри которых мы не видим каких-то состояний»; «длительная операция… где мы видим промежуточное состояние»
- **condition_or_exception:** «промежуточные, возможно, есть, но внешне не видим» (summary уточнение)
- **inferred:** no
- **support:** supported

## C10

- **claim:** Игра = агрегат, собирающий длительные и атомарные операции и вычисляющий состояние по списку/очереди команд (может порождать новые).
- **class:** definition
- **source_location:** summary §5 / raw ~219–230
- **quote:** «игра не что иное, уже как агрегат»; «достаем… первую команду»; «наплодить 0 или больше команд»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C11

- **claim:** Планировщик: простой вариант — очередь FIFO; сложнее — приоритеты / micro-macro tasks / Linux `nice` (−20…19).
- **class:** factual
- **source_location:** summary §6 / raw ~239–245
- **quote:** «очередь – это самый простой вариант планирования»; «микротаски, макротаски»; «nice… от минус 20 до 19»
- **condition_or_exception:** приоритеты/`nice` — аналогии, не обязательный AC
- **inferred:** no
- **support:** supported

## C12

- **claim:** Не класть в очередь напрямую: `IReceiver` + адаптер (`receive` → `q.add`); работа на уровне интерфейса.
- **class:** procedural
- **source_location:** summary §6 / raw ~248–259
- **quote:** «интерфейс, как iReceiver»; «адаптер для очереди»; «не используем никаких словариков, не используем никаких очередей»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C13

- **claim:** Цикл обработки — императивный `while` с условием остановки; рекурсия из‑за стека (~12k) не подходит; набросок без ошибок/стопа — доработать.
- **class:** procedural
- **source_location:** summary §6 / raw ~267–281
- **quote:** «стек вызовов не провалился где-нибудь на 12-тысячной итерации»; [STT «локвайл»] → while «…нету обработки ошибок»
- **condition_or_exception:** CODE_STYLE домена без `while` — конфликт учёта; не тащить слепо в код без решения
- **inferred:** no
- **support:** supported

## C14

- **claim:** Игра = команда длительной операции (макрокоманда может выражаться не только списком подряд).
- **class:** definition
- **source_location:** summary §7 / raw ~285–289
- **quote:** «Игра – это, по сути дела, команда, которая реализует вычисления длительной операции»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C15

- **claim:** Разные игры резолвят `move`/`spec` по-разному (с топливом/коллизией vs без) → scopes: `IoC.Scopes.Create`, в `Execute` поставить скоп игры на поток.
- **class:** procedural
- **source_location:** summary §7 / raw ~299–358
- **quote:** «в игре номер один»; «во второй игре… топлива»; «IOC scopes create»; «ставим ее скоп на текущий поток»
- **condition_or_exception:** пример с топливом/коллизией в Move — **не** поднимать в MUST карты ЛР 4; контекст PR2/инфры
- **inferred:** no
- **support:** supported

## C16

- **claim:** После `init` — потокобезопасный scope-based IoC + root scope; сам IoC ≠ наличие scopes.
- **class:** factual
- **source_location:** summary §7 / raw ~335–339
- **quote:** «потокобезопасном scope-based IOC»; «Создается рутовый скоп»; «сам по себе IC-контейнер не значит, что у вас есть какие-то скопы»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C17

- **claim:** Многопоточный сервер: игры «садятся» на потоки; обсуждение «зачем» оборвано.
- **class:** aside
- **source_location:** summary §7 / raw ~386–393
- **quote:** «очереди не потокобезопасные»; [summary] «Опять-т...»
- **condition_or_exception:** обрыв темы; не AC
- **inferred:** no
- **support:** partial

## C18

- **claim:** Принцип инверсии зависимостей: выделить нужные интерфейсы и реализовать все используемые зависимости.
- **class:** procedural
- **source_location:** summary §3 / raw L159, L116
- **quote:** «принципа инверсии зависимости»; [STT L116 «принципы версии зависимости»] → инверсии; «повыводить» интерфейсы; «все зависимости… должны реализовываться»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C19

- **claim:** Root/рутовый скоп не засорять регистрациями (разный resolve — через отдельные scopes игр).
- **class:** ban
- **source_location:** summary §7 / raw L342
- **quote:** «не хотелось бы вот этот ротовый скоб засорять» [STT «ротовый скоб» → рутовый скоп]
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported
