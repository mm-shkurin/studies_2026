# Карта пары — id 11

| Секция | Якорь | Функция | Must preserve |
|---|---|---|---|
| Практика ↔ лабы | summary §1–2 | frames | материал пары учитывать при сдаче |
| Требования IoC (4 пункта) | summary §3–4 | defines / forbids | автоген адаптеров; min явных Register; рефлексия ≠ стратегия; `new` только в стратегиях |
| Move / Moving vs Movable | summary §5 | defines / example | `Moving` = «движется сейчас»; `new` адаптера в ctor — антипример |
| LSP и снежный ком | summary §5 | forbids / contrasts | `new` конкретного адаптера ломает подстановку; исключения/тесты/цепочки |
| Убрать `new`: IoC vs DI | summary §6 | contrasts / procedure | Resolve убирает тип, но цепляет контейнер; DI в ctor предпочтительнее |
| Виды DI | summary §6 | defines | ctor / method / (C# properties); ctor по умолчанию; method — Repeat/Bridge |
| Стратегия «новый объект» | summary §7 | procedure | Register + каскадный Resolve; замена адаптера через перерегистрацию без правок use-site |
| Агенты / 0 правок | summary §7 | aside | пожелание к лабам, не жёсткий MUST; критерий по отчёту агента |
| Практика Turn + пирамида | summary §8 | procedure / aside | написать `Turn` в том же стиле; знание→умение→навык→привычка |
