# Журнал репозитория

Структура, правила, скиллы. Работа по предметам — в `<Предмет>/log.md`.

## 2026-09-27 13:02 — начальная настройка
- Сделано: папки предметов (DiffEq, MathSec, NLP, OOAD, ProgPractice, SE, DBMS, WebDev), README с сокращениями, материалы разложены по `materials/`.
- Сделано: MobileDev удалён, вместо него WebDev.
- Сделано: в `.claude/skills/` — 11 скиллов из project_marks / textery / Web-Prototype (см. `.claude/THIRD_PARTY.md`).
- Сделано: CLAUDE.md с правилами ведения `progress.md` / `log.md`; созданы эти файлы во всех предметах.

## 2026-09-27 13:06 — git
- Сделано: `git init`, правила git в CLAUDE.md (ветки `main`/`dev`, 1 запись в журнал = 1 коммит, Conventional Commits со scope = предмет), `.gitignore`.
- Решения: упрощённый GitHub Flow из absolute555/textery без PR — работа одна, ревью не нужно. Автор коммитов: mm-shkurin (локальный config). Материалы курса пушатся в публичный репо — решение пользователя.
- Дальше: работа по предметам в `dev`.

## 2026-09-27 13:21 — правила работы с материалами
- Сделано: раздел «Материалы» в CLAUDE.md (порядок доверия источникам, карта ЛР перед стартом, чтение через `notes/`, критерии → чек-лист, методы как на парах, ссылки на источник, не выдумывать, архив не задание, новый материал сразу в учёт). INDEX + notes для SE, DBMS, ProgPractice, WebDev.
- Решения: оглавления больших пособий собирали 3 параллельных агента; ключевые факты (стр. 33 Бояркина, стр. 59 PostgreSQL, группы в методике ПИ) перепроверены.
- Дальше: заполнить `task.md` SE и DBMS.

## 2026-09-27 13:27 — скептик для лаб
- Сделано: `.claude/agents/lab-skeptic.md` + скилл `/check-lab`; раздел «Цикл ЛР» в CLAUDE.md.
- Решения: из Web-Prototype/textery взяты идеи `skeptic` (атака плана), `reviewer` (сверка с критериями), `premortem` (представить проваленную защиту) и слиты в одного агента с режимами `plan` / `solution` — отдельные агенты завязаны на /plan, swarm-report, memory-bank, которых здесь нет. Вердикт `solution` гейтит статус `готова`. Проверка — свежим агентом, не самопроверкой.
- Дальше: первый прогон на реальной ЛР.

## 2026-09-27 13:31 — аудит системы
- Сделано: `project_audit/audit_2026-09-27.md` — аудит CLAUDE.md, README, агентов, 12 скиллов, учёта и INDEX всех предметов, окружения.
- Результат: оценка 7/10. HIGH: скептик не может запустить ноутбук/SQL (нет jupyter, psql); в цикле ЛР нет шага «отчёт .docx»; ЛР в GUI-инструментах (Visual Paradigm, ELMA, IDEF1X) без ручного шага. MED: 9 из 12 скиллов не по курсам (enterprise-architecture исключает UML/ER), агенты без frontmatter, merge в main при 8 предметах в одной ветке, e-mail в публичном log.md, git в OneDrive.
- Решения: папка названа `project_audit` (латиница, как имена файлов в репо).
- Дальше: исправить пункты 1–3 плана из аудита до первой ЛР.

## 2026-09-27 13:36 — аудит: разбор скиллов
- Сделано: в `project_audit/audit_2026-09-27.md` добавлен раздел 6 «Разбор скиллов по одному» — обоснование по каждому из 12 скиллов проекта и 3 пользовательских.
- Результат: оставить 5, с оговоркой 1, отложить 1, удалить 5 (enterprise-architecture, requirements-gap-analysis, stakeholder-interview-guide, mvp-scope-cutting, estimation-from-requirements). Пользовательские memory-bank, task, caveman конфликтуют с учётом проекта.
- Дальше: пользователь правит систему по аудиту.

