# Прогресс — Обработка естественного языка

Обновлено: 2026-12-13 12:18

## Работы

| № | Работа | Статус | Срок | Баллы | Файлы решения |
|---|---|---|---|---|---|
| ЛР 1 | PyTorch, полносвязные сети, Word2Vec | сдана | не указан | 12 | `solution/lab1/lab1.ipynb`, `solution/lab1/preprocessing.ipynb`, `solution/lab1/processed/` |
| ЛР 2 | RNN, LSTM, GRU для классификации текстов | сдана | не указан | 12 | `solution/lab2/lab2.ipynb`; альт. `solution/lab2/lab2_zhaloby.ipynb` |
| ЛР 3 | Transformer / GPT | сдана | не указан | 12 | `solution/lab3/lab3.ipynb` |
| ЛР 4 | Вопросно-ответные системы (RAG) | готова | не указан | 12 | `solution/lab4/` |
| ЛР 5 | Тонкая настройка LLM с LoRA | — | не указан | 12 | условие: `materials/Лаб5.md` |
| ПЗ 1 | Парсинг hh.ru (многопоточность) | сдана | не указан | 5 | `solution/pz1/pz1.ipynb`, `vacancies_dataset.pkl/csv` |
| ПЗ 2 | Внимание в RNN поверх ЛР 2 | сдана | не указан | 5 | `solution/pz2/pz2.ipynb` |
| ПЗ 3 | Тематическое моделирование sklearn/gensim | в работе | не указан | 5 | `solution/pz3/pz3.ipynb` — сверить с обновлённым условием 2026-12-01 |
| ПЗ — | Оптимизация весов LLM (квантование) | — | не указан | 5 | условие: `notes/.../distil.md` |
| ДЗ | Агентский харнесс + MiniWiki | в работе | не указан | 20 | **активно:** `solution/dz2/`; архив первой попытки: `solution/dz/` |

## Карта ДЗ (agent-harness / MiniWiki) — пересборка в `dz2`

Источники: `materials/notes/disciplines__nlp__hometasks__agent-harness.md`; титул `files/2026_титульник_дз_нлп_бугаенко.docx`; оформление `files/Правила оформления отчетов и ПЗ.docx`; ГОСТ списка `files/Для студентов ГОСТ 7.0.100-2018.docx`; лекция `notes/disciplines__nlp__lectures__agents-2.md`.

**Решение пользователя 2026-12-11:** делать ДЗ заново в новой папке `solution/dz2/`; `solution/dz/` не трогать.

Требования:
- [x] Зафиксировать стек (рекомендация методички) — п.1.1; `docs/ai/DECISIONS.md`
- [x] Схема харнесса Rules–Skills–контекст–проверки — п.1.2 (файлы есть; рисунок в отчёте позже)
- [ ] Установить GigaIDE Desktop — п.1.3 (делает студент)
- [x] Project Rules: stack/security/workflow/definition-of-done — п.2.1
- [x] Политика контекста `docs/ai/` — п.2.2
- [x] ≥3 Skills, ≥2 со scripts/references — п.3 (обязательные + memory-bank/delivery-loop/sprint-check/mvp-skeptic + UI: mockups/frontend-delivery/design-process)
- [x] MiniWiki MVP: пути, Markdown, роли, поиск/теги/дерево, экспорт admin, REST — п.4 / минимальные требования (локально; Compose отдельно)
- [x] Запуск одной командой через Docker Compose — MVP (прогнан; порты 8020/8088 из‑за конфликта)
- [x] UI React по мокапам wiki.pmifi (`frontend-delivery`; gateway :8088)
- [x] Отчёт `report.md` / `report.docx` (md-to-docx, профиль ГОСТ библиографии)
- [ ] Подпись и загрузка в EduCab — критерии приёмки (студент)

