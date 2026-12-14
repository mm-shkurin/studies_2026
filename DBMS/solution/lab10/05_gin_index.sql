-- Раздел 4: GIN-индекс. Берём стратегию «сгенерированный столбец» (рис. 14 задания).

DROP INDEX IF EXISTS search_vector_idx;
ALTER TABLE books DROP COLUMN IF EXISTS search_vector;

ALTER TABLE books
    ADD COLUMN search_vector tsvector
    GENERATED ALWAYS AS (
        to_tsvector('english', coalesce(title, '') || ' ' || coalesce(description, ''))
    ) STORED;

CREATE INDEX search_vector_idx ON books USING GIN (search_vector);

\echo '=== EXPLAIN после GIN (на малом срезе планировщик может выбрать Seq Scan) ==='
EXPLAIN (ANALYZE, BUFFERS)
SELECT COUNT(*)
FROM books
WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter');

\echo '=== EXPLAIN с enable_seqscan=off — Bitmap Index Scan по search_vector_idx ==='
SET enable_seqscan = off;
EXPLAIN (ANALYZE, BUFFERS)
SELECT COUNT(*)
FROM books
WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter');
RESET enable_seqscan;

\echo '=== COUNT с индексом ==='
SELECT COUNT(*) AS harry_potter_hits
FROM books
WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter');
