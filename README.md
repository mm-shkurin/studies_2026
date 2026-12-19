# Studies 2026

[![CI](https://github.com/mm-shkurin/studies_2026/actions/workflows/ci.yml/badge.svg)](https://github.com/mm-shkurin/studies_2026/actions/workflows/ci.yml)

Лабораторные работы по предметам.

## Структура

Каждая папка предмета:

```
<Предмет>/
├── task.md      # задание
├── progress.md  # таблица ЛР, текущий фокус, следующий шаг
├── log.md       # журнал действий (только дописывать)
├── materials/   # методички, методика рейтингового контроля, шаблоны, пособия
│   ├── INDEX.md # оглавление материалов: сроки, критерии, страницы
│   └── notes/   # текст PDF/DOCX для поиска
└── solution/    # решение
```

Правила ведения прогресса и журнала — в [CLAUDE.md](CLAUDE.md). Журнал по репозиторию в целом — [log.md](log.md).

## Панель

Сводка по предметам. Обновлять вместе с `progress.md` предмета, когда меняется «Следующий шаг» или появляется срок. Подробности — в `<Предмет>/progress.md`.

| Предмет | Ближайший срок | Следующий шаг |
|---|---|---|
| ProgPractice | демоэкзамен 20.12.26 10:00; ДЗ ФИТ-242 — 30.12 | `/exam-kit`: каркас А, В и С собран; в VS Code пройти `A/SETUP.md`; ДЗ и ЛР 5 — после экзамена |
| SE | РГР на emorar@mail.ru до 25.12 | РГР: `report_v8.docx` (скилл md-to-docx, заголовки капсом) → F9 → отправить |
| DBMS | РГР — 30.12; ЛР 10 — неделя 17 | ЛР 10: `report.docx` → F9 + check-lab; РГР 22: F9 + check-lab |
| WebDev | — | ЛР 1–5 сданы; методика 5×20 в materials |
| OOAD | — | Чистые PR: ЛР 3 [#6](https://github.com/mm-shkurin/ooand_spaceship/pull/6) (57), ЛР 4 [#8](https://github.com/mm-shkurin/ooand_spaceship/pull/8) (32); сервер [#7](https://github.com/mm-shkurin/ooand_spaceship/pull/7) |
| NLP | — | Сдать ЛР 4; ДЗ dz2: подписать отчёт → EduCab; ПЗ 3 |
| DiffEq | ТР1 — 1-я КТ; КР2 — 21–26.12 | ТР/РГР 1 на листочках (PDF в materials) |
| MathSec | — | ЛР 4–6 готовы (вар. 22) — сдать |

## Скиллы Claude (`.claude/skills/`)

Сторонние скиллы — «общие знания» (последняя ступень порядка доверия, CLAUDE.md). Их нотации и методики не подменяют методичку.

| Скилл | Для чего | Где пригодится |
|---|---|---|
| `exam-kit` | комплект шаблонов демоэкзамена: README по глаголам пункта, `recipes.ipynb`, пустой `Report` | ProgPractice, до экзамена 20.12 |
| `start-lab` | «Карта ЛР N» по материалам → `/check-lab plan` | все, в начале каждой ЛР |
| `check-lab` | скептик: атака на карту ЛР (`plan`) и проверка решения перед сдачей (`solution`) | все, обязательно перед `готова` |
| `debug` | поиск причины ошибки в решении | все |
| `add-material` | новый файл → `notes/` + `INDEX.md` + журнал + коммит | все |
| `digest-lectures` | Speakr: digester→skeptic→code-map; `work/NN-*/`; **batch-nonstop**; **handoff** (`work/HANDOFF.md` + блок в progress) | OOAD; A–G done; pending нет — `HANDOFF.md` |
| `defense` | тренировка защиты: вопросы по одному, оценка ответов | все, перед защитой |
| `plain` | переобъяснить простыми словами (`/plain`) | защита ЛР |
| `non-functional-requirements-elicitation` | нефункциональные требования; числа (время отклика и т.п.) помечать как условные | SE (РГР, раздел 1) |
| `ambiguity-detection-in-requirements` | размытые формулировки — вызывать явно на тексте задания | SE, DBMS, WebDev (разбор заданий) |
| `modern-web-app-architecture` | структура SPA, состояние. Уклон в React/Next.js, SSR, Core Web Vitals — задание этого не требует; PWA и service worker не покрывает | только WebDev ЛР 2–3 |
| `software-architecture` | Clean Architecture, SOLID — **не использовать**, пока нет материалов OOAD (курс, судя по пособиям, про UML-модели, а не код) | отложен |

Агенты (`.claude/agents/`): `lab-skeptic` (только чтение), `debugger`, `lecture-digester`, `lecture-skeptic`, `lecture-code-mapper` (пайплайн `/digest-lectures`). Хук `.claude/hooks/check-log.sh` — не даёт закончить ход, если решение изменено без записи в `log.md`.

## Сокращения предметов

| Папка | Предмет | Преподаватель |
|---|---|---|
| `DiffEq` | Дифференциальные уравнения | Полякова Т.А. |
| `MathSec` | Математические основы защиты информации | Белим С.Ю. |
| `NLP` | Обработка естественного языка | Гуненков М.Ю., Бугаенко И.Е. |
| `OOAD` | Объектно-ориентированный анализ и проектирование | Тюменцев Е.А., Малицкий А.С. |
| `ProgPractice` | Практикум по программированию | Бугаенко И.Е. |
| `SE` | Программная инженерия | Плескунов Д.А., Морарь Е.В. |
| `DBMS` | Системы управления базами данных | Плескунов Д.А., Морарь Е.В., Моисеева Н.А. |
| `WebDev` | Разработка web-приложений (в EduCab — «Разработка мобильных приложений») | Мирошниченко А.О. |

## Прочие сокращения

| Сокращение | Значение |
|---|---|
| ЛР | Лабораторная работа |
| РГР | Расчётно-графическая работа |
| ИДЗ | Индивидуальное домашнее задание |
| BPMN | Business Process Model and Notation — нотация бизнес-процессов |
| PWA | Progressive Web App |
| ПЗ | Практическое занятие |
| ML | Machine Learning — машинное обучение |
| CRISP-DM | Cross-Industry Standard Process for Data Mining — методология ведения ML-проекта |
| WS | WorldSkills — формат демоэкзамена |
