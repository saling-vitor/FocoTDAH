/* V2.4 — local, explainable, advisory only. No API, AI service or automatic agenda mutation. */
(()=>{
'use strict';
const defaults=()=>({enabled:true,history:true,cycle:false,budget:60,style:'read'});
const prefs=()=>db.adaptive24&&validAdaptive24(db.adaptive24)?db.adaptive24:defaults();
const baseFor={low:5,normal:15,high:25};
const capFor={low:10,normal:25,high:50};
const days28=d=>validDate(d)&&d>=plusDays(today(),-27)&&d<=today();
function records(){
 const seen=new Set();
 return db.sessions.filter(s=>{if(!s||!validId(s)||seen.has(s.id)||!Number.isFinite(s.seconds)||s.seconds<1||s.seconds>31536000||!sessionDayEntries(s).some(([date,n])=>days28(date)&&n>0))return false;seen.add(s.id);return true});
}
function recentSeconds(s){return sessionDayEntries(s).filter(([date])=>days28(date)).reduce((n,x)=>n+x[1],0)}
function median(a){const b=a.slice().sort((x,y)=>x-y),i=Math.floor(b.length/2);return b.length%2?b[i]:(b[i-1]+b[i])/2}
function durationAdvice(level=routineDay().energy,p=prefs()){
 const fallback=baseFor[level]||5,cap=capFor[level]||10;
 if(!p.history||!level)return {minutes:fallback,count:0,days:0,source:'energy',reason:level?'Duração inicial pela energia informada.':'Energia não informada: começo de 5 minutos.'};
 const ratings=new Map(db.routine.ratings.map(r=>[r.session,r]));
 const a=records().filter(s=>s.manual!==true&&ratings.get(s.id)?.energy===level&&s.seconds>=60&&s.seconds<=7200);
 const days=new Set(a.map(s=>s.date)).size;
 if(a.length<3||days<2)return {minutes:fallback,count:a.length,days,source:'energy',reason:'Histórico ainda pequeno: sugestão inicial pela energia informada.'};
 const med=median(a.map(s=>s.seconds/60));
 const minutes=Math.max(5,Math.min(cap,Math.floor(med/5)*5));
 return {minutes,count:a.length,days,source:'history',reason:'Mediana de '+a.length+' sessões cronometradas ('+days+' dias) com a mesma energia, nos últimos 28 dias.'};
}
function periodAdvice(p=prefs()){
 if(!p.history)return null;
 const by=new Map(db.routine.ratings.map(r=>[r.session,r]));
 const groups=[['Manhã',6,12],['Tarde',12,18],['Noite',18,24],['Madrugada',0,6]].map(([label,a,b])=>{
  const rows=records().map(s=>({s,r:by.get(s.id)})).filter(x=>Number.isInteger(x.r?.hour)&&x.r.hour>=a&&x.r.hour<b&&[1,2,3,4,5].includes(x.r.quality));
  return {label,count:rows.length,days:new Set(rows.map(x=>x.s.date)).size,avg:rows.length?rows.reduce((n,x)=>n+x.r.quality,0)/rows.length:0};
 }).filter(g=>g.count>=3&&g.days>=2).sort((a,b)=>b.avg-a.avg||b.count-a.count);
 // A comparison needs at least two groups. Do not assert a preferred period on sparse/tied data.
 if(groups.length<2||groups[0].avg-groups[1].avg<.25)return null;
 return groups[0];
}
function eligible(c){return !c||!!course(c)&&(!course(c).exam||course(c).exam>today())}
function ranked(){
 const spent=new Map();for(const s of (prefs().history?records():[]))if(s.topic)spent.set(s.topic,(spent.get(s.topic)||0)+recentSeconds(s)/60);
 return rankTopics('all').filter(x=>eligible(x.t.course)).map(x=>({...x,recent:spent.get(x.t.id)||0,adapted:x.score-Math.min(20,(spent.get(x.t.id)||0)/15)})).sort((a,b)=>b.adapted-a.adapted||a.recent-b.recent||a.t.id.localeCompare(b.t.id));
}
function cycleChoice(){
 const p=prefs(),all=db.cycle.filter(x=>eligible(x.course)&&cycleSeconds(x)<x.minutes*60);
 if(!all.length)return null;
 if(!p.cycle)return all[0];
 // Finish partially studied blocks before selecting a less recently studied one. Never reorder stored cycle.
 const spent=new Map();for(const s of (p.history?records():[]))if(s.cycle)spent.set(s.cycle,(spent.get(s.cycle)||0)+recentSeconds(s));
 return all.slice().sort((a,b)=>Number(cycleSeconds(b)>0)-Number(cycleSeconds(a)>0)||(spent.get(a.id)||0)-(spent.get(b.id)||0)||db.cycle.indexOf(a)-db.cycle.indexOf(b))[0];
}
function candidates(){
 if(window.FocoV5?.on)return window.FocoV5.queue().filter(t=>eligible(t.course));
 return pending().filter(t=>eligible(t.course)).slice().sort((a,b)=>Number(b.type==='review')-Number(a.type==='review')||Number(b.date===today())-Number(a.date===today())||b.priority-a.priority||a.date.localeCompare(b.date)||a.time.localeCompare(b.time));
}
function capacity(p=prefs()){
 const study=Math.ceil(totalDay(today())/60),breaks=Math.ceil(db.routine.breaks.filter(b=>b.date===today()).reduce((n,b)=>n+b.seconds,0)/60);
 const events=db.tasks.filter(t=>t.date===today()&&t.type==='event'&&!t.done).reduce((n,t)=>n+t.minutes,0);
 const tasks=db.tasks.filter(t=>t.date===today()&&t.type!=='event'&&!t.done).reduce((n,t)=>n+t.minutes,0);
 return {study,breaks,events,tasks,free:Math.max(0,p.budget-study-breaks-events),goal:Math.max(0,effectiveGoal()-study)};
}
function recommendation(){
 const p=prefs(),d=routineDay(),a=durationAdvice(d.energy,p),c=capacity(p);
 if(db.timer)return {kind:'active',minutes:0,reason:'Já existe uma sessão. Retome ou encerre antes de escolher outra.',advice:a};
 if(d.rest)return {kind:'rest',minutes:0,reason:'Descanso planejado. Nenhuma atividade será movida.',advice:a};
 if(db.courses.some(x=>x.exam===today()))return {kind:'exam',minutes:0,reason:'Dia de prova. Nenhum novo bloco sugerido automaticamente.',advice:a};
 if(!c.goal||!c.free)return {kind:'limit',minutes:0,reason:!c.goal?'Meta de hoje alcançada. Você pode descansar.':'Tempo disponível já utilizado ou reservado.',advice:a};
 const tasks=candidates(),review=tasks.find(t=>t.type==='review');
 const b=!review&&p.cycle?cycleChoice():null;
 const t=review||(!b?tasks[0]:null);
 const r=!t&&!b?ranked()[0]:null;
 const bound=b?Math.floor((b.minutes*60-cycleSeconds(b))/60):t?Math.floor(t.minutes):a.minutes;
 const minutes=Math.max(0,Math.min(a.minutes,c.free,c.goal,bound));
 if(!minutes)return {kind:'limit',minutes:0,reason:'O bloco restante tem menos de um minuto. Use os controles do ciclo para encerrá-lo.',advice:a};
 return {kind:t?'task':b?'cycle':r?'topic':'free',id:t?.id||b?.id||r?.t.id||'',course:t?.course||b?.course||r?.t.course||'',topic:t?.topic||b?.topic||r?.t.id||'',title:t?.title||b?.title||r?.t.name||'Estudo livre no Goodnotes',type:t?.type||'study',minutes,advice:a,reason:t?.type==='review'?'Revisão pendente priorizada, sem mover a agenda.':t?'Atividade existente, sem criar nova pendência.':b?'Bloco incompleto do ciclo, sem reordenar sua fila.':r?(p.history?'Prioridade do edital ajustada pelo tempo estudado recentemente.':'Prioridade do edital, sem usar o histórico recente.'):'Nenhum assunto cadastrado: começo livre.'};
}
function plan(){
 const p=prefs(),r=recommendation(),c=capacity(p),rest=routineDay().energy==='high'?10:5;
 if(!r.minutes)return {blocks:[],reason:r.reason,free:c.free,rest};
 if(db.tasks.some(t=>t.date===today()&&t.adaptive24===true))return {blocks:[],reason:'Já existe um plano sugerido adicionado hoje.',free:c.free,rest};
 if(pending().length)return {blocks:[],reason:'Há atividades pendentes. Priorize a fila existente; nenhum bloco extra será criado.',free:c.free,rest};
 if(p.cycle&&db.cycle.length)return {blocks:[],reason:'O ciclo está ativo. Use a próxima sessão sugerida em vez de duplicar sua fila na agenda.',free:c.free,rest};
 const topics=ranked(),known=db.courses.length>0;
 if(known&&!topics.length)return {blocks:[],reason:'Nenhum assunto elegível do edital para hoje.',free:c.free,rest};
 const blocks=[];let left=Math.max(0,c.free-c.tasks),goal=c.goal;
 for(let i=0;i<3&&left>0&&goal>0;i++){
  if(known&&!topics[i])break;
  const t=topics[i]?.t,n=Math.min(r.advice.minutes,left,goal);
  if(n<1)break;
  blocks.push({date:today(),title:t?.name||'Estudo livre no Goodnotes',course:t?.course||'',topic:t?.id||'',minutes:n});
  left-=n;goal-=n;if(left<=rest)break;left-=rest;
 }
 return {blocks,free:c.free,rest,reason:blocks.length?'Até três blocos, sem preencher toda a agenda. Pausas reservadas entre eles.':'Sem espaço para novos blocos.'};
}
function microSteps(r=recommendation(),style=prefs().style){
 if(!r.minutes)return [];
 const title=String(r.title||'Estudo livre').slice(0,100),tiny=r.minutes<=10;
 const kind=r.type==='review'?'review':style;
 const first='Abrir o Goodnotes e localizar '+title;
 const second=kind==='review'?'Recordar uma ideia de '+title+' antes de consultar; conferir na apostila':kind==='practice'?'Resolver '+(tiny?'uma questão':'até três questões')+' de '+title:'Ler '+(tiny?'um pequeno trecho':'um trecho curto de 1 a 3 páginas')+' de '+title;
 return [first,second,'Marcar o ponto de retomada no Goodnotes'].map(x=>x.slice(0,200));
}
function start(){
 if(!afTimerFresh())return;
 const r=recommendation();if(!r.minutes){toast(r.reason);return}
 startFor(r.course,r.topic,r.kind==='task'?r.id:'',r.minutes);
 if(r.kind==='cycle')focusCycle=r.id;
 minimal=db.daily21?.immersive!==false;
 startTimer();document.querySelector('[data-act=toggleTimer]')?.focus({preventScroll:true});
}
function editSteps(){
 const r=recommendation(),steps=microSteps(r);if(!steps.length){toast(r.reason);return}
 const date=today();
 modal('Personalizar micro-passos','<p class="muted">Edite ou deixe um campo vazio. Os passos são sugestões locais; não leem suas apostilas.</p>'+steps.map((s,i)=>field('Passo '+(i+1),'step'+i,s,'text','maxlength="200"')).join(''),f=>{
  if(today()!==date){toast('O dia mudou. Abra novamente a sugestão.');return false}
  const existing=new Set(dayMicros().map(x=>x.text));
  const add=[];for(let i=0;i<3;i++){const text=String(f.get('step'+i)||'').trim().slice(0,200);if(text&&!existing.has(text)){existing.add(text);add.push(text)}}
  if(db.adhd.micro.length+add.length>10000){toast('Limite de microtarefas atingido.');return false}
  for(const text of add)db.adhd.micro.push({id:id(),text,date,done:false});
  toast(add.length?'Micro-passos adicionados à lista de hoje.':'Nenhum novo passo para adicionar.');
  return true;
 },'Adicionar à lista');
}
function addPlan(){
 const preview=plan();if(!preview.blocks.length){toast(preview.reason);return}
 const signature=JSON.stringify(preview.blocks);
 const mins=preview.blocks.reduce((n,b)=>n+b.minutes,0),rest=(preview.blocks.length-1)*preview.rest;
 if(!confirm('Adicionar '+preview.blocks.length+' bloco(s) à agenda de hoje? '+mins+' min de estudo + '+rest+' min reservados para pausas. Nenhuma atividade será movida.'))return;
 const current=plan();if(JSON.stringify(current.blocks)!==signature||db.tasks.length+current.blocks.length>100000){toast('O plano mudou ou o limite foi atingido. Confira novamente.');return}
 for(const b of current.blocks)db.tasks.push({...b,id:id(),time:'',type:'study',priority:2,done:false,adaptive24:true});
 save();render();toast('Plano adicionado à agenda. Pausas são sugestões, não tarefas.');
}
function panel(){
 const p=prefs();if(!p.enabled)return;
 const root=document.getElementById('content'),r=recommendation(),c=capacity(p),a=plan(),period=periodAdvice(p);
 const el=document.createElement('section');el.className='card adaptive-card';el.id='adaptivePanel';
 const blockList=a.blocks.map(b=>'<div class="adaptive-plan-row"><span>'+esc(b.title)+'</span><span class="mono gold">'+b.minutes+' min</span></div>').join('');
 const total=a.blocks.reduce((n,b)=>n+b.minutes,0),rests=Math.max(0,a.blocks.length-1)*a.rest;
 el.innerHTML='<div class="tiny gold">SUGESTÃO ADAPTATIVA · OPCIONAL</div><h2>'+I('brain')+' '+esc(r.minutes?r.title:'Seu ritmo de hoje')+'</h2><p class="muted">'+esc(r.reason)+'</p>'+(r.minutes?'<div class="adaptive-actions"><button type="button" class="primary" data-adaptive="start">'+I('play')+' Estudar '+r.minutes+' min</button><button type="button" data-adaptive="steps">Personalizar passos</button></div>':'')+'<details><summary>Por que esta sugestão?</summary><p class="muted">'+esc(r.advice.reason)+'</p><p class="muted">Tempo diário informado: '+p.budget+' min · '+c.study+' min registrados · '+c.events+' min de compromissos pendentes · '+c.breaks+' min de pausas registradas. Meta restante: '+c.goal+' min.</p>'+(period?'<p class="muted">Entre horários com avaliações suficientes, '+period.label.toLowerCase()+' teve a maior média: '+period.avg.toFixed(1).replace('.',',')+'/5 ('+period.count+' avaliações). É uma observação, não uma previsão.</p>':'<p class="muted">Sem comparação confiável de horários no histórico recente.</p>')+'</details>'+(page!=='cycle'?'<details><summary>Planejar até três blocos</summary><p class="muted">'+esc(a.reason)+'</p>'+blockList+(a.blocks.length?'<p class="muted">'+total+' min líquidos + '+rests+' min de pausa entre blocos. Nada será criado sem confirmação.</p><button type="button" data-adaptive="plan">Adicionar plano à agenda</button>':'')+'</details>':'');
 const micros=dayMicros();if(micros.length){const details=document.createElement('details');const summary=document.createElement('summary');summary.textContent='Micro-passos de hoje ('+micros.filter(x=>x.done).length+'/'+micros.length+')';details.append(summary);for(const m of micros){const label=document.createElement('label');label.className='routine-check';const input=document.createElement('input');input.type='checkbox';input.className='check';input.dataset.adhdMicro=m.id;input.checked=m.done;const span=document.createElement('span');span.textContent=m.text;if(m.done)span.className='adhd-done';label.append(input,span);details.append(label)}el.append(details)}
 const target=page==='home'?(root.querySelector('.daily-extra')||root.querySelector('.adhd-panel')||root.querySelector('.hero')):root.querySelector('.stack>.card');
 if(target)target.after(el);else root.append(el);
}
function settings(){
 const p=prefs();const el=document.createElement('section');el.className='card adaptive-pref';el.id='adaptiveSettings';
 el.innerHTML='<h2>'+I('brain')+' Inteligência adaptativa</h2><p class="muted">Sugestões locais e transparentes. Nunca altera sua agenda, energia, metas ou ciclo sem uma ação sua.</p><form id="adaptiveForm" class="stack"><label class="row"><input class="check" name="enabled" type="checkbox" '+(p.enabled?'checked':'')+'>Mostrar sugestões adaptativas</label><label class="row"><input class="check" name="history" type="checkbox" '+(p.history?'checked':'')+'>Usar histórico real dos últimos 28 dias</label><label class="row"><input class="check" name="cycle" type="checkbox" '+(p.cycle?'checked':'')+'>Sugerir blocos incompletos do ciclo (retoma parciais primeiro)</label><label for="adaptiveBudget">Tempo diário disponível, incluindo pausas (min)</label><input id="adaptiveBudget" name="budget" type="number" min="5" max="240" step="1" required value="'+p.budget+'"><label for="adaptiveStyle">Micro-passos preferidos</label><select id="adaptiveStyle" name="style">'+[['read','Leitura'],['review','Revisão ativa'],['practice','Prática com questões']].map(([k,l])=>'<option value="'+k+'" '+(p.style===k?'selected':'')+'>'+l+'</option>').join('')+'</select><p class="muted">A energia informada hoje tem prioridade. As sugestões não são avaliações clínicas. Você pode estudar com os controles anteriores mesmo quando não há uma sugestão.</p><button type="submit" class="primary">Salvar preferências adaptativas</button></form>';
 document.getElementById('content').append(el);
}
const oldRender=render;
render=function(){const prev=document.querySelector('#adaptivePanel');const key=d=>d.querySelector('summary')?.textContent.trim().replace(/\s*\(\d+\/\d+\)$/,'');const opened=new Map(prev&&prev.dataset.page===page?[...prev.querySelectorAll('details:not(.journey-alternatives)')].map(d=>[key(d),d.open]):[]);oldRender();if(page==='settings')settings();else if(['home','week','cycle'].includes(page)){panel();const next=document.querySelector('#adaptivePanel');if(next){next.dataset.page=page;[...next.querySelectorAll('details')].forEach(d=>{if(opened.has(key(d)))d.open=opened.get(key(d))})}}};
document.addEventListener('click',e=>{const b=e.target.closest('[data-adaptive]');if(!b||b.disabled)return;if(b.dataset.adaptive==='start')afWithTimerLock(()=>start());else if(b.dataset.adaptive==='steps')editSteps();else if(b.dataset.adaptive==='plan')addPlan()});
document.addEventListener('submit',e=>{if(e.target.id!=='adaptiveForm')return;e.preventDefault();const f=new FormData(e.target),p={enabled:f.has('enabled'),history:f.has('history'),cycle:f.has('cycle'),budget:Number(f.get('budget')),style:f.get('style')};if(!validAdaptive24(p)){toast('Confira o tempo disponível.');return}db.adaptive24=p;save();render();toast('Preferências adaptativas salvas.')});
window.FocoAdaptive={recommendation,durationAdvice,periodAdvice,cycleChoice,capacity,plan,microSteps};
render();
})();
