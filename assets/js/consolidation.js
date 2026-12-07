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

/* Approved Hoje REV01 — reconstruct its actual two-column composition with live nodes. */
(()=>{
'use strict';
Object.assign(icons,{"battery-low":"<rect width=\"16\" height=\"10\" x=\"2\" y=\"7\" rx=\"2\" ry=\"2\" />\n  <line x1=\"22\" x2=\"22\" y1=\"11\" y2=\"13\" />\n  <line x1=\"6\" x2=\"6\" y1=\"11\" y2=\"13\" />","battery-medium":"<rect width=\"16\" height=\"10\" x=\"2\" y=\"7\" rx=\"2\" ry=\"2\" />\n  <line x1=\"22\" x2=\"22\" y1=\"11\" y2=\"13\" />\n  <line x1=\"6\" x2=\"6\" y1=\"11\" y2=\"13\" />\n  <line x1=\"10\" x2=\"10\" y1=\"11\" y2=\"13\" />","battery-full":"<rect width=\"16\" height=\"10\" x=\"2\" y=\"7\" rx=\"2\" ry=\"2\" />\n  <line x1=\"22\" x2=\"22\" y1=\"11\" y2=\"13\" />\n  <line x1=\"6\" x2=\"6\" y1=\"11\" y2=\"13\" />\n  <line x1=\"10\" x2=\"10\" y1=\"11\" y2=\"13\" />\n  <line x1=\"14\" x2=\"14\" y1=\"11\" y2=\"13\" />","list-checks":"<path d=\"m3 17 2 2 4-4\" />\n  <path d=\"m3 7 2 2 4-4\" />\n  <path d=\"M13 6h8\" />\n  <path d=\"M13 12h8\" />\n  <path d=\"M13 18h8\" />"});
const root=()=>document.getElementById('content');
const make=(tag,cls)=>Object.assign(document.createElement(tag),{className:cls});
const icon=(name)=>{const e=make('span','home-approved-icon');e.setAttribute('aria-hidden','true');e.innerHTML=I(name);return e};
const button=(key,label,glyph)=>{const b=make('button','ghost home-link');b.type='button';b.dataset.homeApproved=key;if(glyph)b.append(icon(glyph));b.append(document.createTextNode(label));return b};
const prefix=(el,glyph)=>{if(el&&!el.querySelector(':scope > .home-approved-icon'))el.prepend(icon(glyph))};
function apply(){
 if(page!=='home')return;
 const hero=root().querySelector('.hero'),wrap=hero?.querySelector('.ed-hero-grid'),summary=wrap?.querySelector('.daily-summary'),metric=wrap?.querySelector('.ed-hero-metric'),action=summary?.querySelector('.daily-action');
 if(!action||!metric||hero.classList.contains('home-approved'))return;
 hero.classList.add('home-approved');
 const left=make('div','home-approved-left'),intro=make('div','home-approved-intro');
 for(const n of Array.from(hero.children)){if(n!==wrap&&n.matches('.tiny,h1,p'))intro.append(n)}
 const date=intro.querySelector('.tiny');if(date)date.textContent=date.textContent.replace(/\s*\/\s*CENTRAL DE ESTUDOS$/,'');
 left.append(intro,summary);wrap.prepend(left);
 const tools=make('div','home-approved-actions'),quick=action.querySelector('[data-daily=quick]');
 if(quick){tools.append(quick);if(!db.timer)quick.innerHTML=I('play')+' Começar · '+FocoDailySession.nextMinutes()+' min'}
 const title=action.querySelector('h2');if(!db.timer&&title?.textContent==='Estudo livre no Goodnotes'){title.textContent='Estudo livre';const note=action.querySelector('p');if(note)note.textContent='Comece com um pequeno trecho, sem precisar organizar tudo antes.'}
 const rhythm=root().querySelector('.daily-extra'),adaptive=root().querySelector('#adaptivePanel');
 const personalize=rhythm?.querySelector('.journey-daily-alternatives');
 if(personalize){const custom=make('button','ghost');custom.type='button';custom.dataset.daily='custom';custom.setAttribute('aria-haspopup','dialog');custom.append(icon('settings'),document.createTextNode('Personalizar sessão'));tools.append(custom);personalize.remove()}
 action.append(tools);
 const heading=metric.querySelector(':scope > .tiny');if(heading){heading.textContent='SEU TEMPO DE HOJE';heading.append(icon('timer'))}
 const progress=metric.querySelector('.daily-progress'),goal=metric.querySelector('.audit-time-goal'),bar=progress?.querySelector('.bar'),value=metric.querySelector('.audit-time-value');
 if(value){const match=value.textContent.match(/^(\d+)h\s+(\d+)min$/);if(match){value.replaceChildren(document.createTextNode(match[1].padStart(2,'0')+'h '),Object.assign(document.createElement('small'),{textContent:match[2]+'min'}))}}
 if(progress&&goal&&bar){const line=make('div','home-approved-goal-line'),percent=make('span','mono home-percent');percent.textContent=bar.getAttribute('aria-valuenow')+'%';bar.after(line);line.append(goal,percent);const old=progress.querySelector(':scope > .muted');if(old){if(old.textContent==='Tempo líquido')old.hidden=true;else old.classList.add('home-goal-achieved')}metric.append(button('goal','Ajustar meta','editorial-down'))}
 const homeLeft=root().querySelector('.ed-home-left'),homeRight=root().querySelector('.ed-home-right'),queue=homeLeft?.querySelector(':scope > .card'),header=queue?.querySelector(':scope > .row'),empty=queue?.querySelector(':scope > .empty');
 prefix(header?.querySelector('h2'),'list-checks');
 if(empty){header?.querySelector('[data-act=newTask]')?.remove();empty.classList.add('home-approved-empty');empty.replaceChildren(icon('calendar'),Object.assign(make('strong',''),{textContent:'Nenhuma atividade planejada.'}),Object.assign(make('p','muted'),{textContent:'Comece livremente ou crie uma tarefa quando quiser organizar o dia.'}),button('plan','Planejar meu estudo','right'))}
 if(rhythm){root().querySelector('.routine-home .routine-options')?.remove();root().querySelector('.adhd-panel [data-act=quickStart]')?.remove();const row=rhythm.querySelector(':scope > .row.between'),label=row?.querySelector('b');prefix(label,'brain');const g=rhythm.querySelector('[role=group]');if(g){const prompt=make('p','muted home-energy-prompt');prompt.textContent='Como está sua energia agora?';g.before(prompt);g.classList.add('home-energy-grid');for(const [key,glyph] of [['low','battery-low'],['normal','battery-medium'],['high','battery-full']])prefix(g.querySelector('[data-energy='+key+']'),glyph)}
 const ritual=[...rhythm.querySelectorAll(':scope > details')].find(d=>d.querySelector('summary')?.textContent.includes('Preparar ou encerrar'));if(ritual){ritual.classList.add('ui-disclosure','home-approved-ritual');prefix(ritual.querySelector('summary'),'brain');homeLeft?.append(ritual)}
 }
 if(adaptive){const top=make('div','home-approved-suggestion');const h=adaptive.querySelector(':scope > h2'),ey=adaptive.querySelector(':scope > .tiny'),p=adaptive.querySelector(':scope > p.muted');const r=FocoAdaptive.recommendation();
 if(ey){ey.textContent='SUGESTÃO ADAPTATIVA';top.append(ey)}
 if(h){if(r.kind==='free'&&!routineDay().energy&&r.minutes===5)h.textContent='Começo de 5 minutos';top.append(h)}
 if(p){if(r.kind==='free'&&!routineDay().energy&&r.minutes===5)p.textContent='Um início pequeno é suficiente. Escolha seu ritmo quando quiser.';top.append(p)}
 adaptive.prepend(top);
 const details=[...adaptive.querySelectorAll(':scope > details')],plan=details.find(d=>d.querySelector('summary')?.textContent.includes('Planejar até três blocos')),why=details.find(d=>d.querySelector('summary')?.textContent.includes('Por que esta sugestão'));
 if(plan){top.after(plan);prefix(plan.querySelector('summary'),'calendar')}if(why){(plan||top).after(why);prefix(why.querySelector('summary'),'brain')}
 }
 if(homeLeft){const folds=make('div','home-approved-folds');for(const key of ['home-routine','home-metrics','home-plan','home-next']){const d=homeLeft.querySelector('[data-ui-fold='+key+']');if(!d)continue;const s=d.querySelector('summary');if(key==='home-routine'){s.textContent='Micro-passos e preparação';prefix(s,'list-checks')}else prefix(s,key==='home-metrics'?'chart':'calendar');folds.append(d);if(key==='home-routine'){const ritual=homeLeft.querySelector('.home-approved-ritual');if(ritual)folds.append(ritual)}}const others=hero.querySelector('[data-ui-fold=home-actions]');if(others){for(const b of others.querySelectorAll('[data-act=goCalendar],[data-act=goWeek]'))b.remove();if(others.querySelector('button')){prefix(others.querySelector('summary'),'list');folds.append(others)}else others.remove()}if(folds.childElementCount)homeLeft.append(folds)}
 const reward=homeRight?.querySelector('#rewardHome');if(reward)prefix(reward.querySelector('h2'),'compass');
}
const previous=render;render=function(){previous();apply()};
document.addEventListener('click',e=>{const b=e.target.closest('[data-home-approved]');if(!b)return;if(b.dataset.homeApproved==='plan'){taskDialog();return}let target=root().querySelector('[data-ui-fold=home-routine]');if(!target)return;target.open=true;const s=target.querySelector('summary');const goal=target.querySelector('[data-act=dailyGoal]');(b.dataset.homeApproved==='goal'&&goal?goal:s)?.focus({preventScroll:true});(b.dataset.homeApproved==='goal'&&goal?goal:target).scrollIntoView({block:'center',behavior:'instant'})});
apply();
})();

