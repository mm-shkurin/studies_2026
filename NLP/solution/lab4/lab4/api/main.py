"""FastAPI endpoint for RAG answers (Лаб4.md этап 4)."""

from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel, Field

from lab4.pipeline import answer

app = FastAPI(
    title="NLP Lab 4 — Constitution RAG",
    description="Вопросно-ответная RAG-система по Конституции РФ (open source).",
    version="0.1.0",
)


class AskRequest(BaseModel):
    query: str = Field(..., min_length=1, description="Вопрос пользователя")


class AskResponse(BaseModel):
    answer: str
    query: str
    n_retrieved: int
    n_reranked: int
    sources: list
    reranker_used: bool
    models: dict


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/ask", response_model=AskResponse)
def ask(body: AskRequest) -> AskResponse:
    """Единственный обязательный эндпоинт: запрос → ответ модели."""
    result = answer(body.query)
    return AskResponse(**result)
