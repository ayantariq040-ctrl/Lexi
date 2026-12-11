const V='lexi-admin-v4',SHELL=['./','./admin-index.html','./admin-icon-192.png','./admin-icon-512.png','./admin-manifest.json'],CDN=/^https:\/\/cdnjs\.cloudflare\.com\/ajax\/libs\/pdf\.js\//;
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>Promise.all(SHELL.map(u=>c.add(u).catch(()=>{})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
const put=(r,x)=>{try{const c=x.clone();caches.open(V).then(ca=>ca.put(r,c))}catch(e){}};
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
 if(u.origin!==location.origin){if(CDN.test(r.url)){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(x=>{if(x&&(x.ok||x.type==='opaque'))put(r,x);return x})))}return}
 if(r.mode==='navigate'||/\.html$/.test(u.pathname)){const cached=()=>caches.match(r,{ignoreSearch:true}).then(m=>m||caches.match('./admin-index.html')||caches.match('./'));
  e.respondWith(Promise.race([fetch(r).then(x=>{if(x&&x.ok)put(r,x);return x}),new Promise((_,no)=>setTimeout(no,4500))]).catch(()=>cached().then(m=>m||fetch(r))));return}
 e.respondWith(caches.match(r).then(m=>{const f=fetch(r).then(x=>{if(x&&x.ok)put(r,x);return x}).catch(()=>m);return m||f}))});
