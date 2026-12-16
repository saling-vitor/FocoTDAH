(()=>{
const root=document.getElementById('content');
const defs=[['study','Estudos','chart','overview','Tempo registrado, sessões e evidências de aprendizagem.'],['journey','Jornada','map','map','Sua evolução, missões e reconhecimentos.'],['strategy','Estratégia','compass','campaigns','Campanhas, expedições e recomendações do Atlas.'],['collection','Acervo e ferramentas','award','gallery','Coleções, artes e validação local.']];
const atlasGroups={map:'journey',missions:'journey',history:'journey',campaigns:'strategy',expeditions:'strategy',compass:'strategy',gallery:'collection',specials:'collection',studio:'collection',audit:'collection'};
const last={study:'overview',journey:'map',strategy:'campaigns',collection:'gallery'};
let scheduled=false;
const isStats=()=>page==='stats';
function organize(){
 if(!isStats())return;
 const nav=root.querySelector('.final-stat-tabs'), group=nav?.querySelector('.final-tabs');if(!nav||!group)return;
 const atlas=group.querySelector('#atlasGlobalNav'), atlasButtons=[...group.querySelectorAll('#atlasGlobalNav [data-atlas=tab]')],native=[...group.querySelectorAll('[data-final=stats-tab]')];
 const nativeActive=native.find(b=>b.getAttribute('aria-pressed')==='true'),atlasActive=atlasButtons.find(b=>b.getAttribute('aria-pressed')==='true');
 const category=atlasActive?atlasGroups[atlasActive.dataset.value]:nativeActive?.dataset.value==='journey'?'journey':'study';
 const active=atlasActive||nativeActive;
 if(active)last[category]=active.dataset.value;
 nav.classList.add('progress-organized');
 let cats=nav.querySelector('.progress-categories');if(!cats){cats=document.createElement('div');cats.className='progress-categories';cats.setAttribute('role','group');cats.setAttribute('aria-label','Categorias do progresso');nav.prepend(cats)}
 const wanted=defs.filter(d=>atlas||d[0]==='study'||(d[0]==='journey'&&native.some(b=>b.dataset.value==='journey')));
 if(cats.children.length!==wanted.length){cats.innerHTML=wanted.map(([key,label,icon])=>`<button type="button" data-progress-category="${key}" aria-pressed="false">${I(icon)}<span>${label}</span></button>`).join('')}
 for(const b of cats.children){const on=b.dataset.progressCategory===category;if(b.getAttribute('aria-pressed')!==String(on))b.setAttribute('aria-pressed',String(on))}
 for(const b of native){const journey=b.dataset.value==='journey';b.hidden=journey?(!!atlas||category!=='journey'):category!=='study';const label=({overview:'Visão geral',history:'Sessões',learning:'Aprendizagem',journey:'Minha jornada'})[b.dataset.value];if(label&&b.textContent.trim()!==label)b.textContent=label}
 for(const b of atlasButtons){b.hidden=atlasGroups[b.dataset.value]!==category;if(b.dataset.value==='history'){const span=b.querySelector('span');if(span&&span.textContent!=='Marcos da jornada')span.textContent='Marcos da jornada'}}
 if(atlas)atlas.hidden=category==='study';
 let note=nav.querySelector('.progress-context');if(!note){note=document.createElement('p');note.className='progress-context';nav.append(note)}
 const desc=defs.find(d=>d[0]===category)?.[4]||'';if(note.textContent!==desc)note.textContent=desc;
 const heading=root.querySelector(':scope > .pageheading'),f=root.querySelector('.final-stats-filters'),totals=root.querySelector('#foStudyTotals');
 if(heading&&heading.nextElementSibling!==nav)heading.after(nav);
 if(f){if(nav.nextElementSibling!==f)nav.after(f);f.hidden=category!=='study'||nativeActive?.dataset.value==='learning'}
 if(totals){const anchor=f||nav;if(anchor.nextElementSibling!==totals)anchor.after(totals);totals.hidden=category!=='study'||nativeActive?.dataset.value!=='overview'}
 const exportAll=heading?.querySelector('[data-act=exportCSV]');if(exportAll)exportAll.hidden=category!=='study'||nativeActive?.dataset.value!=='history';
}
function schedule(){if(!scheduled){scheduled=true;queueMicrotask(()=>{scheduled=false;organize()})}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-progress-category]');if(!b||!isStats())return;const key=b.dataset.progressCategory,nav=root.querySelector('.final-stat-tabs');if(b.getAttribute('aria-pressed')==='true')return;const target=key==='study'?nav.querySelector(`[data-final=stats-tab][data-value="${last.study}"]`):nav.querySelector(`#atlasGlobalNav [data-value="${last[key]}"]`)||nav.querySelector('[data-final=stats-tab][data-value=journey]');target?.click();organize();nav.querySelector('[data-progress-category="'+key+'"]')?.focus({preventScroll:true})});
const prior=render;render=function(){prior();organize()};
new MutationObserver(schedule).observe(root,{childList:true,subtree:true,attributes:true,attributeFilter:['aria-pressed']});
organize();
})();