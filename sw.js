/* V3.0 ATLAS: atomic shell cache; never caches personal records or external requests. */
const PREFIX='foco-tdah-shell-';
const CACHE=PREFIX+'3.0-atlas';
const SCOPE=self.registration.scope;
const FINAL_ART_FILES=[];
const SHELL=["index.html","manifest.webmanifest","assets/css/app.css","assets/css/interface.css","assets/css/pwa.css","assets/js/app.js","assets/js/interface.js","assets/js/pwa.js","assets/js/daily.js","assets/js/environment.js","assets/js/rewards.js","assets/js/adaptive.js","assets/js/exchange.js","assets/css/exchange.css","assets/css/design-system/nanquim-tokens.css","assets/css/design-system/nanquim-typography.css","assets/css/design-system/nanquim-materials.css","assets/css/visual.css","assets/js/spotify.js","assets/css/spotify.css","assets/js/journey.js","assets/css/journey.css","assets/js/usability.js","assets/css/usability.css","assets/js/editorial.js","assets/css/editorial.css","assets/js/rfc.js","assets/css/rfc.css","assets/js/final-editorial.js","assets/css/final-editorial.css","assets/js/consolidation.js","assets/css/consolidation.css","assets/css/adaptive.css","assets/css/rewards.css","assets/css/update.css","assets/css/environment.css","assets/css/daily.css","assets/brand/logo.svg","assets/brand/pwa-icon-192.png","assets/brand/pwa-icon-512.png","assets/brand/pwa-maskable-512.png","assets/brand/apple-touch-icon.png","assets/fonts/archivo-latin-wght-normal.woff2","assets/fonts/ibm-plex-mono-latin-400-normal.woff2","assets/ui/topographic-lines-v15-48-1.svg","assets/medals/tempo.png","assets/medals/sessoes.png","assets/medals/dias.png","assets/medals/assuntos.png","assets/medals/revisoes.png","assets/fonts/anton-latin-400-normal.woff2","assets/fonts/ibm-plex-mono-latin-500-normal.woff2","assets/js/cloud.js","assets/css/cloud.css","assets/identidades/origem.webp","assets/identidades/explorador.webp","assets/identidades/cartografo.webp","assets/identidades/navegador.webp","assets/identidades/estrategista.webp","assets/identidades/horizonte.webp","assets/especializacoes/constancia.webp","assets/especializacoes/memoria-ativa.webp","assets/especializacoes/multidisciplinar.webp","assets/especializacoes/recomeco.webp","assets/especializacoes/foco-profundo.webp","assets/especializacoes/equilibrio.webp","assets/js/atlas-catalog.js","assets/js/atlas-engine.js","assets/js/atlas-ui.js","assets/css/atlas.css","assets/atlas-medals/01.svg","assets/atlas-medals/02.svg","assets/atlas-medals/03.svg","assets/atlas-medals/04.svg","assets/atlas-medals/05.svg","assets/atlas-medals/06.svg","assets/atlas-medals/07.svg","assets/atlas-medals/08.svg","assets/atlas-medals/09.svg","assets/atlas-medals/10.svg","assets/atlas-medals/11.svg","assets/atlas-medals/12.svg","assets/atlas-medals/13.svg","assets/atlas-medals/14.svg","assets/atlas-medals/15.svg","assets/atlas-medals/16.svg","assets/atlas-medals/17.svg","assets/atlas-medals/18.svg","assets/atlas-medals/19.svg","assets/atlas-medals/20.svg","assets/atlas-medals/21.svg","assets/atlas-medals/22.svg","assets/atlas-medals/23.svg","assets/atlas-medals/24.svg"].concat(FINAL_ART_FILES).map(p=>new URL(p,SCOPE).href);
const INDEX=SHELL[0];
self.addEventListener('install',event=>{
 event.waitUntil((async()=>{const c=await caches.open(CACHE);try{await c.addAll(SHELL.map(url=>new Request(url,{cache:'reload'})));}catch(e){await caches.delete(CACHE);throw e}})());
 // No skipWaiting: running sessions and open tabs retain the old shell until closed.
});
self.addEventListener('activate',event=>{
 event.waitUntil((async()=>{await Promise.all((await caches.keys()).filter(k=>k.startsWith(PREFIX)&&k!==CACHE).map(k=>caches.delete(k)));await self.clients.claim()})());
});
// Explicit activation only for the sole FOCO window. Never touches other Pages paths.
self.addEventListener('message',event=>{
 if(event.data?.type!=='FOCO_APPLY_UPDATE'||!event.ports[0])return;
 const port=event.ports[0];
 event.waitUntil((async()=>{
  try{
   const windows=(await self.clients.matchAll({type:'window',includeUncontrolled:true})).filter(c=>c.url.startsWith(SCOPE));
   if(windows.length!==1||windows[0].id!==event.source?.id){port.postMessage({ok:false,reason:'Feche as outras janelas do FOCO antes de atualizar.'});return}
   port.postMessage({ok:true});await self.skipWaiting();
  }catch{port.postMessage({ok:false,reason:'Não foi possível ativar a nova versão.'})}
 })());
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
