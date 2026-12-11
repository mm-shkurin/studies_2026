"""Paths and model IDs for Lab 4 (open-weight only; Lab4.md epigraph)."""

from __future__ import annotations

import os
from pathlib import Path

LAB4_ROOT = Path(__file__).resolve().parent.parent
REPO_NLP = LAB4_ROOT.parent.parent  # .../NLP
CONSTITUTION_DOCX = REPO_NLP / "materials" / "files" / "constitutionrf.docx"
CONSTITUTION_MD = REPO_NLP / "materials" / "notes" / "constitutionrf.md"

CACHE_ROOT = Path(os.environ.get("STUDIES2026_NLP_CACHE", Path.home() / ".cache" / "studies2026-nlp"))
CHROMA_DIR = CACHE_ROOT / "lab4-chroma"
COLLECTION_NAME = "constitution_rf"

# Embeddings / reranker / LLM — CPU-friendly open weights (вне курса: конкретные HF id)
EMBEDDING_MODEL = os.environ.get(
    "LAB4_EMBEDDING_MODEL", "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)
# Multilingual cross-encoder (English ms-marco poorly ranks Russian legal text)
RERANKER_MODEL = os.environ.get(
    "LAB4_RERANKER_MODEL", "cross-encoder/mmarco-mMiniLMv2-L12-H384-v1"
)
LLM_MODEL = os.environ.get("LAB4_LLM_MODEL", "Qwen/Qwen2.5-0.5B-Instruct")

RETRIEVE_K = int(os.environ.get("LAB4_RETRIEVE_K", "12"))
RERANK_TOP_N = int(os.environ.get("LAB4_RERANK_TOP_N", "4"))
MAX_NEW_TOKENS = int(os.environ.get("LAB4_MAX_NEW_TOKENS", "192"))
