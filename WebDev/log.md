# Журнал — Разработка web-приложений (в EduCab — «Разработка мобильных приложений»)

Только дописывать вниз. Формат — в корневом CLAUDE.md.

## 2026-09-27 13:02 — папка создана
- Сделано: создана папка вместо MobileDev; `task.md` из Web.txt (ЛР 1–5), `materials/` — Практика 1 HTML.
- Дальше: ЛР 1.

## 2026-09-27 13:21 — индекс материалов
- Сделано: текст всех PDF/DOCX/DOC → `materials/notes/`, оглавление `materials/INDEX.md` (файлы, сроки, критерии, карта по работам, страницы).
- Результат: чек-листы ЛР 1–5, выжимка Практики 1 HTML.
- Дальше: ЛР 1.

## 2026-10-07 — ЛР 1: карта
- Сделано: «Карта ЛР 1» в `progress.md` по `task.md` и `materials/INDEX.md`
- Источники: `task.md` (стр. 6-15), `materials/INDEX.md` (ЛР 1, стр. 19-26)
- Требования: две страницы (prizes.html, laureats.html), семантическая разметка (header, nav, main, footer), таблица (table, thead, tbody, tr, th, td), CSS-стили (границы, zebra, padding), связь через <a>
- Вне курса: таблицы HTML и CSS-стилизация таблиц — в материалах нет, MDN Web Docs
- Дальше: `/check-lab WebDev 1 plan`

## 2026-10-07 — ЛР 1: проверка скептиком (plan)
- Сделано: запущен скептик для проверки карты ЛР 1
- Вердиект: начинать
- Высоких и средних находок нет
- Дальше: создание папки solution/lab1 и файлов prizes.html, laureats.html

## 2026-10-07 — ЛР 1: создание HTML-страниц
- Сделано: создана папка solution/lab1, файлы prizes.html, laureats.html, styles.css
- prizes.html: таблица нобелевских премий (категория, дата вручения, стоимость гранта)
- laureats.html: таблица лауреатов (имя/название, дата рождения/основания, число премий)
- Обе страницы: семантическая разметка (header, nav, main, footer), таблица (table, thead, tbody, tr, th, td), CSS-стили (границы, zebra, padding), связь через <a> в nav
- Дальше: проверка решения (/check-lab WebDev 1 solution)

## 2026-10-07 — ЛР 1: проверка скептиком (solution)
- Сделано: запущен скептик для проверки решения ЛР 1
- Вердиект: сдавать
- Высоких и средних находок нет
- Дальше: статус готова, коммит решения

## 2026-10-10 11:54 — ЛР 1: упрощение CSS
- Сделано: файл styles.css упрощён до минимально необходимого по заданию
- Удалено: глобальный сброс стилей, flexbox-верстка, цвета фона header/nav/footer, hover-эффекты, max-width и margin для main, цвет фона thead
- Оставлено по требованиям задания: границы ячеек (border), чередование цвета строк (nth-child(even)), отступы внутри ячеек (padding)
- Файл: solution/lab1/styles.css (с 85 строк до 12)
- Результат: CSS содержит только обязательные требования из task.md
- Дальше: проверка в браузере

## 2026-10-10 11:55 — ЛР 1: возврат CSS без hover и nth-child
- Сделано: восстановлен исходный CSS, но удалены tbody tr:hover и tbody tr:nth-child(even)
- Удалено: hover-эффект для строк таблицы, чередование цвета строк (zebra)
- Оставлено: все остальные стили (границы ячеек, padding, цвета фона элементов)
- Файл: solution/lab1/styles.css (77 строк)
- Результат: CSS соответствует требованиям, но без hover и zebra-эффекта
- Дальше: проверка в браузере

## 2026-10-10 12:01 — ЛР 1: добавлен nth-child(even) обратно
- Сделано: добавлено tbody tr:nth-child(even) для чередования цвета строк в таблице
- Также пользователь изменил цвета фона: header и footer на #524FE5, nav на #0400fc
- Файл: solution/lab1/styles.css
- Результат: таблица имеет чередование цвета строк через одну
- Дальше: проверка в браузере

