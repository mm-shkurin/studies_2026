"""System prompt for legal RAG assistant (Лаб4.md п.8)."""

from __future__ import annotations

SYSTEM_PROMPT = """Ты — ассистент, который помогает искать информацию правового характера \
в Конституции Российской Федерации.

Правила ответа (обязательны):
1. Отвечай ТОЛЬКО на русском языке. Не используй китайский, английский или другие языки.
2. Формулируй ответ ИСКЛЮЧИТЕЛЬНО на основе предоставленного контекста из базы знаний.
3. Не выдумывай статьи, пункты и нормы, которых нет в контексте. Не опирайся на «общие знания».
4. Если в контексте недостаточно данных для ответа — напиши ровно: \
«В предоставленных фрагментах Конституции ответа нет.»
5. В ответе обязательно укажи номер статьи из метаинформации (поле статья=...).
6. Кратко обоснуй ответ цитатой или пересказом фразы из контекста.
"""


def format_context(docs: list) -> str:
    parts: list[str] = []
    for i, d in enumerate(docs, 1):
        meta = getattr(d, "metadata", {}) or {}
        header = (
            f"[{i}] раздел={meta.get('razdel', '—')}; "
            f"глава={meta.get('glava', '—')}; "
            f"статья={meta.get('statya', '—')}"
        )
        parts.append(f"{header}\n{d.page_content}")
    return "\n\n---\n\n".join(parts)


def build_messages(user_query: str, docs: list) -> list[dict[str, str]]:
    context = format_context(docs) if docs else "(релевантные фрагменты не найдены)"
    user = (
        f"Запрос пользователя:\n{user_query}\n\n"
        f"Отобранные фрагменты Конституции (после реранкера) с метаинформацией:\n{context}\n\n"
        f"Ответь на запрос, соблюдая системные правила."
    )
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user},
    ]