/* UX01–UX10: one visible Agenda destination, preserve internal week engine and saved pins. */
(()=>{
function unifiedNavigation(){for(const nav of [document.getElementById('nav'),document.getElementById('mobileNav')]){if(!nav)continue;let agenda=nav.querySelector('[data-nav=calendar]'),week=nav.querySelector('[data-nav=week]');if(week){if(agenda)week.remove();else{week.dataset.nav='calendar';week.innerHTML=I('calendar')+'<span>Agenda</span>';agenda=week}}if(page==='week'){if(!agenda){const more=nav.querySelector('[data-nav=more]');agenda=document.createElement('button');agenda.dataset.nav='calendar';agenda.innerHTML=I('calendar')+'<span>Agenda</span>';if(more)more.before(agenda);else nav.append(agenda)}for(const b of nav.querySelectorAll('[data-nav]')){b.classList.toggle('active',b===agenda);if(b===agenda)b.setAttribute('aria-current','page');else{b.removeAttribute('aria-current');if(b.dataset.nav==='more')b.removeAttribute('aria-label')}}}}if(page==='week')document.getElementById('crumb').textContent='MEUS MAPAS / AGENDA'}
const old=render;render=function(){old();unifiedNavigation()};unifiedNavigation();
})();


/* FO: update only time readouts, never rerender forms on each tick. */
(()=>{
function paintStudyTime(){
 if(page!=='home'&&page!=='focus')return;
 const saved=totalDay(today()),live=activeDay(today()),n=saved+live,g=effectiveGoal(),f=fmtMin(n);
 const detail='Salvo: '+fmtStudyTime(saved)+(db.timer?.kind==='study'?(db.timer.running?' · Em andamento: ':' · Pausado: ')+secsFmt(live):'')+(afClockReview()?' · Confira a duração recuperada ou a mudança do relógio.':'');
 const home=document.querySelector('.home-approved .audit-time-value');
 if(home){const match=f.match(/^(\d+)h\s+(\d+)min$/);if(match&&home.dataset.foTime!==f){home.dataset.foTime=f;const small=document.createElement('small');small.textContent=match[2]+'min';home.replaceChildren(document.createTextNode(match[1].padStart(2,'0')+'h '),small)}
  const metric=home.closest('.ed-hero-metric'),bar=metric?.querySelector('.bar'),pct=Math.min(100,Math.round(n/(g*60)*100));
  if(bar){bar.setAttribute('aria-valuenow',String(pct));bar.querySelector('i').style.width=Math.min(100,n/(g*60)*100)+'%'}
  const perc=metric?.querySelector('.home-percent');if(perc)perc.textContent=pct+'%';
  let label=metric?.querySelector('[data-fo-time-detail]');if(!label&&metric){label=document.createElement('p');label.className='muted fo-time-detail';label.dataset.foTimeDetail='';metric.querySelector('.home-approved-goal-line')?.after(label)}
 }
 const focus=document.querySelector('[data-fo-focus-total]');if(focus){const exact=fmtStudyTime(n);if(focus.textContent!==exact)focus.textContent=exact;const b=focus.parentElement.querySelector('.bar i');if(b)b.style.width=Math.min(100,n/(g*60)*100)+'%'}
 for(const label of document.querySelectorAll('[data-fo-time-detail]')){if(label.textContent!==detail)label.textContent=detail}
}
const foTick=tick;tick=function(){foTick();paintStudyTime()};
const foRender=render;render=function(){foRender();paintStudyTime()};
// Original setInterval captured the original tick before this layer loaded.
// Refresh readouts independently without rerendering or changing persisted state.
setInterval(paintStudyTime,1000);paintStudyTime();
})();


