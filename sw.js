/* V2.3: atomic shell cache; never caches personal records or external requests. */
const PREFIX='foco-tdah-shell-';
const CACHE=PREFIX+'2.3.0';
const SCOPE=self.registration.scope;
const SHELL=["index.html","manifest.webmanifest","assets/css/app.css","assets/css/interface.css","assets/css/pwa.css","assets/js/app.js","assets/js/interface.js","assets/js/pwa.js","assets/js/daily.js","assets/js/environment.js","assets/js/rewards.js","assets/css/rewards.css","assets/css/environment.css","assets/css/daily.css","assets/brand/logo.svg","assets/brand/pwa-icon-192.png","assets/brand/pwa-icon-512.png","assets/brand/pwa-maskable-512.png","assets/brand/apple-touch-icon.png","assets/fonts/archivo-latin-wght-normal.woff2","assets/fonts/ibm-plex-mono-latin-400-normal.woff2","assets/ui/topographic-lines-v15-48-1.svg"].map(p=>new URL(p,SCOPE).href);
const INDEX=SHELL[0];
self.addEventListener('install',event=>{
 event.waitUntil((async()=>{const c=await caches.open(CACHE);try{await c.addAll(SHELL.map(url=>new Request(url,{cache:'reload'})));}catch(e){await caches.delete(CACHE);throw e}})());
 // No skipWaiting: running sessions and open tabs retain the old shell until closed.
});
self.addEventListener('activate',event=>{
 event.waitUntil((async()=>{await Promise.all((await caches.keys()).filter(k=>k.startsWith(PREFIX)&&k!==CACHE).map(k=>caches.delete(k)));await self.clients.claim()})());
});
self.addEventListener('fetch',event=>{
 const r=event.request,u=new URL(r.url);
 if(r.method!=='GET'||u.origin!==new URL(SCOPE).origin||!u.href.startsWith(SCOPE))return;
 if(r.mode==='navigate'){
  event.respondWith((async()=>{const c=await caches.open(CACHE);return (await c.match(INDEX))||fetch(r)})());return;
 }
 if(!SHELL.includes(u.href))return;
 event.respondWith((async()=>{const c=await caches.open(CACHE);return (await c.match(r))||fetch(r)})());
});