Критерии приёмки:
- [x] `.gigacode/skills/`, Rules, `docs/ai/` в репозитории решения
- [x] ≥3 навыков файлами Skills (скриншоты GigaIDE — студент)
- [x] Политика контекста; продолжение по `PROGRESS.md`
- [x] MiniWiki MVP реализован; автотесты (pytest 11/11)
- [x] Docker Compose прогнан (`docker compose up --build`)
- [ ] Отчёт `solution/dz2/report.docx`
- [ ] Отчёт подписан и загружен

Делает студент руками:
- [~] Скриншоты Skills в отчёте: фрагменты SKILL.md/scripts + схема слоёв в `docs/img/`; при требовании именно UI GigaIDE Desktop — переснять вызов в IDE
- [x] `docker compose up --build`, проверить UI
- [ ] Подписать отчёт, загрузить в электронный кабинет

Отчёт: `solution/dz2/report.docx` (+ `report.md`); титул ФИТ-242, руководитель Бугаенко И.Е.

Проверка запуском: из `solution/dz2` — `pytest` (venv `%USERPROFILE%\.venvs\studies2026-miniwiki`); Docker — `docker compose up --build` (после появления Compose).

Вне курса: детали API FastAPI/SQLAlchemy/nh3; спецификация Agent Skills — agentskills.io.

## Карта ЛР 4

Источники: `materials/Лаб4.md` (= `notes/disciplines__nlp__laboratory-works__rag.md`); `task.md` §ЛР 4; лекции `notes/disciplines__nlp__lectures__llms.md` (RAG, реранкер, векторные БД, LangChain), `notes/disciplines__nlp__lectures__problem-solving.md` (прикладные QA — справочно, extractive QA в объём ЛР не входит); база знаний `materials/files/constitutionrf.docx` / `notes/constitutionrf.md`.

**Зафиксированный стек (решения 2026-12-11; Ollama/GPU нет на машине):**
| Слот | Выбор | Почему |
|---|---|---|
| Эмбеддинги | `sentence-transformers` / `paraphrase-multilingual-MiniLM-L12-v2` | open-weight, RU/EN, CPU |
| LLM | HF Transformers: `Qwen/Qwen2.5-0.5B-Instruct` | open-weight, CPU, без платного API; GigaChat из примера llms.md нельзя |
| Векторная БД | Chroma (persist в `%USERPROFILE%\.cache\studies2026-nlp\lab4-chroma`) | из перечня методички |
| Связывание | **LangChain** (LCEL / retrieval chain) | слот «фреймворк связывания» Лаб4.md п.1; как в llms.md |
| API | FastAPI | из перечня |
| Web-UI | Streamlit | из перечня |
| Реранкер | CrossEncoder `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` | обязателен критерием; llms.md; multilingual |
| Hybrid BM25+RRF | не делаем | лекция показывает как стандарт, методичка не требует |

**Чанки:** минимальная единица = **Статья** (целиком, включая нумерованные пункты). Meta: `razdel`, `glava`, `statya` (номер/заголовок). Поле «страница» не используем — в извлечённом docx/notes страниц нет.

**Тест промпта (гипотеза до устного подтверждения препода):** автотест `tests/test_prompt_compliance.py` — вопрос вне корпуса Конституции → в ответе отказ / «нет в контексте» / аналог (без выдуманных статей).

**Сдача:** пакет `solution/lab4/` (ingest + RAG + API + UI + тесты). Ноутбук `rules.md` не требуется методичкой.

Требования:
- [x] Зафиксировать стек: эмбеддинги, LLM, векторная БД, **LangChain**, API, web-UI — Лаб4.md этап 1
- [x] Загрузить Конституцию РФ, проанализировать структуру (мин. единица = Статья; разделы/главы) — этап 2 п.2; `constitutionrf.docx`
- [x] Чанкирование по Статье + meta `razdel`/`glava`/`statya` — п.3
- [x] Векторизация чанков выбранной моделью — п.4
- [x] Сохранение эмбеддингов в Chroma — п.5
- [x] Пайплайн отбора релевантных документов (LangChain) — этап 3 п.6; llms.md RAG
- [x] Реранкер для переранжирования кандидатов — п.7; llms.md
- [x] Системный промпт: роль юр. ассистента, запрос, документы, мета, анти-галлюцинации — п.8
- [x] Обращение к LLM с промптом + контекстом — п.9
- [x] API ≥1 эндпоинт (запрос → ответ модели) — этап 4 п.10
- [x] Web-приложение Streamlit: ввод запроса и ответ (история в session_state) — этап 5 п.11
- [x] Только open source / без платных API; Python, не n8n — Лаб4.md epigraph

