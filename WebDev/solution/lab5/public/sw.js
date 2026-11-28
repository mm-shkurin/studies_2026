

const CACHE_NAME = 'nobel-prize-v2'
const API_URL = 'https://api.nobelprize.org/v1'

self.addEventListener('install', (event) => {
  self.skipWaiting()
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) =>
      cache.addAll(['/', '/index.html', '/manifest.json', '/icon-192.png', '/icon-512.png'])
    )
  )
})

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((cacheNames) =>
      Promise.all(
        cacheNames
          .filter((name) => name !== CACHE_NAME)
          .map((name) => caches.delete(name))
      )
    ).then(() => self.clients.claim())
  )
})

async function networkFirst(request, { fallbackToIndex = false } = {}) {
  try {
    const response = await fetch(request)
    if (response && response.ok) {
      const cache = await caches.open(CACHE_NAME)
      cache.put(request, response.clone())
    }
    return response
  } catch {
    const cached = await caches.match(request)
    if (cached) return cached
    if (fallbackToIndex) {
      return caches.match('/index.html')
    }
    return new Response('Offline and not cached', {
      status: 503,
      statusText: 'Service Unavailable'
    })
  }
}

self.addEventListener('fetch', (event) => {
  const url = new URL(event.request.url)

  if (event.request.url.startsWith(API_URL)) {
    event.respondWith(networkFirst(event.request))
    return
  }

  if (url.origin === self.location.origin) {
    const isNavigate = event.request.mode === 'navigate'
    event.respondWith(networkFirst(event.request, { fallbackToIndex: isNavigate }))
  }
})
