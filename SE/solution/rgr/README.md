# РГР — Служба доставки цветов (тема 20)

Проектирование приложения для службы доставки цветов средствами UML.

## Состав

| Путь | Назначение |
|---|---|
| `report.md` | Исходник отчёта (md-to-docx) |
| `report_v8.docx` / `report.docx` | Актуальная сборка профилем скилла `fit-rgr-gost.json` (нумерованные заголовки капсом без выделения; в Word: Ctrl+A, F9) |
| `configs/fit-rgr-gost.json` | Алиас профиля скилла `.claude/skills/md-to-docx/configs/fit-rgr-gost.json` |
| `diagrams/*.puml` | UML-исходники (нотация UML, PlantUML `strictuml`) |
| `diagrams/*.png` / `*.svg` | Растровые и векторные UML |
| `diagrams/drawio/*.drawio` | Исходники draw.io: BPMN (редактируемый) + UML (экспорт PNG) |
| `diagrams/01_bpmn_order_delivery.bpmn` | BPMN 2.0 XML (программный генератор, запасной) |
| `img/` | PNG для ссылок из `report.md` |
| `scripts/generate_bpmn.py` | Генератор BPMN XML + PNG |
| `scripts/build_drawio_bpmn.py` | Сборка BPMN в draw.io |

## Диаграммы (как у образца одногруппника)

Два полных прецедента:

| UC | Sequence | Communication | Activity |
|---|---|---|---|
| C1 Оформить заказ | `02_sequence_order` | `03_collaboration_order` | `04_activity_order` |
| K1 Доставить заказ | `05_sequence_delivery` | `06_collaboration_delivery` | `07_activity_delivery` |

Также: акторы, UC, классы (`08_class`), пакеты (`09_packages`), BPMN в draw.io.

## Пересборка UML (PlantUML)

```powershell
java -jar $env:USERPROFILE\.tools\plantuml.jar -tpng -charset UTF-8 SE\solution\rgr\diagrams\*.puml
```

Скопировать PNG в `img/` по именам из `report.md` (см. файлы `img/*`).

## BPMN в draw.io

```powershell
$py = "$env:USERPROFILE\.venvs\studies2026-progpractice\Scripts\python.exe"
& $py SE\solution\rgr\scripts\build_drawio_bpmn.py
& "$env:LOCALAPPDATA\Programs\draw.io\draw.io.exe" -x -f png --crop `
  -o SE\solution\rgr\diagrams\drawio\01_bpmn_order_delivery.png `
  SE\solution\rgr\diagrams\drawio\01_bpmn_order_delivery.drawio
Copy-Item SE\solution\rgr\diagrams\drawio\01_bpmn_order_delivery.png `
  SE\solution\rgr\img\01_bpmn_oformlenie_dostavka.png -Force
```

## Сборка DOCX

```powershell
cd c:\Users\trape\OneDrive\Desktop\Studies_2026
$py = "$env:USERPROFILE\.venvs\studies2026-progpractice\Scripts\python.exe"
$env:PYTHONPATH = ".claude\skills\md-to-docx"
& $py -m md2docx SE\solution\rgr\report.md --config SE\solution\rgr\configs\fit-rgr-gost.json -o SE\solution\rgr\report.docx
```

Профиль скилла сам ставит разрывы, снимает жирный, курсивит латиницу, переводит структурные и нумерованные заголовки в капс и собирает кликабельное оглавление. Если файл занят Word — собрать в `report_vN.docx`. Номера страниц в содержании: `Ctrl+A`, `F9`.
