-- Раздел 3 задания: tsvector, tsquery, @@ (Moodle ЛР 10 / статья).

\echo '=== default_text_search_config ==='
SHOW default_text_search_config;

\echo '=== to_tsvector english (документация FTS) ==='
SELECT to_tsvector(
    'english',
    'Full Text Searching (or just text search) provides the capability to identify natural-language documents that satisfy a query, and optionally to sort them by relevance to the query.'
);

\echo '=== to_tsvector simple ==='
SELECT to_tsvector('simple', 'Harry Potter and the Prisoner of Azkaban');

\echo '=== to_tsquery без операторов — ожидаемая ошибка (ловится DO) ==='
DO $$
BEGIN
    PERFORM to_tsquery('full text search');
EXCEPTION WHEN others THEN
    RAISE NOTICE 'ожидаемая ошибка to_tsquery: %', SQLERRM;
END $$;

\echo '=== to_tsquery с операторами ==='
SELECT to_tsquery('full & text & search & (postgres | pg) & !mysql');

\echo '=== plainto / phraseto / websearch ==='
SELECT plainto_tsquery('english', 'full text search') AS plainto;
SELECT phraseto_tsquery('english', 'full text search') AS phraseto;
SELECT websearch_to_tsquery('english', '"full text" -mysql') AS websearch;

\echo '=== оператор @@ ==='
SELECT to_tsvector(
    'Full Text Searching (or just text search) provides the capability to identify natural-language documents that satisfy a query, and optionally to sort them by relevance to the query.'
) @@ to_tsquery('full & text & search') AS match_true;

SELECT to_tsvector(
    'Full Text Searching (or just text search) provides the capability to identify natural-language documents that satisfy a query, and optionally to sort them by relevance to the query.'
) @@ to_tsquery('full & text & search & (postgres | pg)') AS match_false;

\echo '=== поиск Harry Potter без индекса (на срезе) ==='
SELECT COUNT(*) AS harry_potter_hits
FROM books
WHERE to_tsvector('english', coalesce(title, '') || ' ' || coalesce(description, ''))
      @@ plainto_tsquery('english', 'Harry Potter');