## 2026-10-10 12:08 — ЛР 2: карта
- Сделано: «Карта ЛР 2» в progress.md по task.md и materials/INDEX.md
- Источники: task.md (стр. 17-19), materials/INDEX.md (ЛР 2, стр. 27-33)
- Требования: реактивный фреймворк (выбран Vue.js), переиспользуемый компонент таблицы с props, роутер для переходов, SPA с двумя маршрутами
- Вне курса: Vue.js, Vue Router, компоненты и props, SPA, сборка (Vite) — в материалах нет, документация Vue.js
- Решения: фреймворк для ЛР 2+ — Vue.js (по выбору пользователя)
- Обновлено: статус ЛР 2 в progress.md — в работе, строка WebDev в README.md
- Дальше: /check-lab WebDev 2 plan

## 2026-10-10 12:09 — ЛР 2: проверка скептиком (plan)
- Сделано: запущен скептик для проверки карты ЛР 2
- Вердиект: начинать
- Высоких и средних находок нет
- Дальше: создание папки solution/lab2 и инициализация Vue.js проекта

## 2026-10-16 10:07 — ЛР 2: создание SPA с Vue.js
- Сделано: создана папка solution/lab2, инициализирован Vue.js проект с Vite, установлен vue-router@4
- Файлы: src/router/index.js (роутер с маршрутами /prizes и /laureats), src/components/TableComponent.vue (переиспользуемый компонент таблицы с props headers и data), src/views/PrizesView.vue (страница премий), src/views/LaureatsView.vue (страница лауреатов), src/main.js (подключение роутера), src/App.vue (router-view)
- Решения: фреймворк Vue.js, роутер Vue Router, компонент таблицы переиспользуется в обоих представлениях через props
- Проверка: npm run build выполнен успешно (dist создан)
- Результат: SPA с двумя маршрутами, компонент таблицы с props, переходы через роутер
- Дальше: проверка решения (/check-lab WebDev 2 solution)

## 2026-10-16 10:07 — ЛР 2: проверка скептиком (solution)
- Сделано: запущен скептик для проверки решения ЛР 2
- Вердиект: сдавать
- Высоких и средних находок нет, LOW: чекбоксы в Карте ЛР 2 не отмечены как выполненные
- Результат: решение соответствует требованиям (Vue.js, компонент таблицы с props, роутер, SPA с двумя маршрутами)
- Дальше: отметить чекбоксы в Карте ЛР 2, статус готова, коммит решения

## 2026-10-21 11:57 — ЛР 3: карта
- Сделано: «Карта ЛР 3» в progress.md по task.md и materials/INDEX.md
- Источники: task.md (стр. 21-23), materials/INDEX.md (ЛР 3, стр. 34-38)
- Требования: данные из стороннего API (рекомендуется Nobel Prize API), единый класс-сервис для HTTP-запросов на axios, отдельные классы-сервисы для получения данных, пагинация и фильтрация в таблицах
- Вне курса: axios, API запросы, пагинация, фильтрация, классы-сервисы в JavaScript — в материалах нет, документация axios и Nobel Prize API
- Обновлено: статус ЛР 3 в progress.md — в работе, строка WebDev в README.md
- Дальше: /check-lab WebDev 3 plan

## 2026-10-21 11:57 — ЛР 3: проверка скептиком (plan)
- Сделано: запущен скептик для проверки карты ЛР 3
- Вердиект: доработать
- HIGH: отсутствуют материалы по ЛР 3 в materials/ (только Практика 1), неверный формат ссылок на источники (строки вместо страниц)
- MED: неясна ответственность за пагинацию (клиентская или серверная), не указаны поля для фильтрации
- Результат: нужно уточнить у пользователя вопросы из progress.md
- Дальше: ожидание ответа пользователя на вопросы

## 2026-10-21 12:00 — ЛР 3: решения по вопросам скептика
- Сделано: приняты решения по MED находкам скептика, обновлен progress.md
- Решения: работать только по task.md (материалов нет), пагинация — клиентская (разбивка массива), фильтрация — по категории премии и имени лауреата, UI — выпадающий список и поле ввода
- Обновлено: проверка ЛР 3 (plan) — вердикт «начинать», чекбоксы отмечены, открытые вопросы очищены, следующий шаг
- Дальше: создание папки solution/lab3, копирование решения ЛР 2, установка axios

