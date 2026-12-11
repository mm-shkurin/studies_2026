# Как писать спеки OOAD (старт сессии)

**Читать этим файлом первым**, если цель сессии — спека (новая / ревизия / accept), не код.  
Код PR 3 и check-lab — отдельные сессии (или явное «реализуй 03» / `/check-lab`).

Процесс: **interview → main (~50–70 строк) → Notes → скептик → (потом) код**.  
Образец: delikat / textery / absolute555. Эталон плотности: `stories/03-rotate-start-stop/`.

---

## 0. Состояние на 2026-12-06 (не начинать с нуля)

| # | Папка | Спека | Код | Что делать в сессии спек |
|---|---|---|---|---|
| 01 | `stories/01-infra-scope-workers-move/` | ретро → карта PR 1 | есть | не трогать без причины |
| 02 | `stories/02-game-quantum-endpoint-stop/` | ретро → карта PR 2 | есть | не трогать; check-lab — другая сессия |
| 03 | `stories/03-rotate-start-stop/` | **канон** | **есть** (`solution/lab2/`) | check-lab solution; точечная ревизия спеки |
| 04–11 | `stories/04-…` … `11-…` | **драфт «ориентир»** | нет | ревизия: **07** (06.12) → далее **08/04**, потом 09…; не выдумывать ТЗ ЛР |

Карта: [`stories.md`](stories.md).  
Шаблон: [`templates/story-templates.md`](templates/story-templates.md).

### Источники (порядок доверия)

1. `task.md` / тексты ЛР / LR2_PR1 — если есть  
2. `materials/notes/Praktika.md`, `CODE_STYLE.md`  
3. `materials/notes/ПЗ_1.md` … `ПЗ_4.md` (транскрипты пар; не бланк «сдать ЛР N»)  
4. `SUBJECT_CONTEXT.md` §3–4 (шторминг)  
5. `repos_overview.md` / brndmgd — ориентир имён  
6. `materials/archive_peer_spacebattle/` — **только справка** (правило 9), не канон  
7. Общие знания — с пометкой  

UX клиента (не AC сдачи): [`ui/mockups/index.html`](ui/mockups/index.html).

---

## 1. Копипаст агенту (выбрать один)

### A. Ревизия драфта 04–11 (типичный старт спек)

```
ООАиП. Спеки. Читай OOAD/ProductSpecification/START_SPEC.md целиком,
затем stories.md и папку stories/<NN-slug>/.
Цель: ревизия истории <NN> (уплотнить AC, сверить с ПЗ_*.md / Praktika / штормингом).
Не пиши код. Нет канона ЛР — оставляй «ориентир (нет канона)», не выдумывай пороги.
После правок: log.md + progress.md. Коммит — только если попрошу.
```

### B. Новая история (если появится в stories.md)

```
ООАиП. Пишем спеку истории.
Прочитай START_SPEC.md, stories.md, templates/story-templates.md.
Цель: <номер или исход>. Эталон тона: stories/03-rotate-start-stop/.
Не пиши код. Без канона ЛР — «ориентир».
```

### C. Только 03 (спека уже accept)

```
ООАиП. Ревизия спеки 03 только если есть конкретные правки.
Иначе не переписывай — скажи «канон готов, нужен код».
Папка: stories/03-rotate-start-stop/.
```

### D. Скептик по одной истории

```
Свежий контекст: только stories/<NN-slug>/ + CODE_STYLE + нужные куски Praktika/ПЗ.
Атакуй спеку: дыры AC, scope creep, выдуманные пороги, противоречия.
Вердикт: accept | revise | block. Файлы не правь — список findings.
```

---

## 2. Порядок работы (одна история за ход)

```
stories.md → папка stories/NN-slug/
  → interview.md     (Scope, Sources, DECISION, Open, Create/Modify)
  → NN_Name.md       (Brief, Flow, AC, Validation, Runtime, Core)
  → NN_Name_Notes.md (Warnings, Sources, Out of scope)
  → [опц.] скептик
  → stories.md / log.md / progress.md
```

Уже есть драфт 04–11 → **не создавать папку заново**, править три файла внутри.

---

## 3. Interview

Минимум: Scope in/out · Sources · `DECISION:` · Open · (желательно) Create/Modify.  
Имя = **исход**, не класс. ЛР 3+ без текста препода → «ориентир» в AC.  
Эталон: `stories/03-rotate-start-stop/interview.md`.

---

## 4. Main + Notes

Main — только actionable (шаблон в `templates/`). Notes — warnings / sources / out of scope.  
Серверные (03, 07, 08, 09): C# / IoC / команды.  
Клиентские куски (05, 06, 11): мокап можно ссылать, OpenAPI не обязателен.

Опционально из peer-процесса (в interview/Notes, **не** раздувать main): Non-Goals, Create/Modify.

---

## 5. После правок

1. Self-check: каждый DECISION в AC/Core или out в Notes; в main нет TBD.  
2. `stories.md` актуален.  
3. `OOAD/log.md` + `progress.md` «Следующий шаг».  
4. Коммит — только по просьбе.  
5. Код — только по явной просьбе.

---

## 6. Приоритет (подсказка)

| Когда | Что |
|---|---|
| Сейчас по курсу | **check-lab** PR 3 / PR 2 (код 03 есть) |
| Спека-сессия | Ревизия **08** (repo/права) или **04** (auth); **07** уже уплотнена 2026-12-06 |
| Затем | 09 (collision / ЛР 4); остальные 05–06, 10–11 |
| Позже | 05, 06, 10, 11 (лобби / рейтинг / реплей) |

Не кодировать 04–11 без текста ЛР или явного «карта по веткам + ПЗ».

---

## 7. Чего не делать

- Не подменять методичку C4 / чужим Clean Architecture / peer INV как законом.  
- Не выдумывать баллы, сроки, пороги ammo/рейтинга.  
- Не путать Soft/Hard пула (02) с Actions.Stop (03).  
- Не копировать `.cs` из archive_peer / чужих репо в solution.  
- Не писать в репо, что работу сделала нейросеть.  
- Не класть peer-имена/аудит в progress как канон сдачи.

---

## 8. Чеклист агента

- [ ] Прочитан этот `START_SPEC.md`  
- [ ] Выбрана **одна** история из `stories.md`  
- [ ] Прочитаны источники (INDEX → ПЗ / Praktika / шторминг / эталон 03)  
- [ ] Правки в interview + main + Notes (или вердикт «без изменений»)  
- [ ] Main ≤ ~70 строк  
- [ ] log + progress обновлены  
- [ ] Код не начат без просьбы  

**Спека-сессия:** правь 04–11 или точечно 03.  
**Код-сессия:** `03_RotateStartStop.md` + `solution/lab2/`.
