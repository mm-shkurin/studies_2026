# Claims — id 17

## C1

- **claim:** Коллизия — пересечение множеств точек; проверка двухстадийная: описывающие фигуры, затем вписанные.
- **class:** definition
- **source_location:** summary §2
- **quote:** «первая стадия, очень грубая… вторая стадия, она уже более тонкая»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C2

- **claim:** Для сложных форм — data-driven: заранее перебрать дискретные ситуации и сохранить в файл.
- **class:** procedural
- **source_location:** summary §3–5
- **quote:** «А, ну просто Data-driven подход, да?»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C3

- **claim:** Относительные положение и скорость → четыре числа (x, y, Δx, Δy).
- **class:** procedural
- **source_location:** summary §4
- **quote:** «сократили весь вот этот исходный мусор всего лишь до 4 различных чисел»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C4

- **claim:** Пространство конечно: углы (знаменатель 8), скорость ограничена сверху — перебор до старта.
- **class:** factual
- **source_location:** summary §5
- **quote:** «Их получается всего 8 штук различных»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C5

- **claim:** Фильтр Блума не годится для положительного «есть в списке»; trie по 4 уровням — четыре сравнения.
- **class:** ban
- **source_location:** summary §6
- **quote:** «для того, чтобы проверить… четыре сравнения чисел»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C6

- **claim:** Отдельные таблицы/файлы по парам фигур; Python-ноутбук в PR; C# — десериализация в trie.
- **class:** procedural
- **source_location:** summary §7
- **quote:** «нужно будет этот ноутбук свой в репозитории приложить»; «десерилизовать»
- **condition_or_exception:** имена пар на паре круг/квадрат; в ветке — point/ship/torpedo (hypothesis)
- **inferred:** no
- **support:** supported

## C7

- **claim:** Разные геометрические пары — разные списки ситуаций.
- **class:** procedural
- **source_location:** summary §7
- **quote:** «Вот списки должны быть разные»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C8

- **claim:** Межтиковое пересечение при дискретном шаге всё равно коллизия.
- **class:** example
- **source_location:** summary §7
- **quote:** «Вот эта вот ситуация, она все равно считается коллизией»
- **condition_or_exception:** —
- **inferred:** no
- **support:** supported

## C9

- **claim:** Инвариант класса проверяет сам класс; билдер/фабрика alone недостаточны.
- **class:** ban
- **source_location:** summary §1
- **quote:** «проверку соблюдения инварианта класса» ([STT] также «варианта» — не термин)
- **condition_or_exception:** контекст пары, не MUST collision-ветки
- **inferred:** no
- **support:** supported

## C10

- **claim:** Преподаватель назвал тему «следующей лабораторной» (без имени ветки lab4/collision в Speakr).
- **class:** factual
- **source_location:** raw «следующая лабораторная»
- **quote:** «следующая лабораторная»
- **condition_or_exception:** имя `lab4/collision` — из progress, не Speakr
- **inferred:** yes (связь с ЛР 4 — hypothesis учёта)
- **support:** supported
