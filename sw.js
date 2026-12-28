/* V5: instala primeiro o essencial, de forma atômica. As artes ficam em cache próprio, preenchido sob demanda.
   Nunca guarda registros pessoais nem requisições externas. */
const PREFIX='foco-tdah-shell-';
const CACHE=PREFIX+'10.4-uma-cidade';
/* o número sobe sozinho em docs/selar_manifesto.py quando um desenho que já existia muda */
const ART_CACHE='foco-tdah-artes-v18';
/* desenhos que mudaram desde então: só eles são baixados de novo */
const RENOVA=["assets/animum/capa/amazonas.webp", "assets/animum/capa/bonde.webp", "assets/animum/capa/elevador.webp", "assets/animum/capa/gasometro.webp", "assets/animum/capa/lanterna.webp", "assets/animum/capa/masp.webp", "assets/animum/capa/pampulha.webp", "assets/animum/capa/quintana.webp", "assets/animum/capa/veropeso.webp", "assets/animum/capas-brasil.js", "assets/animum/medalhao.js", "assets/animum/paginas.js", "assets/atlas-obra/medal-93-r.webp", "assets/atlas-obra/mini/medal-93-r.webp"];
/* soma em bytes dos arquivos essenciais; calculada por docs/selar_manifesto.py */
const PESO=1975203;
const ART=/^assets\/(fonts\/ibm-plex-sans-latin-wght-italic\.woff2|(animum|atlas-[a-z0-9-]+|medals|especializacoes|identidades|som|ui\/topogra[\w-]*)[\/.]?[\w./@-]*\.(webp|svg|png|mp3|js))$/;
const SCOPE=self.registration.scope;
const SHELL=["index.html", "assets/css/animum-base.css", "assets/css/animum.css", "assets/js/animum-marca.js", "assets/js/animum-ponte.js", "assets/js/animum-frases.js", "assets/js/animum-som.js", "assets/js/animum-retrato.js","assets/js/animum-janelas.js","assets/js/animum-vida.js", "assets/js/animum-player.js", "assets/js/animum-orgaos.js", "assets/js/intentio-temas.js", "assets/js/animum-rumo.js", "assets/js/animum-jornada.js", "assets/js/animum-avisos.js", "assets/js/animum-civitas.js", "assets/js/animum-pecas.js", "assets/js/animum-canteiro.js", "assets/js/animum-cenas.js", "assets/js/animum-capas.js", "assets/js/animum-fachada.js", "assets/js/animum-cidade.js", "assets/brand/animum.ico", "assets/brand/intentio-app-32.png", "assets/brand/intentio-app-192.png", "assets/brand/intentio-aviso.png", "assets/js/animum.js", "assets/fonts/ibm-plex-sans-latin-wght-normal.woff2", "manifest.webmanifest", "assets/css/app.css", "assets/css/interface.css", "assets/css/pwa.css", "assets/js/app.js", "assets/js/interface.js", "assets/js/pwa.js", "assets/js/daily.js", "assets/js/environment.js", "assets/js/rewards.js", "assets/js/adaptive.js", "assets/js/exchange.js", "assets/css/exchange.css", "assets/css/design-system/nanquim-tokens.css", "assets/css/design-system/nanquim-typography.css", "assets/css/design-system/nanquim-materials.css", "assets/css/visual.css", "assets/js/spotify.js", "assets/css/spotify.css", "assets/js/journey.js", "assets/css/journey.css", "assets/js/usability.js", "assets/css/usability.css", "assets/js/editorial.js", "assets/css/editorial.css", "assets/js/rfc.js", "assets/css/rfc.css", "assets/js/final-editorial.js", "assets/css/final-editorial.css", "assets/js/consolidation.js", "assets/css/consolidation.css", "assets/css/adaptive.css", "assets/css/rewards.css", "assets/css/update.css", "assets/css/environment.css", "assets/css/daily.css", "assets/brand/logo.svg", "assets/fonts/archivo-latin-wght-normal.woff2", "assets/fonts/ibm-plex-mono-latin-400-normal.woff2", "assets/fonts/anton-latin-400-normal.woff2", "assets/fonts/ibm-plex-mono-latin-500-normal.woff2", "assets/js/cloud.js", "assets/css/cloud.css", "assets/js/atlas-catalog.js", "assets/js/atlas-engine.js", "assets/js/atlas-ui.js", "assets/css/atlas.css", "assets/css/lab.css", "assets/css/refinamento-r2.css", "assets/js/preparation-state.js", "assets/js/preparation-engine.js", "assets/js/preparation-ui.js", "assets/css/experience-r05.css", "assets/css/progress-organized.css", "assets/css/evolucao-profissional.css", "assets/js/intelligence-r05.js", "assets/js/experience-r05.js", "assets/js/progress-organized.js", "assets/css/design-system/foco-contextual.css", "assets/js/foco-v5.js", "assets/css/foco-v5.css"].map(p=>new URL(p,SCOPE).href);
const INDEX=SHELL[0];
self.addEventListener('install',event=>{
 event.waitUntil((async()=>{const c=await caches.open(CACHE);try{let feito=0,ultimo=0;const fila=SHELL.slice();
  const conta=async(fim=false)=>{const agora=Date.now();if(!fim&&agora-ultimo<90)return;ultimo=agora;for(const w of await self.clients.matchAll({type:'window',includeUncontrolled:true}))if(w.url.startsWith(SCOPE))w.postMessage({type:'FOCO_DOWNLOAD',feito,total:Math.max(PESO,feito),fim})};
  const baixa=async()=>{for(let url;url=fila.shift();){const r=await fetch(new Request(url,{cache:'reload'}));if(!r.ok)throw Error(url+' '+r.status);const b=await r.clone().arrayBuffer();await c.put(url,r);feito+=b.byteLength;await conta()}};
  await Promise.all(Array.from({length:6},baixa));await conta(true);
 }catch(e){await caches.delete(CACHE);throw e}})());
 // No skipWaiting: running sessions and open tabs retain the old shell until closed.
});
self.addEventListener('activate',event=>{
 event.waitUntil((async()=>{await Promise.all((await caches.keys()).filter(k=>(k.startsWith(PREFIX)&&k!==CACHE)||(k.startsWith('foco-tdah-artes-')&&k!==ART_CACHE)).map(k=>caches.delete(k)));if(RENOVA.length){const c=await caches.open(ART_CACHE);await Promise.all(RENOVA.map(p=>c.delete(SCOPE+p)))}await self.clients.claim()})());
});
// Explicit activation: every other FOCO window must agree (no session, nothing being typed). Never touches other Pages paths.
const concorda=c=>new Promise(ok=>{const ch=new MessageChannel(),t=setTimeout(()=>ok(false),3000);ch.port1.onmessage=e=>{clearTimeout(t);ok(e.data?.ok===true)};c.postMessage({type:'FOCO_PODE_TROCAR'},[ch.port2])});
self.addEventListener('message',event=>{
 if(event.data?.type!=='FOCO_APPLY_UPDATE'||!event.ports[0])return;
 const port=event.ports[0];
 event.waitUntil((async()=>{
  try{
   const windows=(await self.clients.matchAll({type:'window',includeUncontrolled:true})).filter(c=>c.url.startsWith(SCOPE));
   const outras=windows.filter(c=>c.id!==event.source?.id);
   if(outras.length===windows.length||!(await Promise.all(outras.map(concorda))).every(Boolean)){port.postMessage({ok:false,reason:'Feche as outras janelas do Intentio antes de atualizar.'});return}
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
 const path=u.href.slice(SCOPE.length);
 if(ART.test(path)&&!u.search){event.respondWith((async()=>{
  const c=await caches.open(ART_CACHE),hit=await c.match(u.href);if(hit)return hit;
  try{const res=await fetch(r.url,{cache:'no-cache'});if(res.ok&&res.status===200&&res.type==='basic'){const copy=res.clone();event.waitUntil(c.put(u.href,copy).catch(()=>{}))}return res}
  catch(e){const full=u.href.match(/^(.*\/atlas-(?:v5|obra)\/)([\w-]+\.webp)$/),mini=full&&await c.match(full[1]+'mini/'+full[2]);if(mini)return mini;throw e}
 })());return}
 if(!SHELL.includes(u.href))return;
 event.respondWith((async()=>{const c=await caches.open(CACHE);return (await c.match(r))||fetch(r)})());
});

/* toque na notificação: volta ao app aberto ou abre o Foco */
self.addEventListener("notificationclick", e => {
  e.notification.close();
  const alvo = e.notification.data?.url || self.registration.scope;
  e.waitUntil(clients.matchAll({ type: "window", includeUncontrolled: true }).then(l => {
    const j = l.find(c => c.url.startsWith(self.registration.scope));
    return j ? j.focus() : clients.openWindow(alvo);
  }));
});
/* avisos com o app fechado: a nuvem manda, o aparelho mostra */
self.addEventListener("push", e => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch { d = { titulo: e.data?.text() }; }
  const titulo = d.titulo || "Intentio";
  e.waitUntil(self.registration.showNotification(titulo, {
    body: d.corpo || "", tag: d.tag || "intentio", renotify: true,
    icon: "assets/brand/intentio-aviso.png", badge: "assets/brand/intentio-selo.png",
    vibrate: [180, 90, 180], data: { url: self.registration.scope }
  }));
});
