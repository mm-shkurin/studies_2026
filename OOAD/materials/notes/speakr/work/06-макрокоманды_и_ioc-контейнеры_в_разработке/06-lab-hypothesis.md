# Связь с ЛР / PR — id 6 (`hypothesis`)

- **ЛР / PR:** фундамент **PR2 / ЛР3** (MacroCommand + IoC); пара явно: IoC «для второй лабораторной… примерно с 6–7 задачи». Имя ветки — из progress/учёта, в Speakr нет. **ЛР 4 ASK** открыты — Speakr **не** бланк коллизий.
- **Не тащить в код:** Singleton-паттерн (C14); переписывание `new`→пул на call-site (C9); выдавать C3 «коллизия в Move» за AC ЛР 4; путать Macro с GoF Composite без явной цитаты (C17); invent AC из этой пары.
- **Procedural → code-map кандидаты:** C2 (SimpleMacro), C4 (тесты AAA/mocks), C7–C8 (исключение / пустой список), C12–C13 (Resolve/Register/Init без класса Macro у клиента). Детали API → сверка ids **11**, **15**; IC+Macro → **10**, **24**.