## 2026-10-21 12:12 — ЛР 3: реализация
- Сделано: создана папка solution/lab3, скопировано решение ЛР 2, установлен axios, реализованы классы-сервисы, добавлены пагинация и фильтрация
- Файлы: src/services/baseApiService.js (единый класс-сервис для HTTP-запросов на axios), src/services/prizesService.js (класс-сервис для премий), src/services/laureatsService.js (класс-сервис для лауреатов)
- Изменено: src/views/PrizesView.vue (загрузка данных из API, фильтрация по категории, пагинация 10 записей на страницу), src/views/LaureatsView.vue (загрузка данных из API, фильтрация по имени, пагинация 10 записей на страницу)
- Решения: пагинация — клиентская (разбивка массива на страницы), фильтрация — по категории премии (выпадающий список) и по имени лауреата (поле ввода)
- Проверка: npm run build выполнен успешно
- Дальше: проверка решения (/check-lab WebDev 3 solution)

## 2026-10-21 12:12 — ЛР 3: проверка скептиком (solution)
- Сделано: запущен скептик для проверки решения ЛР 3
- Вердиект: сдавать
- HIGH: нет
- MED: используется API v1 вместо v2 (рекомендуемая версия) — вопрос к пользователю
- LOW: имя проекта в package.json осталось "lab2", нет проверки на пустой массив данных
- Результат: все требования task.md выполнены, архитектура корректна, сборка проходит
- Обновлено: проверка ЛР 3 (solution) в progress.md, открытые вопросы
- Дальше: статус готова, коммит решения

## 2026-10-23 — ЛР 4: карта
- Сделано: «Карта ЛР 4» в progress.md по task.md и materials/INDEX.md
- Источники: task.md (строки 25-27), materials/INDEX.md (ЛР 4, строки 40-44)
- Требования: строгая типизация данных из API (рекомендуется io-ts), декодирование ответов axios кодеками, функция decodeOrThrow на fp-ts для обработки Either
- Вне курса: io-ts, fp-ts, кодеки, TypeScript (предполагается, но не указан явно) — в материалах нет, документация io-ts и fp-ts
- Обновлено: статус ЛР 4 в progress.md — в работе, строка WebDev в README.md
- Дальше: /check-lab WebDev 4 plan

## 2026-10-23 — ЛР 4: проверка скептиком (plan)
- Сделано: запущен скептик для проверки карты ЛР 4
- Вердиект: доработать
- HIGH: io-ts требует TypeScript, но текущий проект на JavaScript — неясно, нужно ли мигрировать
- MED: команда проверки не включает проверку типов, не указано место вызова decodeOrThrow
- Решения пользователя: мигрировать только ЛР 4 на TypeScript, ЛР 1-3 оставить на JavaScript; decodeOrThrow вызывать в классах-сервисах
- Обновлено: Карта ЛР 4 (добавлены требования по TypeScript и архитектуре decodeOrThrow, команда проверки с `npx tsc --noEmit`), проверка ЛР 4 (plan) — вердикт «начинать»
- Дальше: создание папки solution/lab4, копирование решения ЛР 3, миграция на TypeScript, установка io-ts и fp-ts

## 2026-10-23 — ЛР 4: реализация
- Сделано: создана папка solution/lab4, скопировано решение ЛР 3, мигрировано на TypeScript, установлены io-ts и fp-ts, реализованы кодеки и decodeOrThrow
- Файлы: package.json (обновлены зависимости: io-ts, fp-ts, typescript, vue-tsc), tsconfig.json, tsconfig.node.json, vite.config.ts, src/env.d.ts
- Файлы сервисов: src/services/baseApiService.ts, src/services/prizesService.ts, src/services/laureatsService.ts (перенесены на TypeScript, типизированы)
- Файлы кодеков: src/codecs/decodeOrThrow.ts (функция decodeOrThrow на fp-ts для обработки Either), src/codecs/prizesCodec.ts (кодек PrizeCodec, PrizesResponseCodec, decodePrizesResponse), src/codecs/laureatsCodec.ts (кодек LaureateCodec, LaureatesResponseCodec, decodeLaureatesResponse)
- Решения: decodeOrThrow вызывается в классах-сервисах (prizesService, laureatsService) после получения данных от API; типы строго определены через io-ts кодеки; при несоответствии кодеку выбрасывается исключение с детальным описанием ошибок
- Проверка: npm install выполнен успешно, npx tsc --noEmit (проверка типов) выполнен успешно, npm run build выполнен успешно
- Результат: механизм строгой типизации данных из API реализован, проект ЛР 4 мигрирован на TypeScript, ЛР 1-3 остаются на JavaScript
- Дальше: проверка решения (/check-lab WebDev 4 solution)