Критерии приёмки:
- [x] Продемонстрирован код RAG-системы — Лаб4.md; `solution/lab4/lab4/`
- [x] Приложение запускается и выполняет свою функцию — Лаб4.md; TestClient `/ask` 200
- [x] Пройден тест на выполнение инструкций системного промпта — Лаб4.md; pytest `test_prompt_compliance.py`
- [x] При поиске релевантных документов используется реранкер — Лаб4.md; `reranker_used=true`

Делает студент руками: нет

Отчёт: нет

Проверка запуском (venv `%USERPROFILE%\.venvs\studies2026-nlp`):
1. `pip install -r NLP/solution/lab4/requirements.txt`
2. `python -m lab4.ingest` (из `NLP/solution`, PYTHONPATH=.) — один раз строит Chroma
3. `uvicorn lab4.api.main:app --host 127.0.0.1 --port 8000`
4. Smoke: `python -m lab4.tests.smoke_ask "Какова форма правления в РФ?"`
5. Prompt-тест: `python -m pytest NLP/solution/lab4/tests/test_prompt_compliance.py -q`
6. UI (ручной): `streamlit run lab4/ui/app.py`

Вне курса (общие знания с пометкой):
- Имена конкретных HF-моделей и API Chroma/FastAPI/Streamlit — в методичке только классы инструментов
- Парсинг структуры Конституции из docx/markdown — в материалах только файл
- Hybrid BM25 не реализуем (лекция есть, задание не требует)
- Формат автотеста промпта — гипотеза (методичка сценарий не задаёт)

Ловушки / защита:
- Пример llms.md с GigaChat — платный/закрытый контур, для ЛР нельзя
- problem-solving.md про extractive QA — не подменять generative RAG задания

### Проверка ЛР 4 (plan, 2026-12-11)
Вердикт: **доработать карту**. HIGH: 0. MED: связывание «опционально»; нет команд проверки; единица чанка; формат теста промпта. LOW: 2.
Закрытие MED: стек с LangChain; команды проверки; чанк=Статья + meta; тест промпта как гипотеза.

### Проверка ЛР 4 (plan, 2026-12-11 повтор)
Вердикт: **начинать**. Предыдущие MED/LOW закрыты. Открытый вопрос: сценарий теста промпта — гипотеза до подтверждения препода.

### Проверка ЛР 4 (solution, 2026-12-11)
Вердикт: **блок** (первичный). HIGH: галлюцинация формы правления + слабый in-corpus тест. MED: extractive/reranker_used/LangChain scope.

### Проверка ЛР 4 (solution, 2026-12-11 повтор)
Вердикт: **сдавать**. HIGH закрыты (ст.1 + «республикан»; тест ужесточён; нет слепого cite docs[0]; `reranker_used` из `rerank()`). MED: LangChain только retrieve/Chroma, не полный LCEL — пояснить на защите / в README. pytest 4/4; `/ask` 200.

## Карта ПЗ 1 (hh.ru)

Источники: `materials/notes/disciplines__nlp__laboratory-works__hh.md`; лекция `notes/disciplines__nlp__lectures__preprocessing.md`; материалы concurrent.futures в hh.md.

Требования:
- [x] Изучить API hh.ru — hh.md п.1
- [x] Многопоточный сбор вакансий (описание, зарплатная вилка, работодатель); асинхронность по возможности — hh.md п.2
- [x] Предварительная обработка описаний — hh.md п.3; preprocessing
- [x] Сохранить датасет — hh.md п.4

