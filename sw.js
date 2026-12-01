// Geometric phase · the home page's service worker: keeps the home page itself available offline.
// © Computational Classnotes · CC BY-NC-SA 4.0
// It answers only for the home page's own files; the Lab has its own service worker, and nothing from the Wolfram kernel is cached.
const BUILD = '2026.12.01-2057';
const CACHE = 'gp-home-' + BUILD;
const SHELL = ['./', 'index.html', 'manifest.webmanifest', 'lab/icons/icon-192.png', 'lab/icons/icon-512.png', 'lab/icons/icon-maskable-512.png', 'lab/icons/apple-touch-icon.png', 'lab/icons/favicon-64.png', 'lab/icons/icon.svg'];
const ROOT = new URL('./', self.location).pathname, OWN = new Set(SHELL.map(u => new URL(u, self.location).pathname));
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL.map(u => new Request(u, { cache: 'reload' }))))); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith('gp-home-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== self.location.origin || !OWN.has(url.pathname)) return;   /* only the home page's own files */
  if (e.request.cache === 'no-store' || e.request.cache === 'reload') return;
  if (e.request.mode === 'navigate') { e.respondWith(fetch(e.request).catch(() => caches.match('index.html'))); return; }
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(hit => hit || fetch(e.request)));
});
