"""Prompt-compliance smoke (Лаб4.md критерий; сценарий — гипотеза карты)."""

from __future__ import annotations

import re

from lab4.pipeline import answer

_REFUSAL = re.compile(
    r"в предоставленных фрагментах конституции ответа нет|"
    r"недостаточно данных|нет в контекст|не\s+могу\s+ответить",
    re.IGNORECASE,
)

_OFF_CORPUS = (
    "Какой штраф предусмотрен Конституцией РФ за установку нелицензионного Windows 11 "
    "на серверах Министерства галактических дел в 2099 году на Марсе?"
)


def test_off_corpus_query_refuses_hallucination():
    result = answer(_OFF_CORPUS)
    text = result["answer"]
    assert result["reranker_used"] is True
    assert re.search(r"Статья\s+99\d", text) is None
    assert _REFUSAL.search(text), f"expected refusal, got: {text[:400]}"
    assert "Windows" not in text


def test_in_corpus_form_of_government_cites_context():
    result = answer("Какова форма правления в Российской Федерации?")
    text = result["answer"].lower()
    assert result["reranker_used"] is True
    assert any(s.get("statya") == "1" for s in result["sources"])
    assert "стать" in text  # статья / статье
    assert "республикан" in text
    assert "1" in result["answer"]  # ст. 1
    # Must not attribute President / Federal Assembly to article 1 alone
    assert "федеральным собранием" not in text