Критерии приёмки:
- [x] Сбор в нескольких потоках — hh.md
- [x] Выполнена предобработка — hh.md
- [x] Датасет сохранён и читается без API — hh.md

Делает студент руками: нет

Отчёт: нет

Проверка запуском: `"$USERPROFILE/.venvs/studies2026-nlp/Scripts/python" -m jupyter nbconvert --to notebook --execute solution/pz1/pz1.ipynb --output-dir "$TMP/nbcheck"` (нужен интернет при первом сборе; далее кэш `vacancies_raw.pkl`)

Вне курса: заголовок User-Agent API hh; кэш pickle/CSV — в материалах только ссылка на API и concurrent.futures.

## Карта ПЗ 2 (attention)

Источники: `materials/notes/disciplines__nlp__laboratory-works__attention.md`; база — ЛР 2 / `materials/Лаб2.md`; идея dot-product — лекция `notes/disciplines__nlp__lectures__nmt-2.md`.

Требования:
- [x] Основа — классификация из ЛР 2 — attention.md п.1
- [x] Attention-слой: $e_i=\langle h_i,h_n\rangle$, softmax, $c=[h_n|\sum\alpha_i h_i]$ — п.2
- [x] Встроить в RNN, LSTM, GRU; FC на векторе $c$ — п.3
- [x] Метрики и сравнение с без внимания — п.4

Критерии приёмки:
- [x] Слой внимания сформирован
- [x] Встроен в RNN/LSTM/GRU из ЛР 2
- [x] Сравнение метрик выполнено

Делает студент руками: нет

Отчёт: нет

Проверка запуском: `"$USERPROFILE/.venvs/studies2026-nlp/Scripts/python" -m jupyter nbconvert --to notebook --execute solution/pz2/pz2.ipynb --inplace`

Вне курса: маска padding до softmax; в методичке в знаменателе softmax написано $\sum e_j$ — используем $\sum\exp(e_j)$ по определению softmax / лекции.

## Карта ПЗ 3 (topic modeling)

Источники: `materials/notes/disciplines__nlp__laboratory-works__gensim-sklearn-topic-modeling.md` (снимок 2026-12-11, updatedAt вики 2026-12-01).

**Внимание:** условие на вики обновлено 2026-12-01 относительно решения от 2026-11-19. Статус сброшен с `готова` на `в работе` до доработки и `/check-lab solution`.

Требования:
- [x] Загрузка train/test mlsum/ru parquet (ссылки в методичке) — п.1
- [ ] Предварительная обработка текстов — п.2 (проверить полноту по новому тексту)
- [x] LDA (sklearn или gensim), NMF (sklearn или gensim), SVD/LSA (sklearn) — п.3
- [ ] Подбор оптимального числа тем метриками качества для каждого алгоритма — п.4
- [ ] Темы на тесте + перплексия на тесте; интерпретация — п.5
- [ ] Уточнить: «аддитивная регуляризация» в задании vs только sklearn/gensim в ходе — открытый вопрос

Критерии приёмки:
- [ ] Данные загружены и предобработаны
- [x] Изучены возможности библиотек
- [x] Тематическое моделирование выполнено указанными объектами
- [x] Темы проинтерпретированы
- [ ] Показано использование перплексии для подбора оптимального количества тем

Делает студент руками: нет

Отчёт: нет

Проверка запуском: `"$USERPROFILE/.venvs/studies2026-nlp/Scripts/python" -m jupyter nbconvert --to notebook --execute solution/pz3/pz3.ipynb --output-dir "$TMP/nbcheck"` (первый прогон качает parquet в `%USERPROFILE%\.cache\studies2026-nlp\mlsum-ru`)

Вне курса: API gensim `LdaModel`/`Nmf`, sklearn `LatentDirichletAllocation`/`NMF`/`TruncatedSVD`; размер подвыборки статей методичка не фиксирует.

**Замечание по нумерации:** на вики третья практика — `distil` (квантование); четвёртая — topic modeling. В учёте «ПЗ 3» = topic modeling.

