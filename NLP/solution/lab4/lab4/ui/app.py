"""Streamlit UI for Constitution RAG (Лаб4.md этап 5)."""

from __future__ import annotations

import streamlit as st

from lab4.pipeline import answer

st.set_page_config(page_title="Конституция РФ — RAG", layout="wide")
st.title("Вопросно-ответная система по Конституции РФ")
st.caption("NLP ЛР 4 · open-source RAG (эмбеддинги + Chroma + реранкер + локальная LLM)")

if "history" not in st.session_state:
    st.session_state.history = []

query = st.text_input("Ваш вопрос", placeholder="Например: Какова форма правления в Российской Федерации?")
ask = st.button("Спросить", type="primary")

if ask and query.strip():
    with st.spinner("Retrieval → rerank → LLM…"):
        result = answer(query.strip())
    st.session_state.history.append(result)

for i, item in enumerate(reversed(st.session_state.history), 1):
    st.subheader(f"Вопрос: {item['query']}")
    st.write(item["answer"])
    with st.expander("Источники (после реранкера)"):
        for s in item["sources"]:
            st.markdown(
                f"- **ст. {s.get('statya')}** · глава {s.get('glava')} · раздел {s.get('razdel')}"
            )
            st.code(s.get("preview") or "", language=None)
    st.divider()