## 2026-10-23 — ЛР 4: исправления по скептику
- Сделано: исправлены HIGH и MED находки скептика по решению пользователя
- HIGH: добавлено поле founded в LaureateCodec (t.union с date и null)
- MED: добавлены ссылки на источники в кодеках и сервисах (документация io-ts, fp-ts, Nobel Prize API, axios)
- MED: as any оставлен в decodePrizesResponse и decodeLaureatesResponse по решению пользователя
- MED: main.js и router/index.js оставлены на JavaScript по решению пользователя (не связаны с типизацией API)
- LOW: команда проверки запуском изменена на npm run type-check вместо npx tsc --noEmit
- Проверка: npm run type-check выполнен успешно, npm run build выполнен успешно
- Дальше: повторная проверка решения (/check-lab WebDev 4 solution)

## 2026-10-23 — ЛР 4: проверка скептиком (solution)
- Сделано: запущен скептик для повторной проверки решения ЛР 4 после исправлений
- Вердиект: сдавать
- HIGH: нет
- MED: нет
- LOW: tsconfig.json не включает .js файлы в проверку типов — допустимо по решению пользователя
- Результат: все требования Карты ЛР 4 выполнены, механизм строгой типизации реализован, сборка и проверка типов проходят успешно
- Обновлено: проверка ЛР 4 (solution) в progress.md, статус ЛР 4 — готова
- Дальше: коммит решения

## 2026-10-23 — ЛР 4: перереализация на JavaScript
- Сделано: удалено решение на TypeScript, создано новое решение на JavaScript с io-ts для runtime-валидации
- Файлы: package.json (зависимости: io-ts, fp-ts без typescript), src/codecs/decodeOrThrow.js, src/codecs/prizesCodec.js, src/codecs/laureatsCodec.js (на JavaScript)
- Файлы сервисов: src/services/baseApiService.js, src/services/prizesService.js, src/services/laureatsService.js (используют decodeOrThrow для декодирования)
- Решения пользователя: вариант на JavaScript (без TypeScript), io-ts используется для runtime-валидации данных
- Проверка: npm install выполнен успешно, npm run build выполнен успешно
- Результат: механизм строгой типизации данных из API реализован на JavaScript через io-ts
- Дальше: проверка решения (/check-lab WebDev 4 solution)

## 2026-10-23 — ЛР 4: проверка скептиком (solution, JS версия)
- Сделано: запущен скептик для проверки решения ЛР 4 на JavaScript
- Вердиект: сдавать
- HIGH: нет
- MED: нет
- LOW: HelloWorld.vue не используется — косметика, не критично
- Проверка запуском: npm install выполнен успешно, npm run build выполнен успешно
- Результат: все требования Карты ЛР 4 выполнены, механизм строгой типизации реализован на JavaScript через io-ts
- Обновлено: проверка ЛР 4 (solution) в progress.md, статус ЛР 4 — готова
- Дальше: коммит решения

## 2026-10-23 — ЛР 5: карта
- Сделано: «Карта ЛР 5» в progress.md по task.md и materials/INDEX.md
- Источники: task.md (строки 29-31), materials/INDEX.md (ЛР 5, строки 46-49)
- Требования: кеширование данных API, работа без интернета, PWA, service worker, отображение данных офлайн, обновление при восстановлении подключения
- Вне курса: PWA, service worker, manifest.json, кеширование — в материалах нет, документация MDN Web Docs
- Обновлено: статус ЛР 5 в progress.md — в работе, строка WebDev в README.md
- Дальше: /check-lab WebDev 5 plan

