{{json
{
  "discipline": "Системы управления базами данных",
  "title": "Полнотекстовый поиск в СУБД PostgreSQL",
  "student": {"name": "Шкурина Михаила Сергеевича", "course": "3", "group": "ФИТ-242", "program": "02.03.02 Фундаментальная информатика и информационные технологии"},
  "teacher": {"title": "доц., к.н.", "name": "Моисеева Н. А."},
  "institution": {"short": "ОмГТУ", "department": "ПМиФИ", "year": "2026"},
  "work": {"type": "Лабораторная работа №10"}
}
}}

# СОДЕРЖАНИЕ

---

# ВВЕДЕНИЕ

Полнотекстовый поиск (Full-Text Search, FTS) в PostgreSQL позволяет искать документы по словам с учётом словоформ, стоп-слов и релевантности. В отличие от `LIKE`, поиск опирается на типы `tsvector` и `tsquery`, оператор `@@` и индекс GIN [1; 2].

Цель работы — освоить встроенный полнотекстовый поиск PostgreSQL: создать базу книг, выполнить примеры с `tsvector` / `tsquery` / `@@`, построить GIN-индекс по сгенерированному столбцу `search_vector`, отсортировать результаты по релевантности и получить фрагменты текста функцией `ts_headline`.

Для достижения цели поставлены следующие задачи.

1. Создать базу данных `books_fts` и таблицу `books`.
2. Загрузить учебный набор данных (срез вместо полного Goodreads; задание допускает свой набор).
3. Выполнить практику по типам `tsvector`, `tsquery` и оператору `@@`.
4. Создать GIN-индекс и проверить план выполнения запроса.
5. Выполнить ранжирование `ts_rank`, веса `setweight`, кастомный ранг и `ts_headline`.

Работа выполнена на PostgreSQL 15. Полный набор Goodreads (~2,3 млн книг) не загружался: в задании допускается выбранный набор данных [1]. На учебном срезе число совпадений «Harry Potter» меньше значения из статьи-образца, что ожидаемо.

---

## Создание базы данных и таблицы books

Создана отдельная база `books_fts`, чтобы не смешивать практику FTS с базой лабораторных работ 2–9. Скрипт создания базы приведён в листинге ниже, скриншот файла — на рисунке.

Листинг: Создание базы данных books_fts

```sql
DROP DATABASE IF EXISTS books_fts;
CREATE DATABASE books_fts
    WITH OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'en_US.utf8'
    LC_CTYPE = 'en_US.utf8'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1;
```

![Скриншот файла 01_create_database.sql](img/code_01_db.png)

Таблица `books` соответствует схеме задания: `isbn`, `title`, `description`, `year`, `rating`, `rating_count`, `pages`, `authors[]`.

Листинг: Создание таблицы books

```sql
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    isbn TEXT,
    title TEXT,
    description TEXT,
    year INTEGER,
    rating FLOAT,
    rating_count INTEGER,
    pages INTEGER,
    authors INTEGER[]
);
```

![Скриншот файла 02_create_table.sql](img/code_02_table.png)

## Загрузка данных

В таблицу загружен учебный срез из 100 книг: серия Harry Potter и дополнительные строки, достаточные для запросов `@@`, GIN и ранжирования. Начало файла наполнения показано на рисунке. Число записей проверено запросом `COUNT(*)`.

![Начало файла 03_sample_data.sql](img/code_03_data.png)

![Результат COUNT(*) FROM books](img/count_books.png)

## Ключевые понятия FTS

Конфигурация текстового поиска по умолчанию — `english`. Функция `to_tsvector` строит документ: стоп-слова отбрасываются, слова приводятся к лексемам. Конфигурация `simple` стоп-слова не удаляет и стемминг не выполняет.

Листинг: Практика tsvector, tsquery и оператора @@

```sql
SHOW default_text_search_config;

SELECT to_tsvector(
    'english',
    'Full Text Searching (or just text search) provides the capability to identify natural-language documents that satisfy a query, and optionally to sort them by relevance to the query.'
);

SELECT to_tsvector('simple', 'Harry Potter and the Prisoner of Azkaban');

SELECT to_tsquery('full & text & search & (postgres | pg) & !mysql');

SELECT plainto_tsquery('english', 'full text search') AS plainto;
SELECT phraseto_tsquery('english', 'full text search') AS phraseto;
SELECT websearch_to_tsquery('english', '"full text" -mysql') AS websearch;

SELECT COUNT(*) AS harry_potter_hits
FROM books
WHERE to_tsvector('english', coalesce(title, '') || ' ' || coalesce(description, ''))
      @@ plainto_tsquery('english', 'Harry Potter');
```

![Скриншот файла 04_fts_concepts.sql](img/code_04_fts.png)

### 3.1 Типы tsvector и tsquery

Результат `to_tsvector` для конфигурации `english` и для `simple` показан на рисунках ниже. Функция `to_tsquery` требует явных операторов `&`, `|`, `!`. Функции `plainto_tsquery`, `phraseto_tsquery` и `websearch_to_tsquery` принимают обычный текст.

![Результат to_tsvector с конфигурацией english](img/tsvector_english.png)

![Результат to_tsvector с конфигурацией simple](img/tsvector_simple.png)

![Результат to_tsquery с операторами](img/tsquery_ops.png)

![Результаты plainto_tsquery, phraseto_tsquery и websearch_to_tsquery](img/tsquery_plain.png)

