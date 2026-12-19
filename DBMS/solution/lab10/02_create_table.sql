-- Таблица books — Moodle ЛР 10, рис. 1 / статья Schibsted–Vend.
-- Выполнять в базе books_fts: \c books_fts

DROP TABLE IF EXISTS books CASCADE;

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

COMMENT ON TABLE books IS 'Каталог книг для демонстрации FTS (Goodreads-подобная схема)';
