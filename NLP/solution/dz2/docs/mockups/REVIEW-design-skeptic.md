# Ревью мокапов: design-process + mvp-skeptic

Дата: 2026-12-11.

## Вердикты (первый прогон)

| Скилл | Вердикт |
| --- | --- |
| design-process | **iterate** · Recommended: направление B (document-first + role chrome) |
| mvp-skeptic (plan) | **доработать** |

## HIGH (закрыты в этой итерации)

1. Нет Export ZIP / нет shell admin → `03-page-admin.html` (+ mobile), меню «Экспорт ZIP».
2. Reader только forbidden → `03-page-reader.html` (read-only, без private/write).
3. Mobile header overcrowded → CSS: search icon, avatar-only; убрана мёртвая «Теги».

## MED (частично)

- Home: список без card-shadow; footer без «Powered by FastAPI».
- Page: actions под заголовком/meta.
- Create vs edit → `04-edit-new.html`.
- Экран фильтра тегов — отложен (chips достаточно).

## Questions (остались у пользователя)

1. Аноним = тот же UI, что reader? (сейчас да, `03-page-reader`).
2. Готово к `frontend-delivery`?

## Повтор

После правок: паритет desktop/mobile для новых экранов; можно `frontend-delivery`, если пользователь ок.
