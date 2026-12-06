/* Presentation adapter only. No records, storage, scoring, timer or scheduling changes. */
(()=>{
'use strict';
const root=()=>document.getElementById('content');
const isMobile=()=>innerWidth<=700;
function metric(){
 const el=root().querySelector('.ed-hero-metric .daily-progress>.mono');
 if(!el||el.classList.contains('audit-time'))return;
 const pieces=el.textContent.match(/^(.*?)\s*\/\s*(\d+)\s*min$/);
 if(!pieces)return;
 const time=document.createElement('span'),goal=document.createElement('span');
 time.className='audit-time-value';time.textContent=pieces[1];
 goal.className='audit-time-goal';goal.textContent='Meta flexível · '+pieces[2]+' min';
 el.classList.add('audit-time');el.replaceChildren(time,goal);
}
function decorateDetail(container,kind){
 if(!container)return;
 const heading=container.querySelector('h2');
 if(heading){heading.tabIndex=-1;heading.classList.add('audit-detail-heading')}
 if(container.querySelector('.audit-return'))return;
 const b=document.createElement('button');b.type='button';b.className='ghost audit-return';b.dataset.auditBack=kind;
 b.innerHTML=I('left')+' '+(kind==='errors'?'Voltar aos registros':'Voltar às categorias');
 container.prepend(b);
}
function enhance(){
 if(page==='home')metric();
 if(page==='errors')decorateDetail(root().querySelector('.final-error-detail'),'errors');
 if(page==='settings')for(const pane of root().querySelectorAll('[data-setting-pane]'))decorateDetail(pane,'settings');
}
function focusAt(el){
 if(!el||!el.getClientRects().length)return;
 el.focus({preventScroll:true});el.scrollIntoView({block:'start',behavior:'instant'});
}
const oldRender=render;render=function(){oldRender();enhance()};
document.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b||!isMobile())return;
 const back=b.dataset.auditBack;
 if(back==='errors'){focusAt(root().querySelector('.final-error-list [aria-pressed=true]')||root().querySelector('#finalErrorSearch'));return}
 if(back==='settings'){focusAt(root().querySelector('.final-setting-nav [aria-pressed=true]'));return}
 // Original handlers run first; move focus into the selected destination on touch and keyboard alike.
 if(page==='errors'&&b.dataset.final==='error-select')focusAt(root().querySelector('.final-error-detail .audit-detail-heading'));
 if(page==='settings'&&b.dataset.final==='setting-tab')focusAt(root().querySelector('[data-setting-pane]:not([hidden]) .audit-detail-heading'));
});
enhance();
})();