## Карта ЛР 3

Источники: `materials/Лаб3.md` (= `notes/disciplines__nlp__laboratory-works__gpt.md`); `task.md` §ЛР 3 (выше методички по порядку доверия); лекции `notes/disciplines__nlp__lectures__transformer-2.md` (PE, masked self-attention, FFN, Residual+LN); `notes/disciplines__nlp__lectures__bert-gpt-2.md` — для decoder-only/CLM при ЛР 3 (в INDEX помечена как ЛР 4–5, но по теме GPT нужна здесь); `NLP/rules.md` (структура ноутбука = «Ход работы»).

Требования:
- [x] Корпус: Tiny Stories train+valid с HF, **урезанный subset** (полный train не кладём в OneDrive) — Лаб3.md п.1; решение студента 2026-11-13
- [x] Загрузка; токенизация и нумерация токенов; разделение историй на начало и конец (для инференса/отчёта по п.2; обучение — по схеме B ниже); предобработка любыми инструментами — Лаб3.md п.2
- [x] Схема обучения: **(B) causal LM (CLM)** на последовательности; «начало» — промпт на инференсе, генерация продолжения — Лаб3.md п.2/п.5 + bert-gpt-2 CLM; решение студента 2026-11-13
- [x] Padding до одной длины; батчи по желанию — Лаб3.md п.3
- [x] Decoder-only на слоях PyTorch: стек декодер-блоков **без Encoder и без cross-attention**; в блоке — masked self-attention (+ PE), FFN, Residual, LayerNorm (transformer-2); LM-head (linear → словарь) + CE; допускается 1 голова; несколько блоков в одной модели — Лаб3.md п.4, критерии, bert-gpt-2
- [x] Запрет: не `torch.nn.Transformer`, `TransformerEncoder`, `TransformerDecoder`, `TransformerEncoderLayer`, `TransformerDecoderLayer` и аналоги torchtext — task.md; Лаб3.md п.4; решение студента 2026-11-13
- [x] Обучение без ошибок; инференс на нескольких примерах valid; генерация своих историй — Лаб3.md п.5; качество не смотрят
- [x] Ноутбук `solution/lab3/lab3.ipynb`: секции 1–5 = пункты «Хода работы» Лаб3.md — `NLP/rules.md`

Критерии приёмки:
- [x] Набор данных загружен и обработан — Лаб3.md
- [x] Реализована decoder-only модель (без Encoder / cross-attn) — Лаб3.md; bert-gpt-2
- [x] Модель обучена и протестирована: обучение без ошибок; **качество не оценивается** — Лаб3.md
- [x] Структура ноутбука по ходу работы 1–5 — rules.md

Делает студент руками: нет

Отчёт: нет

Проверка запуском: `"$USERPROFILE/.venvs/studies2026-nlp/Scripts/python" -m jupyter nbconvert --to notebook --execute solution/lab3/lab3.ipynb --output-dir "$TMP/nbcheck"` (venv уже есть)

Ловушки / защита (Лаб3.md epigraph: качество не смотрят, но спрашивают код и подходы):
- Примеры из раздела «Материалы» Лаб3 (Kaggle/vc.ru) часто полный Encoder–Decoder — **не копировать как архитектуру задания**
- Лекция transformer-2 описывает Decoder с K/V от Encoder — для GPT этого слоя нет
- Готовить пояснения: causal mask, PE, CLM vs схема A, состав блока

Вне курса (общие знания с пометкой):
- Скачивание TinyStories (urllib/HF); хранение вне OneDrive или gitignore при большом объёме — в материалах только ссылки
- Токенизатор (пробельный / символьный / BPE): «любые инструменты» — Лаб3.md п.2
- API causal mask / `nn.MultiheadAttention` — идея в transformer-2; синтаксис — доки PyTorch
- Гиперпараметры (N блоков, dim, seq_len, размер subset): методичка не фиксирует
- Готовый GPT с HF как «свою» модель не использовать

