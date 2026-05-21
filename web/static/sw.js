/* ============================================================
   Coach Skills — Service Worker
   Cache strategy:
   - App shell (cache-first): CSS, manifest, icons
   - Pages/partials (network-first with cache fallback)
   - API endpoints: never intercepted
   ============================================================ */

const CACHE_NAME = 'coach-skills-v1';
const SHELL_URLS = [
  '/static/style.css',
  '/static/manifest.json',
  '/static/icon-192.png',
  '/static/icon-512.png',
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => cache.addAll(SHELL_URLS))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(
        keys.filter(k => k !== CACHE_NAME).map(k => caches.delete(k))
      ))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const url = new URL(event.request.url);

  // Never intercept API or SSE calls
  if (url.pathname.startsWith('/api/')) return;

  // Cache-first for static assets
  if (url.pathname.startsWith('/static/')) {
    event.respondWith(
      caches.match(event.request)
        .then(cached => cached || fetch(event.request)
          .then(response => {
            const clone = response.clone();
            caches.open(CACHE_NAME).then(c => c.put(event.request, clone));
            return response;
          })
        )
    );
    return;
  }

  // Network-first for pages/partials
  event.respondWith(
    fetch(event.request)
      .then(response => {
        if (response.ok) {
          const clone = response.clone();
          caches.open(CACHE_NAME).then(c => c.put(event.request, clone));
        }
        return response;
      })
      .catch(() => caches.match(event.request)
        .then(cached => cached || new Response(
          '<html><body style="background:#0f172a;color:#f1f5f9;font-family:sans-serif;display:flex;align-items:center;justify-content:center;height:100vh;text-align:center"><div><p style="font-size:2rem">📡</p><p>Hors ligne</p><p style="color:#94a3b8;font-size:.875rem">Lancez le serveur et synchronisez</p></div></body></html>',
          { headers: { 'Content-Type': 'text/html' } }
        ))
      )
  );
});