## 2026-10-23 — ЛР 5: проверка скептиком (plan)
- Сделано: запущен скептик для проверки карты ЛР 5
- Вердиект: доработать
- HIGH: отсутствует требование manifest.json, отсутствует требование регистрации service worker
- MED: не уточнено, что кешируется и стратегия, не указано, как обновлять кеш
- LOW: команда проверки не проверяет PWA-функциональность
- Решения пользователя: стратегия API — Network First, кешировать только данные API, обновлять кеш автоматически при следующем запросе
- Обновлено: Карта ЛР 5 (добавлены требования manifest.json, регистрация service worker, уточнены стратегия и обновление кеша, улучшена проверка запуском), проверка ЛР 5 (plan) — вердикт «начинать»
- Дальше: создание папки solution/lab5, копирование решения ЛР 4, добавление PWA и service worker

## 2026-10-23 — ЛР 5: реализация
- Сделано: создана папка solution/lab5, скопировано решение ЛР 4, добавлен PWA и service worker
- Файлы: package.json (имя проекта lab5), index.html (добавлен <link rel='manifest'>), public/sw.js (service worker с Network First для API), public/manifest.json (PWA manifest с name, short_name, icons, start_url, display)
- Изменено: src/main.js (регистрация service worker через navigator.serviceWorker.register с проверкой поддержки API)
- Решения: стратегия кеширования API — Network First (сначала сеть, при ошибке кеш); кешируются только данные API, статические ресурсы не кешируются; кеш обновляется автоматически при следующем запросе после появления сети
- Проверка: npm install выполнен успешно, npm run build выполнен успешно, sw.js и manifest.json скопированы в dist
- Результат: PWA реализован, service worker зарегистрирован, кеширование API настроено
- Дальше: проверка решения (/check-lab WebDev 5 solution)

## 2026-10-23 — ЛР 4: удаление комментариев
- Сделано: удалены все комментарии из файлов ЛР 4 (codecs, services, vite.config.js)
- Файлы: src/codecs/decodeOrThrow.js, src/codecs/prizesCodec.js, src/codecs/laureatsCodec.js, src/services/baseApiService.js, src/services/prizesService.js, src/services/laureatsService.js, vite.config.js
- Результат: код без комментариев, ошибка сборки исправлена (удалены дублирующиеся строки class и export)
- Проверка: npm run build выполнен успешно
- Дальше: проверка в браузере

## 2026-10-23 — ЛР 4: исправление валидации io-ts
- Сделано: исправлены кодеки под реальную структуру API v1
- Изменено: category — t.type({ en: t.string }) вместо t.literal с сокращениями; gender — t.string вместо t.literal
- Изменено: PrizesView.vue — обновлены категории на полные названия (Physics, Chemistry и т.д.); обращение к prize.category.en
- Изменено: prizesService.getPrizesByCategory — сравнение с prize.category.en
- Изменено: laureatsService.getLaureatesByCategory — сравнение с prize.category.en
- Результат: валидация данных из API должна проходить без ошибок
- Дальше: проверка в браузере

## 2026-10-23 — ЛР 4: переписывание кодеков под реальную структуру API
- Сделано: переписаны кодеки под реальную структуру Nobel Prize API v1
- Проблема: кодеки были написаны под документацию, но API возвращает другую структуру
- Изменено: prizesCodec — PrizeCodec (year, category, laureates с id, firstname, surname, motivation, share)
- Изменено: laureatsCodec — LaureateCodec (id, firstname, surname, born, died, gender, prizes с year, category, share, motivation)
- Изменено: PrizesView.vue — обновлены заголовки таблицы, маппинг данных (year, category, laureates.length)
- Изменено: LaureatsView.vue — обновлены заголовки таблицы, маппинг данных (firstname + surname, born, prizes.length)
- Изменено: prizesService — обновлена фильтрация по category (строка)
- Изменено: laureatsService — обновлена фильтрация по имени и категории
- Проверка: npm run build выполнен успешно
- Дальше: проверка в браузере