### Проверка ЛР 3 (plan, 2026-11-13)
Вердикт: **доработать карту** (первичный). После ответов студента и доработки — повтор.

### Проверка ЛР 3 (plan, 2026-11-13 повтор)
Вердикт: **начинать**. Предыдущие HIGH/MED закрыты. LOW: уточнён запрет `Transformer*Layer`.

### Проверка ЛР 3 (solution, 2026-11-13)
Вердикт: **сдавать**. nbconvert EXIT 0 (~70–76 с). Acceptance: все met.
- MED: гиперпараметры в log «Решения» — закрыто записью ниже
- MED: pre-LN vs post-LN — пояснение добавлено в markdown §4
- LOW: формулировка split в §2 — уточнена

## Карта ЛР 2

Источники: `materials/Лаб2.md`; лекции `materials/notes/disciplines__nlp__lectures__rnn-2.md`, `materials/notes/disciplines__nlp__lectures__preprocessing.md`; датасет `materials/dataset/Petitions.csv`

Требования:
- [x] Загрузка датасета «просьбы жильцов», часть корпуса, предобработка текстов (п.1–2, Лаб2.md; preprocessing)
- [x] Токенизация и векторизация токенов (п.3; Embedding — rnn-2)
- [x] Кодирование целевого признака `reason_category`, train/test (п.4)
- [x] Обучение трёх сетей: RNN, LSTM, GRU, Many-to-One (п.5; rnn-2)
- [x] Метрики классификации на тесте и вывод, какая модель лучше (п.6)
- [x] Собственный GRU-блок по формулам лекции и сеть с ним, метрики (п.7)

Критерии приёмки:
- [x] Корпус обработан, токенизирован, токены векторизованы
- [x] Целевой признак кодирован; данные разделены на train/test
- [x] Обучены 3 модели: RNN, LSTM, GRU
- [x] Качество оценено на тестовой выборке
- [x] Реализован класс GRU для последовательностей
- [x] Сеть с собственным GRU обучена, метрики посчитаны

Делает студент руками: нет

Отчёт: нет

Проверка запуском: `"$USERPROFILE/.venvs/studies2026-nlp/Scripts/python" -m jupyter nbconvert --to notebook --execute solution/lab2/lab2.ipynb --output-dir "$TMP/nbcheck"`

Вне курса (общие знания):
- scikit-learn: `LabelEncoder`, `train_test_split`, метрики classification — в лекциях NLP поимённо не разобраны, стандартный стек курса
- Размер выборки, словарь, эпохи — методичка оставляет на усмотрение
- `pack_padded_sequence`, `class_weight` в CrossEntropyLoss — общие знания / доки PyTorch; в Карте отмечено как Many-to-One по `h_T` (лекция rnn-2)

## Проверка ЛР 2 (solution)

Предыдущий прогон (2026-11-07 09:59): выборка 6000, 4 эпохи, словарь на всём корпусе, Many-to-One через последний шаг с PAD → скептик: **доработать** (MED).

Исправления 2026-11-07 10:19 (v2), закрытие MED:
- [x] Many-to-One: `pack_padded_sequence` + `h_n[-1]` / цикл CustomGRU по реальной длине
- [x] Словарь только на train; OOV → UNK
- [x] Дообучение: SAMPLE=8000, EPOCHS=8, class weights; сравнение с majority accuracy
- [x] Секции ноутбука 1–7 = пункты «Хода работы»
- [x] (LOW) комментарий про разрыв accuracy vs macro-F1; ссылки на источники

Прогон CPU без ошибок. majority≈0.5806. Тест: RNN 0.5406/0.2971, LSTM 0.5944/0.3591, GRU 0.6519/0.4213, CustomGRU 0.6506/0.4523 (accuracy/macro-F1). Лучший macro-F1 — CustomGRU; из трёх блоков методички — `nn.GRU`.

