# Выстрел создаёт ракету при наличии боеприпасов - Notes

## Warnings

### Functional

- Создание ракеты ≠ уничтожение: collision — история 09.
- Политика боеприпасов ≠ SoftStop/HardStop пула и ≠ `Actions.Stop` (03).
- «Права в игре» (Praktika) — 08 / Authorizer; не подменять политикой ammo.

### Technical

- `archive_peer_spacebattle` (`CheckAmmo`, `ConsumeAmmo`, `Ammo: 5`, 2PC, `EntitySpawnFactory`) — **справка**, не канон сдачи (правило 9). Не переносить пороги в AC.
- brndmgd lab3 имена — ориентир поведения/файлов, не копировать `.cs`.
- ПЗ_1…ПЗ_4 не задают AC выстрела: ПЗ_4 про скоупы; упоминания ракет в ПЗ — иллюстрации нагрузки/агента, не ТЗ.

## Suggestions & Future

- Если ЛР оформит Shoot как Macro (Check → Create → Start) — зафиксировать в каноне, не сейчас.
- Регистрация в репозитории — дописать AC после accept 08 / текста ЛР 3.

## Technical Notes

### Sources

1. Шторминг: `SUBJECT_CONTEXT.md` §4 D п.3; легенда §3 (розовый/фиолетовый = правило до Execute).
2. `CODE_STYLE.md` §6 — `if (fuel/ammo)` → команда-проверка.
3. `Praktika.md` — права в игре (стык с 08).
4. `repos_overview.md` — `lab3/03_torpedo`, `04_shoot_command`; деревья Shoot/Torpedo/тесты.
5. ПЗ_1…4 — нет бланка shoot; не повышать до ТЗ.
6. Peer archive — только справка.

### Course fit

- Отдельного текста ЛР 3 (shoot/torpedo) в materials нет → статус «ориентир».
- Карта ЛР 3 в `progress.md` не построена (правило 8); эта спека не заменяет `/start-lab OOAD 3`.
- Код 07 не начинать без текста ЛР или явного «карта по веткам + ПЗ».

### Out of scope

- Auth/токен (04); repo/Authorizer (08); collision (09); топливо; астероиды; лобби/рейтинг/реплей (05–06, 10–11); UI-мокап как AC; Soft/Hard пула; peer JSON-rules / 2PC.

### Create / Modify

См. `interview.md` (пути условные до выбора lab2 vs lab3).
