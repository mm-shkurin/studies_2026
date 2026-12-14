-- Раздел 5: ts_rank, нормализация, setweight, кастомный ранг (rating + popularity).

\echo '=== базовый ts_rank ==='
SELECT title,
       ts_rank(search_vector, plainto_tsquery('english', 'Harry Potter')) AS rank
FROM books
WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter')
ORDER BY rank DESC
LIMIT 10;

\echo '=== ts_rank с нормализацией 2 (длина документа) ==='
SELECT title,
       ts_rank(search_vector, plainto_tsquery('english', 'Harry Potter'), 2) AS rank
FROM books
WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter')
ORDER BY rank DESC
LIMIT 10;

\echo '=== setweight title=A, description=D ==='
SELECT title,
       ts_rank(
           setweight(to_tsvector('english', coalesce(title, '')), 'A') ||
           setweight(to_tsvector('english', coalesce(description, '')), 'D'),
           plainto_tsquery('english', 'Harry Potter')
       ) AS rank
FROM books
WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter')
ORDER BY rank DESC
LIMIT 10;

\echo '=== кастомный ранг: ts_rank * rating/5 * log(popularity) ==='
-- В полном Goodreads max(rating_count)=4899965; на срезе берём динамический максимум.
SELECT title,
       rating_count,
       rating,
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

\echo '=== ts_headline (разд. 6 задания) ==='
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