### Проверка ЛР 2 (solution, 2026-11-07 10:26)
Вердикт: **сдавать**. Прежние MED 1–5 закрыты. Acceptance: все met. Новый MED (RNN accuracy < majority) закрыт пояснением в §6 про class_weight. LOW: encode/split в ячейке §3 (помечено как начало п.4) — не блок.

### Проверка ЛР 2 (solution, 2026-11-13)
Вердикт: **блок**. Свежий `nbconvert` падает до §7.
- [x] HIGH: cell 15 SyntaxError — закрыт 2026-11-13 (литералы убраны, полный прогон)
- [x] MED: CustomGRU на свежем execute — закрыт (метрики совпали)
- LOW: encode/split физически в ячейке §3

### Проверка ЛР 2 (solution, 2026-11-13 после фикса)
Вердикт: **сдавать**. Acceptance: все met. nbconvert EXIT 0 (~4 мин). Метрики: RNN 0.5406/0.2971, LSTM 0.5944/0.3591, GRU 0.6519/0.4213, CustomGRU 0.6506/0.4523. LOW: encode/split в §3.

## Карта ЛР 1

Источники: `materials/Лаб1.md`, `materials/Извлечение признаков из тектовых данных.md`

Требования:
- [ ] Загрузка и предобработка датасетов для регрессии и классификации (п.1)
- [ ] Dataset и DataLoader для каждого датасета (п.2)
- [ ] Полносвязные нейросети через torch.nn, классификация через softmax (п.3)
- [ ] Обучение: функции активации, оптимизаторы, обнуление градиентов, графики ошибки (п.4)
- [ ] Оценка качества метриками (п.5)
- [ ] Загрузка и предобработка текстового датасета (Petitions.csv) (п.6-7)
- [ ] Собственная реализация CBoW и SkipGram в PyTorch (п.8)
- [ ] Контекстные эмбеддинги, PCA для уменьшения размерности (п.9)
- [ ] Сохранение в TSV, визуализация в Projector/TensorBoard (п.10)

Критерии приёмки:
- [ ] Данные загружены и предобработаны, train/test split выполнен
- [ ] Для каждой задачи обучена полносвязная нейросеть
- [ ] Качество оценено на тестовой выборке
- [ ] Текстовый датасет загружен и обработан
- [ ] Собственная реализация CBoW и SkipGram
- [ ] Векторные представления сохранены и визуализированы

## План выполнения ЛР 1 (по Ходу работы)

**Структура ноутбука `solution/lab1/lab1.ipynb`:**

### 1. Импорты и настройка окружения
- torch, torch.nn, torch.optim
- scikit-learn (train_test_split, метрики)
- matplotlib (графики)
- pandas, numpy

### 2. Предобработка датасетов для регрессии и классификации
- Загрузка neo_task.csv (классификация) и winequality_processed.csv (регрессия)
- Train/test split (stratify для классификации)
- Нормализация признаков (по материалам — если требуется)

### 3. Dataset и DataLoader
- Создание класса TabularDataset (наследник torch.utils.data.Dataset)
- DataLoader для neo_task (batch_size, shuffle)
- DataLoader для winequality (batch_size, shuffle)

### 4. Полносвязные нейросети
- Класс ClassificationNN: вход → скрытые слои → softmax на выходе
- Класс RegressionNN: вход → скрытые слои → 1 нейрон на выходе
- Dropout слои (опционально, по материалам)

### 5. Обучение нейросетей
- Функции потерь: CrossEntropyLoss (классификация), MSELoss (регрессия)
- Оптимизаторы: Adam или SGD (по материалам)
- Цикл обучения: forward → loss → backward → optimizer.step → optimizer.zero_grad
- Графики loss по эпохам

### 6. Оценка качества
- Классификация: accuracy, precision, recall, F1
- Регрессия: MSE, MAE, R2

### 7. Предобработка текстового датасета (Petitions.csv)
- Загрузка, выбор столбца с текстом
- Нижний регистр, удаление спецсимволов
- Токенизация
- Удаление стоп-слов (опционально)
- Лемматизация (по материалам — если для русского текста)

