const CACHE = "academy-shell-v3";
const SHELL = [
  "./",
  "./index.html",
  "./courses.html",
  "./pathways.html",
  "./studio.html",
  "./learning.html",
  "./manifest.json",
  "./src/style.css",
  "./src/calm.css",
  "./src/site.css",
  "./src/ui/chrome.js",
  "./src/home.css",
  "./src/ui/ui.css",
  "./src/atlas/tokens.css",
  "./src/atlas/atlas.css",
  "./src/learn/learn.css",
  "./src/app.js",
  "./src/balance.js",
  "./src/rooms.js",
  "./src/stage.js",
  "./src/ui/page.js",
  "./src/ui/widgets.js",
  "./src/ui/course-index.js",
  "./src/learn/home.js",
  "./src/learn/explain.js",
  "./src/learn/record.js",
  "./src/learn/room-guide.js",
  "./src/learn/diagnostic.js",
  "./src/learn/path.js",
  "./src/learn/engine.js",
  "./src/learn/map.js",
  "./vendor/fonts/geist.woff2",
  "./vendor/three/three.module.js",
  "./vendor/three/addons/controls/OrbitControls.js",
  "./courses/01-engineering-foundations/index.html",
  "./courses/02-python-engineering/index.html",
  "./courses/03-calculus-differential-equations/index.html",
  "./courses/04-linear-algebra-numerical-methods/index.html",
  "./courses/05-statics-structural-mechanics/index.html",
  "./courses/06-computational-geometry/index.html",
  "./courses/07-finite-element-methods/index.html",
  "./courses/08-structural-simulation/index.html",
  "./courses/09-structural-dynamics/index.html",
  "./courses/10-shell-mechanics/index.html",
  "./courses/11-computational-materials/index.html",
  "./courses/12-engineering-optimisation/index.html",
  "./courses/13-sustainable-engineering/index.html",
  "./courses/14-research-software-reproducibility/index.html",
  "./courses/15-scientific-research-publication/index.html",
  "./courses/16-research-specialisations/index.html",
];

self.addEventListener("install", (event) => {
  event.waitUntil(caches.open(CACHE).then((cache) => cache.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (event) => {
  event.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((key) => key !== CACHE).map((key) => caches.delete(key)))).then(() => self.clients.claim()));
});

self.addEventListener("fetch", (event) => {
  const url = new URL(event.request.url);
  if (event.request.method !== "GET" || url.origin !== self.location.origin) return;
  event.respondWith(fetch(event.request).then((response) => {
    if (response.ok) {
      const copy = response.clone();
      caches.open(CACHE).then((cache) => cache.put(event.request, copy));
    }
    return response;
  }).catch(() => caches.match(event.request)));
});
