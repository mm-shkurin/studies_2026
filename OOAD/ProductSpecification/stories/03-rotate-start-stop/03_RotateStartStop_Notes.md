# Корабль поворачивается; долгая операция стартует и стопается - Notes

## Warnings

### Functional

- На защите не путать `Actions.Stop` с SoftStop/HardStop (история 02).
- Уровень A (IoC Start как brndmgd) сам по себе не доказывает Stop: для стопаемой операции нужен уровень B (один injectable reference).

### Technical

- Issue 2.7 «вектор (4,8)» = угол numerator 4, не `Vector`.
- Свойства адаптера: `Properties.Orientation` / `Properties.AngularSpeed` (не Position/AngularVelocity).
- brndmgd `new` в Start.Execute отвергнут в пользу IoC Resolve — при вопросе «как в репо курса» отвечать: поведение то же, создание через зарегистрированные Macro/Send.

## Suggestions & Future

- `MacroMoveRotate` — после зелёных AC, если попросят.
- Топливо на поворот — при тексте ЛР/issue.

## Technical Notes

### Sources

- `repos_overview.md` — issue 2.7, Actions.Start, Injectable.
- `Praktika.md` — IRotatingObject / генерация.
- `CODE_STYLE.md`; ADR-0004 (тонкий алиас Move → образец Rotate).
- brndmgd lab2/08…19 — ориентир поведения.
- Шторминг D — якорь.

### Course fit

- Отдельного ТЗ «PR 3» нет: Praktika + issue 2.7 + граница вне PR 2.
- Канон сдачи — эта спека + материалы; чужие репо — ориентир.

### Out of scope

- Auth, shoot, repo, collision, Soft/Hard пула, CreateGame/Endpoint, JSON-rules, UI как AC, MacroMoveRotate.

### Create / Modify

См. `interview.md`. Имя регистратора injectable: `RegisterIoCDependencyCommandInjectableCommand`.
