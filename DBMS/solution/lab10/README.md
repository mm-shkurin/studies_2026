# ЛР 10. Полнотекстовый поиск в СУБД PostgreSQL

Источник задания: Moodle (edu2.omgtu.ru), курс «Системы управления базами данных (Моисеева Н.А.)», файл `Лабораторная работа №10.pdf` (13 стр.). В пособии Малкова практической работы по FTS нет. Доп. ссылка в Moodle: статья на Habr про FTS; SQL-листинги из рисунков PDF сверены с оригиналом статьи [How to Use PostgreSQL Full-Text Search](https://schibsted-vend.pl/blog/how-to-use-postgresql-full-text-search/) (Goodreads / Books).

## Что сделать по заданию

1. Создать БД и таблицу `books` (isbn, title, description, year, rating, rating_count, pages, authors[]).
2. Загрузить данные Goodreads **или** выбранный набор (в PDF явно допускается свой датасет).
3. Пройти практику: `tsvector` / `tsquery` / `@@`, GIN-индекс (сгенерированный столбец `search_vector`), `ts_rank` / веса / кастомный ранг, кратко — `ts_headline`.
4. Оформить отчёт (в PDF отдельного чек-листа отчёта нет; по аналогии с другими ЛР — формулировки, SQL, скриншоты).

## Файлы

| Файл | Назначение |
|---|---|
| `01_create_database.sql` | БД `books_fts` |
| `02_create_table.sql` | таблица `books` |
| `03_sample_data.sql` | учебный срез (~100 строк) для прогона без скачивания 2+ млн |
| `04_fts_concepts.sql` | концепции FTS |
| `05_gin_index.sql` | GENERATED `search_vector` + GIN |
| `06_ranking.sql` | ранжирование и headline |
| `import_goodreads.py` | опциональный импорт полного NDJSON |
| `make_assets.py` | скриншоты SQL-файлов и результатов psql в `img/` |
| `report.md` | исходник отчёта (md-to-docx) |
| `report.docx` | сборка профилем скилла `fit-rgr-gost.json` |
| `configs/fit-rgr-gost.json` | алиас профиля скилла `.claude/skills/md-to-docx/configs/fit-rgr-gost.json` |

## Проверка запуском

Нужен Docker Desktop и контейнер PostgreSQL 15 (как в CLAUDE.md):

```powershell
docker start dbms-pg
# если нет:
# docker run -d --name dbms-pg -e POSTGRES_PASSWORD=postgres -p 5432:5432 postgres:15
```

```powershell
Get-Content solution/lab10/01_create_database.sql -Raw | docker exec -i dbms-pg psql -U postgres -v ON_ERROR_STOP=1
Get-Content solution/lab10/02_create_table.sql -Raw | docker exec -i dbms-pg psql -U postgres -d books_fts -v ON_ERROR_STOP=1
Get-Content solution/lab10/03_sample_data.sql -Raw | docker exec -i dbms-pg psql -U postgres -d books_fts -v ON_ERROR_STOP=1
Get-Content solution/lab10/04_fts_concepts.sql -Raw | docker exec -i dbms-pg psql -U postgres -d books_fts -v ON_ERROR_STOP=1
Get-Content solution/lab10/05_gin_index.sql -Raw | docker exec -i dbms-pg psql -U postgres -d books_fts -v ON_ERROR_STOP=1
Get-Content solution/lab10/06_ranking.sql -Raw | docker exec -i dbms-pg psql -U postgres -d books_fts -v ON_ERROR_STOP=1
```

На срезе число совпадений «Harry Potter» меньше 2874 из статьи (там полный Goodreads) — это ожидаемо.

## Сборка DOCX

```powershell
cd c:\Users\trape\OneDrive\Desktop\Studies_2026
$py = "$env:USERPROFILE\.venvs\studies2026-progpractice\Scripts\python.exe"
& $py DBMS\solution\lab10\make_assets.py
$env:PYTHONPATH = ".claude\skills\md-to-docx"
& $py -m md2docx DBMS\solution\lab10\report.md --config DBMS\solution\lab10\configs\fit-rgr-gost.json -o DBMS\solution\lab10\report.docx
```

Номера страниц в содержании: `Ctrl+A`, `F9`. При желании скриншоты в `img/` можно заменить снимками pgAdmin.
