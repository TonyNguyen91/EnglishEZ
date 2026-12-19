// Lưu app vào bộ nhớ đệm để chạy offline sau lần mở đầu tiên.
// Mỗi khi cập nhật EnglishEZ.html, tăng số phiên bản dưới đây (và APP_VERSION trong EnglishEZ.html) để iPad tải bản mới.
const CACHE = 'mochi-v57';
const VOICE = 'mochi-voice';   // giọng đọc thu sẵn: giữ lại qua các lần cập nhật app
const FILES = ['./voice/keys.json', './', './index.html', './EnglishEZ.html', './manifest.webmanifest', './icon-192.png', './icon-512.png', './assets/backgrounds/forest.jpg', './assets/backgrounds/coast.jpg', './assets/backgrounds/dunes.jpg', './assets/fonts/baloo-2-latin-700-normal.woff2', './assets/fonts/baloo-2-latin-800-normal.woff2', './assets/fonts/baloo-2-vietnamese-700-normal.woff2', './assets/fonts/baloo-2-vietnamese-800-normal.woff2', './assets/fonts/quicksand-latin-500-normal.woff2', './assets/fonts/quicksand-latin-700-normal.woff2', './assets/fonts/quicksand-latin-ext-500-normal.woff2', './assets/fonts/quicksand-latin-ext-700-normal.woff2', './assets/fonts/quicksand-vietnamese-500-normal.woff2', './assets/fonts/quicksand-vietnamese-700-normal.woff2'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, {cache:'reload'})))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== CACHE && k !== VOICE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  // Tra từ trên mạng (từ điển, dịch) đi thẳng ra mạng, không qua bộ nhớ đệm của app.
  if(e.request.method !== 'GET' || u.origin !== self.location.origin || u.pathname.startsWith('/.netlify/')) return;
  // Danh sách giọng đọc: lấy bản mới trên mạng (có thêm câu mới), mất mạng thì dùng bản đã lưu.
  if(u.pathname.endsWith('/voice/keys.json')){
    e.respondWith(fetch(e.request, {cache: 'no-store'}).then(r => {
      if(r.ok){ const c2 = r.clone(); caches.open(CACHE).then(c => c.put('./voice/keys.json', c2)); }
      return r;
    }).catch(() => caches.match('./voice/keys.json')));
    return;
  }
  // File giọng đọc: lấy từ bộ nhớ đệm, chưa có thì tải và lưu lại để lần sau nghe không cần mạng.
  if(/\/voice\/[a-z0-9]+\.mp3$/.test(u.pathname)){
    e.respondWith(caches.open(VOICE).then(c => c.match(u.pathname.replace(/^.*\/voice\//, 'voice/')).then(hit => hit || fetch(e.request).then(r => {
      if(r.ok && r.status === 200) c.put(u.pathname.replace(/^.*\/voice\//, 'voice/'), r.clone());
      return r;
    }))));
    return;
  }
  e.respondWith(caches.match(e.request, {ignoreSearch: true}).then(hit => hit || fetch(e.request)));
});
