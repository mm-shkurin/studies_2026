# РГР СУБД — тема 22: автомастерская

Источники: Moodle `РГР_СУБД_Задание.pdf`, `Темы_РГР_СУБД.pdf` (тема 22), титул `materials/Титульный_лист_РГР_ФИТ.docx`. Карта — `DBMS/progress.md` «Карта РГР».

## Предметная область (кратко)

Учёт клиентов и их автомобилей, каталог услуг и запчастей, заказ-наряды на ремонт с назначением мастера, составом работ и списанием запчастей. Деньги и часы — `NUMERIC` с фиксированной точностью.

Таблицы (8): `clients`, `cars`, `employees`, `services`, `parts`, `work_orders`, `order_services`, `order_parts`.

## Файлы

| Файл | Назначение |
|---|---|
| `01_create_database.sql` | БД `autoservice` |
| `02_create_tables.sql` | DDL + FK/CHECK |
| `03_indexes.sql` | индексы |
| `04_sample_data.sql` | тестовые данные (≥15 записей) |
| `05_queries.sql` | запросы таблицы 1 (кроме п. 6) |
| `06_objects.sql` | 2 mat. view, 2 курсора, функция, процедура, 2 триггера + запрос п. 6 |
| `07_check_integrity.sql` | демонстрация отказов FK/CHECK/триггера |
| `draft/idef1x.puml` | черновик для draw.io |
| `img/` | скриншоты студента |
| `report.md` | исходник отчёта (md-to-docx) |
| `report.docx` | актуальная сборка профилем скилла `fit-rgr-gost.json` |
| `configs/fit-rgr-gost.json` | алиас профиля скилла `.claude/skills/md-to-docx/configs/fit-rgr-gost.json` |

## Сборка DOCX

```powershell
cd c:\Users\trape\OneDrive\Desktop\Studies_2026
$py = "$env:USERPROFILE\.venvs\studies2026-progpractice\Scripts\python.exe"
$env:PYTHONPATH = ".claude\skills\md-to-docx"
& $py -m md2docx DBMS\solution\rgr\report.md --config DBMS\solution\rgr\configs\fit-rgr-gost.json -o DBMS\solution\rgr\report.docx
```

Профиль скилла сам ставит разрывы, снимает жирный, курсивит латиницу, переводит структурные и нумерованные заголовки в капс и собирает кликабельное оглавление. Если файл занят Word — собрать в `report_vN.docx`. Номера страниц в содержании: `Ctrl+A`, `F9`.

## Проверка запуском

```powershell
# Docker Desktop должен быть запущен
docker start dbms-pg
# если контейнера нет:
# docker run -d --name dbms-pg -e POSTGRES_PASSWORD=postgres -p 5432:5432 postgres:15

docker exec -i dbms-pg psql -U postgres -v ON_ERROR_STOP=1 -c "DROP DATABASE IF EXISTS autoservice;"
Get-Content solution/rgr/01_create_database.sql -Raw -Encoding UTF8 | docker exec -i dbms-pg psql -U postgres -v ON_ERROR_STOP=1
Get-Content solution/rgr/02_create_tables.sql -Raw -Encoding UTF8 | docker exec -i dbms-pg psql -U postgres -d autoservice -v ON_ERROR_STOP=1
Get-Content solution/rgr/03_indexes.sql -Raw -Encoding UTF8 | docker exec -i dbms-pg psql -U postgres -d autoservice -v ON_ERROR_STOP=1
Get-Content solution/rgr/04_sample_data.sql -Raw -Encoding UTF8 | docker exec -i dbms-pg psql -U postgres -d autoservice -v ON_ERROR_STOP=1
Get-Content solution/rgr/05_queries.sql -Raw -Encoding UTF8 | docker exec -i dbms-pg psql -U postgres -d autoservice -v ON_ERROR_STOP=1
Get-Content solution/rgr/06_objects.sql -Raw -Encoding UTF8 | docker exec -i dbms-pg psql -U postgres -d autoservice -v ON_ERROR_STOP=1
Get-Content solution/rgr/07_check_integrity.sql -Raw -Encoding UTF8 | docker exec -i dbms-pg psql -U postgres -d autoservice -v ON_ERROR_STOP=1
```

Вывод сохранить в `check_output.txt`.

## Ручные шаги

1. Перенести `draft/idef1x.puml` в draw.io → `img/idef1x.png`, указать среду в отчёте.
2. ERD из pgAdmin или draw.io → `img/erd.png`.
3. Скрины запросов `img/q_*.png`, целостности `img/integrity.png`.
4. Титул: ФИТ-242, тема про автомастерскую, рук. Моисеева Н.А.
5. В Word: Ctrl+A, F9; подпись на титуле.