/* FO: the main rail starts with starting, studying, and seeing recorded time. */
(()=>{
function focusPriorities(){
 const nav=document.getElementById('nav'),home=nav?.querySelector('[data-nav=home]'),focus=nav?.querySelector('[data-nav=focus]'),progress=nav?.querySelector('[data-nav=stats]');
 if(home&&focus&&progress){home.after(focus);focus.after(progress)}
 if(page==='stats'){
  const host=document.querySelector('#content .final-stat-tabs');
  if(host&&!document.getElementById('foStudyTotals')){
   const box=document.createElement('section');box.className='card fo-study-totals';box.id='foStudyTotals';
   const filter=courseFilter,now=today(),start=dateObj(now);start.setDate(start.getDate()-((start.getDay()+6)%7));const week=dayKey(start),month=now.slice(0,7)+'-01';
   const sumPeriod=(from)=>sessionsInPeriod(from,now,filter).reduce((n,s)=>n+s.seconds,0);
   box.innerHTML='<h2>Tempo líquido registrado</h2><div class="fo-study-totals-grid">'+[['Hoje',totalDay(now,filter)],['Esta semana',sumPeriod(week)],['Este mês',sumPeriod(month)]].map(([label,n])=>'<div><span class="muted">'+label+'</span><strong class="mono gold">'+fmtStudyTime(n)+'</strong></div>').join('')+'</div><p class="muted">Somente sessões salvas · '+esc(filter==='all'?'Todos os concursos':courseName(filter))+' · semana de segunda a domingo · mês civil.</p>';
   host.before(box);box.hidden=!!host.querySelector('[data-value=journey][aria-pressed=true]');
  }
 }
 if(page==='focus'){
  const b=document.querySelector('.rfc-timer [data-act=toggleTimer]');if(b)b.setAttribute('aria-label',db.timer?(db.timer.running?'Pausar sessão':'Retomar sessão'):'Começar a estudar');
 }
}
const prior=render;render=function(){prior();focusPriorities()};focusPriorities();
})();


