/* FOCO V5 — camada de uso pensada para TDAH.
   Padrão: interface nova. "classica" devolve a interface V4.2 sem perder dados.
   Campos novos são opcionais e ficam nos registros existentes:
   tarefa.parou / topico.parou (onde parou), tarefa.guardada, tarefa.anterior, sessao.tarefa, db.foco5. */
(()=>{
'use strict';
const FLAG='foco.interface',DEVICE='foco.avisos';
const read=(k,d)=>{try{return localStorage.getItem(k)??d}catch{return d}},write=(k,v)=>{try{localStorage.setItem(k,v);return true}catch{return false}};
const MODO=read(FLAG,'nova'),V=window.FocoV5={on:MODO!=='classica',animum:MODO!=='classica'&&MODO!=='v5'}; // "v5" mantém as telas V5; o padrão abre o desenho Animum
const $r=()=>document.getElementById('content'),make=(tag,cls,html='')=>Object.assign(document.createElement(tag),{className:cls,innerHTML:html});
const clip=(s,n=160)=>String(s??'').trim().slice(0,n);
icons.mais='<circle cx="12" cy="5" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="12" cy="19" r="1"/>';
icons.captura='<path d="M12 20h9"/><path d="M16.376 3.622a1 1 0 0 1 3.002 3.002L7.368 18.635a2 2 0 0 1-.855.506l-2.872.838a.5.5 0 0 1-.62-.62l.838-2.872a2 2 0 0 1 .506-.854z"/>';
icons.ajuda='<circle cx="12" cy="12" r="10"/><path d="m4.93 4.93 4.24 4.24"/><path d="m14.83 9.17 4.24-4.24"/><path d="m14.83 14.83 4.24 4.24"/><path d="m9.17 14.83-4.24 4.24"/><circle cx="12" cy="12" r="4"/>';

/* ---------- fila única: a mesma ordem decide a próxima ação e as sugestões ---------- */
V.queue=()=>pending().slice().sort((a,b)=>Number(b.date===today())-Number(a.date===today())||Number(b.type==='review')-Number(a.type==='review')||b.priority-a.priority||(a.time||'99').localeCompare(b.time||'99')||b.date.localeCompare(a.date));
V.next=()=>V.queue()[0]||null;
const other=()=>{const t=db.timer,now=t?.task||V.next()?.id;return V.queue().find(x=>x.id!==now&&x.topic!==(t?.topic||V.next()?.topic||'-'))||V.queue().find(x=>x.id!==now)||null};

/* ---------- revisões: uma de cada vez, com teto diário ---------- */
const STEPS=[1,7,15,30,60];
const limit=()=>{const n=db.foco5?.revisoesDia;return Number.isInteger(n)&&n>=1&&n<=30?n:5};
function reviewDate(days,courseId){
 const exam=course(courseId)?.exam,load=new Map();for(const t of db.tasks)if(t.type==='review'&&!t.done)load.set(t.date,(load.get(t.date)||0)+1);
 let d=plusDays(today(),days);for(let i=0;i<60&&(load.get(d)||0)>=limit();i++)d=plusDays(d,1);
 return exam&&exam>today()&&d>=exam?null:d;
}
function scheduleReview(t,days,previous=''){
 if(!t||db.tasks.some(x=>x.type==='review'&&!x.done&&x.topic===t.id)||db.tasks.length>=100000)return null;
 const date=reviewDate(days,t.course);if(!date)return null;
 const row={id:id(),title:'Revisão · '+t.name,date,time:'',course:t.course,topic:t.id,type:'review',minutes:15,priority:2,done:false,...(previous?{anterior:previous}:{})};db.tasks.push(row);return row;
}
/* nota: facil avança uma etapa, esforco mantém o ritmo, esqueci volta para amanhã */
function nextReview(task,grade='esforco'){
 const t=topic(task.topic);if(!t)return null;
 const done=db.tasks.filter(x=>x.type==='review'&&x.done&&x.topic===t.id&&x.esqueci!==true).length;
 if(grade==='esqueci')task.esqueci=true;
 return scheduleReview(t,grade==='esqueci'?1:STEPS[Math.min(STEPS.length-1,Math.max(1,done)+(grade==='facil'?1:0))],task.id);
}
const oldTopicStatus=setTopicStatus;
setTopicStatus=function(t,s){
 if(!V.on)return oldTopicStatus(t,s);
 const old=t.status;t.status=s;
 if(db.settings.autoReview&&old==='new'&&s!=='new'&&!t.reviewCreated){const r=scheduleReview(t,1);t.reviewCreated=true;toast(r?'Primeira revisão marcada para '+fmtDate(r.date)+'. A próxima depende de como você lembrar.':'Assunto atualizado.')}
};
document.addEventListener('change',e=>{
 const k=e.target.dataset?.toggle;if(!V.on||!k)return;const t=db.tasks.find(x=>x.id===k);if(!t||t.type!=='review')return;
 if(t.done){const r=nextReview(t);if(r){save();render();toast('Revisão feita. Próxima em '+fmtDate(r.date)+'.')}}
 else{const r=db.tasks.find(x=>x.anterior===t.id&&!x.done);if(r){db.tasks=db.tasks.filter(x=>x!==r);save();render()}}
});

/* ---------- avisos: som, vibração e notificação ---------- */
const alerts=()=>{try{return {som:true,vibrar:true,notificar:false,...JSON.parse(read(DEVICE,'{}'))}}catch{return {som:true,vibrar:true,notificar:false}}};
let audio=null;
/* o aviso é um som gravado (assets/som/aviso.mp3), lido uma vez e guardado pronto; sem ele, as notas geradas assumem */
let gravado=null,lendo=null;
const leAviso=ctx=>lendo??=fetch('assets/som/aviso.mp3').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(b=>new Promise((ok,no)=>{const p=ctx.decodeAudioData(b,ok,no);p?.then?.(ok,no)})).then(b=>gravado=b).catch(()=>{lendo=null;return null});
V.leAviso=leAviso;
const unlock=()=>{if(!alerts().som)return;try{audio??=new (window.AudioContext||window.webkitAudioContext)();if(audio.state==='suspended')audio.resume().catch(()=>{});leAviso(audio)}catch{}};
/* o aviso precisa vencer a música: passa por compressor e limitador. Nível 1 é suave, 2 é alto (padrão) e 3 é muito alto. */
let vozes=[],volta=0;
function calaAviso(){clearTimeout(volta);volta=0;for(const o of vozes)try{o.stop()}catch{}vozes=[]}
function somAviso(ctx,saida,nivel=2,up=true,som=null){
 const N=[0,{v:.34,r:1,x:1.1},{v:.95,r:2,x:2.6},{v:1.25,r:3,x:5}][nivel]||{v:.95,r:2,x:2.6},ent=ctx.createGain(),com=ctx.createDynamicsCompressor(),cur=ctx.createWaveShaper(),fim=ctx.createGain();
 com.threshold.value=-20;com.knee.value=8;com.ratio.value=nivel>1?14:3;com.attack.value=.002;com.release.value=.16;
 cur.curve=Float32Array.from({length:1025},(_,i)=>Math.tanh((i/512-1)*N.x)/Math.tanh(N.x));cur.oversample='2x';fim.gain.value=nivel>1?.88:.7;ent.gain.value=N.v;ent.connect(com).connect(cur).connect(fim).connect(saida);
 if(som){const L=[],t0=ctx.currentTime+.03,p=som.duration*.8;ent.gain.value=[0,1,3.2,4.6][nivel]||2.6;for(let r=0;r<N.r;r++){const o=ctx.createBufferSource();o.buffer=som;o.connect(ent);o.start(t0+r*p);L.push(o)}return{vozes:L,dura:(N.r-1)*p+som.duration+.1}}
 const L=[],notas=up?[659.25,880,1174.66]:[1174.66,880,1318.51],passo=.2,bloco=1.25,t0=ctx.currentTime+.04;
 for(let r=0;r<N.r;r++)notas.forEach((f,i)=>{const s=t0+r*bloco+i*passo,d=i===2?1:.5;[[1,.62],[2,.5],[3,.34],[4.02,.16]].forEach(([m,a])=>{const o=ctx.createOscillator(),g=ctx.createGain();o.type='sine';o.frequency.value=f*m;g.gain.setValueAtTime(0,s);g.gain.linearRampToValueAtTime(a,s+.012);g.gain.exponentialRampToValueAtTime(.0008,s+d/(.7+m*.3));o.connect(g).connect(ent);o.start(s);o.stop(s+d+.05);L.push(o)})});
 return{vozes:L,dura:(t0-ctx.currentTime)+(N.r-1)*bloco+1.5}
}
V.somAviso=somAviso;
function chime(up=true){
 if(!audio)return false;const a={nivel:2,insistir:false,calar:true,...alerts()},toca=()=>{try{if(navigator.audioSession)navigator.audioSession.type='transient'}catch{}const r=somAviso(audio,audio.destination,a.nivel,up,gravado);vozes=r.vozes;return r.dura};
 /* outro app com som pode ter interrompido o áudio da página: retoma antes de tocar */
 if(audio.state!=='running'){const p=audio.resume?.();if(!p)return false;p.then(()=>{if(audio.state==='running')toca()}).catch(()=>{})}
 const dura=audio.state==='running'?toca():4;
 document.dispatchEvent(new CustomEvent('foco-aviso',{detail:{ms:dura*1000,calar:a.calar}}));return true;
}
/* repetir até a pessoa tocar na tela, no máximo seis vezes */
function insiste(up,n=6){clearTimeout(volta);if(n<1||!alerts().insistir)return;volta=setTimeout(()=>{chime(up);insiste(up,n-1)},7000)}
for(const t of ['pointerdown','keydown'])document.addEventListener(t,()=>{if(volta)calaAviso()},{capture:true,passive:true});
async function notify(title,body){
 if(!alerts().notificar||!('Notification' in window)||Notification.permission!=='granted'||document.visibilityState==='visible')return;
 const opt={body,tag:'foco-sessao',renotify:true,requireInteraction:true,vibrate:[160,90,160],icon:'assets/brand/animum-192.png',badge:'assets/brand/animum-192.png',data:{url:location.href.split('#')[0]+'#foco'}};
 try{const r=await navigator.serviceWorker?.getRegistration();if(r)await r.showNotification(title,opt);else new Notification(title,opt)}catch{}
}
function alertEnd(title,body,up=true){const a=alerts();if(a.som){calaAviso();chime(up);insiste(up)}if(a.vibrar)try{navigator.vibrate?.([160,90,160])}catch{}notify(title,body)}
V.alert=alertEnd;

/* ---------- janela própria, independente dos formulários existentes ---------- */
const box=document.createElement('dialog');box.id='focoV5Dialog';box.setAttribute('aria-labelledby','focoV5Title');document.body.append(box);
let boxState=null;
function open(html,state={}){boxState=state;box.innerHTML=html;if(!box.open)box.showModal();box.scrollTop=0}
function close(){boxState=null;if(box.open)box.close()}
box.addEventListener('close',()=>{boxState=null});
const act=(a,label,cls='',extra='')=>'<button type="button" class="'+cls+'" data-v5="'+a+'" '+extra+'>'+label+'</button>';
const title=(t,k='')=>'<div class="v5-dialog-head"><div>'+(k?'<div class="tiny gold">'+k+'</div>':'')+'<h2 id="focoV5Title">'+esc(t)+'</h2></div>'+act('close',I('x'),'ghost','aria-label="Fechar"')+'</div>';
const minutesText=s=>s<60?Math.floor(s)+' s':Math.round(s/60)+' min';
const spent=k=>db.sessions.filter(s=>s.tarefa===k).reduce((n,s)=>n+s.seconds,0);

/* ---------- fim da sessão ---------- */
const oldFinish=finishTimer;
finishTimer=function(auto=false){
 const t=db.timer&&{...db.timer},before=db.sessions.length;
 if(!V.on||!t)return oldFinish(auto);
 const mode=db.daily21?.finish||'stop',reached=auto&&t.mode==='countdown'&&currentElapsed()>=t.target;
 oldFinish(auto);
 if(t.kind==='break'){if(db.timer?.id===t.id)return;if(reached)alertEnd('Pausa concluída','Seu próximo passo está pronto.',true);breakEnd();return}
 if(reached)alertEnd('Tempo de estudo concluído','Registrado. Escolha continuar, pausar ou concluir.',false);
 if(db.timer)return; // continuar em tempo livre ou pausa automática
 const s=db.sessions.length>before?db.sessions.find(x=>x.id===t.id):null;if(!s)return;
 minimal=false;if(page==='focus')render();
 sessionEnd(t,s,reached&&mode==='stop');
};
function sessionEnd(t,s,reached){
 if(V.fim)return V.fim(t,s,reached);
 const task=db.tasks.find(x=>x.id===t.task),top=topic(t.topic),name=task?.title||top?.name||'Estudo livre',total=task?spent(task.id):0,rest=suggestedBreak(s.seconds,routineDay().energy||'normal');
 open(title(reached?'Tempo concluído':'Sessão registrada',esc(name))+
 '<p class="v5-big mono">'+minutesText(s.seconds)+'</p>'+
 (task?'<p class="muted">Previsto: '+task.minutes+' min · já estudados nesta tarefa: '+minutesText(total)+'</p>':'')+
 '<div class="field"><label for="v5Stop">Onde você parou? <span class="muted">(opcional)</span></label><input id="v5Stop" maxlength="160" autocomplete="off" placeholder="Ex.: página 12, art. 5º" value="'+esc(task?.parou||top?.parou||'')+'"></div>'+
 (task?.type==='review'?'<fieldset class="v5-grade"><legend>Como foi lembrar?</legend>'+[['facil','Fácil'],['esforco','Com esforço'],['esqueci','Esqueci']].map(([k,l])=>'<label><input type="radio" name="v5Grade" value="'+k+'" '+(k==='esforco'?'checked':'')+'><span>'+l+'</span></label>').join('')+'</fieldset>':'')+
 '<div class="v5-choices">'+(task&&!task.done?act('done',I('check')+' Terminei esta tarefa','primary'):'')+act('more',I('play')+' Mais 5 min',task&&!task.done?'':'primary')+act('rest',I('clock')+' Pausa de '+rest+' min')+act('later',task&&!task.done?'Continuar depois':'Fechar','ghost')+'</div>',{kind:'end',t,rest});
}
function keepStop(){
 const st=boxState,text=clip(document.getElementById('v5Stop')?.value);if(!st?.t)return;
 const task=db.tasks.find(x=>x.id===st.t.task),top=topic(st.t.topic),target=task||top;
 if(target){if(text)target.parou=text;else delete target.parou}else if(text)db.notes.push({id:id(),text:'Parei em: '+text,date:today()});
}
function breakEnd(){
 if(V.fimPausa)return V.fimPausa();
 const t=V.next();open(title('Pausa concluída','PRONTO PARA VOLTAR')+(t?'<p>Próximo passo: <strong>'+esc(t.title)+'</strong></p>'+(t.parou?'<p class="muted">Você parou em: '+esc(t.parou)+'</p>':''):'<p>Comece com um trecho pequeno no Goodnotes.</p>')+'<div class="v5-choices">'+act('resume',I('play')+' Voltar por 5 min','primary')+act('rest',I('clock')+' Mais 3 min')+act('close','Encerrar por agora','ghost')+'</div>',{kind:'break',rest:3});
}
function study(minutes,task,course_='',topic_=''){
 if(db.timer)return;startFor(task?.course||course_,task?.topic||topic_,task?.id||'',minutes);minimal=db.daily21?.immersive!==false;startTimer();document.querySelector('[data-act=toggleTimer]')?.focus({preventScroll:true});
}

/* ---------- travei ---------- */
function stuck(){
 const t=db.timer,task=db.tasks.find(x=>x.id===(t?.task||V.next()?.id)),name=task?.title||topicName(t?.topic)||'sua apostila',alt=other();
 open(title('Travou? Acontece.','ESCOLHA UMA SAÍDA')+'<p class="muted">Não precisa resolver tudo. Só o próximo movimento.</p><div class="v5-choices v5-stack">'+
 act('tiny','<strong>Um passo menor</strong><small>Abrir '+esc(name)+' e ler um parágrafo. 2 minutos.</small>')+
 (alt?act('switch','<strong>Trocar de assunto</strong><small>'+esc(alt.title)+'</small>','','data-id="'+esc(alt.id)+'"'):'')+
 act('rest','<strong>Pausa curta</strong><small>3 minutos longe da tela, água ou alongamento.</small>')+
 act('capture','<strong>Tirar da cabeça</strong><small>Anotar o que está puxando sua atenção.</small>')+'</div>',{kind:'stuck',rest:3});
}

/* ---------- captura rápida ---------- */
function capture(){
 open(title('Guardar pensamento','CAPTURA RÁPIDA')+'<p class="muted">Escreva e volte ao estudo. Você organiza depois, na tela Hoje.</p><form id="v5Capture"><div class="field"><label for="v5Thought">O que passou pela cabeça?</label><textarea id="v5Thought" maxlength="1000" required></textarea></div><div class="v5-choices"><button type="submit" class="primary">Guardar</button></div></form>',{kind:'capture'});document.getElementById('v5Thought').focus();
}
document.addEventListener('submit',e=>{
 if(e.target.id==='v5Capture'){e.preventDefault();const text=clip(document.getElementById('v5Thought').value,1000);if(!text)return;db.notes.push({id:id(),text,date:today()});save();close();if(!db.timer||page!=='focus')render();toast('Guardado. Está na tela Hoje.')}
 if(e.target.id==='v5Settings'){
  e.preventDefault();const f=new FormData(e.target),n=Number(f.get('cap'));if(!Number.isInteger(n)||n<1||n>30){toast('Informe de 1 a 30 revisões por dia.');return}
  const a={som:f.has('som'),vibrar:f.has('vibrar'),notificar:f.has('notificar')};
  const done=()=>{write(DEVICE,JSON.stringify(a));db.foco5={...(db.foco5||{}),revisoesDia:n};save();render();toast('Avisos salvos neste aparelho.')};
  if(a.notificar&&'Notification' in window&&Notification.permission!=='granted')Notification.requestPermission().then(p=>{if(p!=='granted'){a.notificar=false;done();toast('O navegador não autorizou notificações. Som e vibração continuam.')}else done()}).catch(()=>{a.notificar=false;done()});
  else{if(a.notificar&&!('Notification' in window))a.notificar=false;done()}
 }
});

/* ---------- pendências antigas ---------- */
const late=()=>pending().filter(t=>t.date<today()),shelved=()=>db.tasks.filter(t=>t.guardada===true&&!t.done);
let undo=null;
function change(list,fn,message){undo=list.map(t=>[t.id,{date:t.date,time:t.time,guardada:t.guardada}]);list.forEach(fn);save();render();const el=document.getElementById('toast');toast(message);const b=make('button','v5-undo','Desfazer');b.type='button';b.dataset.v5='undo';el.append(' ',b);clearTimeout(toastTimeout);toastTimeout=setTimeout(()=>el.hidden=true,9000)}
function spread(){
 const list=late().sort((a,b)=>b.priority-a.priority||a.date.localeCompare(b.date)),load=new Map();for(const t of db.tasks)if(!t.done&&!guardada(t))load.set(t.date,(load.get(t.date)||0)+t.minutes);
 const plan=new Map();for(const t of list){const exam=course(t.course)?.exam,days=Array.from({length:7},(_,i)=>plusDays(today(),i)).filter(d=>!exam||exam<today()||d<exam);const d=(days.length?days:[today()]).sort((a,b)=>(load.get(a)||0)-(load.get(b)||0)||a.localeCompare(b))[0];plan.set(t.id,d);load.set(d,(load.get(d)||0)+t.minutes)}
 change(list,t=>{t.date=plan.get(t.id);t.time=''},list.length+' atividade(s) distribuída(s) nos próximos 7 dias.');
}

/* ---------- linhas de tarefa ---------- */
const tag=c=>{const x=course(c);if(!x||db.courses.length<2)return '';const s=clip(x.name.split(/\s[—–-]\s/)[0],60);return '<span class="v5-tag">'+esc(s.length>20?s.slice(0,19).trim()+'…':s)+'</span>'};
const shortDate=d=>dateObj(d).toLocaleDateString('pt-BR',{day:'numeric',month:'short'}).replace('.','');
const oldRow=taskRow;
taskRow=function(t){
 if(!V.on)return oldRow(t);
 const k=esc(t.id),n=esc(t.title),bits=[t.time?esc(t.time):'',t.type==='event'?'Compromisso':t.minutes+' min',t.type==='review'?'Revisão':'',t.date<today()&&!t.done?'de '+shortDate(t.date):''].filter(Boolean).join(' · ');
 return '<div class="task v5-task '+(t.done?'done':'')+'"><input class="check" type="checkbox" data-toggle="'+k+'" aria-label="Concluir '+n+'" '+(t.done?'checked':'')+'><div class="grow"><div class="task-title">'+n+'</div><div class="muted">'+tag(t.course)+bits+'</div>'+(t.parou&&!t.done?'<div class="v5-stop">Parou em: '+esc(t.parou)+'</div>':'')+'</div><div class="actions">'+(!t.done&&t.type!=='event'?btn('startTask','','play','ghost','data-id="'+k+'" aria-label="Preparar sessão: '+n+'" title="Preparar sessão de estudo"'):'')+
 '<details class="v5-menu"><summary aria-label="Mais opções: '+n+'">'+I('mais')+'</summary><div>'+btn('editTask','Editar','edit','ghost','data-id="'+k+'" aria-label="Editar '+n+'"')+(!t.done&&t.type!=='event'?act('tomorrow',I('calendar')+' Passar para amanhã','ghost','data-id="'+k+'"')+act('shelve',I('list')+' Guardar para depois','ghost','data-id="'+k+'"'):'')+btn('deleteTask','Excluir','trash','ghost danger','data-id="'+k+'" aria-label="Excluir '+n+'"')+'</div></details></div></div>';
};

/* ---------- tela Hoje ---------- */
const openFolds=new Map();
const fold=(key,label,nodes,cls='')=>{const d=make('details','card v5-fold '+cls);d.dataset.v5Fold=key;d.open=openFolds.get(key)===true;d.append(make('summary','','<span>'+label+'</span>'+I('editorial-down')));const b=make('div','v5-fold-body');b.append(...nodes.filter(Boolean));d.append(b);return d};
function homeV5(){
 const root=$r(),grid=root.querySelector('.ed-home-grid'),left=grid?.querySelector('.ed-home-left'),right=grid?.querySelector('.ed-home-right');if(!left||!right)return;
 const queue=[...left.children].find(n=>n.querySelector('h2')?.textContent.trim()==='Fila de estudos'),rhythm=right.querySelector('.daily-extra');
 // próxima ação
 const t=V.next(),hero=root.querySelector('.home-approved-left'),actions=hero?.querySelector('.home-approved-actions');
 if(actions&&!db.timer)actions.insertAdjacentHTML('beforeend',act('stuck',I('ajuda')+' Travei','ghost'));
 if(t?.parou&&!db.timer&&!db.daily21?.cycle)hero?.querySelector('.daily-action p')?.insertAdjacentHTML('afterend','<p class="v5-stop">Você parou em: <strong>'+esc(t.parou)+'</strong></p>');
 // meta mínima primeiro; o resto é bônus
 const metric=root.querySelector('.ed-hero-metric'),n=totalDay(today())+activeDay(today()),g=effectiveGoal()*60,m=Math.min(db.settings.minimum*60,g),ok=n>=m,bar=metric?.querySelector('.bar'),line=metric?.querySelector('.audit-time-goal'),pct=metric?.querySelector('.home-percent');
 if(bar&&line){const p=Math.min(100,Math.round((ok?n/g:n/m)*100));bar.classList.toggle('v5-ok',ok);const i=bar.querySelector('i');if(i)i.style.width=p+'%';if(bar.hasAttribute('aria-valuenow')){bar.setAttribute('aria-valuenow',String(p));bar.setAttribute('aria-label',ok?'Meta do dia':'Mínimo do dia')}line.textContent=ok?(n>=g?'Meta de '+Math.round(g/60)+' min alcançada':'Mínimo feito. O resto é bônus até '+Math.round(g/60)+' min'):'Mínimo do dia: '+Math.round(m/60)+' min';if(pct)pct.textContent=p+'%'}
 // fila curta
 if(queue){
  const todays=V.queue().filter(x=>x.date===today()),events=db.tasks.filter(x=>x.date===today()&&x.type==='event'&&!x.done),done=db.tasks.filter(x=>x.date===today()&&x.done),top=todays.slice(0,3),more=todays.slice(3);
  const card=make('section','card v5-queue','<div class="row between"><h2>Fila de hoje</h2>'+btn('newTask','Nova tarefa','plus','smallbtn ghost')+'</div>');
  card.append(make('div','',top.length?top.map(taskRow).join(''):'<p class="muted v5-empty">'+(done.length?'Tudo o que estava na fila foi feito.':'Nada marcado para hoje. Dá para começar livre ou planejar algo pequeno.')+'</p>'+(done.length?'':'<button type="button" data-nav="week">'+I('calendar')+' Planejar minha semana</button>')));
  if(events.length)card.append(make('div','v5-events',events.map(taskRow).join('')));
  if(more.length)card.append(fold('rest','Ver o resto · '+more.length,[make('div','',more.map(taskRow).join(''))],'v5-inner'));
  if(done.length)card.append(fold('done','Feitas hoje · '+done.length,[make('div','',done.map(taskRow).join(''))],'v5-inner'));
  queue.replaceWith(card);
  const old=late();
  if(old.length){
   const last=db.sessions.reduce((a,s)=>s.date>a?s.date:a,''),away=last&&last<plusDays(today(),-1);
   const c=make('section','card v5-back','<h2>'+(away?'Que bom que você voltou.':'Ficou de outros dias')+'</h2><p class="muted">Nada se perdeu e nada precisa ser feito de uma vez. '+(old.length===1?'Retome quando quiser.':'Escolha uma para recomeçar.')+'</p>'+V.queue().filter(x=>x.date<today()).slice(0,3).map(taskRow).join('')+'<div class="row v5-back-actions">'+act('spread',I('calendar')+' Distribuir na semana')+act('shelve-all','Guardar '+(old.length===1?'para depois':'as '+old.length),'ghost')+'</div>');
   away&&!top.length?card.before(c):card.after(c);
  }
 }
 const kept=shelved();if(kept.length)left.append(fold('kept','Guardadas para depois · '+kept.length,[make('div','',kept.map(x=>'<div class="task v5-task"><div class="grow"><div class="task-title">'+esc(x.title)+'</div><div class="muted">'+tag(x.course)+x.minutes+' min</div></div>'+act('unshelve','Trazer para hoje','','data-id="'+esc(x.id)+'"')+'</div>').join(''))]));
 const notes=db.notes.slice().reverse();if(notes.length)left.append(fold('notes','Pensamentos para organizar · '+notes.length,[make('div','',notes.slice(0,20).map(x=>'<div class="task v5-task"><div class="grow"><div class="task-title">'+esc(x.text)+'</div><div class="muted">'+shortDate(x.date)+'</div></div><div class="actions">'+act('note-task','Virar tarefa','','data-id="'+esc(x.id)+'"')+act('note-drop',I('trash'),'ghost','data-id="'+esc(x.id)+'" aria-label="Apagar pensamento"')+'</div></div>').join(''))]));
 // ferramentas preservadas, fora do caminho
 const adaptive=right.querySelector('#adaptivePanel'),keep=new Set([...left.querySelectorAll('.v5-queue,.v5-back,.v5-fold')]);adaptive?.querySelector('.home-approved-suggestion')?.remove();
 const rest=[...left.children].filter(x=>!keep.has(x));const extra=[...right.children].filter(x=>x!==rhythm&&!x.matches('#rewardHome,.atlas-today-mission,.atlas-today-grid'));
 if(rest.length||extra.length)left.append(fold('tools','Mais ferramentas de hoje',[...rest,...extra],'v5-tools'));
 const state=rhythm?.querySelector('.row.between .muted');if(state&&/^Não informada/.test(state.textContent))state.textContent='Energia não informada';
}

/* ---------- navegação em quatro áreas ---------- */
const AREAS=[['home','Hoje','home',['home']],['focus','Foco','timer',['focus']],['calendar','Plano','calendar',['calendar','week','cycle','reviews','routine']],['courses','Edital','book',['courses','errors','stats']]];
const TABS={calendar:[['calendar','Agenda'],['cycle','Ciclo'],['reviews','Revisões'],['routine','Rotina']],courses:[['courses','Concursos'],['errors','Erros'],['stats','Progresso']]};
const lastIn={};
function navV5(){
 const area=AREAS.find(a=>a[3].includes(page));if(area)lastIn[area[0]]=page==='week'?'calendar':page;
 const items=m=>AREAS.map(([k,l,i,pages])=>{const on=pages.includes(page);return '<button type="button" data-nav="'+(on?k:lastIn[k]||k)+'" data-v5-area="'+k+'" class="'+(on?'active':'')+'" '+(on?'aria-current="page"':'')+'>'+I(i)+'<span>'+l+'</span></button>'}).join('');
 const nav=document.getElementById('nav'),mobile=document.getElementById('mobileNav');nav.innerHTML=items();mobile.innerHTML=items();
 const tabs=area&&TABS[area[0]];$r().querySelector('.v5-tabs')?.remove();
 if(tabs)$r().insertAdjacentHTML('afterbegin','<nav class="v5-tabs" aria-label="'+area[1]+'">'+tabs.map(([k,l])=>{const on=page===k||k==='calendar'&&page==='week';return '<button type="button" data-nav="'+k+'" '+(on?'aria-current="page"':'')+'>'+l+'</button>'}).join('')+'</nav>');
 const crumb=document.getElementById('crumb');if(crumb)crumb.textContent=(area?area[1]:'Meus Mapas')+(area&&area[3].length>1?' / '+({calendar:'Agenda',week:'Semana',cycle:'Ciclo',reviews:'Revisões',routine:'Rotina',courses:'Concursos',errors:'Caderno de erros',stats:'Progresso'})[page]:area?'':' / '+({settings:'Configurações',more:'Mais ferramentas'})[page]);
}

/* ---------- Foco, Semana, Concursos, Progresso e Configurações ---------- */
function focusV5(){
 const root=$r(),s=root.querySelector('.rfc-timer');if(!s)return;
 s.querySelector('.timeractions')?.insertAdjacentHTML('beforeend',act('stuck',I('ajuda')+' Travei','ghost v5-stuck'));
 if(db.env22?.visual===undefined||db.env22.visual==='legacy')s.classList.add('v5-no-bar');
 if(!minimal&&!db.timer){const nodes=[s.querySelector('.rfc-setup'),s.querySelector('.rfc-clock-mode'),s.querySelector('.rfc-focus-aux'),s.querySelector('.rfc-timer-note')].filter(Boolean);if(nodes.length)s.append(...nodes)}
 const body=root.querySelector('#integrated-focus .lab-grid');if(body)for(const c of body.children)if(c.querySelector('h2')?.textContent.trim()==='Pensamentos guardados')c.hidden=true;
 const d=root.querySelector('#integrated-focus details');if(d&&!d.dataset.v5){d.dataset.v5='1';d.open=openFolds.get('focus-context')===true;d.dataset.v5Fold='focus-context'}
}
function weekV5(){
 const w=$r().querySelector('#integrated-week');if(!w)return;
 const cards=[...w.children],preview=cards.find(c=>c.querySelector('h2')?.textContent.trim()==='Prévia da próxima semana'),head_=w.querySelector('.integrated-heading');if(!preview)return;
 const h=preview.querySelector('h2');h.textContent='Seu plano da semana';h.insertAdjacentHTML('afterend','<p class="muted">Sugestão pronta. Desmarque o que não quiser e confirme.</p>');
 const tools=cards.filter(c=>c!==preview&&c!==head_),classic=$r().querySelector('#r05ClassicPlan'),after=[...$r().children].filter(c=>c!==w&&c.matches('#adaptivePanel,#foManualPlan,.ed-analysis,.stack')||c.parentElement?.matches?.('.stack')&&false);
 for(const d of preview.querySelectorAll('.lab-day')){const b=d.querySelector('strong'),k=d.querySelector('[data-plan-free]')?.dataset.planFree;if(b&&k)b.textContent=dateObj(k).toLocaleDateString('pt-BR',{weekday:'short',day:'2-digit',month:'2-digit'}).replace('.','')}
 w.prepend(preview);head_?.remove();preview.after(fold('week-adjust','Ajustar o plano',tools,'v5-tools'));
 const stack=w.closest('.stack')||w.parentElement,others=[...stack.children].filter(c=>c!==w&&!c.matches('.pageheading,.v5-tabs,.ed-view'));const extra=[classic,...others.filter(c=>c!==classic)].filter(Boolean);
 if(extra.length)w.after(fold('week-more','Outras formas de planejar',extra,'v5-tools'));
}
function coursesV5(){
 const a=$r().querySelector('#integrated-courses'),stack=$r().querySelector(':scope > .stack');if(!a||!stack||!db.courses.length)return;
 const first=a.querySelector('.integrated-accent'),rest=[...a.children].filter(c=>c!==first);if(first){stack.before(a)}if(rest.length){const f=fold('course-analysis','Análise, prioridades e importação',rest,'v5-tools');stack.after(f);f.classList.add('foco-integrated','lab-shell')}
}
function statsV5(){
 const o=$r().querySelector('[data-final-panel=overview]');if(!o)return;
 const rows=db.tasks.filter(t=>t.done&&t.type!=='event').map(t=>({t,real:spent(t.id)/60})).filter(x=>x.real>=1).slice(-30);
 const est=rows.reduce((n,x)=>n+x.t.minutes,0),real=rows.reduce((n,x)=>n+x.real,0),k=est?real/est:0,c=make('section','card v5-estimate','<h2>Previsto e realizado</h2>'+(rows.length<3?'<p class="muted">Aparece depois de 3 tarefas concluídas com cronômetro ('+rows.length+' até agora). Ajuda a calibrar quanto tempo reservar.</p>':'<p class="v5-big mono">'+k.toFixed(1).replace('.',',')+'×</p><p class="muted">'+(k>1.15?'Suas tarefas costumam levar mais do que o previsto. Reserve cerca de '+Math.round(25*k/5)*5+' min para o que parece de 25.':k<.85?'Você costuma terminar antes do previsto. Dá para reservar menos tempo.':'Sua previsão está próxima do tempo real.')+' Base: '+rows.length+' tarefas.</p>'+rows.slice(-5).reverse().map(x=>{const m=Math.max(x.t.minutes,x.real);return '<div class="v5-est"><span>'+esc(x.t.title)+'</span><i style="width:'+Math.max(2,x.t.minutes/m*100)+'%"></i><i class="real" style="width:'+Math.max(2,x.real/m*100)+'%"></i><small class="muted">previsto '+x.t.minutes+' · real '+Math.round(x.real)+' min</small></div>'}).join('')));o.append(c);
}
function settingsV5(){
 const ui=$r().querySelector('[data-setting-pane=interface]'),rh=$r().querySelector('[data-setting-pane=rhythm]'),st=$r().querySelector('[data-setting-pane=study]');
 if(ui){const c=make('section','card v5-interface','<h2>Versão da interface</h2><p class="muted">'+(V.on?'Você usa a interface nova: quatro áreas, telas mais curtas e avisos no fim da sessão. A anterior continua disponível, com os mesmos dados.':'Você usa a interface anterior. Seus dados são os mesmos nas duas.')+'</p>'+act('switch-ui',V.on?'Usar a interface anterior':'Usar a interface nova',V.on?'':'primary'));ui.querySelector('.final-section-title')?.after(c)}
 if(!V.on)return;
 if(rh){const a=alerts(),row=(k,l,d)=>'<label class="v5-switch"><input class="check" type="checkbox" name="'+k+'" '+(a[k]?'checked':'')+'><span><strong>'+l+'</strong><small class="muted">'+d+'</small></span></label>';
  rh.querySelector('.final-section-title')?.after(make('section','card v5-alerts','<h2>Avisos e revisões</h2><form id="v5Settings" class="stack">'+row('som','Som no fim','Três notas suaves ao terminar estudo ou pausa.')+row('vibrar','Vibração','Funciona no Android. O iPhone e o iPad não permitem.')+row('notificar','Notificação','Aparece com o app em segundo plano, se o sistema não o suspender.')+'<div class="field"><label for="v5Cap">Máximo de revisões por dia</label><input id="v5Cap" name="cap" type="number" min="1" max="30" required value="'+limit()+'"><small class="muted">Passando disso, a revisão vai para o dia seguinte.</small></div><div class="row"><button type="submit" class="primary">Salvar avisos</button>'+act('test','Testar aviso')+'</div></form>'))}
 const label=st?.querySelector('[name=autoReview]')?.closest('label');if(label)for(const n of label.childNodes)if(n.nodeType===3&&/revis/i.test(n.textContent))n.textContent=' Marcar a primeira revisão ao estudar um tópico (as próximas seguem como você lembrar)';
}
const WORDS=new Map([['Cobertura ponderada','Edital visto'],['Cobertura declarada','Edital visto'],['Domínio ponderado','Já domino'],['Domínio declarado','Já domino'],['Com registro de estudo','Assuntos com estudo'],['COBERTURA DO EDITAL','TÓPICOS DOMINADOS'],['Cobertura do edital','Tópicos dominados'],['Matriz de cobertura','Cobertura por matéria'],['Meus Erros','Caderno de erros'],['Ajustes','Configurações']]);
function words(){
 const w=document.createTreeWalker($r(),NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const s=n.textContent.trim();if(WORDS.has(s))n.textContent=n.textContent.replace(s,WORDS.get(s));else if(s.startsWith('A programação automática original de 1, 7, 15'))n.textContent='Cada revisão feita marca a próxima. O intervalo cresce quando você lembra bem e encurta quando esquece.';else if(s.startsWith('Hipótese inicial de '))n.textContent=n.textContent.replace('Hipótese inicial de ','Estimativa: ')}
}

/* ---------- montagem ---------- */
const top=document.querySelector('.topbar>.row:last-child'),cap=make('button','ghost smallbtn v5-capture',I('captura')+'<span>Anotar</span>');cap.type='button';cap.dataset.v5='capture';cap.setAttribute('aria-label','Guardar pensamento');cap.title='Guardar pensamento';cap.hidden=!V.on;top.querySelector('#settingsButton')?.before(cap);
document.body.classList.toggle('v5',V.on);
const oldRender=render;let last='';
render=function(){
 const active=document.activeElement,key=active?.closest?.('[data-v5]')?.dataset.v5,kid=active?.dataset?.id,area=active?.dataset?.v5Area;
 if(last===page)for(const d of document.querySelectorAll('[data-v5-fold]'))openFolds.set(d.dataset.v5Fold,d.open);else openFolds.clear();last=page;
 oldRender();
 if(V.on){try{({home:homeV5,focus:focusV5,week:weekV5,courses:coursesV5,stats:statsV5})[page]?.();navV5();words()}catch(e){console.error('FOCO V5',e)}}
 if(page==='settings')settingsV5();
 if(active&&!active.isConnected&&document.activeElement===document.body){const n=area?document.querySelector('[data-v5-area='+area+']'):key?[...document.querySelectorAll('[data-v5]')].find(x=>x.dataset.v5===key&&x.dataset.id===kid):null;(n?.getClientRects().length?n:null)?.focus({preventScroll:true})}
};
/* ligar o áudio custa alguns quadros. Na Apple precisa ser no próprio toque; nos outros espera a animação do primeiro toque passar. */
const APPLE=/iPad|iPhone|iPod/.test(navigator.userAgent)||/^((?!Chrom|Android).)*Safari/.test(navigator.userAgent);
document.addEventListener('pointerdown',()=>{if(audio?.state==='running')return;APPLE?unlock():setTimeout(unlock,900)},{capture:true,passive:true});document.addEventListener('keydown',unlock,true);
document.addEventListener('click',e=>{const m=e.target.closest('.v5-menu');for(const d of document.querySelectorAll('.v5-menu[open]'))if(d!==m)d.open=false;if(m&&e.target.closest('.v5-menu button'))m.open=false});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){const d=document.querySelector('.v5-menu[open]');if(d){d.open=false;d.querySelector('summary').focus();e.stopPropagation()}}},true);
document.addEventListener('click',e=>{
 const b=e.target.closest('[data-v5]');if(!b||b.disabled)return;const a=b.dataset.v5,k=b.dataset.id,st=boxState,t=k&&db.tasks.find(x=>x.id===k),lock=fn=>afWithTimerLock(fn);
 switch(a){
 case 'close':close();break;
 case 'stuck':stuck();break;
 case 'capture':capture();break;
 case 'done':{keepStop();const x=db.tasks.find(y=>y.id===st?.t.task),g=box.querySelector('[name=v5Grade]:checked')?.value;let r=null;if(x){x.done=true;delete x.parou;if(x.type==='review')r=nextReview(x,g)}save();close();go('home');toast(r?'Feito. Próxima revisão em '+fmtDate(r.date)+'.':'Tarefa concluída. Um passo a menos.');break}
 case 'more':{keepStop();save();const s=st?.t,x=db.tasks.find(y=>y.id===s?.task);close();lock(()=>study(5,x,s?.course,s?.topic));break}
 case 'later':keepStop();save();close();render();break;
 case 'rest':{if(st?.kind==='end'){keepStop();save()}const n=st?.rest||3;close();lock(()=>{if(db.timer?.kind==='study'){oldFinish(false)}if(!db.timer){if(page!=='focus')go('focus');startTimer('break',n)}});break}
 case 'resume':{const x=V.next();close();lock(()=>study(5,x));break}
 case 'tiny':{const s=db.timer,x=s?null:V.next();close();if(s){if(!s.running)lock(()=>toggleTimer());if(page!=='focus')go('focus');toast('Só um parágrafo. O cronômetro segue com você.')}else lock(()=>study(2,x));break}
 case 'switch':close();lock(()=>{if(db.timer)oldFinish(false);if(t&&!db.timer)study(5,t)});break;
 case 'spread':spread();break;
 case 'shelve-all':change(late(),x=>{x.guardada=true},'Guardadas. Elas ficam em Hoje, fora da fila.');break;
 case 'shelve':if(t)change([t],x=>{x.guardada=true},'Guardada para depois.');break;
 case 'tomorrow':if(t)change([t],x=>{x.date=plusDays(today(),1);x.time=''},'Passou para amanhã.');break;
 case 'unshelve':if(t){delete t.guardada;t.date=today();t.time='';save();render();toast('De volta à fila de hoje.')}break;
 case 'undo':if(undo){for(const [i,v] of undo){const x=db.tasks.find(y=>y.id===i);if(x){x.date=v.date;x.time=v.time;if(v.guardada)x.guardada=true;else delete x.guardada}}undo=null;save();render();toast('Desfeito.')}break;
 case 'note-task':{const n=db.notes.find(x=>x.id===k);if(n){db.tasks.push({id:id(),title:clip(n.text),date:today(),time:'',course:'',topic:'',type:'study',minutes:15,priority:2,done:false});db.notes=db.notes.filter(x=>x!==n);save();render();toast('Virou tarefa de hoje.')}break}
 case 'note-drop':if(confirm('Apagar este pensamento?')){db.notes=db.notes.filter(x=>x.id!==k);save();render()}break;
 case 'test':unlock();setTimeout(()=>{const ok=chime(false);try{navigator.vibrate?.([160,90,160])}catch{}toast(ok?'Este é o aviso de fim de sessão.':'O som está desligado ou bloqueado neste aparelho.')},120);break;
 case 'switch-ui':if(db.timer){toast('Encerre a sessão aberta antes de trocar a interface.');return}if(write(FLAG,V.on?'classica':'nova')){sessionStorage.setItem('foco.v5.retorno','settings');location.reload()}break;
 }
});
/* artes offline: baixa miniaturas aos poucos, sem travar a instalação */
async function warmArt(wait=60){
 try{if(!navigator.onLine||navigator.connection?.saveData||!navigator.serviceWorker?.controller||db.timer)return;
 const c=await caches.open('foco-tdah-artes-v6'),ids=[...Array.from({length:96},(_,i)=>'medal-'+(i+1)),...Array.from({length:18},(_,i)=>'identity-'+(i+1)),...Array.from({length:24},(_,i)=>'spec-'+(i+1)),...Array.from({length:12},(_,i)=>'special-'+(i+1)),...FocoAtlasCatalog.missions.map(x=>'mission-'+x.id)].map(i=>'assets/atlas-v5/mini/'+i+'.webp');
 if(V.animum)ids.unshift(...['hoje_f','hoje_d','sol',...['farol','fogueira','barco','lua','lanterna','compasso','planeta'].map(k=>'hoje-'+k),...Object.keys(window.AnimumOrgaos?.temas||{}).filter(k=>k!=='federal').map(k=>'orgao-'+k),'tela-edital','tela-rev','tela-conq','tela-mis',...['5','15','25','50','90','pausa'].flatMap(k=>['luz-'+k,'moldura-'+k]),...[0,1,2].map(k=>'expedicao-'+k),...Array.from({length:18},(_,k)=>'capa-'+(k+1))].map(k=>'assets/animum/'+k+'.webp'));
 for(const i of ids){const u=new URL(i,document.baseURI).href;if(db.timer||!navigator.onLine)return;if(!await c.match(u))await fetch(u).catch(()=>{});await new Promise(r=>setTimeout(r,wait))}}catch{}
}
V.warmArt=warmArt;setTimeout(()=>warmArt(),12000);
if(sessionStorage.getItem('foco.v5.retorno')){sessionStorage.removeItem('foco.v5.retorno');page='settings'}
render();
})();
