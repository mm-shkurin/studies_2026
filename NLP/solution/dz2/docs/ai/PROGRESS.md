# Прогресс MiniWiki

Обновлено: 2026-12-11 (отчёт)

План (не дневник). Маркеры: `[x]` done · `[~]` in progress · `[ ]` pending · `[S]` skipped.

## Харнесс

- [x] Skills: микс A+B (`skill-layers.md`; B вызывает A)
- [x] Project Rules (`.gigacode/rules/`) + guidelines session-memory
- [x] `docs/ai/` + политика plan / decisions / gotchas / summaries
- [x] Bootstrap `.memory-bank/` + наполнение из условия ДЗ
- [x] `clear-session` без push
- [x] Схема харнесса в отчёте (рисунок Rules–Skills–контекст–проверки)
- [x] Скриншоты Skills (слой A: SKILL.md/scripts; схема A+B) в `docs/img/` / отчёте

## Спринты (методичка)

- [x] **0** Каркас + `/health` + pytest
- [x] **0b** `docker compose up --build` из `infra/` (порты 8020/8088)
- [x] **1** CRUD страниц, Markdown+nh3 — XSS-тест
- [x] **2** Поиск, теги, дерево — `/api/search`, `/api/tags`, `/api/pages/tree`
- [x] **3** Auth и роли — `test_roles` (admin/editor/reader)
- [x] **4** Экспорт `.md` — ZIP по путям; только admin (`test_export`)

## UI

- [x] HTML-мокапы как wiki.pmifi + роли/export (`docs/mockups/`; REVIEW design+skeptic)
- [x] Согласование → React (явный запрос «все переноси на реакт»)
- [x] Перенос макетов в `frontend/` (`frontend-delivery`): Shell/Tree, login/home/page/edit/search; wiki.css; Vite proxy :8020; gateway rebuild :8088

## Сдача

- [x] Отчёт `report.md` / `report.docx` (Skills: сначала A, затем B; md-to-docx + ГОСТ библиография)
- [ ] Подпись и загрузка в EduCab