/* FO14: centralized planning, preserving native engines and the approved Hoje layout. */
(()=>{
 let manualOpen=false;
 const root=()=>document.getElementById('content');
 function shortcut(kind,description){
  const box=document.createElement('div');box.className='fo-plan-shortcut';
  const p=document.createElement('p');p.className='muted';p.textContent=description;
  const b=document.createElement('button');b.type='button';b.className='ghost';b.dataset.foPlan=kind;
  b.innerHTML=I('calendar')+(kind==='manual'?' Planejar manualmente na Agenda':' Ver plano sugerido na Agenda');box.append(p,b);return box;
 }
 function organize(){
  if(page==='home'){
   const fold=root().querySelector('[data-ui-fold=home-plan]');
   if(fold){const summary=fold.querySelector(':scope > summary');if(summary){fold.replaceChildren(summary,shortcut('manual','Organize blocos e pausas na Agenda quando quiser. Nenhum planejamento é necessário para começar.'))}}
   const plan=[...root().querySelectorAll('#adaptivePanel details')].find(x=>x.querySelector('summary')?.textContent.includes('Planejar até três blocos'));
   if(plan){const summary=plan.querySelector(':scope > summary');plan.replaceChildren(summary,shortcut('adaptive','Veja e confirme os blocos sugeridos na Agenda.'))}
  }
  if(page==='week'){
   const host=root().querySelector('#adaptivePanel')||root().querySelector('.ed-week-layout');
   if(host){
    const fold=document.createElement('details');fold.className='card fo-manual-plan';fold.id='foManualPlan';fold.open=manualOpen;
    const summary=document.createElement('summary');summary.textContent='Planejamento manual de hoje';
    const body=document.createElement('div');body.innerHTML=manualPlanning();
    fold.append(summary,body);host.after(fold);fold.addEventListener('toggle',()=>{manualOpen=fold.open});previewPlan();
   }
  }
 }
 const original=render;
 render=function(){const timerFocus=page==='focus'&&document.activeElement?.dataset.act==='toggleTimer';original();organize();if(timerFocus&&page==='focus')root().querySelector('[data-act=toggleTimer]')?.focus({preventScroll:true})};
 document.addEventListener('click',e=>{
  const b=e.target.closest('[data-fo-plan]');if(!b)return;
  const kind=b.dataset.foPlan;weekStart=monday(today());if(kind==='manual')manualOpen=true;go('week');
  const target=kind==='manual'?root().querySelector('#foManualPlan'):[...root().querySelectorAll('#adaptivePanel details')].find(x=>x.querySelector('summary')?.textContent.includes('Planejar até três blocos'));
  if(target){target.open=true;target.querySelector('summary')?.focus({preventScroll:true});target.scrollIntoView({block:'start'})}
 });
 organize();
})();