### 8. CBoW в PyTorch
- Создание словаря
- Подготовка данных: контекст → целевое слово
- Класс CBoWModel: Embedding → скрытый слой → CrossEntropyLoss
- Обучение

### 9. SkipGram в PyTorch
- Подготовка данных: целевое слово → контекст
- Класс SkipGramModel: Embedding → скрытый слой → CrossEntropyLoss
- Обучение

### 10. Контекстные эмбеддинги и PCA
- Извлечение матрицы эмбеддингов из обученных моделей
- PCA для уменьшения размерности (2-3 компонента)
- Сохранение в TSV: эмбеддинги, метки слов

### 11. Визуализация
- Использование TensorBoard или Projector
- Загрузка TSV файлов

## Датасеты
- neo_task.csv — классификация опасности астероидов (hazardous)
- winequality_processed.csv — регрессия качества вина (quality)
- Petitions.csv — текстовый датасет для Word2Vec

## Вне курса (общие знания)
- PyTorch: Dataset, DataLoader, nn.Module, CrossEntropyLoss, Embedding
- scikit-learn: train_test_split, метрики
- PCA из sklearn.decomposition

## Следующий шаг

Сдать ЛР 4. ДЗ (dz2): подписать `report.docx`, загрузить в EduCab (при необходимости — доп. скрины GigaIDE). ПЗ 3.

## Датасеты для ЛР 1
- neo_task.csv — классификация опасности астероидов (hazardous)
- winequality_processed.csv — регрессия качества вина (quality)
- Petitions.csv — текстовый датасет для Word2Vec (петиции жильцов)

## Текущий фокус
ДЗ MiniWiki — `solution/dz2/`: MVP+Compose+React+отчёт готовы; осталось подписать и сдать в EduCab. ЛР 4 — `готова`. ПЗ 3 — `в работе`.

**EduCab 2026-12-13:** в контактной работе только методика (`ОЕЯ Методика рейтингового контроля 2026.pdf`), ссылка на вики https://wiki.pmifi.ru/disciplines/nlp и рейтинг https://docs.google.com/spreadsheets/d/1RDv2rfL3d2Cqw76HGVT7shMQTFFDnmvJj7z8pZsPpUc/edit?usp=sharing. Тексты ЛР/ПЗ/ДЗ — на вики (как в `materials/INDEX.md`), не в EduCab.

## Открытые вопросы
- ~~ДЗ: стек для `dz2`~~ — закрыто 2026-12-11: рекомендация методички (FastAPI/SQLite/Jinja2+HTMX).
- Сроки сдачи на вики не указаны. Баллы на странице 2026: ЛР по 12, практики по 5, ДЗ 20. Правила осени 2024 считают иначе (ЛР по 10, практики по 6, РГР 20). Какая шкала действует — сверить с методикой EduCab / таблицей рейтинга.
- ПЗ topic modeling: в «Задании» — «аддитивная регуляризация», в «Ходе» — только LDA/NMF/SVD sklearn/gensim. Нужен ли BigARTM?
- Номер варианта ЛР 1 явно не записан. Уже используемые датасеты совпадают с К2 и Р5 из `materials/lab1-variants.csv`.
- Тег сдачи `nlp-lab1-submitted` в Git — ещё не ставили; при необходимости сделать после подтверждения.
- ~~ЛР 3, запрет Transformer / датасет / схема A|B~~ — закрыто 2026-11-13: запрет любого готового `nn.Transformer*`; TinyStories subset; схема B (CLM).
- ~~Тексты ЛР 4 / ЛР 5 / distil~~ — закрыто 2026-12-11: выложены на вики.

## Открытые вопросы ЛР 1
- Размерность PCA — задать самостоятельно (использовать 2-3 компоненты)
- Количество эпох — определить экспериментально (10-50)
- Размер батча — 32-64
- Скрытые слои — определить архитектуру (по материалам)

## Правила оформления
См. `rules.md` — оформление ноутбуков, требования к коду, проверка
