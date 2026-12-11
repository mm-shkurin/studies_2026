# Common (курс ООАиП)

Бинарные зависимости курса, не наш исходный код.

| Файл | Назначение |
|---|---|
| `core.dll` | `App.Ioc`, `App.ICommand`, … |
| `scopes.dll` | `App.Scopes`, … |

Источник текущей копии: https://github.com/mm-shkurin/OOAnD (`Common/`, совпадает с `brndmgd/OOAnD`).

**Важно (2026-11-27):** DLL под **.NET 8**. Проекты Lab2 временно **net10.0** (локальный runtime только 10.x) + эти DLL. CI курса (7.0.x) — после переноса / net7 Common.

В ТЗ PR 1: «Используются существующие App.Ioc, App.ICommand и App.Scopes из Common».  
`ICommandReceiver` в этих DLL **нет** — объявляется в solution.