/* AF26: local recovery exports; no automatic restoration or remote mutation. */
(()=>{
 const prefixes=['meus-mapas-foco.cloud.recovery.','meus-mapas-foco.history.recovery.',AF_SESSION_RECOVERY];
 let opened=false;
 function copies(){const result=[];try{const current=new Map(db.sessions.map(s=>[s.id,afSessionSignature(s)]));for(const key of Object.keys(localStorage)){if(!prefixes.some(p=>key.startsWith(p)))continue;try{const raw=localStorage.getItem(key),value=JSON.parse(raw);if(!validateBackup(value))continue;const journal=key.startsWith(AF_SESSION_RECOVERY);if(journal&&value.sessions.every(s=>current.get(s.id)===afSessionSignature(s)))continue;result.push({key,raw,kind:journal?'Sessões preservadas · cópia parcial':key.startsWith(prefixes[0])?'Conflito de nuvem':'Alteração do histórico',count:value.sessions.length,seconds:value.sessions.reduce((n,s)=>n+s.seconds,0)})}catch{}}}catch{}return result}
 function mount(){if(page!=='settings')return;const pane=document.querySelector('[data-setting-pane=data]');if(!pane)return;const records=copies(),card=document.createElement('details');card.className='card af-recovery';card.id='afRecovery';card.open=opened;card.innerHTML='<summary>Cópias de recuperação ('+records.length+')</summary><p class="muted">Exportações locais do navegador. Podem conter dados de uma conta anterior; confira o arquivo antes de importar. Nenhuma cópia é enviada ou restaurada automaticamente. Cópias parciais contêm apenas sessões preservadas e seus vínculos; importar como backup substitui os dados atuais. Exporte também o histórico atual antes de qualquer importação.</p>'+(records.length?records.map(x=>'<div class="task"><div class="grow"><strong>'+x.kind+'</strong><p class="muted">'+x.count+' sessões · '+fmtStudyTime(x.seconds)+'</p><small class="mono">'+esc(x.key.split('.').at(-1))+'</small></div><button type="button" data-af-export="'+esc(x.key)+'">'+I('download')+' Exportar JSON</button></div>').join(''):'<p class="muted">Nenhuma cópia válida encontrada neste navegador.</p>');pane.append(card);card.addEventListener('toggle',()=>{opened=card.open})}
 const prior=render;render=function(){prior();mount()};
 document.addEventListener('click',e=>{const b=e.target.closest('[data-af-export]');if(!b)return;const x=copies().find(x=>x.key===b.dataset.afExport);if(!x){toast('Cópia indisponível.');return}download('FOCO_RECUPERACAO_'+x.key.split('.').at(-1)+'.json',x.raw,'application/json')});
 mount();
})();


