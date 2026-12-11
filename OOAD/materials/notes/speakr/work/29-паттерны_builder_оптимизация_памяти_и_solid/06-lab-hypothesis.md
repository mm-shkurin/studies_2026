# Связь с ЛР / PR — id 29 (`hypothesis`)

- **ЛР / PR:** гипотеза — материал пары питает **теорию порождающих паттернов** (Builder, хвостом Prototype) и аналогию с игровым сервером курса; к **текущей ЛР 4 (коллизии)** прямой бланк не выводится. Имя ветки в Speakr **не названо** → «из progress/учёта».
- **Не тащить в код:** полный SOLID-рефакторинг MatrixBuilder «методами → command» без задания; Result в общий `MatrixBuilder`; выдуманные AC/форматы матрицы; запрет Singleton «потому что Speakr» (в записи запрета нет — он из учёта).
- **Procedural → code-map кандидаты:** (hypothesis) интерфейс `beginRow`/`cell`; билдеры HighTriangle / diagonal / lower; макро-MatrixBuilder как композиция; позже — `clone`/Prototype за IoC, если Praktika/ветки это потребуют. Подтверждать только после `accepted` и сверки с task/branches.
