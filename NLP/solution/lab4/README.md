# NLP ЛР 4 — RAG по Конституции РФ

Источник: `materials/Лаб4.md`. Стек: sentence-transformers → Chroma → CrossEncoder → Qwen2.5-0.5B-Instruct; связывание LangChain; API FastAPI; UI Streamlit.

**Связывание (LangChain):** через LangChain идут `Document`, `HuggingFaceEmbeddings`, `Chroma` и `as_retriever().invoke` (этап отбора, Лаб4.md п.6 / лекция llms.md). Реранкер (CrossEncoder) и генерация (Transformers pipeline + grounded extractive fallback для tiny CPU LLM) — отдельные шаги в `pipeline.py`: на защите объяснить, что фреймворк связывания закрывает retrieval-контур, а не обязан оборачивать каждый слой в LCEL.

## Установка

```powershell
& "$env:USERPROFILE\.venvs\studies2026-nlp\Scripts\python.exe" -m pip install -r requirements.txt
```

Кэш индексов и моделей: `%USERPROFILE%\.cache\studies2026-nlp\` (вне OneDrive).

## Запуск

Из каталога `NLP/solution/lab4`:

```powershell
$py = "$env:USERPROFILE\.venvs\studies2026-nlp\Scripts\python.exe"
$env:PYTHONPATH = (Get-Location).Path

# 1) индекс (один раз)
& $py -m lab4.ingest

# 2) API
& $py -m uvicorn lab4.api.main:app --host 127.0.0.1 --port 8000

# 3) smoke
& $py -m lab4.smoke_ask "Какова форма правления в Российской Федерации?"

# 4) тест промпта
& $py -m pytest lab4/tests/test_prompt_compliance.py -q

# 5) UI
& $py -m streamlit run lab4/ui/app.py
```

POST `/ask` body: `{"query": "..."}`.
