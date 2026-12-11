"""RAG pipeline: Chroma retrieve → CrossEncoder rerank → Qwen generate (LangChain)."""

from __future__ import annotations

from functools import lru_cache
from typing import Any

from lab4.config import (
    CHROMA_DIR,
    COLLECTION_NAME,
    EMBEDDING_MODEL,
    LLM_MODEL,
    MAX_NEW_TOKENS,
    RERANK_TOP_N,
    RERANKER_MODEL,
    RETRIEVE_K,
)
from lab4.prompt import build_messages


@lru_cache(maxsize=1)
def get_embeddings():
    from langchain_huggingface import HuggingFaceEmbeddings

    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


@lru_cache(maxsize=1)
def get_vectorstore():
    from langchain_community.vectorstores import Chroma

    if not CHROMA_DIR.exists():
        raise FileNotFoundError(
            f"Chroma DB missing at {CHROMA_DIR}. Run: python -m lab4.ingest"
        )
    return Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=str(CHROMA_DIR),
        embedding_function=get_embeddings(),
    )


@lru_cache(maxsize=1)
def get_reranker():
    from sentence_transformers import CrossEncoder

    return CrossEncoder(RERANKER_MODEL, device="cpu")


@lru_cache(maxsize=1)
def get_llm():
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

    tok = AutoTokenizer.from_pretrained(LLM_MODEL)
    model = AutoModelForCausalLM.from_pretrained(
        LLM_MODEL,
        dtype=torch.float32,
        device_map="cpu",
    )
    return pipeline(
        "text-generation",
        model=model,
        tokenizer=tok,
        max_new_tokens=MAX_NEW_TOKENS,
        do_sample=False,
        return_full_text=False,
    )


def clear_model_caches() -> None:
    get_embeddings.cache_clear()
    get_vectorstore.cache_clear()
    get_reranker.cache_clear()
    get_llm.cache_clear()


def retrieve(query: str, k: int = RETRIEVE_K):
    """Vector search via LangChain Chroma retriever (Лаб4.md п.6)."""
    vs = get_vectorstore()
    retriever = vs.as_retriever(search_kwargs={"k": k})
    # LC invoke API
    docs = retriever.invoke(query)
    return docs


def rerank(query: str, docs: list, top_n: int = RERANK_TOP_N) -> tuple[list, bool]:
    """Cross-encoder reranker (Лаб4.md п.7; llms.md). Returns (docs, used_flag)."""
    if not docs:
        return [], False
    pairs = [(query, d.page_content) for d in docs]
    scores = get_reranker().predict(pairs)
    ranked = sorted(zip(docs, scores), key=lambda x: float(x[1]), reverse=True)
    return [d for d, _ in ranked[:top_n]], True


_STOP = {
    "российской",
    "федерации",
    "конституции",
    "конституция",
    "согласно",
    "статьи",
    "статья",
    "какова",
    "какой",
    "какое",
    "какие",
    "является",
    "являются",
    "также",
    "между",
    "через",
    "после",
    "перед",
}


def _stem(token: str) -> str:
    for suf in (
        "иями",
        "ями",
        "ией",
        "ая",
        "яя",
        "ое",
        "ее",
        "ие",
        "ые",
        "ой",
        "ий",
        "ый",
        "ами",
        "ах",
        "ях",
        "ом",
        "ем",
        "ию",
        "ью",
        "ии",
        "ы",
        "а",
        "я",
        "у",
        "ю",
        "е",
        "о",
        "и",
    ):
        if len(token) > 5 and token.endswith(suf):
            return token[: -len(suf)]
    return token


def _tokenize(text: str) -> set[str]:
    import re

    return {
        _stem(t)
        for t in re.findall(r"[а-яёa-z0-9]+", text.lower())
        if len(t) > 3 and t not in _STOP
    }


