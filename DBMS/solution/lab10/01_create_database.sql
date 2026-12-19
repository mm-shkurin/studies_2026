-- ЛР 10. База для полнотекстового поиска (по заданию Moodle / статье Schibsted–Vend).
-- Отдельная БД books_fts — не пересекается с formula1 из ЛР 2–9.
-- Источник схемы: Moodle «Лабораторная работа №10.pdf», разд. 2; оригинал SQL —
-- https://schibsted-vend.pl/blog/how-to-use-postgresql-full-text-search/

DROP DATABASE IF EXISTS books_fts;
CREATE DATABASE books_fts
    WITH OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'en_US.utf8'
    LC_CTYPE = 'en_US.utf8'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1;

COMMENT ON DATABASE books_fts IS 'ЛР 10: FTS, набор книг (образец Goodreads)';
