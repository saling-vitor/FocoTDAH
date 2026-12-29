/* Intentio — os dois modos: Concurso (index.html) e Vida (vida.html).
   Uma conta só, dois mundos. Tudo o que o Vida grava neste aparelho leva o prefixo "vida:"; o Concurso segue com as chaves de sempre.
   A única coisa que os dois leem no mesmo lugar é o login da conta. Este arquivo vem antes de todos os outros. */
'use strict';
(()=>{const M=window.__MODO=document.documentElement.dataset.modo==='vida'?'vida':'concurso',PRE='vida:',NOME={concurso:'Concurso',vida:'Vida'},PAG={concurso:'index.html',vida:'vida.html'};
/* o login (e só ele), a escolha do modo e o convite de instalar valem para os dois */
const COMUM=new Set(['meus-mapas-foco.cloud.auth.v1','intentio.modo','intentio.troca','animum.instalar','animum.versao']),P=Storage.prototype,cru={get:P.getItem,set:P.setItem,del:P.removeItem};
const k_=k=>COMUM.has(String(k))||String(k).startsWith(PRE)?k:PRE+k;
if(M==='vida'){P.getItem=function(k){return cru.get.call(this,k_(k))};P.setItem=function(k,v){return cru.set.call(this,k_(k),v)};P.removeItem=function(k){return cru.del.call(this,k_(k))};
 /* os bancos de cópias e a trava da sessão também são separados */
 if(window.IDBFactory){const abre=IDBFactory.prototype.open;IDBFactory.prototype.open=function(n,...a){return abre.call(this,PRE+n,...a)}}
 if(window.LockManager){const pede=LockManager.prototype.request;LockManager.prototype.request=function(n,...a){return pede.call(this,PRE+n,...a)}}
 /* aviso de outra aba: o que é do Concurso não chega aqui, e o que é do Vida chega com o nome que o app conhece */
 addEventListener('storage',e=>{if(e.__v||e.key===null||COMUM.has(e.key))return;e.stopImmediatePropagation();if(!e.key.startsWith(PRE))return;const n=new StorageEvent('storage',{key:e.key.slice(PRE.length),newValue:e.newValue,oldValue:e.oldValue,url:e.url,storageArea:e.storageArea});n.__v=1;dispatchEvent(n)},true)}
const ls=k=>{try{return cru.get.call(localStorage,k)}catch{return null}},gr=(k,v)=>{try{cru.set.call(localStorage,k,v)}catch{}};
gr('intentio.modo',M);
/* só pergunta se há uma sessão correndo do outro lado, para o ponto no seletor; nenhum dado é lido para dentro deste modo */
const aberta=m=>{try{return/"timer":\{/.test(ls((m==='vida'?PRE:'')+'meus-mapas-foco-standalone-v14')||'')}catch{return false}};
const Mv=()=>!matchMedia('(prefers-reduced-motion:reduce)').matches;let indo=0;
/* a troca: a marca enche na cor do modo de destino, a página troca por baixo e o nome aparece no fim */
function ir(m){if(indo||m===M||!NOME[m])return;indo=1;gr('intentio.modo',m);gr('intentio.troca',String(Date.now()));const v=document.createElement('div');v.id='abre';v.className='troca '+m;v.setAttribute('aria-hidden','true');v.style.opacity=0;v.innerHTML=`<div><div class="abre9">${window.AnimumMarca?.traco()||''}</div><b>Intentio</b><span class="nao">.</span></div>`;(document.querySelector('dialog[open]')||document.body).append(v);void v.offsetWidth;v.style.opacity=1;setTimeout(()=>{location.href=PAG[m]},Mv()?320:0)}
addEventListener('pageshow',e=>{if(e.persisted){indo=0;document.querySelector('#abre.troca')?.remove();gr('intentio.modo',M)}});
/* o seletor é a mesma peça das abas do app: uma caixa de vidro com duas metades. A chama acesa, na cor do modo, diz onde você está */
window.__modo18=()=>`<div class="md18" role="group" aria-label="Modo do app">${Object.entries(NOME).map(([k,n])=>`<button type="button" class="${k}" data-modo="${k}" aria-pressed="${k===M}" ${k!==M&&aberta(k)?'data-aberta title="Sessão aberta neste modo"':''}>${k===M?AnimumMarca.sinal('md'+k,k,'',1):AnimumMarca.sinal('md'+k,k,'#8f897b',0)}<span>${n}</span></button>`).join('')}</div>`;
const ob=l=>l.map(([n,h])=>`<img src="assets/animum/civ/${n}.webp" alt="" style="height:${h}%">`).join('');
function folha(){let d=document.getElementById('modos');if(!d){d=document.createElement('dialog');d.id='modos';d.setAttribute('aria-label','Trocar de modo');d.addEventListener('click',e=>{const b=e.target.closest('[data-m]');if(b){d.close();ir(b.dataset.m)}else if(e.target===d||e.target.closest('.x'))d.close()});document.body.append(d)}
 const c=(m,t,l)=>`<button type="button" data-m="${m}" aria-pressed="${m===M}"><span class="c ${m}">${ob(l)}</span><b>${NOME[m]}</b><small>${t}</small><small class="e">${m===M?'Aberto agora':aberta(m)?'Sessão de foco aberta':'Toque para abrir'}</small></button>`;
 d.innerHTML=`<header><h2 tabindex="-1" autofocus>Trocar de modo</h2><button class="x" type="button" aria-label="Fechar">✕</button></header><p>Uma conta só, com dois mundos. Cada modo guarda as suas tarefas, medalhas, missões, mapa, retrato e ajustes. Nada passa de um para o outro.</p><div class="g">${c('concurso','Edital, assuntos, provas e revisões.',[['15-sobrado',56],['90-prefeitura',92],['25-livraria',56]])}${c('vida','Trabalho, casa, saúde, pessoas e tempo para si.',[['25-cafe',56],['15-casa-com-jardim',66],['05-coreto',74]])}</div>`;d.showModal()}
document.addEventListener('click',e=>{const b=e.target.closest?.('[data-modo]');if(b&&b.tagName==='BUTTON'){e.preventDefault();e.stopImmediatePropagation();ir(b.dataset.modo);return}if(e.target.closest?.('#top .brand')){e.preventDefault();e.stopImmediatePropagation();folha()}},true);
/* cópia de segurança de um modo não abre no outro */
window.__guardaModo=()=>{const v=validateBackup;validateBackup=p=>v(p)&&((p.animum?.modo||'concurso')===M);if(M==='vida'&&db.animum?.modo!=='vida')db.animum={...(db.animum||{}),modo:'vida'}};
window.IntentioModo={modo:M,ir,folha,aberta}})();
