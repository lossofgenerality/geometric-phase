// Geometric Phase Lab · service worker: keeps the Lab itself available offline.
// © Computational Classnotes · CC BY-NC-SA 4.0
// Only the Lab's own files are cached. Calls to the Wolfram kernel are never cached or replayed.
const BUILD = '2026.12.01-1931';
const CACHE = 'gp-lab-' + BUILD;
const SHELL = ['./', 'index.html', 'manifest.webmanifest', 'vendor/three.min.js', 'vendor/OrbitControls.js',
  'icons/icon.svg', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/icon-maskable-512.png', 'icons/apple-touch-icon.png', 'icons/favicon-64.png', 'brand/ccn-brand-stacked.png', 'brand/ccn-brand-stacked-on-dark.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL.map(u => new Request(u, { cache: 'reload' }))))); });
self.addEventListener('message', e => { if (e.data === 'skipWaiting') self.skipWaiting(); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith('gp-lab-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== self.location.origin || !url.pathname.startsWith(new URL('./', self.location).pathname)) return;
  if (e.request.cache === 'no-store' || e.request.cache === 'reload') return;   /* the Update button's checks always go to the network */
  if (e.request.mode === 'navigate') { e.respondWith(fetch(e.request).catch(() => caches.match('index.html'))); return; }
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(hit => hit || fetch(e.request).then(res => {
    if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); }
    return res;
  })));
});
