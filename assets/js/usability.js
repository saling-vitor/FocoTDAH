/* V2.6.1: keyboard continuity and navigation. No new domain state. */
(()=>{
'use strict';
let previousPage=page;
const attrs=['data-act','data-id','data-date','data-nav','data-toggle','data-adhd-micro','data-energy','data-view','data-min','data-kind','data-quality','data-daily','data-adaptive','data-pwa','data-env','data-journey-tab','data-journey-emblem','data-journey-mission','data-transfer','name','type'];
function scope(e){return e.closest('#dialog,#spotifyPanel,#content,#nav,#mobileNav,.topbar')||document.body}
function signature(e){return [e.tagName,...attrs.map(a=>e.getAttribute(a)||''),e.tagName==='SUMMARY'?e.textContent.trim():''].join('\u001f')}
function locator(e){
 if(!e||e===document.body||e===document.documentElement||!e.isConnected)return null;
 const root=scope(e),container=root.id?'#'+root.id:root.classList.contains('topbar')?'.topbar':'body';
 if(e.id)return {container,id:e.id};
 const sig=signature(e),form=e.closest('form')?.id||'',candidates=[...root.querySelectorAll('button,input,select,textarea,summary,a')].filter(n=>signature(n)===sig&&(n.closest('form')?.id||'')===form);
 if(!candidates.includes(e))return null;
 return {container,sig,form,index:candidates.indexOf(e)};
}
function find(ref){
 if(!ref)return null;const root=document.querySelector(ref.container);if(!root)return null;
 if(ref.id){const node=document.getElementById(ref.id);return node&&root.contains(node)?node:null}
 return [...root.querySelectorAll('button,input,select,textarea,summary,a')].filter(n=>signature(n)===ref.sig&&(n.closest('form')?.id||'')===ref.form)[ref.index];
}
function usable(e){return !!e&&e.isConnected&&!e.disabled&&!e.hidden&&e.getClientRects().length>0&&getComputedStyle(e).visibility!=='hidden'}
function restore(ref){
 const el=find(ref);if(usable(el)){el.focus({preventScroll:true});return}
 // A removed or disabled action must not throw keyboard users back to the top of the document.
 if(ref?.container==='#content'||ref?.container==='#dialog')document.getElementById('content').focus({preventScroll:true});
}
function navigation(){
 for(const nav of [document.getElementById('nav'),document.getElementById('mobileNav')]){
  if(!nav)continue;const more=nav.querySelector('[data-nav=more]');
  if(!more)continue;
  const current=[...nav.querySelectorAll('[data-nav]')].find(b=>b.dataset.nav===page);
  if(!current){more.classList.add('active');more.setAttribute('aria-current','location');more.setAttribute('aria-label','Mais ferramentas — seção atual: '+(navs.find(n=>n[0]===page)?.[2]||page))}
 }
}
function detailsState(){
 const root=document.getElementById('content');
 return new Map([...root.querySelectorAll('details')].filter(d=>d.querySelector('summary')).map(d=>[detailKey(d),d.open]));
}
function detailKey(d){
 if(d.id)return d.id;
 if(d.dataset.uiFold)return 'ui:'+d.dataset.uiFold;
 const parent=d.closest('section[id]')?.id||d.closest('form[id]')?.id||'';
 return parent+'|'+d.querySelector('summary')?.textContent.trim().replace(/\s*\(\d+\/\d+\)$/,'');
}
function restoreDetails(state){
 // Settings disclosures previously reset after saving a preference. Preserve by semantic key.
 if(page!=='settings')return;
 for(const d of document.querySelectorAll('#content details')){const k=detailKey(d);if(state.has(k))d.open=state.get(k)}
}
const oldRender=render;
render=function(){
 const same=previousPage===page,active=document.activeElement,ref=same?locator(active):null,details=same&&page==='settings'?detailsState():new Map();
 previousPage=page;oldRender();navigation();restoreDetails(details);
 if(ref&&!active.isConnected&&(document.activeElement===document.body||document.activeElement===document.documentElement))restore(ref);
};
let opener=null;
const oldModal=modal;
modal=function(...args){opener=locator(document.activeElement);return oldModal(...args)};
document.getElementById('dialog').addEventListener('close',()=>{const ref=opener;opener=null;if(ref&&ref.container!=='#dialog'&&!document.getElementById('dialog').open&&(document.activeElement===document.body||!document.activeElement?.isConnected))restore(ref)});
navigation();
})();
