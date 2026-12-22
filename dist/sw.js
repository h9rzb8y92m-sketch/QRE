// Con internet chiede sempre al sito se c'è una versione nuova (no-cache); senza, usa l'ultima salvata.
// I progressi su GitHub non passano mai da qui: si leggono sempre dal vivo.
const C='qre',mine=q=>new URL(q.url).origin===location.origin;
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'])))});
self.addEventListener('activate',e=>e.waitUntil(Promise.all([self.clients.claim(),caches.open(C).then(c=>c.keys().then(k=>Promise.all(k.filter(q=>!mine(q)).map(q=>c.delete(q)))))])));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||!mine(e.request))return;e.respondWith(fetch(e.request.url,{cache:'no-cache'}).then(r=>{if(r.ok){const k=r.clone();e.waitUntil(caches.open(C).then(c=>c.put(e.request,k)))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('./'))))});
