"""Скриншоты SQL и результатов запросов для отчёта ЛР 10."""
from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
IMG = ROOT / "img"
IMG.mkdir(exist_ok=True)

DOCKER = [
    "docker", "exec", "-i", "dbms-pg",
    "psql", "-U", "postgres", "-v", "ON_ERROR_STOP=1",
]


def font(size: int = 14) -> ImageFont.ImageFont:
    for name in (
        r"C:\Windows\Fonts\consola.ttf",
        r"C:\Windows\Fonts\cour.ttf",
        r"C:\Windows\Fonts\arial.ttf",
    ):
        p = Path(name)
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def wrap_line(line: str, f: ImageFont.ImageFont, max_px: int) -> list[str]:
    if not line:
        return [" "]
    if f.getbbox(line)[2] <= max_px:
        return [line]
    parts: list[str] = []
    current = ""
    for ch in line:
        trial = current + ch
        if f.getbbox(trial)[2] <= max_px:
            current = trial
        else:
            if current:
                parts.append(current)
            current = ch
    if current:
        parts.append(current)
    return parts or [" "]


def text_image(lines: list[str], out: Path, title: str | None = None, max_width: int = 1400) -> None:
    f = font(14)
    ft = font(15)
    pad = 18
    max_px = max_width - pad * 2
    raw = ([title, ""] if title else []) + lines
    content: list[tuple[str, bool]] = []
    for i, line in enumerate(raw):
        is_title = bool(title) and i == 0
        wrapped = wrap_line(line, ft if is_title else f, max_px)
        for j, piece in enumerate(wrapped):
            content.append((piece, is_title and j == 0))
    heights = []
    for line, is_title in content:
        use = ft if is_title else f
        bbox = use.getbbox(line if line else " ")
        heights.append(bbox[3] - bbox[1] + 6)
    w = max_width
    h = sum(heights) + pad * 2
    img = Image.new("RGB", (w, h), (248, 249, 251))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, w - 1, h - 1], outline=(180, 186, 196))
    y = pad
    for (line, is_title), ht in zip(content, heights):
        use = ft if is_title else f
        color = (30, 40, 60) if is_title else (20, 20, 20)
        draw.text((pad, y), line, fill=color, font=use)
        y += ht
    img.save(out)


def code_image(sql_path: Path, out: Path, title: str) -> None:
    raw = sql_path.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    lines = [f"{i:02d}  {line}" for i, line in enumerate(raw, start=1)]
    text_image(lines, out, title=title)


def psql(sql: str, db: str | None = "books_fts") -> str:
    cmd = DOCKER + (["-d", db] if db else []) + ["-c", sql]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (r.stdout or "") + (r.stderr or "")
    if r.returncode != 0:
        raise RuntimeError(out)
    return out


