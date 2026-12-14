# РГР — Служба доставки цветов (тема 20)

Проектирование приложения для службы доставки цветов средствами UML.

## Состав

| Путь | Назначение |
|---|---|
| `report.md` | Исходник отчёта (md-to-docx) |
| `report.docx` | Собранный документ |
| `diagrams/*.puml` | UML-исходники PlantUML |
| `diagrams/*.png` | Сгенерированные UML/BPMN изображения |
| `diagrams/01_bpmn_order_delivery.bpmn` | BPMN 2.0 XML |
| `img/` | Копии PNG для ссылок из `report.md` |
| `scripts/generate_bpmn.py` | Генератор BPMN XML + PNG |

## Пересборка UML (PlantUML)

Из корня репозитория:

```powershell
java -jar plantuml.jar -tpng SE\solution\rgr\diagrams\*.puml
```

Затем скопировать PNG в `img/` (имена с русскими подписями в отчёте):

```powershell
Copy-Item SE\solution\rgr\diagrams\00_actors.png SE\solution\rgr\img\00_aktory.png -Force
Copy-Item SE\solution\rgr\diagrams\01_use_case.png SE\solution\rgr\img\01_pretsedenty.png -Force
Copy-Item SE\solution\rgr\diagrams\02_sequence_order.png SE\solution\rgr\img\02_posledovatelnost_oformit_zakaz.png -Force
Copy-Item SE\solution\rgr\diagrams\03_collaboration_order.png SE\solution\rgr\img\03_kooperaciya_oformit_zakaz.png -Force
Copy-Item SE\solution\rgr\diagrams\04_activity_order.png SE\solution\rgr\img\04_deyatelnost.png -Force
Copy-Item SE\solution\rgr\diagrams\05_class.png SE\solution\rgr\img\05_klassy.png -Force
```

## Пересборка BPMN

```powershell
$py = "$env:USERPROFILE\.venvs\studies2026-progpractice\Scripts\python.exe"
& $py SE\solution\rgr\scripts\generate_bpmn.py
```

Скрипт импортирует `bpmn_kit` из `SE/solution/lab6/scripts/` и пишет `diagrams/01_bpmn_order_delivery.{bpmn,png}` плюс копию в `img/01_bpmn_oformlenie_dostavka.png`.

## Сборка DOCX

```powershell
cd c:\Users\trape\OneDrive\Desktop\Studies_2026
$py = "$env:USERPROFILE\.venvs\studies2026-progpractice\Scripts\python.exe"
$env:PYTHONPATH = ".claude\skills\md-to-docx"
& $py -m md2docx SE\solution\rgr\report.md --config .claude\skills\md-to-docx\configs\fit-academic.json -o SE\solution\rgr\report.docx
```

Если оглавление в Word пустое: открыть документ, `Ctrl+A`, `F9`.