## 2026-10-23 12:26 — ЛР 4: исправление валидации (API v1 структура)
- Сделано: исправлены кодеки и компоненты под реальную структуру Nobel Prize API v1
- Проблема: кодеки были написаны под структуру API v2, но приложение использует API v1
- Источник: https://api.nobelprize.org/v1/prize.json и https://api.nobelprize.org/v1/laureate.json — проверен формат ответа
- Изменено: prizesCodec.js — PrizeCodec (year, category с полными названиями chemistry/physics/literature/peace/medicine/economics, overallMotivation, laureates с id, firstname, surname, motivation, share)
- Изменено: laureatsCodec.js — LaureateCodec (id, firstname, surname, born, died, bornCountry, bornCountryCode, bornCity, diedCountry, diedCountryCode, diedCity, gender, prizes с year, category, share, motivation, affiliations)
- Изменено: PrizesView.vue — categories на полные названия (physics, chemistry, medicine, literature, peace, economics), маппинг на prize.year вместо awardYear, prizeAmountAdjusted заменён на 'N/A'
- Изменено: LaureatsView.vue — маппинг на firstname + surname вместо knownName/orgName, born вместо birth.date, prizes вместо nobelPrizes
- Изменено: prizesService.js — getPrizesByYear использует prize.year вместо awardYear
- Изменено: laureatsService.js — getLaureateByName использует firstname + surname, getLaureatesByCategory использует prizes вместо nobelPrizes
- Проверка: npm run build выполнен успешно
- Результат: кодеки соответствуют реальной структуре API v1, валидация должна проходить без ошибок
- Дальше: проверка в браузере

## 2026-10-24 12:27 — ЛР 4: исправление ошибок валидации io-ts
- Сделано: исправлены кодеки для обработки вариативности данных Nobel Prize API v1
- Проблема: API возвращает undefined для отсутствующих полей, пустые массивы в affiliations, gender="org" для организаций
- Изменено: prizesCodec.js — добавлены t.undefined во все union-поля (overallMotivation, firstname, surname, motivation, share); laureates может быть t.undefined

## 2026-11-07 09:17 — ЛР 5: проверка скептиком (solution)
- Сделано: запущен скептик для проверки решения ЛР 5
- Вердиект: доработать
- HIGH: иконки PWA не соответствуют требованиям (SVG вместо PNG 192px/512px), service worker и manifest не будут скопированы в dist (vite.config.js не настроен), сборка не выполнена (папка dist/ отсутствует)
- MED: HTTPS не настроен, README.md не обновлён
- LOW: 3 находки (README.md шаблон, .gitignore, нет инструкции по проверке PWA)
- Вопросы к пользователю: PNG или SVG для иконок, какой плагин для копирования файлов, как проверять офлайн-режим
- Обновлено: проверка ЛР 5 (solution) в progress.md, статус ЛР 5 — в работе, текущий фокус, следующий шаг, открытые вопросы
- Дальше: исправление HIGH находок
- Изменено: laureatsCodec.js — добавлены t.undefined во все union-поля; affiliations заменён на t.unknown (структура слишком вариативна); gender добавлен literal('org')
- Изменено: baseApiService.js — тайм-аут увеличен с 10000 до 30000 ms (API Nobel Prize отвечает медленно)
- Изменено: удалены комментарии из decodeOrThrow.js, prizesCodec.js, laureatsCodec.js, baseApiService.js, prizesService.js, laureatsService.js, vite.config.js
- Проверка: npm run build выполнен успешно; в браузере данные загружаются без ошибок валидации
- Результат: io-ts валидация работает с реальными данными API v1
- Дальше: коммит, изменение дизайна

## 2026-10-24 12:35 — ЛР 4: обновление дизайна
- Сделано: обновлён визуальный стиль приложения
- Изменено: PrizesView.vue — градиентный header/footer (фиолетовый), белый nav с hover-эффектами, карточки фильтров с тенями, градиентные кнопки пагинации
- Изменено: LaureatsView.vue — тот же стиль, что и PrizesView
- Изменено: TableComponent.vue — градиентный заголовок таблицы, hover-эффекты на строках, закруглённые углы, тени
- Решения: современный дизайн с градиентами, анимациями, тремя, шрифт Segoe UI
- Дальше: коммит дизайна