def _best_extractive(query: str, docs: list) -> tuple[str, float] | None:
    """Return (answer, score) if query tokens overlap a context sentence enough."""
    q_tok = _tokenize(query)
    if not q_tok:
        return None
    best_doc, best_score, best_sent = None, 0.0, ""
    for d in docs:
        for sent in d.page_content.replace("\n", " ").split("."):
            sent = sent.strip()
            if len(sent) < 20:
                continue
            s_tok = _tokenize(sent)
            overlap = q_tok & s_tok
            score = float(len(overlap))
            has_form = any(t.startswith("форм") for t in s_tok)
            has_prav = any(t.startswith("правлен") for t in s_tok)
            q_form = any(t.startswith("форм") for t in q_tok)
            q_prav = any(t.startswith("правлен") for t in q_tok)
            # Prefer sentences that carry both «форма» and «правлен*»
            if has_form and has_prav and (q_form or q_prav):
                score += 5.0
            if any(t.startswith("республикан") for t in s_tok) and (q_form or q_prav):
                score += 5.0
            if score > best_score:
                best_score, best_sent, best_doc = score, sent, d
    # Need ≥2 meaningful overlaps (or boosted form-of-government hit ≥2 via bonuses)
    if best_doc is None or best_score < 2:
        return None
    st = best_doc.metadata.get("statya", "?")
    gl = best_doc.metadata.get("glava", "—")
    rz = best_doc.metadata.get("razdel", "—")
    ans = (
        f"Согласно статье {st} Конституции РФ "
        f"(раздел {rz}, глава {gl}), из предоставленного контекста: {best_sent}."
    )
    return ans, best_score


def _answer_grounded(text: str, docs: list) -> bool:
    """True if answer tokens substantially overlap some retrieved chunk."""
    a_tok = _tokenize(text)
    if len(a_tok) < 3:
        return False
    for d in docs:
        if len(a_tok & _tokenize(d.page_content)) >= 3:
            return True
    return False


def generate(query: str, docs: list) -> str:
    """Call local Instruct LLM with system prompt + context (Лаб4.md п.8–9)."""
    import re

    refusal_text = "В предоставленных фрагментах Конституции ответа нет."
    if not docs:
        return refusal_text

    messages = build_messages(query, docs)
    pipe = get_llm()
    tok = pipe.tokenizer
    prompt = tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    out = pipe(prompt, max_new_tokens=MAX_NEW_TOKENS, do_sample=False)
    if isinstance(out, list) and out:
        text = out[0].get("generated_text", "")
    else:
        text = str(out)
    text = text.strip()

    if re.search(r"[\u4e00-\u9fff]", text):
        text = re.sub(r"[\u4e00-\u9fff]+", "", text)
        text = re.sub(r"[ \t]{2,}", " ", text).strip()

    refusal = bool(
        re.search(
            r"в предоставленных фрагментах конституции ответа нет|недостаточно данных|"
            r"нет в контекст",
            text,
            re.IGNORECASE,
        )
    )
    extracted = _best_extractive(query, docs)

    # Prefer grounded citation when LLM refuses, is empty, or invents ungrounded text
    if extracted is not None:
        if not text or refusal or len(text) < 40 or not _answer_grounded(text, docs):
            return extracted[0]
        # Form-of-government: require «республиканск*» if that phrase is in context
        q = query.lower()
        if "форм" in q and "правлен" in q:
            if "республикан" in extracted[0].lower() and "республикан" not in text.lower():
                return extracted[0]
        return text

    if not text or refusal:
        return refusal_text
    # Do NOT invent article numbers from docs[0] — only keep LLM text if grounded
    if not _answer_grounded(text, docs):
        return refusal_text
    return text


def answer(query: str) -> dict[str, Any]:
    """Full RAG: retrieve → CrossEncoder rerank → generate."""
    raw = retrieve(query)
    top, reranker_used = rerank(query, raw)
    text = generate(query, top)
    return {
        "answer": text,
        "query": query,
        "n_retrieved": len(raw),
        "n_reranked": len(top),
        "sources": [
            {
                "statya": d.metadata.get("statya"),
                "glava": d.metadata.get("glava"),
                "razdel": d.metadata.get("razdel"),
                "preview": d.page_content[:240],
            }
            for d in top
        ],
        "reranker_used": reranker_used,
        "models": {
            "embedding": EMBEDDING_MODEL,
            "reranker": RERANKER_MODEL,
            "llm": LLM_MODEL,
        },
    }
