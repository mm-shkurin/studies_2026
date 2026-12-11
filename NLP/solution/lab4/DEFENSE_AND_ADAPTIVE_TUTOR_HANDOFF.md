# ЛР 4 NLP — защита пайплайна + handoff «вариант Adaptive Tutor»

Дата: 2026-12-11.  
Официальное решение лабы: `NLP/solution/lab4/` (Конституция РФ).  
Проект тьютора: `C:\Users\trape\OneDrive\Desktop\adaptive-tutor\`.

---

## 0. Важно (не перепутать)

| | Официальная ЛР 4 | Adaptive Tutor |
|---|---|---|
| База знаний | Конституция (`constitutionrf.docx`) | PDF / презентации лекций |
| Куда сдавать | `solution/lab4/` + критерии методички | отдельный продукт |
| Можно ли сдать тьютор *вместо* лабы | **Только если преподаватель явно разрешил** | иначе — нет |

На защите курса NLP по умолчанию показывают **lab4**. Тьютор — тот же пайплайн «другими словами» / запасной демо-нарратив.  
«Вторая вариация лабы на тьюторе» — отдельная сессия (промпт в §4); сначала спросить у препода, засчитывают ли.

---

## 1. Шпаргалка защиты пайплайна (60–90 сек)

### 1.1. Каркас фразы (общий для lab4 и тьютора)

> Это RAG: вопрос → эмбеддинг → поиск ближайших чанков в векторной БД → (реранкер) → системный промпт с контекстом и метаданными → LLM → ответ в API/UI. Модель не «вспоминает» корпус из весов: ей подкладывают найденные фрагменты. Так снижаем галлюцинации.

### 1.2. Таблица «слот методички → что у меня»

| Слот Лаб4.md | lab4 (официально) | Adaptive Tutor (рассказ) |
|---|---|---|
| Эмбеддинги | `paraphrase-multilingual-MiniLM-L12-v2` (sentence-transformers) | TEI / `all-MiniLM-L6-v2` (dim 384), `HttpEmbeddings` |
| Векторная БД | Chroma (локальный persist) | Qdrant (`HttpQdrant` / `QdrantPieces`) |
| Связывание | LangChain: Document + Chroma retriever | свой application-слой (`context_build`, usecase), не LangChain |
| LLM | HF `Qwen2.5-0.5B-Instruct` (CPU) | `HttpTutor` + `FREE_LLM_CHAT_URL` |
| API | FastAPI `POST /ask` | backend FastAPI `:8010` (чат по документу) |
| UI | Streamlit | Vite frontend `:5174` (+ мокап) |
| Чанк + meta | Статья; `razdel` / `glava` / `statya` | куски текста; страница / слайд в цитате |
| Реранкер | CrossEncoder `mmarco-mMiniLMv2-L12-H384-v1` (**обязателен в лабе**) | **проверить в коде** — если нет, на защите лабы не врать; для тьютора сказать честно |
| Промпт | юр. ассистент, только из контекста | режимы (Профессор / …) + ответ с опорой на материал |

### 1.3. Что показать руками (lab4)

Из `NLP/solution/lab4/` (venv `studies2026-nlp`, `PYTHONPATH=.`):

1. `python -m lab4.ingest` — 142 статьи в Chroma.  
2. `uvicorn lab4.api.main:app --port 8000` → `POST /ask`  
   - вопрос: «Какова форма правления в РФ?» → ст. **1**, «республиканская…», `reranker_used: true`.  
   - вопрос вне корпуса (Windows/Марс) → отказ «в предоставленных фрагментах… нет».  
3. Опционально: `streamlit run lab4/ui/app.py`.  
4. Опционально: `pytest lab4/tests -q`.

### 1.4. Вопросы защиты (и куда смотреть ответ)

1. **Зачем реранкер, если уже есть top-k?**  
   Bi-encoder быстро отбирает кандидатов; cross-encoder точнее переупорядочивает пары (вопрос, документ). В lab4: retrieve 12 → rerank 4. Лекция `llms.md`.

2. **Почему ответ только из контекста?**  
   Системный промпт (`lab4/prompt.py`): роль, запрет выдумывать статьи, отказ если фрагментов мало. Иначе LLM додумывает из параметров.

3. **Почему чанк = Статья?**  
   Минимальная правовая единица Конституции; meta глава/раздел помогают цитировать. У тьютора аналог — страница/слайд.

4. **Почему не GigaChat / платный API?**  
   Epigraph Лаб4: только open source. У нас HF / self-hosted.

5. **Где LangChain, если реранк и LLM свои?**  
   Связывание на этапе отбора: `Document` + embeddings + Chroma retriever. Реранк/генерация рядом в `pipeline.py` (CPU tiny LLM + grounded fallback). Не обязан весь путь быть LCEL.

6. **Что если retrieval пустой / off-topic?**  
   Отказ по промпту / тест `test_prompt_compliance.py`.

### 1.5. Как связать ответ с Adaptive Tutor (одним абзацем)

> В Adaptive Tutor тот же RAG-контур: лекции режутся на куски с meta страницы/слайда, эмбеддинги через TEI, поиск в Qdrant, сбор контекста в `context_build`, ответ `HttpTutor` в чате UI с панелью «Источники». Отличие домена (учёба vs Конституция) и стека (Qdrant/Vite vs Chroma/Streamlit); идея одна.

Не утверждать на защите лабы, что «реранкер в тьюторе есть», пока не подтвердишь в коде.

---

## 2. Файлы, которые открыть перед защитой / сессией

### lab4
- `NLP/materials/Лаб4.md` — условие  
- `NLP/solution/lab4/README.md` — запуск  
- `NLP/solution/lab4/lab4/pipeline.py` — retrieve → rerank → generate  
- `NLP/solution/lab4/lab4/prompt.py` — системный промпт  
- `NLP/solution/lab4/lab4/chunking.py` — Статья + meta  
- `NLP/solution/lab4/lab4/api/main.py` — `/ask`  
- `NLP/progress.md` — «Карта ЛР 4», вердикт solution=`сдавать`

### Adaptive Tutor
- `adaptive-tutor/.memory-bank/index.md` — обзор и resume  
- `adaptive-tutor/.memory-bank/tech-details/stack.md` — стек (если есть)  
- `adaptive-tutor/backend/application/context_build.py` — сборка контекста / поиск  
- `adaptive-tutor/backend/adapters/search/qdrant_pieces.py` — запись/поиск векторов  
- `adaptive-tutor/backend/adapters/embeddings/http_embeddings.py`  
- `adaptive-tutor/backend/adapters/tutor/http_tutor.py` — LLM  
- `adaptive-tutor/ProductSpecification/stories.md` — истории (чат, индекс, источники)  
- `adaptive-tutor/adaptive-tutor-mockup.html` — UI-эталон  

---

## 3. Чеклист перед защитой (5 мин)

- [ ] Chroma индекс есть (`%USERPROFILE%\.cache\studies2026-nlp\lab4-chroma`) или `ingest` прогнан  
- [ ] `/ask` на «форма правления» → ст.1 + республиканская  
- [ ] Off-corpus → отказ  
- [ ] Можешь показать в коде вызов CrossEncoder  
- [ ] Можешь назвать 6 слотов стека без бумажки  
- [ ] (Опционально) тьютор поднят: infra + backend `:8010` + frontend `:5174` — один вопрос по загруженной лекции с цитатой страницы  

---

## 4. ПРОМПТ ДЛЯ СЛЕДУЮЩЕЙ СЕССИИ (скопировать целиком)

````text
Ты работаешь в репозитории Studies_2026 (правила CLAUDE.md) и в проекте Adaptive Tutor.

## Цель сессии
Сделать «вторую вариацию» NLP ЛР 4 (RAG QA) на базе Adaptive Tutor — для защиты/демо того же пайплайна на учебном корпусе.
Официальная сдача лабы уже есть: `NLP/solution/lab4/` (Конституция), статус `готова`, skeptic solution = сдавать.
Не ломай и не подменяй официальный lab4 без явной просьбы.

## Сначала спроси меня (обязательно)
1. Преподаватель разрешил сдавать/показывать Adaptive Tutor как ЛР 4, или это только демо/рассказ рядом с lab4?
2. Нужен ли обязательный реранкер в тьюторе (в методичке Лаб4 он обязателен)?
3. Цель сессии: (A) шпаргалка+маппинг слотов без кода, (B) дописать реранкер/промпт-тест в тьютор, (C) тонкая обёртка/скрипт демо под критерии Лаб4.

## Контекст — официальная ЛР 4
- Условие: `NLP/materials/Лаб4.md`
- Карта и вердикты: `NLP/progress.md` §«Карта ЛР 4»
- Решение: `NLP/solution/lab4/` (Chroma, LangChain retriever, CrossEncoder, Qwen2.5-0.5B, FastAPI `/ask`, Streamlit)
- Handoff/защита: `NLP/solution/lab4/DEFENSE_AND_ADAPTIVE_TUTOR_HANDOFF.md`

Критерии Лаб4.md:
- код RAG есть
- приложение запускается и работает
- тест соблюдения системного промпта
- при поиске используется реранкер
Только open source / без платных API; Python; не n8n.
База в методичке — Конституция; для вариации тьютора база = загруженные лекции (PDF/pptx), meta = страница/слайд.

## Контекст — Adaptive Tutor
- Путь: `C:\Users\trape\OneDrive\Desktop\adaptive-tutor\`
- Resume: `.memory-bank/index.md`
- Стек по факту: Postgres/Redis/Qdrant/TEI (`all-MiniLM-L6-v2`), backend `:8010`, Vite `:5174`
- Ключевые файлы: `backend/application/context_build.py`, `adapters/search/qdrant_pieces.py`, `adapters/embeddings/http_embeddings.py`, `adapters/tutor/http_tutor.py`
- Продукт: индекс лекций → чат с цитатой страницы/слайда → источники; не подменяй это «ещё одним Streamlit lab4».

## Что сделать в сессии
1. Прочитать handoff и Лаб4.md; коротко сверить слоты тьютора с таблицей в handoff §1.2 (где пробелы: реранкер, тест промпта, «связывание»).
2. По моим ответам на вопросы выше — выбранный режим A/B/C.
3. Если B/C: минимальный diff в adaptive-tutor (или тонкий demo-скрипт), чтобы можно было пройти критерии Лаб4 на учебном корпусе: retrieval → rerank → prompt с ролью/анти-галлюцинациями → LLM → API/UI уже существующие.
4. Написать короткий «скрипт защиты тьютор-варианта» (60 сек) + что кликать.
5. Запись: если трогали Studies_2026 — `NLP/log.md` + `progress.md` по правилам CLAUDE.md. Код тьютора — в его репо/журнале, не смешивать с официальным lab4.
6. Коммит в Studies_2026 — только если я попросил.

## Запреты
- Не удалять/не заменять `solution/lab4/` Конституцией на лекции.
- Не утверждать, что методичка разрешает любую KB — без моего «препод сказал ок».
- Не тащить платные API.
- Не выдумывать структуру тьютора — читай файлы.
````

---

## 5. После сессии «вариации»

Обновить в этом файле или в `NLP/log.md`:
- разрешил ли препод;
- появился ли реранкер в тьюторе;
- одна команда демо (compose + curl/чат).

---

## 6. Режим A (2026-12-11): шпаргалка + маппинг по коду тьютора

**Решение сессии:** только шпаргалка/маппинг, без правок кода.  
**Статус сдачи тьютора как ЛР 4:** не подтверждён — по умолчанию **демо/рассказ рядом с lab4**.  
**Реранкер в тьюторе:** в коде **нет** (поиск по `adaptive-tutor/backend` — 0 совпадений `rerank` / CrossEncoder). На защите лабы не утверждать, что он есть.

### 6.1. Сверка слотов (пробелы отмечены)

| Слот Лаб4.md | lab4 | Adaptive Tutor (факт кода) | Пробел? |
|---|---|---|---|
| Эмбеддинги | paraphrase-multilingual-MiniLM-L12-v2 | TEI / `HttpEmbeddings`, модель `all-MiniLM-L6-v2`, dim 384 | нет |
| Векторная БД | Chroma | Qdrant (`HttpQdrant` + `QdrantPieces.matching`) | нет |
| Связывание | LangChain Document + Chroma retriever | свой application/usecase слой (`context_build`, `SendMessage` → `search.matching` → `HttpTutor`) — **не LangChain** | слот «фреймворк связывания» закрыт своим кодом; на защите сказать честно |
| LLM | Qwen2.5-0.5B HF | `HttpTutor` + `FREE_LLM_CHAT_URL` (chat/completions) | нет (оба open/self-hosted) |
| API | FastAPI `POST /ask` | FastAPI backend `:8010` (чат по документу) | нет |
| UI | Streamlit | Vite/React `:5174` | нет |
| Чанк + meta | Статья; razdel/glava/statya | куски PDF/pptx; meta `page` / `slide` в `Source` | нет (другой корпус) |
| Реранкер | CrossEncoder, retrieve 12 → rerank 4 | **нет** — только top-`REPLY_SOURCE_LIMIT` (=10) из Qdrant | **да** — критерий Лаб4 не закрыт |
| Системный промпт | юр. ассистент, только из контекста | `_MODE_SYSTEM` в `http_tutor.py`: professor / five_year_old / socratic / examiner + «Answer only from the supplied material» | роль другая (учёба), анти-галлюцинации есть |
| Тест промпта | `test_prompt_compliance.py` (off-corpus отказ) | отдельного compliance-теста нет; есть тест текста режима (`test_http_tutor.py`) | **да** — критерий «тест системного промпта» не закрыт как в лабе |

Цепочка тьютора: вопрос → embed (`HttpEmbeddings`) → `QdrantPieces.matching` → до 10 `Source` → system+user с Material/page → LLM → UI «Источники».

### 6.2. Скрипт защиты тьютор-варианта (~60 сек)

> Это тот же RAG, что в ЛР 4, на учебном корпусе. Лекция режется на куски с meta страницы или слайда, эмбеддинги через TEI (`all-MiniLM-L6-v2`), поиск ближайших в Qdrant, контекст собирается в application-слое, ответ даёт LLM через `HttpTutor` в чате — рядом панель «Источники» с цитатой страницы. Отличия от официальной сдачи: база — лекции, не Конституция; стек Qdrant/Vite вместо Chroma/Streamlit; связывание своё, не LangChain. Реранкера в тьюторе сейчас нет — в lab4 он есть (CrossEncoder), как требует методичка.

Если спросили «почему без реранкера»: честно — в продукте пока bi-encoder top-k; для критерия Лаб4 реранкер показан в `solution/lab4/`.

### 6.3. Что кликать (демо)

1. Поднять infra + backend `:8010` + frontend `:5174` (см. `.memory-bank/index.md`).  
2. Войти → открыть/загрузить лекцию → дождаться индекса (векторы ready).  
3. Чат → режим **Профессор** → вопрос по содержанию лекции.  
4. Показать ответ + панель **Источники** (page/slide).  
5. (Опционально) вопрос вне материала — ожидать опору на «только из material» / слабый контекст; отдельного жёсткого отказа как в lab4 может не быть.

Официальная сдача по-прежнему: `NLP/solution/lab4/` + чеклист §3.
