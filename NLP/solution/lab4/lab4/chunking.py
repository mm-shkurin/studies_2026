"""Chunk Constitution RF by Article (Лаб4.md п.2–3; единица = Статья)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from docx import Document

from lab4.config import CONSTITUTION_DOCX, CONSTITUTION_MD


@dataclass
class Chunk:
    chunk_id: str
    text: str
    razdel: str
    glava: str
    statya: str


_RE_RAZDEL = re.compile(r"^РАЗДЕЛ\s+(.+)$", re.IGNORECASE)
_RE_GLAVA = re.compile(r"^ГЛАВА\s+(\d+)\.?\s*(.*)$", re.IGNORECASE)
_RE_STATYA = re.compile(r"^Статья\s+(\d+(?:\.\d+)?)\.?\s*(.*)$", re.IGNORECASE)


def load_constitution_lines() -> list[str]:
    """Prefer docx (методичка); fallback to notes markdown."""
    if CONSTITUTION_DOCX.is_file():
        doc = Document(str(CONSTITUTION_DOCX))
        lines = [p.text.strip() for p in doc.paragraphs if p.text and p.text.strip()]
        if lines:
            return lines
    if CONSTITUTION_MD.is_file():
        raw = CONSTITUTION_MD.read_text(encoding="utf-8")
        return [ln.strip() for ln in raw.splitlines() if ln.strip()]
    raise FileNotFoundError(f"No constitution source: {CONSTITUTION_DOCX} / {CONSTITUTION_MD}")


def analyze_structure(lines: list[str] | None = None) -> dict:
    """Short structural report for Lab stage 2."""
    lines = lines or load_constitution_lines()
    razdels, glavas, articles = set(), set(), []
    for ln in lines:
        if m := _RE_RAZDEL.match(ln):
            razdels.add(m.group(1).strip())
        elif m := _RE_GLAVA.match(ln):
            glavas.add(m.group(1))
        elif m := _RE_STATYA.match(ln):
            articles.append(m.group(1))
    return {
        "min_unit": "Статья",
        "n_lines": len(lines),
        "n_razdel": len(razdels),
        "n_glava": len(glavas),
        "n_statya": len(articles),
        "razdels": sorted(razdels),
        "source": str(CONSTITUTION_DOCX if CONSTITUTION_DOCX.is_file() else CONSTITUTION_MD),
    }


def chunk_by_article(lines: list[str] | None = None) -> list[Chunk]:
    lines = lines or load_constitution_lines()
    razdel = ""
    glava = ""
    current_num: str | None = None
    current_title = ""
    buf: list[str] = []
    chunks: list[Chunk] = []

    def flush() -> None:
        nonlocal current_num, current_title, buf
        if current_num is None or not buf:
            current_num, current_title, buf = None, "", []
            return
        body = "\n".join(buf).strip()
        header = f"Статья {current_num}"
        if current_title:
            header = f"{header}. {current_title}"
        text = f"{header}\n{body}".strip()
        chunks.append(
            Chunk(
                chunk_id=f"art-{current_num}",
                text=text,
                razdel=razdel or "—",
                glava=glava or "—",
                statya=current_num,
            )
        )
        current_num, current_title, buf = None, "", []

    for ln in lines:
        if m := _RE_RAZDEL.match(ln):
            flush()
            razdel = m.group(1).strip()
            continue
        if m := _RE_GLAVA.match(ln):
            flush()
            title = m.group(2).strip()
            glava = f"{m.group(1)}" + (f". {title}" if title else "")
            # In the docx the chapter title often sits on the next line
            if not title:
                glava = f"{m.group(1)}.__PENDING_TITLE__"
            continue
        if m := _RE_STATYA.match(ln):
            flush()
            current_num = m.group(1)
            current_title = m.group(2).strip()
            continue
        if glava.endswith("__PENDING_TITLE__") and current_num is None:
            num = glava.replace(".__PENDING_TITLE__", "")
            glava = f"{num}. {ln}"
            continue
        if current_num is not None:
            buf.append(ln)

    flush()
    return chunks


def chunks_to_langchain_docs(chunks: list[Chunk]):
    """LangChain Document list (фреймворк связывания — Лаб4.md п.1)."""
    from langchain_core.documents import Document

    return [
        Document(
            page_content=c.text,
            metadata={
                "chunk_id": c.chunk_id,
                "razdel": c.razdel,
                "glava": c.glava,
                "statya": c.statya,
            },
        )
        for c in chunks
    ]
