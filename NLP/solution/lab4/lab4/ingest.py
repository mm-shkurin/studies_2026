"""Build Chroma collection from Constitution chunks (Лаб4.md этап 2)."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from lab4.chunking import analyze_structure, chunk_by_article, chunks_to_langchain_docs
from lab4.config import CHROMA_DIR, COLLECTION_NAME
from lab4.pipeline import get_embeddings


def build_index(*, reset: bool = True) -> dict:
    structure = analyze_structure()
    chunks = chunk_by_article()
    docs = chunks_to_langchain_docs(chunks)

    if reset and CHROMA_DIR.exists():
        shutil.rmtree(CHROMA_DIR)
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)

    from langchain_community.vectorstores import Chroma

    vs = Chroma.from_documents(
        documents=docs,
        embedding=get_embeddings(),
        collection_name=COLLECTION_NAME,
        persist_directory=str(CHROMA_DIR),
    )
    # ensure persist
    if hasattr(vs, "persist"):
        vs.persist()

    report = {
        "structure": structure,
        "n_chunks": len(chunks),
        "chroma_dir": str(CHROMA_DIR),
        "sample_meta": [
            {"id": c.chunk_id, "statya": c.statya, "glava": c.glava, "razdel": c.razdel}
            for c in chunks[:5]
        ],
    }
    out = Path(__file__).resolve().parent.parent / "ingest_report.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


def main() -> None:
    report = build_index(reset=True)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