## 2026-09-27 13:45 — исправления по аудиту
- Сделано: `CLAUDE.md` — шаблон «Карта ЛР N» (блоки «Делает студент руками», «Отчёт», «Проверка запуском», «Вне курса»), шаги «Ручные шаги», «Отчёт», `/defense` в цикле ЛР; разделы «Окружение», «Отчёт», «Стиль текстов»; правило 5 разделяет «выход за курс» и «в материалах нет»; Git — теги `<scope>-lab<N>-submitted` вместо «main = сданные ЛР», OneDrive как принятый риск; «Панель» в README.
- Сделано: frontmatter у `.claude/agents/lab-skeptic.md` (только Read/Grep/Glob/Bash) и `debugger.md`; скептик проверяет запуск по «Окружению», `.docx`-отчёт, скриншоты ручных шагов; `debugger` — репро без тестов, `why_for_student`. `check-lab`/`debug` вызывают `subagent_type`.
- Сделано: новые скиллы `start-lab`, `add-material`, `defense`; скрипт `.claude/scripts/docx2txt.py`; Stop-хук `.claude/hooks/check-log.sh` (+ `.claude/settings.json`). Удалены скиллы `enterprise-architecture`, `requirements-gap-analysis`, `stakeholder-interview-guide`, `mvp-scope-cutting`, `estimation-from-requirements`; README и `.claude/THIRD_PARTY.md` обновлены.
- Сделано: e-mail убран из записи 13:06 — исключение из правила «только дописывать» ради приватности (в метаданных коммитов e-mail остаётся). Раздел 7 «Статус исправлений» в `project_audit/audit_2026-09-27.md`.
- Результат: хук проверен вручную — изменение `SE/solution/` без `SE/log.md` → код 2 с сообщением; с правкой `log.md` → предмет не упоминается; `stop_hook_active: true` → код 0. `docx2txt.py` проверен на титуле РГР SE.
- Решения: репозиторий остаётся публичным и в OneDrive (решение пользователя); сдача отмечается тегом (решение пользователя). venv — вне OneDrive, чтобы не синхронизировать тысячи файлов. Вместо отдельного скилла для UML/BPMN/ER — раздел «Ручные шаги» (черновик PlantUML/Mermaid).
- Дальше: перезапустить Claude Code (подхватить агентов и хук); первая ЛР — через `/start-lab`.

## 2026-12-06 15:32 — Учёт сдачи по предметам
- Сделано: обновлены progress/log WebDev, ProgPractice, NLP, SE, DBMS, MathSec; Панель README.
- Результат: WebDev 5/5, ProgPractice 4/5, NLP ЛР 3, SE Таксопарк 1–5, DBMS 9/10, MathSec 3/3 сданы.
- Дальше: ProgPractice ЛР 5; SE ЛР 6+РГР; NLP ПЗ; DBMS 10; OOAD check-lab; DiffEq — задания.

## 2026-12-11 21:33 — Скилл digest-lectures + агенты Speakr
- Сделано: `.claude/skills/digest-lectures/` (SKILL + templates/digest.md); агенты `lecture-digester`, `lecture-skeptic`, `lecture-code-mapper`; строка в README; smoke на OOAD 14/17 (см. `OOAD/log.md`).
- Результат: пайплайн digester → skeptic → code-map работает; Speakr не поднимается в бланк ЛР.
- Дальше: при новых id — `/digest-lectures OOAD <ids>`; коммит по просьбе.

## 2026-12-11 21:40 — digest-lectures: папка work/ на расшифровку + BEST_PRACTICES
- Сделано: вывод скилла = `notes/speakr/work/NN-slug/` (8 файлов); BEST_PRACTICES; обновлены агенты/SKILL; см. `OOAD/log.md`.
- Дальше: коммит по просьбе.

