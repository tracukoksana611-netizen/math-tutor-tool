/* Math Tutor Service Worker */
const CACHE_VERSION = 'v325';
const BASE = '/math-tutor-tool/';
const STATIC_CACHE  = `mt-static-${CACHE_VERSION}`;
const PAGES_CACHE   = `mt-pages-${CACHE_VERSION}`;
const ASSETS_CACHE  = `mt-assets-${CACHE_VERSION}`;

const STATIC_ASSETS = [
  BASE,
  BASE + 'offline.html',
  BASE + 'manifest.json',
  BASE + 'assets/index-v325-layout.js',
  BASE + 'assets/index-v324-layout.css',
  BASE + 'assets/lesson-v325.js',
  BASE + 'assets/lesson-v325.css',
];

/* ──────────────────────────────────────────── install */
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(STATIC_CACHE).then((cache) =>
      cache.addAll(STATIC_ASSETS.map(path => new Request(path, { cache: "reload" })))
    ).then(() => self.skipWaiting())
  );
});

/* ──────────────────────────────────────────── activate */
self.addEventListener('activate', (event) => {
  const VALID = [STATIC_CACHE, PAGES_CACHE, ASSETS_CACHE];
  event.waitUntil(
    caches.keys()
      .then((keys) =>
        Promise.all(keys.filter((k) => /^mt-(static|pages|assets)-/.test(k) && !VALID.includes(k)).map((k) => caches.delete(k)))
      )
      .then(() => self.clients.claim())
  );
});

/* ──────────────────────────────────────────── helpers */
function isApiRequest(url) {
  return url.pathname.startsWith('/api/') ||
         url.pathname.startsWith('/auth/') ||
         url.pathname.startsWith(BASE + 'api/') ||
         url.pathname.startsWith(BASE + 'auth/') ||
         !url.pathname.startsWith(BASE) ||
         url.origin !== self.location.origin;
}

function isStaticAsset(url) {
  return /\.(js|css|woff2?|ttf|otf|eot|svg|png|jpg|jpeg|gif|ico|webp)(\?.*)?$/.test(url.pathname);
}

function isNavigationRequest(request) {
  return request.mode === 'navigate';
}

/* ──────────────────────────────────────────── fetch */
self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  const url = new URL(event.request.url);

  // Never cache API / auth / cross-origin requests
  if (isApiRequest(url)) return;

  // Static assets → Cache First
  if (isStaticAsset(url)) {
    event.respondWith(
      caches.open(ASSETS_CACHE).then(async (cache) => {
        const cached = await cache.match(event.request) || await (await caches.open(STATIC_CACHE)).match(event.request);
        if (cached) return cached;
        const response = await fetch(event.request);
        if (response.ok) {
          try { await cache.put(event.request, response.clone()); } catch (_) { /* cache failure must not block network */ }
        }
        return response;
      })
    );
    return;
  }

  // Navigation → Network First, cache success, fallback to offline
  if (isNavigationRequest(event.request)) {
    event.respondWith(
      fetch(event.request, { cache: "no-cache" })
        .then(async (response) => {
          if (response.ok) {
            try {
              const copy = response.clone();
              const cache = await caches.open(PAGES_CACHE);
              await cache.put(event.request, copy);
            } catch (_) { /* cache failure must not block network */ }
          }
          return response;
        })
        .catch(async () => {
          const pages = await caches.open(PAGES_CACHE);
          const shell = await caches.open(STATIC_CACHE);
          const cached = await pages.match(event.request) || await shell.match(event.request);
          const path = new URL(event.request.url).pathname;
          // Standalone HTML lessons must not silently become the SPA home page.
          const route = path.slice(BASE.length).replace(/\/$/, '');
          const isPublicRoute = ['', 'index.html', 'algebra', 'geometry', 'past-nmt'].includes(route) || /^topics\/\d+$/.test(route);
          const index = isPublicRoute ? await shell.match(BASE) : null;
          return cached || index || (await shell.match(BASE + 'offline.html')) || Response.error();
        })
    );
    return;
  }

  // Everything else → Network First, fallback to cache
  event.respondWith(
    fetch(event.request)
      .then(async (response) => {
        if (response.ok) {
          try {
            const copy = response.clone();
            const cache = await caches.open(PAGES_CACHE);
            await cache.put(event.request, copy);
          } catch (_) { /* cache failure must not block network */ }
        }
        return response;
      })
      .catch(async () => (await (await caches.open(PAGES_CACHE)).match(event.request)) || (await (await caches.open(STATIC_CACHE)).match(event.request)) || Response.error())
  );
});

/* ──────────────────────────────────────────── messages */
self.addEventListener('message', (event) => {
  if (event.data?.type === 'SKIP_WAITING') {
    self.skipWaiting();
  }
});
