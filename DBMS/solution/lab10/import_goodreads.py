"""Опциональный импорт полного Goodreads JSON (NDJSON, строка = объект).

Источник данных: https://cseweb.ucsd.edu/~jmcauley/datasets/goodreads.html
Скрипт из задания Moodle (рис. 2) адаптирован на Python.

Пример:
  python import_goodreads.py --file goodreads_books.json \\
    --dsn postgresql://postgres:postgres@localhost:5432/books_fts
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import psycopg2
from psycopg2.extras import execute_values


def parse_row(record: dict) -> tuple:
    authors = record.get("authors") or []
    author_ids = []
    for a in authors:
        try:
            author_ids.append(int(a.get("author_id")))
        except (TypeError, ValueError, AttributeError):
            continue
    pages = record.get("num_pages")
    try:
        pages_i = int(pages) if pages not in (None, "") else None
    except (TypeError, ValueError):
        pages_i = None
    year = record.get("publication_year")
    try:
        year_i = int(year) if year not in (None, "") else None
    except (TypeError, ValueError):
        year_i = None
    rating = record.get("average_rating")
    try:
        rating_f = float(rating) if rating not in (None, "") else None
    except (TypeError, ValueError):
        rating_f = None
    rating_count = record.get("ratings_count")
    try:
        rating_count_i = int(rating_count) if rating_count not in (None, "") else None
    except (TypeError, ValueError):
        rating_count_i = None
    return (
        record.get("isbn") or None,
        record.get("title") or None,
        record.get("description") or None,
        year_i,
        rating_f,
        rating_count_i,
        pages_i,
        author_ids or None,
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True, type=Path)
    ap.add_argument("--dsn", default="postgresql://postgres:postgres@localhost:5432/books_fts")
    ap.add_argument("--batch", type=int, default=5000)
    ap.add_argument("--limit", type=int, default=0, help="0 = все строки")
    args = ap.parse_args()

    conn = psycopg2.connect(args.dsn)
    conn.autocommit = False
    cur = conn.cursor()
    cur.execute("TRUNCATE books RESTART IDENTITY")
    batch: list[tuple] = []
    total = 0
    with args.file.open(encoding="utf-8") as f:
        for line in f:
            if args.limit and total >= args.limit:
                break
            line = line.strip()
            if not line:
                continue
            try:
                batch.append(parse_row(json.loads(line)))
            except json.JSONDecodeError:
                continue
            if len(batch) >= args.batch:
                execute_values(
                    cur,
                    "INSERT INTO books (isbn, title, description, year, rating, "
                    "rating_count, pages, authors) VALUES %s",
                    batch,
                )
                total += len(batch)
                batch.clear()
                conn.commit()
                print("inserted", total)
    if batch:
        execute_values(
            cur,
            "INSERT INTO books (isbn, title, description, year, rating, "
            "rating_count, pages, authors) VALUES %s",
            batch,
        )
        total += len(batch)
        conn.commit()
    cur.execute("SELECT COUNT(*) FROM books")
    print("done, count=", cur.fetchone()[0])
    cur.close()
    conn.close()


if __name__ == "__main__":
    main()
