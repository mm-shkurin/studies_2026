# Speakr digests — Handoff

Обновлено: {{DATE}}  
Предмет: {{SUBJECT}}  
Фраза новой сессии: «Прочитай `notes/speakr/work/HANDOFF.md` — очередь Speakr и следующий шаг».

## Сейчас

- **Сделано (accepted):** {{DONE_IDS}}
- **Черновики / needs_fix:** {{DRAFT_IDS}}
- **Дубли (stub duplicate_of):** {{DUP_IDS}}
- **Очередь pending:** {{PENDING_IDS}} ({{PENDING_COUNT}})
- **Последний прогон:** {{LAST_RUN}}

## Следующий шаг

{{NEXT_STEP}}

Рекомендуемые волны (если очередь большая):

| Волна | Ids | Зачем |
|---|---|---|
| A | 15, 6, 11 | агрегат / Macro / IoC |
| B | 3, 4, 28 | планировщик / акторы |
| C | 7, 8, 9 | Command / TDD / SOLID |
| D | 29, 30, 32 | Builder / мост / порождающие |
| — | 19,20,21,22,24,27 | не гнать отдельно — `duplicate_of` меньшего id |

Команда: `/digest-lectures {{SUBJECT}} <ids>` (batch-nonstop сам).  
Только обновить этот файл: `/digest-lectures {{SUBJECT}} handoff`.

## Открытые вопросы (накопленные)

{{QUESTIONS}}

## Не делать

- Не поднимать Speakr в бланк ЛР / MUST карты без ответа студента.
- Не читать raw целиком; не `all-pending` без нужды, если горит текущая ЛР.