## 2026-12-11 21:43 — digest-lectures: batch-nonstop
- Сделано: в `.claude/skills/digest-lectures/SKILL.md` — режим batch-nonstop (дефолт при ≥2 id / all-pending): волны ≤3, без пауз и вопросов посреди; early exit только на `блок`; `interactive` отключает. README + speakr README.
- Дальше: `/digest-lectures OOAD <ids>` или `all-pending`.

## 2026-12-11 21:45 — digest-lectures: флаг handoff
- Сделано: флаг/режим `handoff` в SKILL + template `templates/HANDOFF.md`; файл `OOAD/materials/notes/speakr/work/HANDOFF.md`; блок «Speakr digests» и правка Handoff в `OOAD/progress.md`; README.
- Результат: новая сессия читает HANDOFF (done 14/17, волна A = 15,6,11); `/digest-lectures OOAD handoff` только обновляет снимок.
- Дальше: ответы ASK ЛР 4 или `/digest-lectures OOAD 15,6,11 handoff`.


## 2026-12-11 23:40 — sync: commit all subjects + PR to main
- Сделано: собраны незакоммиченные изменения по предметам (NLP, MathSec, SE, ProgPractice, WebDev, DBMS, OOAD digests/skill); .gitignore — .env, catboost_info, nbconvert logs, vpp.bak/lck; push dev → PR → merge в main.
- Результат: веб-PR и merge на GitHub.
- Дальше: работать на dev.


## 2026-12-11 23:45 — chore(repo): GitHub Actions CI
- Сделано: .github/workflows/ci.yml — hygiene, OOAD tests (lab2 + deferred-matrix), Python py_compile, WebDev build lab2–5, сводка All checks; бейдж в README.
- Результат: галочки на push/PR в Actions.
- Дальше: push + PR в main, дождаться green.


## 2026-12-11 23:48 — fix(repo): DiffEq INDEX for CI hygiene
- Сделано: заглушка DiffEq/materials/INDEX.md после падения hygiene в Actions.
- Дальше: green CI → merge PR #2.


## 2026-12-11 23:50 — chore(repo): CI merged to main
- Сделано: PR #2 merged; Actions green (hygiene, OOAD, Python, WebDev lab2–5, All checks).
- Дальше: работать на dev.


## 2026-12-13 12:18 — chore(repo): синхронизация учёта с EduCab

- Сделано: по авторизованному EduCab (Контактная работа) сняты ленты всех дисциплин ФИТ-242 → `_educab_sync/`. Обновлены DiffEq (материалы+учёт), WebDev (методика), DBMS/NLP/MathSec/ProgPractice/OOAD/SE/панель README — устранены расхождения «нет заданий» / «искать ЛР10 в EduCab» и т.п.
- Результат: панель и progress согласованы со снимком 2026-12-13. Военная подготовка и физкультура в репозитории не ведутся (EduCab: 0 и 2 объявления кафедры).
- Дальше: работать по обновлённым «Следующий шаг».

## 2026-12-19 12:11 — chore(repo): автоматическое оформление РГР в скилле md-to-docx

- Сделано: в скилл `.claude/skills/md-to-docx` добавлены профиль `configs/fit-rgr-gost.json`, модуль `md2docx/postprocess.py`, флаги конвертера (`force_no_bold`, `inline_code_as_italic`, `explicit_page_breaks`, `blank_line_before`, нумерация источников) и правила в `SKILL.md` / README. Если Word COM не обновляет поля, оглавление собирается гиперссылками на закладки.
- Результат: сборка SE РГР через алиас профиля дала `report_v6.docx` без ручной пост-обработки: без жирного, латиница курсивом, структурные разделы и пункты 1–6 с новой страницы, нумерованный список источников, 25 кликабельных пунктов содержания.
- Решения: локальный профиль ФИТ, не полный ГОСТ 7.32; родительный падеж ФИО в JSON по-прежнему задаётся вручную — конвертер имена не склоняет.
- Дальше: студент обновляет поля в Word (`Ctrl+A`, `F9`) и отправляет РГР.

## 2026-12-19 12:18 — chore(repo): капс нумерованных заголовков в скилле md-to-docx

