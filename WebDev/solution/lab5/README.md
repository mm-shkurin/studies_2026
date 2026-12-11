# ЛР 5 — Кеширование (PWA)

SPA на Vue 3 + Vite: таблицы нобелевских премий и лауреатов (API v1 + io-ts), плюс PWA с service worker.

## Запуск

```bash
npm ci
npm run dev
```

Сборка и предпросмотр (нужен для проверки service worker — он не работает по `file://`):

```bash
npm run build
npm run preview
```

Открыть URL из `preview` (обычно `http://localhost:4173`). На localhost service worker допускается без HTTPS.

## PWA

- `public/manifest.json` — манифест (name, short_name, icons 192/512 PNG, start_url, display)
- `public/sw.js` — service worker: Network First для API (`api.nobelprize.org/v1`) и для same-origin (HTML/JS/CSS)
- Регистрация в `src/main.js` через `navigator.serviceWorker.register('/sw.js')`
- При событии `online` страница перезагружается и подтягивает свежие данные
- Файлы из `public/` Vite копирует в корень `dist/` при сборке

## Проверка офлайн

1. `npm run build && npm run preview`
2. DevTools → Application → Service Workers — статус «activated» (при необходимости обновить страницу дважды)
3. Открыть премии и лауреатов, дождаться загрузки данных (заполнятся кеш API и shell)
4. DevTools → Network → Offline
5. Обновить страницу — приложение открывается из кеша, таблицы с закешированными данными
6. Снять Offline — страница перезагрузится (`online`) и обновит данные из сети

Дополнительно: Lighthouse → Progressive Web App.
