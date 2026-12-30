/* MEUS MAPAS FOCO V2.0: progressive PWA and private local backups.
   Domain state and the V1.5 storage key stay unchanged. */
(()=>{
'use strict';
const DB='focotdah-backups-v2', STORE='snapshots', MAX=20*1024*1024, KEEP=7;
let connection=null, pending=Promise.resolve(), registration=null, promptEvent=null;
const RELEASE='15.3';let checking=false,applying=false,updateText='',applyTimeout=null;
let backupState='Nenhuma cópia verificada ainda.', installState='Verificando disponibilidade…', cacheState='Verificando cache offline…', persistState='Verificando armazenamento…';
const standalone=()=>matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
const valid=raw=>{try{return typeof raw==='string'&&raw.length<=MAX&&validateBackup(JSON.parse(raw))}catch{return false}};
function openDB(){
 if(!('indexedDB' in window))return Promise.reject(Error('IndexedDB indisponível'));
 if(!connection)connection=new Promise((resolve,reject)=>{const req=indexedDB.open(DB,1);
 req.onupgradeneeded=()=>req.result.createObjectStore(STORE,{keyPath:'id'});
 req.onsuccess=()=>{req.result.onversionchange=()=>{req.result.close();connection=null};resolve(req.result)};
 req.onerror=()=>reject(req.error);req.onblocked=()=>reject(Error('Banco bloqueado por outra aba'));
 }).catch(e=>{connection=null;throw e});
 return connection;
}
async function transaction(mode,work){
 const database=await openDB();return new Promise((resolve,reject)=>{
 const tx=database.transaction(STORE,mode), store=tx.objectStore(STORE);
 let result;tx.oncomplete=()=>resolve(result);tx.onerror=()=>reject(tx.error);tx.onabort=()=>reject(tx.error||Error('Transação cancelada'));
 try{work(store,v=>result=v)}catch(e){tx.abort();reject(e)}
 });
}
function queue(work){const task=pending.then(work);pending=task.catch(()=>{});return task}
function snapshot(raw){
 if(!valid(raw))return Promise.reject(Error('Dados inválidos ou acima de 20 MB'));
 const day=today(), now=Date.now();
 return transaction('readwrite',(s)=>{const req=s.getAllKeys();req.onsuccess=()=>{
 const keys=req.result, first=day+':inicio', latest=day+':recente';
 if(!keys.includes(first))s.put({id:first,day,created:now,raw});
 s.put({id:latest,day,created:now,raw});
 const dateOf=k=>String(k).split(':')[0];
 const dates=[...new Set([...keys.map(dateOf),day])].sort().reverse().slice(0,KEEP);
 for(const k of keys)if(!dates.includes(dateOf(k)))s.delete(k);
 }});
}
function list(){return transaction('readonly',(s,done)=>{const r=s.getAll();r.onsuccess=()=>done(r.result.sort((a,b)=>b.created-a.created||b.id.localeCompare(a.id)))})}
function read(id){return transaction('readonly',(s,done)=>{const r=s.get(id);r.onsuccess=()=>done(r.result)})}
function status(){const el=document.getElementById('pwaOnline');if(el)el.textContent=navigator.onLine?'Conexão disponível':'Offline · dados permanecem locais';
 const c=document.getElementById('pwaCache');if(c)c.textContent=cacheState;
 const p=document.getElementById('pwaPersist');if(p)p.textContent=persistState;
 const b=document.getElementById('pwaBackup');if(b)b.textContent=backupState;
 const i=document.getElementById('pwaInstallStatus');if(i)i.textContent=standalone()?'Aplicativo em janela independente.':installState;
 const button=document.getElementById('pwaInstall');if(button)button.hidden=standalone()||!promptEvent;
 updateControls();
}
async function refreshList(){
 const select=document.getElementById('pwaCopies');if(!select)return;
 const chosen=select.value;try{await pending;const rows=await list();if(!select.isConnected)return;
 select.replaceChildren(new Option('Selecione uma cópia',''));
 for(const r of rows)if(valid(r.raw)){const label=new Date(r.created).toLocaleString('pt-BR')+' · '+(r.id.endsWith(':restore')?'antes da restauração':r.id.endsWith(':transfer')?'antes da transferência':r.id.endsWith(':inicio')?'início do dia':'mais recente');select.add(new Option(label,r.id))}
 if([...select.options].some(o=>o.value===chosen))select.value=chosen;
 }catch{backupState='Cópias indisponíveis. Use a exportação JSON.';status()}
}
function capture(){
 let raw;try{raw=localStorage.getItem(KEY)}catch{return}
 if(!storageOK||!valid(raw))return;
 queue(()=>snapshot(raw)).then(()=>{backupState='Cópia automática local atualizada.';status();if(page==='settings')refreshList()}).catch(()=>{backupState='Falha na cópia automática. Exporte o JSON.';status()});
}
const originalSave=save;
save=function(){originalSave();capture()};
async function eraseBackups(){
 try{await queue(()=>transaction('readwrite',s=>s.clear()));backupState='Cópias automáticas apagadas.';status();refreshList()}
 catch{backupState='Não foi possível apagar as cópias. Limpe os dados do site no navegador.';toast(backupState);status()}
}
window.focoPwa={eraseBackups,estado:()=>estadoAtualizacao(),ouvir(f){ouvinte=f},procurar:()=>requestUpdate(true,false),aplicar:()=>requestUpdate(true,true),copias:()=>copiasValidas(),usarCopia:(id,a)=>usarCopia(id,a),get instalado(){return standalone()},get instalavel(){return !standalone()&&!!promptEvent},async instalar(){if(!promptEvent)return false;const e=promptEvent;promptEvent=null;await e.prompt();installState=(await e.userChoice).outcome==='accepted'?'Instalação solicitada.':'Instalação dispensada.';status();return true},async beforeTransfer(raw){
 if(!valid(raw))throw Error('Dados atuais inválidos; exporte um JSON antes de continuar.');
 const day=today();await queue(()=>transaction('readwrite',s=>{s.put({id:day+':transfer',day,created:Date.now(),raw})}));
 backupState='Cópia anterior à transferência criada.';status();
}};
async function checkPersist(request=false){
 try{if(!navigator.storage?.persisted){persistState='O navegador não oferece proteção contra remoção automática.'}
 else {const granted=request&&navigator.storage.persist?await navigator.storage.persist():await navigator.storage.persisted();persistState=granted?'Persistência concedida pelo navegador.':'Persistência não concedida; mantenha backups JSON externos.'}}catch{persistState='Não foi possível verificar a persistência.'}status()
}
function updateControls(){
 avisa();const ready=!!registration?.waiting, label=applying?'Aplicando atualização…':checking?'Verificando…':ready?'Nova versão pronta':updateText||'Você está na V'+RELEASE;
 for(const b of document.querySelectorAll('[data-pwa=update]')){b.disabled=checking||applying;b.dataset.ready=String(ready);b.setAttribute('aria-label','Atualizar app — '+label);const sub=b.querySelector('[data-update-status]');if(sub){sub.textContent=label;b.title=label;}else if(b.closest('#pwaPanel'))b.textContent=ready?'Aplicar atualização':'Verificar atualização';}
}
/* estado da atualização para a interface: fase, bytes baixados e tempo restante */
let baixa=null,ouvinte=null,recado='';
const avisa=()=>{try{ouvinte?.()}catch{}};
const estadoAtualizacao=()=>({versao:RELEASE,fase:applying?'aplicando':baixa?'baixando':checking?'verificando':registration?.waiting?'pronta':'parada',recado,...(baixa||{})});
navigator.serviceWorker?.addEventListener('message',e=>{const d=e.data;if(d?.type!=='FOCO_DOWNLOAD'||!registration?.active)return;if(d.fim){baixa=null;avisa();return}baixa={feito:d.feito,total:d.total,inicio:baixa?.inicio||Date.now()};const s=(Date.now()-baixa.inicio)/1000,p=d.feito/d.total;baixa.parte=Math.min(1,p);baixa.resta=p>.04&&s>.4?Math.max(1,Math.ceil(s*(1-p)/p)):null;avisa()});
const procuraQuieta=()=>{if(navigator.onLine&&registration&&!registration.waiting&&!registration.installing&&document.visibilityState==='visible')registration.update().catch(()=>{})};
setInterval(procuraQuieta,36e5);document.addEventListener('visibilitychange',procuraQuieta);
async function copiasValidas(){await pending;return (await list()).filter(r=>valid(r.raw)).map(r=>({id:r.id,quando:r.created,tipo:r.id.endsWith(':restore')?'antes de restaurar':r.id.endsWith(':transfer')?'antes de transferir':r.id.endsWith(':inicio')?'início do dia':'mais recente'}))}
async function usarCopia(id,acao){const row=await read(id);if(!row||!valid(row.raw))throw Error('Cópia inválida ou indisponível.');if(acao==='baixar'){download('INTENTIO_COPIA_'+row.day+'.json',row.raw,'application/json');return}await trocaPelaCopia(row)}
async function trocaPelaCopia(row){
 if(db.timer)throw Error('Encerre a sessão antes de restaurar uma cópia.');
 const current=JSON.stringify(db),stored=localStorage.getItem(KEY);if(!storageOK||!valid(current))throw Error('Exporte os dados atuais antes de restaurar.');
 const day=today();await queue(()=>transaction('readwrite',s=>{s.put({id:day+':restore',day,created:Date.now(),raw:current})}));
 if(db.timer||JSON.stringify(db)!==current||localStorage.getItem(KEY)!==stored)throw Error('Os dados mudaram durante a restauração. Confira novamente.');
 const next={...fresh(),...JSON.parse(row.raw),timer:null};if(!validateBackup(next))throw Error('Cópia incompatível.');
 afReplaceLocal(next,stored);focusCourse=focusTopic=focusTask=focusCycle='';courseFilter=weekCourse='all';save();go('home');
}
function watch(r){
 registration=r;
 function inspect(){cacheState=r.waiting?'Atualização pronta. Encerre o cronômetro antes de aplicar pelo botão Atualizar app.':r.active?'Cache offline instalado.':'Preparando cache offline…';status()}
 r.addEventListener('updatefound',()=>{const w=r.installing;if(w)w.addEventListener('statechange',()=>{baixa=null;if(w.state==='redundant'&&r.active&&!r.waiting&&!applying)recado='A versão nova não terminou de baixar. Nada mudou aqui; o app tenta de novo na próxima abertura.';avisa();if(w.state==='redundant'&&!r.active){cacheState='Falha na instalação offline. Verifique a rede e tente novamente.';status()}else inspect()});inspect()});
 navigator.serviceWorker.addEventListener('controllerchange',()=>{inspect();if(applying||acompanha){clearTimeout(applyTimeout);acompanha=false;if(!db.timer){try{sessionStorage.removeItem('intentio.abriu')}catch{}location.reload();return}applying=false;document.body.inert=false;status()}});inspect();
}
async function setup(){
 if(!('serviceWorker' in navigator)||!window.isSecureContext){cacheState='Offline PWA exige HTTPS ou localhost.';status();return}
 try{watch(await navigator.serviceWorker.register('./sw.js',{scope:'./',updateViaCache:'none'}));await navigator.serviceWorker.ready;if(!registration.waiting){cacheState='Cache offline instalado.';status()}}catch{cacheState='Não foi possível preparar o cache offline.';status()}
}
function timerExists(){
 try{return !!db.timer||!!JSON.parse(localStorage.getItem(KEY)||'null')?.timer}catch{return true}
}
async function waitForInstall(worker){
 if(!worker||['installed','activated','redundant'].includes(worker.state))return;
 await new Promise(resolve=>{const done=()=>{if(['installed','activated','redundant'].includes(worker.state)){clearTimeout(timer);worker.removeEventListener('statechange',done);resolve()}};const timer=setTimeout(()=>{worker.removeEventListener('statechange',done);resolve()},180000);worker.addEventListener('statechange',done);done()})
}
/* Antes de trocar de versão, o que está na memória precisa estar gravado. Os dados que vêm da nuvem voltam com os
   campos em outra ordem: isso não é mudança e não impede nada. Mudança de verdade é gravada aqui, e se outra janela
   gravou primeiro, save() guarda a versão desta janela nas cópias de recuperação antes de adotar a do aparelho. */
const mesmos=(a,b)=>afSessionSignature(a)===afSessionSignature(b);
const comoAbre=raw=>{const p=JSON.parse(raw);return{...fresh(),...p,settings:{...fresh().settings,...p.settings}}};
function garanteGravado(){
 if(!storageOK||!valid(JSON.stringify(db)))throw Error('Não foi possível validar os dados. Baixe uma cópia em Ajustes antes de atualizar.');
 const igual=()=>{const s=localStorage.getItem(KEY);return s===null?mesmos(db,fresh()):valid(s)&&mesmos(comoAbre(s),{...db,settings:{...fresh().settings,...db.settings}})};
 if(!igual())save();
 if(!storageOK||!igual())throw Error('Não foi possível gravar os dados neste aparelho. Baixe uma cópia em Ajustes antes de atualizar.');
}
/* outra janela pediu a troca: esta concorda se não há sessão nem texto sendo escrito, e recarrega junto */
let acompanha=false;
navigator.serviceWorker?.addEventListener('message',e=>{if(e.data?.type!=='FOCO_PODE_TROCAR'||!e.ports[0])return;let ok=false;try{const a=document.activeElement;if(!timerExists()&&!checking&&!applying&&!document.querySelector('dialog[open]')&&!a?.matches?.('textarea,input:not([type=checkbox],[type=radio],[type=range])')){garanteGravado();ok=true;acompanha=true;setTimeout(()=>acompanha=false,20000)}}catch{}e.ports[0].postMessage({ok})});
async function requestUpdate(direto=false,aplicar=true){
 const toast=t=>{recado=t;if(!direto)globalThis.toast(t);avisa()};recado='';
 if(checking||applying)return;
 if(!navigator.onLine){updateText='Sem conexão · V'+RELEASE;status();toast('Sem conexão. Você pode continuar estudando offline.');return}
 if(!navigator.serviceWorker||!window.isSecureContext){toast('Atualização PWA exige HTTPS ou localhost.');return}
 checking=true;updateText='';status();
 try{
  if(!registration){registration=await navigator.serviceWorker.getRegistration('./');if(!registration)throw Error('Cache ainda não instalado. Tente novamente após o carregamento.')}
  if(!registration.waiting){await registration.update();await waitForInstall(registration.installing)}
  if(!registration.waiting){updateText=registration.installing?'Baixando nova versão…':'Você está na V'+RELEASE;toast(registration.installing?'Download em andamento. Confira novamente.':'Nenhuma atualização disponível nesta verificação.');return}
  if(!aplicar){toast('Nova versão pronta para aplicar.');return}
  if(timerExists()){toast('Atualização pronta. Encerre ou descarte a sessão antes de aplicar.');return}
  if(!direto&&!confirm('Aplicar a nova versão agora? Uma cópia local será criada antes da atualização.'))return;
  // Freeze this document during the handoff. Refuse any active timer; other windows must agree first.
  applying=true;document.body.inert=true;status();
  garanteGravado();const raw=JSON.stringify(db),stored=localStorage.getItem(KEY);
  await queue(()=>snapshot(raw));
  if(localStorage.getItem(KEY)!==stored)throw Error('Os dados mudaram durante a atualização. Toque em Atualizar de novo.');
  if(timerExists())throw Error('Uma sessão está aberta. Encerre antes de atualizar.');
  const worker=registration.waiting;if(!worker)throw Error('A atualização mudou de estado. Feche e reabra o app.');
  const reply=await new Promise((resolve,reject)=>{const channel=new MessageChannel();const timer=setTimeout(()=>{channel.port1.close();reject(Error('Sem resposta da nova versão. Toque em Atualizar de novo.'))},8000);channel.port1.onmessage=e=>{clearTimeout(timer);channel.port1.close();resolve(e.data)};worker.postMessage({type:'FOCO_APPLY_UPDATE'},[channel.port2])});
  if(!reply?.ok)throw Error(reply?.reason||'Feche as outras janelas do Intentio e tente de novo.');
  applyTimeout=setTimeout(()=>{if(!registration?.waiting&&!timerExists()){location.reload();return}applying=false;document.body.inert=false;status();toast('Atualização preparada. Feche e reabra o app se necessário.')},15000);
 }catch(e){applying=false;document.body.inert=false;toast('Atualização não aplicada: '+e.message)}
 finally{checking=false;status()}
}
window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();promptEvent=e;installState='Instalação disponível neste navegador.';status()});
window.addEventListener('appinstalled',()=>{promptEvent=null;installState='Instalação concluída.';status()});
window.addEventListener('online',status);window.addEventListener('offline',status);
function addPanel(){
 const root=document.getElementById('content');if(!root||page!=='settings')return;
 root.insertAdjacentHTML('beforeend','<section class="card pwa-panel" id="pwaPanel" aria-labelledby="pwaTitle"><h2 id="pwaTitle">Aplicativo e proteção dos dados</h2><p class="muted" id="pwaOnline"></p><p class="pwa-state" id="pwaInstallStatus"></p><div class="pwa-actions"><button type="button" id="pwaInstall" class="primary" data-pwa="install" hidden>Instalar aplicativo</button><button type="button" data-pwa="update">Verificar atualização</button></div><details><summary>Como instalar no meu dispositivo</summary><p>Windows: Chrome ou Edge, ícone de instalação na barra de endereço ou menu do navegador.</p><p>iPhone e iPad: Safari, Compartilhar → Adicionar à Tela de Início. Android: Chrome, menu → Instalar aplicativo ou Adicionar à tela inicial.</p><p>Abra uma vez com internet para baixar o cache. O navegador decide se a instalação está disponível.</p></details><p class="pwa-state" id="pwaCache"></p><div class="divider"></div><h3>Armazenamento</h3><p id="pwaPersist" class="pwa-state"></p><button type="button" data-pwa="persist">Solicitar proteção contra remoção</button><p class="muted">Dados e cópias ficam neste navegador/perfil, não no GitHub. A transferência V2.5 protege o arquivo por senha; os registros armazenados neste navegador não são criptografados pelo FOCO. Quando a nuvem estiver ativada em Conta e nuvem, os dados são sincronizados após o encerramento da sessão; alterações offline aguardam reconexão. A sessão aberta fica neste dispositivo: encerre e sincronize antes de trocar de aparelho. Não inicie sessões simultâneas em dispositivos desconectados. Se houver versões diferentes, compare-as antes de escolher; não há fusão automática. Limpar dados do site pode apagar registros ainda não enviados.</p><div class="divider"></div><h3>Cópias automáticas locais</h3><p id="pwaBackup" class="pwa-state" role="status"></p><p class="muted">Mantém início e última alteração de até sete datas com registros. Exporte JSON regularmente para uma pasta externa.</p><div class="pwa-actions"><button type="button" data-pwa="snapshot">Criar cópia agora</button><button type="button" data-pwa="refresh">Atualizar lista</button></div><label for="pwaCopies">Cópia para recuperação</label><select id="pwaCopies"><option value="">Selecione uma cópia</option></select><div class="pwa-actions"><button type="button" data-pwa="export">Exportar cópia selecionada</button><button type="button" data-pwa="restore">Restaurar cópia selecionada</button><button type="button" class="danger" data-pwa="erase">Apagar cópias automáticas</button></div></section>');
 status();refreshList();
}
const originalRender=render;render=function(){originalRender();addPanel()};
document.addEventListener('click',async e=>{
 const b=e.target.closest('[data-pwa]');if(!b)return;const action=b.dataset.pwa;
 b.disabled=true;try{
 if(action==='install'){if(promptEvent){const event=promptEvent;promptEvent=null;await event.prompt();const choice=await event.userChoice;installState=choice.outcome==='accepted'?'Instalação solicitada.':'Instalação dispensada.'}status()}
 else if(action==='persist')await checkPersist(true);
 else if(action==='update')await requestUpdate()
 else if(action==='snapshot'){if(!storageOK||!valid(JSON.stringify(db)))throw Error('Dados não disponíveis para cópia');save();await pending;await refreshList()}
 else if(action==='refresh')await refreshList();
 else if(action==='erase'){if(confirm('Apagar as cópias automáticas? Os registros atuais serão mantidos.'))await eraseBackups()}
 else if(action==='export'||action==='restore'){
 const id=document.getElementById('pwaCopies')?.value;if(!id)throw Error('Selecione uma cópia.');
 const row=await read(id);if(!row||!valid(row.raw))throw Error('Cópia inválida ou indisponível.');
 if(action==='export'){download('MEUS_MAPAS_FOCO_COPIA_'+row.day+'.json',row.raw,'application/json');toast('Cópia exportada.')}
 else {if(db.timer)throw Error('Encerre a sessão antes de restaurar uma cópia.');if(!confirm('Substituir os registros atuais pela cópia selecionada? Exporte os dados atuais primeiro.'))return;
 const current=JSON.stringify(db),stored=localStorage.getItem(KEY);if(!storageOK||!valid(current))throw Error('Exporte os dados atuais antes de restaurar.');
 const day=today();await queue(()=>transaction('readwrite',s=>s.put({id:day+':restore',day,created:Date.now(),raw:current})));
 if(db.timer||JSON.stringify(db)!==current||localStorage.getItem(KEY)!==stored)throw Error('Os dados mudaram durante a restauração. Confira novamente.');
 const next={...fresh(),...JSON.parse(row.raw),timer:null};if(!validateBackup(next))throw Error('Cópia incompatível.');
 // Write first, so a quota failure does not replace the in-memory records.
 afReplaceLocal(next,stored);focusCourse=focusTopic=focusTask=focusCycle='';courseFilter=weekCourse='all';save();go('home');toast('Cópia restaurada. Sessão antiga não retomada.')}
 }
 }catch(err){toast('Não concluído: '+err.message);status()}finally{b.disabled=false;if(action==='update')updateControls()}
});
for(const el of document.querySelectorAll('.app-update-icon'))el.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a9 9 0 1 1-2.64-6.36"/><path d="M21 3v6h-6"/></svg>';
capture();checkPersist();setup();if(page==='settings')addPanel();status();
})();