## 2026-10-24 12:40 — ЛР 4: упрощение дизайна
- Сделано: убраны градиенты, тени, закруглённые углы; заменён цветовой стиль
- Изменено: PrizesView.vue — серый header/footer (#f8f9fa), синий акцент (#007bff), обычные границы вместо теней
- Изменено: LaureatsView.vue — тот же стиль, что и PrizesView
- Изменено: TableComponent.vue — серый заголовок (#f8f9fa), обычные границы, без теней и закруглений
- Решения: минималистичный дизайн без градиентов и теней
- Дальше: коммит

## 2026-10-24 12:45 — ЛР 4: исправление колонки таблицы
- Сделано: заменена колонка "Стоимость гранта" на "Число лауреатов"
- Проблема: API Nobel Prize v1 не содержит данных о сумме гранта (prizeAmount отсутствует)
- Изменено: PrizesView.vue — заголовок таблицы "Стоимость гранта" → "Число лауреатов"
- Изменено: PrizesView.vue — маппинг данных: 'N/A' → prize.laureates.length
- Результат: таблица показывает актуальные данные из API
- Дальше: коммит

## 2026-10-24 13:26 — ЛР 4: удаление dark mode
- Сделано: удалена тёмная тема из style.css
- Изменено: style.css — удалён блок @media (prefers-color-scheme: dark) с переменными для тёмной темы
- Результат: приложение работает только в светлой теме
- Дальше: коммит

## 2026-10-24 13:26 — ЛР 4: изменение цвета кнопки
- Сделано: изменён цвет фона кнопки предыдущей страницы пагинации
- Изменено: PrizesView.vue — background-color кнопки изменён с #fff на #c2c2c2
- Результат: кнопка визуально отличается от активной кнопки
- Дальше: коммит

## 2026-11-20 10:12 � �� 5: ����������� PWA � �������
- �������: �������� �� 5 �� �������� PWA ����� ��������� ��������
- ��������: `solution/lab5/public/icon-192.png`, `icon-512.png` � PNG-������ ��� manifest
- ��������: `solution/lab5/public/manifest.json` � ������ PNG 192/512 ������ SVG
- ��������: ������, �������, views, baseApiService ����������� �� ������� �� 4 (API v1: year/category/firstname/�); ������ � lab5 ���������� ���� v2 (awardYear/knownName) ��� baseURL v1 � decode �����
- ��������: `solution/lab5/public/sw.js` � Network First ��� API � same-origin shell; skipWaiting/clients.claim; ��� ������ response.ok; fallback 503 / index.html ��� navigate; CACHE_NAME nobel-prize-v2
- ��������: `solution/lab5/src/main.js` � online > location.reload() ��� ���������� ������
- ��������: `solution/lab5/README.md` � �������� PWA � �������� ������ ����� npm run preview
- ��������: ����� �������������� vite-plugin-static-copy (����� �� public/ Vite �������� � dist ���)
- �������: ���������� shell + API (��� shell hard reload offline ����������); PNG ����������� ��� installability; �������� �� localhost ��� HTTPS
- ��������: npm ci && npm run build � OK; dist �������� sw.js, manifest.json, icon-*.png; preview: ������� ������ (69 ���.) � ��������� (103 ���.) �����������; SW active
- ������: �������� ��������� (solution)

## 2026-11-20 10:12 � �� 5: �������� ��������� (solution)
- �������: ��������� �������� ������� �� 5 ����� �����������
- ��������: �������
- HIGH: ��� (������� ������, dist/public, ������ v1, ������-reload � �������)
- MED: ����� ����� ������� API� ������������ sw.js (shell) � ���������� � �����; ������ ����� ��� reload ����� ���� �� controlled � ����� �� ������
- LOW: 2 (HelloWorld.vue; ���������� ����)
- ���������: ������ �� 5 > ������; ������� �����; ��������� ��� = �����; ������ README
- ������: ����� �� 5

## 2026-12-06 15:32 — Учёт: подтверждение сдачи студентом
- Сделано: статусы в progress.md по факту сдачи (студент).
- Результат: ЛР 1–5 → сдана (все).
- Дальше: по «Следующий шаг» в progress.md.

## 2026-12-13 12:18 — Синхронизация с EduCab (контактная работа)

- Сделано: сверка ленты заданий EduCab ФИТ-242 со снимком в `_educab_sync/`; актуализированы progress/task/INDEX/панель README где были расхождения.
- Результат: см. корневой `log.md` и `_educab_sync/SUMMARY.md`.
- Дальше: по «Следующий шаг» в progress.md предмета.

## 2026-12-13 12:18 — WebDev: методика из EduCab

- Сделано: скачана `materials/Методика_рейтингового_контроля_2026.pdf` (+ notes); INDEX/progress — баллы 5×20, ссылка на рейтинг.
- Результат: закрыт открытый вопрос «методика неизвестна».
- Дальше: курс ЛР закрыт; следить за таблицей рейтинга.
