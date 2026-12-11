const CACHE='rwcard-v10';
const ASSETS=['./','index.html','manifest.webmanifest','icon.svg','icon-180.png','icon-192.png','icon-512.png','vendor/zxing/zxing.min.js','vendor/tesseract/tesseract.min.js','vendor/tesseract/worker.min.js'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>Promise.all(ASSETS.map(a=>c.add(new Request(a,{cache:'reload'})).catch(()=>{})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
// Always try the network first (asking the server whether the file changed, instead of using the
// browser's 10-minute copy), and fall back to the saved copy when there is no signal.
self.addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET')return;
  const same=new URL(q.url).origin===location.origin,big=/\/vendor\//.test(q.url);
  e.respondWith(fetch(same&&!big?new Request(q,{cache:'no-cache'}):q).then(r=>{if(r.ok||r.type==='opaque'){const cp=r.clone();caches.open(CACHE).then(c=>c.put(q,cp))}return r}).catch(()=>caches.match(q,{ignoreSearch:true}).then(m=>m||(q.mode==='navigate'?caches.match('index.html'):undefined)).then(m=>m||Response.error())))});
