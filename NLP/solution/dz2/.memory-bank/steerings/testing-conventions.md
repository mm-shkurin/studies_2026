# Тестирование

Стек: pytest + httpx (TestClient FastAPI). После каждой задачи спринта — `pytest`; при красных тестах не коммитить (Rule `workflow.md`).

Минимум по спринтам (имена ориентировочные):

| Спринт | Что доказать тестом |
| --- | --- |
| 0 | `/health` отвечает ok |
| 1 | CRUD страниц; XSS-инъекция не в HTML |
| 2 | Поиск по title и body |
| 3 | Права admin / editor / reader |
| 4 | Экспорт только admin; структура файлов = пути |

Перед сдачей auth/XSS/export — skill `security-review`. Перед статусом «MVP готов» — `mvp-skeptic` по чеклисту в его `references/`.