- Сделано: в профиле `fit-rgr-gost.json` включён `uppercase` для заголовков уровней 2 и 3; в `md2docx/converter.py` добавлено преобразование текста заголовка в прописные без жирного и без свойства Word All Caps. Обновлены `SKILL.md`, README скилла и копия skill плагина. Профиль `fit-academic.json` не менялся.
- Результат: Markdown можно писать обычным регистром (`## Акторы и варианты использования`); в DOCX получается `3 АКТОРЫ И ВАРИАНТЫ ИСПОЛЬЗОВАНИЯ` и `3.1 АКТОРЫ ИНФОРМАЦИОННОЙ СИСТЕМЫ`. Сборка SE РГР из обычного регистра дала 25 заголовков капсом без жирного.
- Решения: правило оформления хранится в скилле, а не в ручной правке `report.md`.
- Дальше: при следующей сборке РГР с этим профилем капс нумерованных заголовков ставится автоматически.

## 2026-12-19 18:52 — chore(repo): скилл exam-kit для шаблонов демоэкзамена

- Сделано: `.claude/skills/exam-kit/` — процедура сборки комплекта к демоэкзамену ProgPractice (README с карточками функций по глаголам пункта, `recipes.ipynb`, пустые `Report_*.ipynb`). Скилл добавлен в таблицу корневого `README.md`.
- Результат: после `/clear` агент читает скилл и продолжает с пункта в `ProgPractice/progress.md`. Комплект `solution/exam-kit/` ещё не создавался.
- Решения: скилл лежит рядом с `start-lab` / `check-lab`; к лабораторным не относится. Коммит не делался — пользователь не просил.
- Дальше: `/exam-kit A 1.1`.

## 2026-12-19 20:16 — docs(repo): локальная работа выкладывается в dev и main
- Сделано: по запросу пользователя незакоммиченные материалы предметов и комплект демоэкзамена готовятся к коммиту в `dev`, затем к слиянию в `main` и пушу в `origin`.
- Решения: грязный указатель подмодуля `.claude/skills/md-to-docx` не коммитится, пока внутри подмодуля есть незафиксированные правки.
- Дальше: `git push origin dev`, слить `dev` в `main`, `git push origin main`.

## 2026-12-19 20:19 — docs(repo): локальная работа запушена в dev и main
- Сделано: незакоммиченные файлы ProgPractice, DBMS, SE и панель README закоммичены в `dev` и отправлены в `origin/dev`. Затем `dev` влит в `main` и `main` отправлен в `origin`.
- Результат: `origin/dev` до записи журнала — `ecd2303`; `origin/main` — `18d7250` (`Merge branch 'dev'`). Быстрое слияние `--ff-only` не прошло из‑за merge-коммитов GitHub на `main`, поэтому сделано обычное слияние.
- Решения: в `main` попали и ранее не запушенные коммиты `dev` (ЛР 5, РГР SE, образцы DBMS). Подмодуль `md-to-docx` оставлен незакоммиченным: внутри него локальные правки и один коммит впереди чужого `origin`.
- Дальше: работать на `dev`. На экзамене — комплект `ProgPractice/solution/exam-kit/`.

## 2026-12-19 20:57 — docs(repo): шпаргалка синтаксиса комплекта экзамена
- Сделано: в `ProgPractice/solution/exam-kit/` добавлен `snippets.md`. По запросу пользователя изменение готовится к пушу в `exam_kit` и в `studies_2026`.
- Дальше: коммит на `dev`, пуш `origin/dev`, слияние в `main`, пуш `exam_kit`.

## 2026-12-19 20:58 — docs(repo): snippets.md запушен в exam_kit и studies_2026
- Сделано: шпаргалка синтаксиса комплекта экзамена отправлена в `exam_kit` и в `studies_2026`.
- Результат: `exam_kit` `origin/main` = `7c70268`; `studies_2026` `origin/dev` = `64d5ad3`; `studies_2026` `origin/main` = `dc3bb30`.
- Дальше: работать на `dev`.
