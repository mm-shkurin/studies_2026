# ЛР 9. Курсоры

Предметная область — чемпионат «Формула-1», база `formula1` из лабораторной 2. Текст задания — EduCab: изучить пособие стр. 141–150; для созданной БД решить **три** задачи с курсором внутри хранимой процедуры или функции; оформить отчёт (формулировки, SQL-скрипты, скриншоты).

Задачи 1–2 — перенос образцов практической работы пособия (стр. 147–150). Задача 3 — возврат открытого курсора из функции (теория, стр. 141, 146): в образце практической работы этого нет.

## Что сделано

1. Процедура `result_select(p_race_id, p_driver_id, p_car_id)` — перенос `order_select`. Связанный курсор, цикл `OPEN` / `FETCH` / `EXIT WHEN NOT FOUND` / `CLOSE`, печать через `RAISE NOTICE`. `NULL` в параметре — «не фильтровать».
2. Таблица `may_results` и процедура `fill_may` — перенос `ord_febr`. Курсор читает результаты гонок с датой от 1 до 31 мая 2026 и вставляет их в пустую таблицу. Литералы `DATE '...'` вместо строк образца (зависимость от `DateStyle`). Процедура сама строки не удаляет.
3. Функция `team_driver_points(p_team_id)` — `RETURNS refcursor`. Открывает именованный портал `team_driver_points_cur` с агрегатом очков пилотов (опциональный фильтр по команде) и возвращает курсор вызывающему. Вызов — внутри транзакции: `SELECT team_driver_points(...)`, затем `FETCH ALL FROM team_driver_points_cur`; перед повторным вызовом в той же транзакции — `CLOSE team_driver_points_cur`.

## Контрольные данные

| Гонка | Дата | Пилот | Болид | Место | Очки |
|---|---|---|---|---|---|
| 1, Monaco Grand Prix | 2026-05-24 | 1, Charles Leclerc | 1, SF-24 | 1 | 25 |
| 1 | 2026-05-24 | 2, Lewis Hamilton | 2, W15 | 2 | 18 |
| 2, British Grand Prix | 2026-07-05 | 2, Lewis Hamilton | 2, W15 | 1 | 25 |
| 2 | 2026-07-05 | 1, Charles Leclerc | 3, SF-24B | 2 | 18 |

Ожидание: `result_select` — NOTICE 4, 2, 2, 1, 1. В `may_results` после `fill_may` — 2 строки. `team_driver_points(NULL)` — 2 пилота (по 43 очка); `team_driver_points(1)` — 1 пилот (Ferrari / Leclerc, 43).

## Файлы

| Файл | Что делает |
|---|---|
| `cursors.sql` | Три подпрограммы и таблица `may_results` |
| `check_cursors.sql` | Контрольные строки и вызовы |
| `check_output.txt` | Вывод проверки на PostgreSQL 15 |
| `build_report.py` | Сборка `report.docx` |

## Проверка запуском

База создаётся заново, как в лабораторной 8: `DROP DATABASE`, `CREATE DATABASE` с локалью `en_US.utf8` вместо `Russian_Russia.1251`, затем `02_create_tables.sql`. Скрипт `03_check.sql` не запускать: он откатывает данные.

```text
docker start dbms-pg
docker exec dbms-pg psql -U postgres -c "DROP DATABASE IF EXISTS formula1"
docker exec -i dbms-pg psql -U postgres -v ON_ERROR_STOP=1 < solution/lab2/01_create_database.sql
docker exec -i dbms-pg psql -U postgres -d formula1 -v ON_ERROR_STOP=1 < solution/lab2/02_create_tables.sql
docker exec -i dbms-pg psql -U postgres -d formula1 -v ON_ERROR_STOP=1 < solution/lab9/cursors.sql
docker exec -i dbms-pg psql -U postgres -d formula1 -v ON_ERROR_STOP=1 < solution/lab9/check_cursors.sql
```

(Локаль `Russian_Russia.1251` в `01_create_database.sql` на тестовом стенде заменить на `en_US.utf8`.)

## Скриншоты

Снимает студент в своём pgAdmin и кладёт в `img/`:

| Файл | Вызов |
|---|---|
| `01_select_all.png` | `CALL result_select(NULL, NULL, NULL);` |
| `02_select_race.png` | `CALL result_select(1, NULL, NULL);` |
| `03_select_driver.png` | `CALL result_select(NULL, 1, NULL);` |
| `04_select_car.png` | `CALL result_select(NULL, NULL, 1);` |
| `05_select_pair.png` | `CALL result_select(1, 1, NULL);` |
| `06_may_results.png` | содержимое `may_results` после `CALL fill_may();` |
| `07_standings_all.png` | `BEGIN; SELECT team_driver_points(NULL); FETCH ALL FROM team_driver_points_cur; CLOSE team_driver_points_cur; COMMIT;` |
| `08_standings_team.png` | то же для `team_driver_points(1)` |

После этого выполнить `python build_report.py`.
