/* REV02 — lote Rotina / Foco / Concursos. Camada exclusivamente editorial. */
(()=>{
'use strict';
let selectedCourse='', query='', subject='all', status='all';
const root=()=>document.getElementById('content');
const el=(tag,cls,html='')=>Object.assign(document.createElement(tag),{className:cls,innerHTML:html});
const label=(s)=>'<div class="tiny gold">'+s+'</div>';
const icon=(name)=>I(name);
const action=(key,text,cls='ghost')=>'<button type="button" class="'+cls+'" data-rfc="'+key+'">'+text+'</button>';
const heading=(s)=>s?.querySelector('h2')?.textContent.trim();
function disclosure(node,title,key,open=false){const d=el('details','rfc-disclosure');d.dataset.rfcFold=key;d.open=opened.has(key)?opened.get(key):open;d.append(el('summary','', '<span>'+esc(title)+'</span>'+icon('rfc-chevron')));const content=el('div','rfc-foldbody');d.append(content);content.append(node);return d;}
icons['rfc-chevron']='<path d="m6 9 6 6 6-6" />'; // Lucide chevron-down v0.456.0
const opened=new Map();
function routineLayout(){
 const stack=root().querySelector(':scope > .stack');if(!stack)return;
 // The simplified interface already wraps secondary panels. Unwrap, then rebuild consistent disclosures.
 const nodes=[...stack.children].map(n=>n.matches('details[data-ui-fold]')?n.querySelector('.ui-content')?.firstElementChild:n).filter(Boolean);
 const energyCard=nodes[0],rituals=nodes[1],recovery=nodes.find(n=>heading(n)==='Retomar no seu ritmo'),quality=nodes.find(n=>heading(n)==='Qualidade da concentração'),pause=nodes.find(n=>heading(n)==='Pausas e recuperação'),patterns=nodes.find(n=>heading(n)==='Meu ritmo');
 if(!energyCard||!rituals||!recovery||!quality||!pause||!patterns)return;
 for(const n of nodes)n.querySelectorAll('.journey-duplicate-heading').forEach(h=>h.classList.remove('journey-duplicate-heading'));
 energyCard.classList.add('rfc-energy');
 energyCard.querySelector('h2').textContent='Seu ritmo de hoje';
 const energyButtons=energyCard.querySelector('.routine-options');for(const b of energyButtons.querySelectorAll('button[data-energy]')){const k=b.dataset.energy;if(k==='none')continue;const desc={low:'Baixa',normal:'Moderada',high:'Alta'}[k];b.innerHTML='<span class="rfc-energy-level" aria-hidden="true">'+[1,2,3].map((n)=>'<i class="'+(n<={low:1,normal:2,high:3}[k]?'filled':'')+'"></i>').join('')+'</span>'+esc(desc);}
 const energySummary=el('div','rfc-energy-control');energyButtons.before(energySummary);energySummary.append(energyButtons);energySummary.append(el('p','muted rfc-energy-hint', 'Opcional · pode mudar ao longo do dia.'));
 const grid=el('div','rfc-grid');const left=el('div','rfc-column'),right=el('div','rfc-column');grid.append(left,right);
 const start=rituals.children[0],end=rituals.children[1];
 start.classList.add('rfc-ritual');end.classList.add('rfc-ritual');
 for(const [k,n] of [['start',start],['end',end]]){const items=db.routine.templates[k],count=items.filter(x=>routineDay().done.includes(x.id)).length;const header=n.firstElementChild;header.querySelector('.tiny.gold')?.remove();header.after(el('div','rfc-ritual-progress','<div class="bar" role="progressbar" aria-label="Passos do ritual '+(k==='start'?'de início':'de encerramento')+'" aria-valuemin="0" aria-valuemax="'+Math.max(1,items.length)+'" aria-valuenow="'+count+'"><i style="width:'+(items.length?count/items.length*100:0)+'%"></i></div>'));}
 start.querySelector(':scope > p.muted')?.remove();
 const intro=el('div','rfc-ritual-head','<h2>Rituais de estudo</h2><p class="muted">Prepare-se ou encerre o dia, sem etapas obrigatórias.</p>');
 const group=el('section','card rfc-ritual-group');group.append(intro,start,disclosure(end,'Ritual de encerramento','routine-end',false));left.append(group);
 // Use original microtasks and flexible-goal handlers. These have no new data model.
 const temp=el('div','',adhdHome());const micro=temp.firstElementChild;micro.querySelector('h2').textContent='Pequenos passos e meta flexível';
 micro.querySelector('.adhd-top')?.classList.add('rfc-micro');left.append(disclosure(micro,'Microtarefas e meta flexível','routine-micro'));
 recovery.classList.add('rfc-recovery');
 const choices=recovery.querySelector(':scope > .row');if(choices){for(const b of choices.querySelectorAll('button')){const isRest=b.dataset.act==='recoverRest',isMin=b.dataset.act==='recoverMinimum',selected=isRest?routineDay().rest:isMin?routineDay().recovery==='gentle':routineDay().recovery==='restart';b.setAttribute('aria-pressed',String(!!selected));if(selected)b.classList.add('rfc-choice-current');}}recovery.querySelector('[data-act=recoverFive]')?.classList.remove('primary');
 right.append(recovery,disclosure(pause,'Pausas e recuperação','routine-pause'),disclosure(quality,'Avaliar concentração','routine-quality'));
 patterns.classList.add('rfc-patterns');right.append(disclosure(patterns,'Tendências do meu ritmo','routine-patterns'));
 stack.replaceChildren(energyCard,grid);
 for(const b of stack.querySelectorAll('button.primary'))b.classList.remove('primary');
 const first=start.querySelector('[data-act=editRitual]');if(first)first.classList.add('rfc-minor');
}
function focusLayout(){
 const layout=root().querySelector('.focus-layout'),section=layout?.querySelector(':scope > section'),extras=layout?.querySelector('.focus-extras');if(!section||!extras)return;
 section.classList.add('rfc-timer');
 const tools=section.querySelector('.adhd-timer-tools'),target=tools?.querySelector('.adhd-target'),clock=section.querySelector('#ring'),setup=section.querySelector('[data-ui-fold=focus-setup]')||section.querySelector('.focus-settings');
 const timerActions=section.querySelector('.timeractions');if(!clock||!timerActions)return;
 if(target){target.classList.add('rfc-target');clock.before(target)}
 if(setup){setup.classList.add('rfc-setup');const sum=setup.querySelector('summary');if(sum){sum.classList.add('rfc-chevron-summary');sum.innerHTML='<span>Matéria e duração</span>'+I('rfc-chevron')}timerActions.after(setup);if(setup.tagName==='DETAILS'&&!db.timer&&!opened.has('focus-setup'))setup.open=false;}
 const modeGroup=tools?.querySelector('[aria-label="Exibição do tempo"]');if(modeGroup){const panel=el('details','rfc-disclosure rfc-clock-mode');panel.dataset.rfcFold='focus-mode';panel.open=opened.get('focus-mode')||false;panel.append(el('summary','','<span>Exibição do tempo</span>'+icon('rfc-chevron')));const inner=el('div','rfc-foldbody');inner.append(modeGroup);inner.insertAdjacentHTML('beforeend','<p class="muted af-focus-note">Restante e decorrido exibem números. Para barra ou círculo sem números, use os controles de ambiente.</p>');panel.append(inner);tools.prepend(panel)}
 const interruption=tools?.querySelector('details:not(.rfc-clock-mode)');if(interruption){interruption.classList.add('rfc-disclosure');interruption.dataset.rfcFold='focus-interrupt';const sum=interruption.querySelector('summary');if(sum)sum.innerHTML='<span>Distrações e retomada</span>'+I('rfc-chevron');interruption.open=opened.get('focus-interrupt')||false;}
 const oldExtra=extras.querySelector('[data-ui-fold=focus-extras]');const items=oldExtra?[...oldExtra.querySelector('.ui-content').children]:[...extras.children];
 const thought=items.find(n=>n.querySelector('#noteForm')),daily=items.find(n=>heading(n)==='Hoje');
 if(thought&&daily){thought.classList.add('rfc-thought');daily.classList.add('rfc-focus-daily');daily.querySelector('h2').textContent='Estudo de hoje';extras.replaceChildren(daily,thought);}
 if(interruption&&!minimal){extras.append(interruption);}else if(interruption&&minimal&&thought){interruption.append(thought);}
 const info=section.querySelector(':scope > p.muted');if(info){info.classList.add('rfc-timer-note');if(document.body.classList.contains('rfc-preview'))info.textContent='Pausas não entram no tempo líquido. Neste protótipo, os dados são mantidos apenas durante a avaliação.';}
 const primary=section.querySelector('[data-act=toggleTimer]');if(primary)primary.classList.add('rfc-start');
 // The stable Spotify iframe stays OUTSIDE the rerendered content. No reparenting.
 document.getElementById('spotifyPanel')?.classList.add('rfc-audio');
 for(const b of extras.querySelectorAll('.primary'))b.classList.remove('primary');section.querySelector('[data-act=smartBreak]')?.classList.remove('primary');
 const links=el('div','rfc-focus-links',action('audio',I('headphones')+' Sons locais e conforto'));if(!minimal)timerActions.after(links);
 // Preserve the original audio panel, form actions and timer nodes; only reorder presentation.
 section.classList.toggle('rfc-session-active',!!db.timer);
 const modePanel=section.querySelector('.rfc-clock-mode');if(modePanel&&setup){setup.after(modePanel);modePanel.classList.add('rfc-mode-adjacent')}
 if(setup?.tagName==='DETAILS'&&opened.has('focus-setup'))setup.open=opened.get('focus-setup');
 const auxiliary=[...section.children].find(n=>n.matches('.row')&&n.querySelector('[data-act=manualLog]'));if(auxiliary)auxiliary.classList.add('rfc-focus-aux');
 if(thought){thought.querySelector('h2').textContent='Pensamentos';thought.querySelector('p.muted').textContent='Guarde uma ideia sem interromper a sessão.';}
 if(daily){daily.classList.add('rfc-daily-compact');}
 const modeLabel=modePanel?.querySelector('summary span');if(modeLabel){const v=db.env22?.visual,modeName=v&&v!=='legacy'?({ring:'Círculo',bar:'Barra',none:'Sem progresso'}[v]||'Personalizada'):({remaining:'Restante',elapsed:'Decorrido',hidden:'Sem números'}[db.adhd.clockView]||'Restante');modeLabel.textContent='Exibição do tempo · '+modeName;}
 if(!minimal&&thought&&daily)extras.replaceChildren(thought,...[...extras.children].filter(n=>n!==thought&&n!==daily),daily);
}
function coursesLayout(){
 const stack=root().querySelector(':scope > .stack');if(!stack)return;
 if(!db.courses.length){stack.classList.add('rfc-courses-empty');const empty=stack.firstElementChild,create=root().querySelector('[data-act=newCourse]');empty.innerHTML='<div class="rfc-empty-icon">'+icon('book')+'</div><h2>Seu próximo edital começa aqui.</h2><p class="muted">Cadastre o concurso e organize os tópicos. O conteúdo continua no Goodnotes.</p>';if(create){create.dataset.rfc='new-course';create.innerHTML=I('plus')+' Cadastrar concurso';empty.append(create)}else empty.insertAdjacentHTML('beforeend',action('new-course',icon('plus')+' Cadastrar concurso','ghost'));return;}
 const cards=[...stack.children],list=db.courses;
 if(!list.some(c=>c.id===selectedCourse)){selectedCourse=list[0].id;subject='all';status='all';query='';}
 const c=list.find(c=>c.id===selectedCourse),idx=list.indexOf(c),detail=cards[idx];if(!detail)return;
 const topics=db.topics.filter(t=>t.course===c.id),done=topics.filter(t=>t.status==='done').length,studied=topics.filter(t=>t.status==='studied').length;
 const left=el('section','card rfc-course-list','<div class="rfc-list-heading"><h2>Editais</h2><span class="mono muted">'+list.length+'</span></div>');
 const mobile=el('div','rfc-mobile-course','<label for="rfcCourseSelect">Concurso selecionado</label><select id="rfcCourseSelect">'+list.map(x=>'<option value="'+esc(x.id)+'" '+(x.id===c.id?'selected':'')+'>'+esc(x.name)+'</option>').join('')+'</select>');left.append(mobile);
 for(const x of list){const ts=db.topics.filter(t=>t.course===x.id),n=ts.filter(t=>t.status==='done').length,percent=ts.length?Math.round(n/ts.length*100):0;const b=el('button','rfc-course-button'+(x.id===c.id?' active':''),'<span class="tiny gold">'+esc(x.board||'BANCA NÃO INFORMADA')+'</span><strong>'+esc(x.name)+'</strong><span class="muted">'+(x.exam?esc(fmtDate(x.exam))+' · ':'')+n+'/'+ts.length+' dominados</span><span class="bar"><i style="width:'+percent+'%"></i></span>');b.type='button';b.dataset.rfc='course';b.dataset.id=x.id;b.setAttribute('aria-pressed',String(x.id===c.id));left.append(b);}
 const header=detail.firstElementChild;detail.classList.add('rfc-course-detail');header.classList.add('rfc-course-head');
 const context=header.querySelector('.grow > .muted');if(context)context.textContent=c.role||'Cargo não informado';
 header.querySelector('[data-act=newTopic]')?.classList.add('rfc-new-topic');for(const b of header.querySelectorAll('button[aria-label]'))b.setAttribute('aria-label',b.getAttribute('aria-label')+': '+c.name);
 const coverBar=detail.querySelector(':scope > .bar');if(coverBar){coverBar.classList.add('rfc-cover-bar');const total=topics.length||1;coverBar.innerHTML='<i class="rfc-cover-done" style="width:'+(done/total*100)+'%"></i><i class="rfc-cover-studied" style="width:'+(studied/total*100)+'%"></i>';coverBar.setAttribute('role','img');coverBar.setAttribute('aria-label',done+' dominados, '+studied+' em consolidação, '+(topics.length-done-studied)+' não estudados');const legend=el('div','rfc-cover-legend','<span><i class="rfc-cover-done"></i> Dominado</span><span><i class="rfc-cover-studied"></i> Em consolidação</span><span><i></i> Não estudado</span>');coverBar.nextElementSibling?.after(legend);}
 const rows=[...detail.querySelectorAll(':scope > .task')];const rowMap=new Map(rows.map(n=>[n.querySelector('[data-topic-status]')?.dataset.topicStatus,n]));
 const subjects=[...new Set(topics.map(t=>t.subject))].sort((a,b)=>a.localeCompare(b));if(subject!=='all'&&!subjects.includes(subject))subject='all';
 const makeSelect=(id,values,v)=>'<select id="'+id+'">'+values.map(([k,l])=>'<option value="'+esc(k)+'" '+(k===v?'selected':'')+'>'+esc(l)+'</option>').join('')+'</select>';
 const filters=el('div','rfc-course-filters','<div class="field"><label for="rfcSearch">Buscar tópico</label><input id="rfcSearch" type="search" value="'+esc(query)+'" placeholder="Nome ou matéria"></div><div class="field"><label for="rfcSubject">Matéria</label>'+makeSelect('rfcSubject',[['all','Todas'],...subjects.map(s=>[s,s])],subject)+'</div><div class="field"><label for="rfcStatus">Situação</label>'+makeSelect('rfcStatus',[['all','Todas'],['new','Não estudado'],['studied','Estudado'],['done','Dominado']],status)+'</div>');
 const metrics=el('div','rfc-course-metrics',[['TÓPICOS',topics.length],['EM CONSOLIDAÇÃO',studied],['DOMINADOS',done]].map(([k,v])=>'<div>'+label(k)+'<strong class="mono">'+v+'</strong></div>').join(''));
 const groups=el('div','rfc-topic-groups');
 const match=t=>(subject==='all'||subject===t.subject)&&(status==='all'||status===t.status)&&(!query||[t.name,t.subject].some(s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().includes(query.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase())));
 for(const subj of subjects){const a=topics.filter(t=>t.subject===subj&&match(t));if(!a.length)continue;const g=el('section','rfc-subject');g.append(el('h3','',''+esc(subj)+' <span class="muted">· '+a.length+'</span>'));for(const t of a){const n=rowMap.get(t.id);if(n){n.classList.add('rfc-topic');n.querySelector('.grow > .muted')?.classList.add('rfc-repeated-status');const meta=n.querySelector('.grow > .tiny');if(meta)meta.textContent='PESO '+t.weight+' · DIFICULDADE '+t.difficulty+(t.incidence!=null?' · INCIDÊNCIA '+t.incidence:'');n.dataset.state=t.status;n.querySelector('[data-topic-status]').setAttribute('aria-label','Situação de '+t.name);for(const b of n.querySelectorAll('button[aria-label]'))b.setAttribute('aria-label',b.getAttribute('aria-label')+': '+t.name);g.append(n)}}groups.append(g)}
 if(!groups.children.length)groups.append(el('div','empty',topics.length?'Nenhum tópico corresponde aos filtros.':'Adicione os tópicos do edital para acompanhar sua cobertura.'));
 for(const n of [...detail.children])if(n!==header&&n.classList.contains('empty'))n.remove();
 for(const n of rows)if(n.parentNode===detail)n.remove();
 detail.insertBefore(metrics,detail.children[1]);const count=topics.filter(match).length,results=el('div','rfc-filter-results','<span role="status" class="muted">'+count+' de '+topics.length+' tópicos</span>'+((query||subject!=='all'||status!=='all')?action('clear-filters','Limpar filtros'):'') );detail.append(filters,results,groups);const grid=el('div','rfc-courses-grid');grid.append(left,detail);stack.replaceChildren(grid);
}
let previousPage=page;const oldRender=render;
render=function(){const same=previousPage===page,active=document.activeElement,activeId=active?.id,activeData=active?.dataset.rfc,activeCourse=active?.dataset.id;
 if(same){for(const d of root().querySelectorAll('details[data-rfc-fold],details[data-ui-fold=focus-setup]'))opened.set(d.dataset.rfcFold||d.dataset.uiFold,d.open)}
 previousPage=page;oldRender();root().dataset.rfcPage=page;if(page==='routine')routineLayout();else if(page==='focus')focusLayout();else if(page==='courses')coursesLayout();
 if(same&&active&&!active.isConnected){const target=activeId?.startsWith('rfc')?document.getElementById(activeId):activeData?[...root().querySelectorAll('[data-rfc]')].find(b=>b.dataset.rfc===activeData&&b.dataset.id===activeCourse):null;if(target?.getClientRects().length)target.focus({preventScroll:true})}if(same&&active?.isConnected&&document.activeElement!==active&&active.getClientRects().length)active.focus({preventScroll:true});
};
document.addEventListener('click',e=>{const b=e.target.closest('[data-rfc]');if(!b)return;if(b.dataset.rfc==='clear-filters'){query='';subject=status='all';render();document.getElementById('rfcSearch')?.focus();}else if(b.dataset.rfc==='course'){selectedCourse=b.dataset.id;subject='all';status='all';query='';render();if(innerWidth<=700)root().querySelector('.rfc-course-detail')?.scrollIntoView({block:'start'});}else if(b.dataset.rfc==='new-course'){if(!b.dataset.act)courseDialog();}else if(b.dataset.rfc==='audio'){const d=document.querySelector('#envPanel');if(d){d.open=true;d.querySelector('summary')?.focus({preventScroll:true});d.scrollIntoView({block:'start'})}}else if(b.dataset.rfc==='thoughts'){const t=document.querySelector('#noteForm textarea');t?.focus({preventScroll:true});t?.scrollIntoView({block:'center'})}});
document.addEventListener('change',e=>{if(e.target.id==='rfcCourseSelect'){selectedCourse=e.target.value;subject=status='all';query='';render();document.getElementById('rfcCourseSelect')?.focus({preventScroll:true});}else if(e.target.id==='rfcSubject'){subject=e.target.value;render()}else if(e.target.id==='rfcStatus'){status=e.target.value;render()}});
document.addEventListener('input',e=>{if(e.target.id!=='rfcSearch')return;query=e.target.value;const pos=e.target.selectionStart;render();const x=document.getElementById('rfcSearch');x?.focus({preventScroll:true});x?.setSelectionRange(pos,pos)});
window.RFC={get selectedCourse(){return selectedCourse},resetView(){opened.clear();selectedCourse='';query='';subject=status='all';}};
render();
})();
