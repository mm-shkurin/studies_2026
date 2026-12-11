# Claims — id 14

## C1

- **claim:** Завязываться на интерфейсе, а не на конкретной реализации (DIP); для распределённого выполнения нужны потокобезопасные конструкции.
- **class:** factual
- **source_location:** summary §1
- **quote:** «мы завязываемся не на конкретной реализации, а на интерфейсе»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C2

- **claim:** В задании нужна авторизация (права на действие); аутентификацию реализовывать не нужно.
- **class:** ban
- **source_location:** summary §2–3
- **quote:** «Аутентификацию не нужно»; «Нам нужна авторизация»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C3

- **claim:** Модель прав — тройка «кто — над чем — какое действие»; проверка вхождения в список разрешённых.
- **class:** procedural
- **source_location:** summary §2
- **quote:** «проверить вхождение где-то в той ситуации, которую мы сейчас наблюдаем»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C4

- **claim:** Подход должен быть устойчив к новым объектам/пользователям/действиям; иначе новый корабль без записи — отказ управления.
- **class:** procedural
- **source_location:** summary §4
- **quote:** «приоритетной задачей является не составление списка а организация такого подхода, который будет устойчив»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C5

- **claim:** Идентификаторы — UUID 128 бит; права искать префиксным деревом (три сравнения), не линейным O(n).
- **class:** procedural
- **source_location:** summary §4–5
- **quote:** «128 бит»; «за три сравнения»
- **condition_or_exception:** SHOULD-уровень для trie vs HashSet в уже сданной ЛР 3
- **inferred:** no
- **support:** supported

## C6

- **claim:** В команде с топливом исключения не выбрасывать и цепочку не прерывать.
- **class:** ban
- **source_location:** summary §7
- **quote:** «в команде с топливом, исключения не выбрасывайте, эту цепочку действий не прерывайте»
- **condition_or_exception:** относится к топливу/исключениям, не к collision-чеклисту ЛР 4
- **inferred:** no
- **support:** supported

## C7

- **claim:** `IProcessable` резолвить один раз в `Execute`, дальше только поля.
- **class:** procedural
- **source_location:** summary §8
- **quote:** «вы резолвите iprocessable вот здесь вот в execute»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C8

- **claim:** Проверка коллизии — шаг операции движения после сдвига (и расхода топлива); поле — квадранты; проскакивание — две смещённые сетки или соседние квадранты.
- **class:** procedural
- **source_location:** summary §9
- **quote:** «проверили топливо, сдвинули… проверяем, столкнулся»; «две сетки»
- **condition_or_exception:** конфликт с картой ЛР 4 / спекой 09 (отдельная CheckCollision, Move без матрицы) — см. hypothesis
- **inferred:** no
- **support:** supported

## C9

- **claim:** Уметь за константное время определять столкновение двух объектов (после отсечения).
- **class:** procedural
- **source_location:** summary §9–10
- **quote:** [STT raw «калития»] → нормализованный смысл summary: «произошла ли коллизия»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C10

- **claim:** Микроуровень: описанные фигуры → точная проверка; предрасчёт relative + trie — подробно id 17.
- **class:** procedural
- **source_location:** summary §10
- **quote:** «жертвовать памятью»; «за четыре сравнения»
- **condition_or_exception:** детали не разворачивать здесь
- **inferred:** yes (ссылка на id 17 — оркестратор/учёт)
- **support:** supported