/* AF15/16: one preference index, existing independent controls remain authoritative. */
(()=>{
 const choices=[
  {key:'calm',label:'Baixa estimulação',description:'Vidro e textura globais',active:()=>db.settings.calm===true,tab:'study',selector:'#settingsForm [name=calm]'},
  {key:'quiet',label:'Menos estímulos',description:'Interface, textura e anel colorido',active:()=>db.ui?.quiet===true,tab:'interface',selector:'#uiForm [name=quiet]'},
  {key:'soft',label:'Conforto visual diário',description:'Movimento e apresentação do ritmo',active:()=>db.daily21?.soft===true,tab:'rhythm',selector:'#dailyForm [name=soft]'},
  {key:'environment',label:'Conforto sensorial no Foco',description:'Ambiente e movimento',active:()=>db.env22?.calm===true,selector:'#envCalm'}
 ];
 function reveal(selector){const target=document.querySelector(selector);if(!target)return;let parent=target.parentElement;while(parent){if(parent.tagName==='DETAILS')parent.open=true;parent=parent.parentElement}target.focus({preventScroll:true});target.scrollIntoView({block:'nearest'})}
 function mount(){
  if(page==='settings'){
   const pane=document.querySelector('[data-setting-pane=interface]');
   if(pane&&!document.getElementById('afComfortIndex')){
    const card=document.createElement('section');card.className='card af-comfort';card.id='afComfortIndex';card.setAttribute('aria-labelledby','afComfortTitle');
    card.innerHTML='<h2 id="afComfortTitle">Conforto e estímulos</h2><p class="muted">As quatro preferências podem ser combinadas. O efeito de uma opção não cancela as outras. Abra o controle original para alterar apenas o que deseja.</p><div class="stack">'+choices.map(c=>'<button type="button" class="af-comfort-link" data-af-comfort="'+c.key+'"><span><strong>'+esc(c.label)+'</strong><small class="muted">'+esc(c.description)+'</small></span><span class="af-comfort-state">'+(c.active()?'Ativo':'Inativo')+'</span>'+I('right')+'</button>').join('')+'</div>';
    pane.querySelector('.ui-prefs')?.before(card);if(!card.isConnected)pane.append(card);
   }
  }
  if(page==='focus'){
   const body=document.querySelector('.rfc-clock-mode .rfc-foldbody');
   if(body&&!body.querySelector('[data-af-display=visual]'))body.insertAdjacentHTML('beforeend','<button type="button" class="ghost af-display-link" data-af-display="visual">Barra, círculo e conforto visual '+I('right')+'</button>');
   const visual=document.querySelector('#envVisual');
   if(visual&&!document.querySelector('[data-af-display=numeric]'))visual.insertAdjacentHTML('afterend','<button type="button" class="ghost af-display-link" data-af-display="numeric">Restante, decorrido e ocultar números '+I('right')+'</button>');
  }
 }
 const original=render;render=function(){original();mount()};
 document.addEventListener('click',e=>{
  const b=e.target.closest('[data-af-comfort],[data-af-display]');if(!b)return;
  if(b.dataset.afDisplay){reveal(b.dataset.afDisplay==='visual'?'#envVisual':'.rfc-clock-mode [data-act=clockView][aria-pressed=true]');return}
  const choice=choices.find(c=>c.key===b.dataset.afComfort);if(!choice)return;
  if(choice.tab){document.querySelector('[data-final=setting-tab][data-value='+choice.tab+']')?.click()}else go('focus');
  reveal(choice.selector);
 });
 mount();
})();