### 3.2 Оператор сопоставления

Оператор `@@` проверяет соответствие документа запросу. Поиск «Harry Potter» по полям `title` и `description` на учебном срезе дал 71 совпадение. Функция `coalesce` подставляет пустую строку вместо `NULL`, иначе конкатенация дала бы `NULL` и строка не попала бы в поиск.

![Проверка оператора @@](img/match_op.png)

![Число книг по запросу Harry Potter без индекса](img/harry_count.png)

## Индексация GIN

На малом срезе планировщик может выбрать Seq Scan даже после создания индекса. Чтобы показать работу GIN, дополнительно выполнен `EXPLAIN` с `enable_seqscan = off`. Выбрана стратегия задания: сгенерированный столбец `search_vector` и индекс GIN.

Листинг: Сгенерированный столбец search_vector и индекс GIN

```sql
ALTER TABLE books
    ADD COLUMN search_vector tsvector
    GENERATED ALWAYS AS (
        to_tsvector('english', coalesce(title, '') || ' ' || coalesce(description, ''))
    ) STORED;

CREATE INDEX search_vector_idx ON books USING GIN (search_vector);

EXPLAIN (ANALYZE, BUFFERS)
SELECT COUNT(*)
FROM books
WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter');
```

![Скриншот файла 05_gin_index.sql](img/code_05_gin.png)

На 100 строках планировщик оставляет Seq Scan. При `enable_seqscan = off` появляется Bitmap Index Scan по `search_vector_idx`. Повторный `COUNT` по столбцу `search_vector` снова даёт 71.

![План EXPLAIN после создания GIN](img/explain_default.png)

![План EXPLAIN при enable_seqscan = off](img/explain_gin.png)

![Число книг по запросу Harry Potter с search_vector](img/harry_count_idx.png)

## Ранжирование и ts_headline

Функция `ts_rank` оценивает частоту совпавших лексем. Третий аргумент `2` делит ранг на длину документа. Функция `setweight` назначает веса: совпадение в `title` (вес A) важнее совпадения в `description` (вес D). Веса не ставятся в `WHERE`, чтобы PostgreSQL мог использовать индекс при отборе строк.

Кастомный ранг учитывает оценку книги и популярность: `ts_rank * rating / 5 * ln(rating_count + 1) / ln(max(rating_count) + 1)`. На учебном срезе максимум `rating_count` берётся динамически, а не константой 4899965 из полного Goodreads.

Листинг: Ранжирование ts_rank, setweight, кастомный ранг и ts_headline

```sql
SELECT title,
       ts_rank(search_vector, plainto_tsquery('english', 'Harry Potter')) AS rank
FROM books
WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter')
ORDER BY rank DESC
LIMIT 10;

SELECT title,
       ts_rank(
           setweight(to_tsvector('english', coalesce(title, '')), 'A') ||
           setweight(to_tsvector('english', coalesce(description, '')), 'D'),
           plainto_tsquery('english', 'Harry Potter')
       )
       * rating / 5
       * ln(rating_count + 1) / ln((SELECT MAX(rating_count) FROM books) + 1)
       AS total_rank
FROM books
WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter')
ORDER BY total_rank DESC NULLS LAST
LIMIT 10;

SELECT title,
       ts_headline(
           'english',
           coalesce(description, ''),
           plainto_tsquery('english', 'Harry Potter'),
           'MaxWords=20, MinWords=5'
       ) AS headline
FROM books
WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter')
ORDER BY rating_count DESC NULLS LAST
LIMIT 5;
```

![Скриншот файла 06_ranking.sql](img/code_06_rank.png)

Результаты базового `ts_rank`, нормализации, весов, кастомного ранга и `ts_headline` показаны на рисунках ниже. По кастомному рангу первой оказывается книга Harry Potter and the Sorcerer's Stone.

![Базовое ранжирование ts_rank](img/rank_basic.png)

![Ранжирование ts_rank с нормализацией 2](img/rank_norm.png)

![Ранжирование с весами setweight](img/rank_weight.png)

![Кастомный ранг с рейтингом и популярностью](img/rank_custom.png)

![Фрагменты текста ts_headline](img/headline.png)

---

# ЗАКЛЮЧЕНИЕ

В ходе лабораторной работы создана база `books_fts` с таблицей `books` и учебным срезом данных. Выполнены примеры `to_tsvector`, `to_tsquery`, `plainto_tsquery`, `phraseto_tsquery`, `websearch_to_tsquery` и оператора `@@`. Построен GIN-индекс по сгенерированному столбцу `search_vector`; при `enable_seqscan = off` план содержит Bitmap Index Scan. Выполнено ранжирование `ts_rank`, учтены длина документа и веса полей, рассчитан кастомный ранг и получены фрагменты `ts_headline`. Цель работы достигнута.

---

# СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ

- Лабораторная работа № 10. Полнотекстовый поиск (Full-Text Search, FTS) в PostgreSQL : метод. материалы / ОмГТУ, каф. ПМиФИ. — Омск, 2026.
- PostgreSQL 15 Documentation. Chapter 12. Full Text Search. — URL: https://www.postgresql.org/docs/15/textsearch.html (дата обращения: 19.12.2026).
- How to Use PostgreSQL Full-Text Search / Schibsted Vend. — URL: https://schibsted-vend.pl/blog/how-to-use-postgresql-full-text-search/ (дата обращения: 19.12.2026).
