"""Unit tests for Constitution chunking (no GPU / LLM)."""

from lab4.chunking import analyze_structure, chunk_by_article


def test_structure_has_articles():
    s = analyze_structure()
    assert s["min_unit"] == "Статья"
    assert s["n_statya"] >= 100


def test_chunk_meta_fields():
    chunks = chunk_by_article()
    assert len(chunks) >= 100
    c = next(x for x in chunks if x.statya == "1")
    assert "Статья 1" in c.text
    assert c.razdel
    assert c.glava
    assert c.chunk_id == "art-1"