def psql_file(path: Path, db: str | None = None) -> str:
    cmd = DOCKER + (["-d", db] if db else [])
    r = subprocess.run(
        cmd,
        input=path.read_text(encoding="utf-8"),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    out = (r.stdout or "") + (r.stderr or "")
    if r.returncode != 0:
        raise RuntimeError(f"{path.name}: {out}")
    return out


def shot(name: str, sql: str, title: str) -> None:
    lines = [
        ln for ln in psql(sql).replace("\r\n", "\n").strip("\n").split("\n")
        if ln.strip() not in {"BEGIN", "COMMIT", "SET"}
    ]
    if len(lines) > 40:
        lines = lines[:40] + ["…"]
    text_image(lines, IMG / name, title=title)


def combo(name: str, sql: str, title: str) -> None:
    """Скрин запроса: текст SQL и результат psql."""
    result = psql(sql).replace("\r\n", "\n").strip("\n").split("\n")
    if len(result) > 28:
        result = result[:28] + ["…"]
    sql_lines = [ln.rstrip() for ln in sql.strip().split("\n")]
    lines = ["-- SQL --", *sql_lines, "", "-- результат --", *result]
    text_image(lines, IMG / name, title=title)


def main() -> None:
    psql_file(ROOT / "01_create_database.sql")
    psql_file(ROOT / "02_create_table.sql", "books_fts")
    psql_file(ROOT / "03_sample_data.sql", "books_fts")

    code_image(ROOT / "01_create_database.sql", IMG / "code_01_db.png", "01_create_database.sql")
    code_image(ROOT / "02_create_table.sql", IMG / "code_02_table.png", "02_create_table.sql")
    raw = (ROOT / "03_sample_data.sql").read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    head = [f"{i:02d}  {line}" for i, line in enumerate(raw[:28], start=1)] + ["…"]
    text_image(head, IMG / "code_03_data.png", title="03_sample_data.sql (начало файла)")
    code_image(ROOT / "04_fts_concepts.sql", IMG / "code_04_fts.png", "04_fts_concepts.sql")
    code_image(ROOT / "05_gin_index.sql", IMG / "code_05_gin.png", "05_gin_index.sql")
    code_image(ROOT / "06_ranking.sql", IMG / "code_06_rank.png", "06_ranking.sql")

    shot("count_books.png", "SELECT COUNT(*) AS books_cnt FROM books;", "COUNT(*) FROM books")
    combo(
        "tsvector_english.png",
        "SELECT to_tsvector('english', 'Full Text Searching (or just text search) provides the capability to identify natural-language documents that satisfy a query, and optionally to sort them by relevance to the query.');",
        "to_tsvector english",
    )
    combo(
        "tsvector_simple.png",
        "SELECT to_tsvector('simple', 'Harry Potter and the Prisoner of Azkaban');",
        "to_tsvector simple",
    )
    combo(
        "tsquery_ops.png",
        "SELECT to_tsquery('full & text & search & (postgres | pg) & !mysql');",
        "to_tsquery",
    )
    combo(
        "tsquery_plain.png",
        "SELECT plainto_tsquery('english', 'full text search') AS plainto, phraseto_tsquery('english', 'full text search') AS phraseto, websearch_to_tsquery('english', '\"full text\" -mysql') AS websearch;",
        "plainto / phraseto / websearch",
    )
    combo(
        "match_op.png",
        "SELECT to_tsvector('Full Text Searching provides the capability to identify natural-language documents') @@ to_tsquery('full & text & search') AS match_true;",
        "оператор @@",
    )
    combo(
        "harry_count.png",
        "SELECT COUNT(*) AS harry_potter_hits FROM books WHERE to_tsvector('english', coalesce(title, '') || ' ' || coalesce(description, '')) @@ plainto_tsquery('english', 'Harry Potter');",
        "поиск Harry Potter без индекса",
    )

    psql_file(ROOT / "05_gin_index.sql", "books_fts")
    shot(
        "explain_default.png",
        "EXPLAIN (ANALYZE, BUFFERS) SELECT COUNT(*) FROM books WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter');",
        "EXPLAIN после GIN",
    )
    shot(
        "explain_gin.png",
        "BEGIN; SET LOCAL enable_seqscan = off; EXPLAIN (ANALYZE, BUFFERS) SELECT COUNT(*) FROM books WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter'); COMMIT;",
        "EXPLAIN enable_seqscan=off",
    )
    combo(
        "harry_count_idx.png",
        "SELECT COUNT(*) AS harry_potter_hits FROM books WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter');",
        "поиск Harry Potter по search_vector",
    )

    combo(
        "rank_basic.png",
        "SELECT title, ts_rank(search_vector, plainto_tsquery('english', 'Harry Potter')) AS rank FROM books WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter') ORDER BY rank DESC LIMIT 10;",
        "ts_rank",
    )
    combo(
        "rank_norm.png",
        "SELECT title, ts_rank(search_vector, plainto_tsquery('english', 'Harry Potter'), 2) AS rank FROM books WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter') ORDER BY rank DESC LIMIT 10;",
        "ts_rank нормализация 2",
    )
    combo(
        "rank_weight.png",
        "SELECT title, ts_rank(setweight(to_tsvector('english', coalesce(title, '')), 'A') || setweight(to_tsvector('english', coalesce(description, '')), 'D'), plainto_tsquery('english', 'Harry Potter')) AS rank FROM books WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter') ORDER BY rank DESC LIMIT 10;",
        "setweight A/D",
    )
    combo(
        "rank_custom.png",
        "SELECT title, rating_count, rating, ts_rank(setweight(to_tsvector('english', coalesce(title, '')), 'A') || setweight(to_tsvector('english', coalesce(description, '')), 'D'), plainto_tsquery('english', 'Harry Potter')) * rating / 5 * ln(rating_count + 1) / ln((SELECT MAX(rating_count) FROM books) + 1) AS total_rank FROM books WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter') ORDER BY total_rank DESC NULLS LAST LIMIT 10;",
        "кастомный ранг",
    )
    combo(
        "headline.png",
        "SELECT title, ts_headline('english', coalesce(description, ''), plainto_tsquery('english', 'Harry Potter'), 'MaxWords=20, MinWords=5') AS headline FROM books WHERE search_vector @@ plainto_tsquery('english', 'Harry Potter') ORDER BY rating_count DESC NULLS LAST LIMIT 5;",
        "ts_headline",
    )
    print("assets:", len(list(IMG.glob("*.png"))))


if __name__ == "__main__":
    main()
