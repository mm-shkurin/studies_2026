# Связь с ЛР / PR — id 11 (`hypothesis`)

- **ЛР 2–3 (уже в коде / стиль):** IoC, автоген адаптеров, запрет `new` в домене, `IMovingObject` / Rotate — согласуется с C1–C5, C9, C13; канон имён — `CODE_STYLE` / карта, не invent из Speakr.
- **ЛР 4 (ASK открыты):** коллизии — отдельная ветка; id 11 даёт IoC/DI-контекст, **не** collision-бланк. Не предлагать новые AC карты из этой пары.
- **Не тащить в код:** invent AC «0 строк в отчёте агента»; `IMovable`; Singleton/Composite как паттерны; ручные адаптеры; рефлексию как Resolve-стратегию.
- **Procedural → code-map кандидаты:** C1 (EnsureAdapter/AutoRegistrar), C4 (`new` только в стратегиях), C9–C10 (ctor DI), C13 (Register/Resolve cascade) — после `accepted` и закрытия ASK, не сейчас.
