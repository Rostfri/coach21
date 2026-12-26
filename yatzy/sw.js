// Yatzy Mentor: fungerar utan nät. Allt hämtas från nätet när det går och sparas för offline.
const C='yatzymentor-v14',F=['./','index.html','i18n.js','manifest.json','yatzy_ev.bin.gz','yatzy_us_ev.bin.gz','yatzy_de_ev.bin.gz','icon-192.png','icon-512.png','apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('yatzymentor-')&&x!==C).map(x=>caches.delete(x)))));self.clients.claim()});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;const u=new URL(e.request.url);
  // Strategitabellerna ändras aldrig: ta dem från cachen först.
  if(u.pathname.endsWith('_ev.bin.gz')){e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request).then(n=>{const c=n.clone();caches.open(C).then(x=>x.put(e.request,c));return n})));return}
  if(u.origin!==location.origin)return;
  e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(C).then(x=>x.put(e.request,c));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});
