# История 07 — Выстрел создаёт ракету при наличии боеприпасов

## Scope

**Внутри (Goals):**
- Приказ выстрелить → политика боеприпасов → создать ракету → задать скорость/направление → двигать ракету (шторминг D п.3).
- Политика боеприпасов — отдельная команда/объект до Create (розовый/фиолетовый стикер; CODE_STYLE).
- Ракета — игровой объект; движение через уже принятые `Move` / `Start` (истории 01–03), не отдельный физдвижок.

**Prerequisite (паттерны, не канон ЛР 3):** IoC + команды PR 1–3; очередь/квант игры (02). Репозиторий объектов (08) — мягкая зависимость: «ракета в мире» без 08 проверяется тестовым контейнером/фабрикой.

**Non-Goals:** auth/токен (04); права Authorizer (08); collision/уничтожение (09); топливо поворота; астероиды; UI Space как AC; peer 2PC/`InTransaction`/JSON-rules/`Ammo: 5`.

## Sources (порядок доверия)

1. Нет текста ЛР 3 / issue shoot — канона преподавателя нет
2. `SUBJECT_CONTEXT.md` §3–4 D п.3 (шторминг)
3. `CODE_STYLE.md` — политика = команда/объект, не `if` в клиенте Execute
4. `Praktika.md` — «права в игре» (пересечение с 08, не механика выстрела)
5. `repos_overview.md` — ветки `lab3/03_torpedo`, `04_shoot_command`; имена Shoot/Torpedo/IShooter — **ориентир**
6. `ПЗ_1.md`…`ПЗ_4.md` — сырьё пар; отдельного ТЗ выстрела/порогов ammo нет (ПЗ_4 — скоупы)
7. `archive_peer_spacebattle/` — **только справка** (правило 9), не DECISION

## Decisions

DECISION: все AC и пороги до текста ЛР 3 — **«ориентир (нет канона преподавателя)»**. Число патронов, расход за выстрел, тип снаряда, скорость ракеты **не выдумывать**.

DECISION: порядок шторминга обязателен для Flow: политика боеприпасов **до** Create; при отказе Create не вызывается (ракета не появляется).

DECISION: ракета после Create получает направление и скорость (откуда брать поля — из канона ЛР / теста-фикстуры; не из peer `game-rules.json`).

DECISION: движение ракеты — `ICommand` в scope/очереди **игры** (Worker/квант), не на потоке Endpoint. Композиция «поставить Move в цикл» — через `Actions.Start` (03) или эквивалент по канону ЛР; отдельный `MoveTorpedoCommand` не MUST.

DECISION: ориентир имён (не acceptance): `ShootCommand`, `IShooter`, `Torpedo`, `ITorpedoFactory` / `TorpedoFactory`, `RegisterIoCDependencyShootCommand`, `RegisterIoCDependencyTorpedo` — `repos_overview` lab3. Peer `CheckAmmo`/`ConsumeAmmo`/`EntitySpawnFactory` — не копировать как закон.

DECISION: регистрация созданной ракеты в `IGameObjectRepository` — когда канон 08; до него AC «создана» = фабрика/команда вернула объект с заданными velocity/direction.

## Create / Modify (ориентир путей)

**Create** (когда будет канон ЛР 3; пути условные под `solution/lab3/` или продолжение lab2):
- `…/Commands/ShootCommand.cs` (+ опц. команда-политика ammo)
- `…/Interfaces/IShooter.cs`, `ITorpedoFactory.cs` (имена — ориентир)
- `…/Models/Torpedo.cs`, `TorpedoFactory.cs`
- `…/IoC/RegisterIoCDependencyShootCommand.cs`, `RegisterIoCDependencyTorpedo.cs`
- тесты: Shoot (fail/success политики), TorpedoFactory, TorpedoMove / Start

**Modify:** не трогать Soft/Hard пула (02); не смешивать с collision (09).

## Open

- Порог/расход ammo, тип снаряда, числовые velocity — нет в materials.
- Является ли Shoot макросом (Check → Create → Start) или одной командой с политикой снаружи — уточнить по тексту ЛР.
- Ключи IoC order для Actions.Shoot — нет канона.
- Нужен ли отдельный интерфейс «расходующий ammo» vs свойства `IShooter` — нет в Praktika.
