# Материалы — Обработка естественного языка

Снимок страницы [wiki.pmifi.ru/disciplines/nlp](https://wiki.pmifi.ru/disciplines/nlp) от **2026-12-11** (на вики страница обновлена 2026-12-09, Иван Бугаенко). Текст страниц лежит в `notes/`, картинки лекций — в `img/`, ноутбуки — в `notebooks/`.

## Баллы и сроки

| Блок | Баллы | Где текст |
|---|---|---|
| ЛР 1–5 | по 12, всего 60 | ЛР 1–5 со ссылками; ЛР 4 = RAG, ЛР 5 = LoRA |
| Практические задачи | 20, по 5 за задачу | все четыре со ссылками, включая `distil` (квантование) |
| Домашнее задание | 20, обязательно для зачёта на любую оценку | `notes/disciplines__nlp__hometasks__agent-harness.md` |

Срока сдачи на вики нет.

Правила оценивания осени 2024 (`notes/disciplines__nlp__assessment.md`) считают иначе: ЛР по 10 баллов, практические по 6, плюс РГР 20. Это другой документ. Какая шкала действует в 2026, по материалам не выбрать.

## Файлы текущего курса (осень 2026)

| Файл | Текст | Что внутри | Когда нужен |
|---|---|---|---|
| `notes/disciplines__nlp.md` | — | Оглавление дисциплины: лекции, ЛР, практики, ДЗ, ссылка на рейтинг | старт |
| `notes/disciplines__nlp__lectures__preprocessing.md` | — | Предобработка текста (лекция 2025, стоит в оглавлении 2026) | ЛР 1, практики |
| `notes/disciplines__nlp__lectures__vectorization.md` | — | Векторные представления | ЛР 1 |
| `notes/disciplines__nlp__lectures__rnn-2.md` | — | RNN, LSTM, GRU | ЛР 2 |
| `notes/disciplines__nlp__lectures__nmt-2.md` | — | Encoder-Decoder, машинный перевод | практика «внимание» |
| `notes/disciplines__nlp__lectures__transformer-2.md` | — | Transformer, Attention is all you need | ЛР 3 |
| `notes/disciplines__nlp__lectures__bert-gpt-2.md` | — | Transfer learning: BERT, GPT | ЛР 3–5 |
| `notes/disciplines__nlp__lectures__problem-solving.md` | — | Прикладные задачи NLP | ЛР 4 |
| `notes/disciplines__nlp__lectures__ssm.md` | — | SSM, Mamba | лекция |
| `notes/disciplines__nlp__lectures__xlstm.md` | — | xLSTM | лекция |
| `notes/disciplines__nlp__lectures__llms.md` | — | LLM и RAG | ЛР 4, ДЗ |
| `notes/disciplines__nlp__lectures__training-reasoning.md` | — | Обучение и рассуждения в LLM | ДЗ, ЛР 5 |
| `notes/disciplines__nlp__lectures__agents-2.md` | — | AI-агенты V2 (в оглавлении 2026 вместо старой `agents`) | ДЗ |
| `notes/disciplines__nlp__lectures__topic-modeling-2.md` | — | Тематическое моделирование | практика topic modeling |
| `Лаб1.md` | [notes](notes/disciplines__nlp__laboratory-works__torch-w2v.md) | ЛР 1: полносвязная сеть и Word2Vec, 12 баллов | ЛР 1 |
| `Лаб2.md` | [notes](notes/disciplines__nlp__laboratory-works__rnn.md) | ЛР 2: классификация текстов RNN/LSTM/GRU и свой GRU, 12 баллов | ЛР 2 |
| `Лаб3.md` | [notes](notes/disciplines__nlp__laboratory-works__gpt.md) | ЛР 3: decoder-only GPT, 12 баллов | ЛР 3 |
| `Лаб4.md` | [notes](notes/disciplines__nlp__laboratory-works__rag.md) | ЛР 4: RAG QA по Конституции РФ, API + web, реранкер, 12 баллов | ЛР 4 |
| `Лаб5.md` | [notes](notes/disciplines__nlp__laboratory-works__lora.md) | ЛР 5: LoRA / PEFT, zero-shot vs SFT на обращениях жильцов, 12 баллов | ЛР 5 |
| `notes/disciplines__nlp__laboratory-works__hh.md` | — | Практика: парсинг вакансий hh.ru, 5 баллов | практика |
| `notes/disciplines__nlp__laboratory-works__attention.md` | — | Практика: внимание в RNN поверх ЛР 2, 5 баллов | практика |
| `notes/disciplines__nlp__laboratory-works__distil.md` | — | Практика: квантование LLM INT8/INT4 + бенчмарки, 5 баллов (URL `distil`, в тексте дистилляции нет) | практика |
| `notes/disciplines__nlp__laboratory-works__gensim-sklearn-topic-modeling.md` | — | Практика: LDA/NMF/SVD, mlsum/ru, перплексия для числа тем, 5 баллов | практика |
| `notes/disciplines__nlp__hometasks__agent-harness.md` | — | ДЗ: агентский харнесс и MiniWiki, 20 баллов | ДЗ |
| `lab1-variants.csv` | — | Таблица вариантов ЛР 1: К1–К8 и Р1–Р8 | ЛР 1 |
| `dataset/Petitions.csv` | — | «Просьбы жильцов», столбец категории `reason_category` | ЛР 1–2, ЛР 5, практика attention |
| `files/constitutionrf.docx` | [notes](notes/constitutionrf.md) | Конституция РФ — база знаний ЛР 4 (и ранее ДЗ 2025) | ЛР 4 |
| `files/2026_титульник_дз_нлп_бугаенко.docx` | [notes](notes/titul-dz-bugaenko-2026.md) | Титульный лист ДЗ, преподаватель Бугаенко | ДЗ |
| `files/Правила оформления отчетов и ПЗ.docx` | [notes](notes/pravila-oformleniya-otchetov.md) | Требования к отчёту, на которые ссылается ДЗ | ДЗ |
| `files/Для студентов ГОСТ 7.0.100-2018.docx` | [notes](notes/gost-7-0-100-2018.md) | Оформление списка источников | ДЗ |
| `files/Список использованных источников.pptx` | — | Слайды к оформлению списка источников | ДЗ |
| `pytorch.txt` | — | Две ссылки на документацию PyTorch | ЛР 1 |
| `Введение_в_PyTorch.ipynb` | — | Ноутбук, который уже лежал в папке | ЛР 1 |

Картинки лекций, на которые ссылаются конспекты, лежат в `img/`.

## Ноутбуки с вики

| Файл | Откуда |
|---|---|
| `notebooks/Введение в PyTorch.ipynb` | ЛР 1, ноутбук по тензорам |
| `notebooks/Предварительная обработка текстовых данных.ipynb` | лекция по предобработке, пометка «старый ноутбук» |
| `notebooks/Предварительно обученные модели для векторизации текстовых данных.ipynb` | лекция по векторизации |
| `notebooks/Предварительно обученные модели для векторизации текстовых данных 2024.ipynb` | та же тема, вариант 2024 |
| `notebooks/Работа с текстовыми данными в torchtext и torchdata. PyTorch Advanced.ipynb` | оглавление 2024 |
| `notebooks/Использование моделей с Hugging Face.ipynb` | лекция по прикладным задачам |
| `notebooks/Sentence Transformers.ipynb` | лекция NLU |
| `notebooks/Spacy.ipynb` | лекции NLU и прикладных задач |
| `notebooks/Тематическое моделирование с использованием аддитивной регуляризации.ipynb` | тематическое моделирование |
| `notebooks/Тематическое моделирование с использованием трансформеров.ipynb` | тематическое моделирование |
| `notebooks/Тематическое моделирование с использованием трансформеров V2.ipynb` | тематическое моделирование |
| `notebooks/Распознавание и синтез речи (Crash Course).ipynb` | лекция по речи; пример `files/respect.wav` |

## Архив (страницы прошлых лет, на которые ведёт вики)

Оглавления: `notes/disciplines__nlp__2024.md`, `notes/disciplines__nlp__2025.md`. Это не задание осени 2026, пока страница 2026 на них не ссылается как на текущую работу.

| Файл | Что внутри |
|---|---|
| `notes/disciplines__nlp__assessment.md` | Правила оценивания, осень 2024 |
| `notes/disciplines__nlp__questions.md` | Контрольные вопросы к зачёту (обновлены на вики 2024-12-05) |
| `notes/disciplines__nlp__practical-tasks.md` | Пять практических заданий прежнего списка |
| `notes/disciplines__nlp__hometasks__rag.md` | ДЗ 2025: интеллектуальный поиск (RAG) |
| `notes/disciplines__nlp__laboratory-works__homework-2025.md` | ДЗ бакалавров ФИТ-МО-23 |
| `notes/disciplines__nlp__laboratory-works__torch.md` | Прежняя ЛР: только полносвязная сеть, без Word2Vec |
| `notes/disciplines__nlp__laboratory-works__word2vec.md` | Прежняя ЛР: отдельный Word2Vec |
| `notes/disciplines__nlp__laboratory-works__seq2seq.md` | Прежняя ЛР: нейронный машинный перевод |
| `notes/disciplines__nlp__laboratory-works__topic-modeling.md` | Прежняя ЛР: тематическое моделирование новостей |
| `notes/disciplines__nlp__laboratory-works__applied-nlp-problems.md` | Прежняя ЛР: кластеризация отзывов (не ЛР 4 2026) |
| `notes/disciplines__nlp__lectures__rnn.md`, `nmt.md`, `transformer.md`, `bert-gpt.md`, `word2vec.md`, `topic-modeling.md`, `nlu.md`, `agents.md`, `speech.md`, `topic-modeling-2.md`, `topic-modeling-in-practice.md` | Лекции прошлых редакций (`agents.md` — старая; в 2026 в оглавлении `agents-2`) |
| `files/титульник_дз_нлп_бугаенко.docx`, `files/титульник_дз_нлп_гуненков.docx`, `files/NLP ДЗ Титульник.docx` | Титульные листы прежних домашних заданий |
| `Извлечение признаков из тектовых данных.md` | Конспект, который уже лежал в папке |

## Что не положено в репозиторий

- Рейтинг группы — в таблице есть ФИО. В `notes/disciplines__nlp.md` оставлена только ссылка.
- Расписания консультаций. В файле на вики прямо сказано, что график меняется и локальную копию лучше не хранить. Ссылка — в `notes/disciplines__nlp.md`.
- TinyStories (обучающая и тестовая выборки ЛР 3) — большие файлы на Hugging Face, ссылки в `Лаб3.md`.
- Набор предложений Яндекс Переводчика для архивной ЛР seq2seq — Google Drive не отдал файл без входа.
- Картинки старых лекций с `storage.yandexcloud.net` отвечают 404. В конспектах архивных лекций ссылки оставлены как на вики.
- PDF статей, на которые ссылаются лекции, не скачивались: в конспекте есть адрес статьи.
- Веса LLM / ollama-модели для ЛР 4–5 и практики `distil` — качать локально вне OneDrive.

## Замечания

- Снимок 2026-12-11: появились тексты ЛР 4 (`rag`), ЛР 5 (`lora`), практики `distil`; обновлены оглавление и текст ПЗ topic modeling.
- Название ЛР 4 на вики: «вопросно-ответные системы» (суммаризация из старого названия убрана).
- Практика `distil`: в URL «дистилляция», в условии — только квантование INT8/INT4.
- В задании ПЗ topic modeling есть фраза про «аддитивную регуляризацию», в ходе работы — LDA/NMF/SVD без BigARTM. Противоречие — в «Открытые вопросы».
- Консультации Бугаенко на странице 2026: «скоро».
- Варианты ЛР 1 в `lab1-variants.csv`. Уже используемые `neo_task.csv` / wine quality совпадают с К2 и Р5.
- В `Petitions.csv` целевой признак для ЛР 2 / ЛР 5 — столбец `reason_category`.

## EduCab (2026-12-13)

В контактной работе: методика рейтинга PDF; вики https://wiki.pmifi.ru/disciplines/nlp ; таблица рейтинга https://docs.google.com/spreadsheets/d/1RDv2rfL3d2Cqw76HGVT7shMQTFFDnmvJj7z8pZsPpUc/edit?usp=sharing . Тексты ЛР/ПЗ/ДЗ — на вики, не в EduCab.

