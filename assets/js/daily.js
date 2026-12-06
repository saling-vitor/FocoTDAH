/* V2.1: daily routines and optional focus tools; offline, no external services. */
(()=>{
'use strict';
const defaults=()=>({quick:5,immersive:true,autoPlan:false,finish:'stop',soft:false,reward:false,cycle:false,days:[]});
const prefs=()=>db.daily21&&validDaily21(db.daily21)?db.daily21:defaults();
const task=()=>pending().find(t=>t.date===today())||pending()[0]||null;
function block(){
 if(!prefs().cycle||!db.cycle.length)return null;
 return db.cycle.find(x=>cycleSeconds(x)<x.minutes*60)||db.cycle[0];
}
const recommended=()=>({low:10,normal:25,high:50})[routineDay().energy]||5;
const quickMinutes=()=>prefs().quick==='adaptive'?recommended():prefs().quick;
const focusButton=()=>document.querySelector('[data-act=toggleTimer]')?.focus({preventScroll:true});
function begin(minutes=5){
 if(db.timer){go('focus');minimal=prefs().immersive;if(!db.timer.running)toggleTimer();else render();focusButton();return}
 const b=block(),t=b?null:task();
 if(b&&db.cycle.every(x=>cycleSeconds(x)>=x.minutes*60)){db.cycleRound++;save()}
 const left=b?Math.max(1,Math.ceil((b.minutes*60-cycleSeconds(b))/60)):t?.minutes;
 const n=minutes==='planned'?(left||quickMinutes()):b?Math.min(minutes,left):minutes;
 startFor(b?.course||t?.course||'',b?.topic||t?.topic||'',t?.id||'',n);
 if(b)focusCycle=b.id;
 minimal=prefs().immersive;startTimer();focusButton();
}
function prepareDay(){
 const p=prefs(),d=today();
 if(!p.autoPlan||p.days.includes(d)||!storageOK)return;
 try{const current=JSON.parse(localStorage.getItem(KEY)||'null');if(current?.daily21?.days?.includes(d))return}catch{return}
 db.daily21={...p,days:[...p.days,d].sort().slice(-366)};
 if(!db.timer&&!routineDay().rest&&!db.tasks.some(t=>t.date===d)&&!pending().length&&!totalDay(d)&&db.tasks.length<100000){
  const b=block(),t=b?topic(b.topic):rankTopics('all')[0]?.t;
  db.tasks.push({id:id(),title:b?.title||t?.name||'Estudo livre no Goodnotes',date:d,time:'',course:b?.course||t?.course||'',topic:b?.topic||t?.id||'',type:'study',minutes:Math.max(1,Math.min(effectiveGoal(),quickMinutes())),priority:2,done:false});
 }
 save();
}
let observed=today();
function rollover(){if(observed!==today()){observed=today();prepareDay();if(page==='home'||page==='routine')render()}}
function split(){
 const t=task(),b=block(),title=(b?.title||t?.title||'Estudo livre').slice(0,110);
 const steps=['Abrir o Goodnotes e localizar '+title,'Ler um trecho curto de '+title+' (ex.: 1 a 3 páginas)','Recordar uma ideia sem consultar; marcar o próximo ponto'];
 const existing=new Set(dayMicros().map(x=>x.text));
 const add=steps.filter(x=>!existing.has(x)).slice(0,Math.max(0,10000-db.adhd.micro.length));
 for(const text of add)db.adhd.micro.push({id:id(),text,date:today(),done:false});
 save();render();document.querySelector('[data-ui-fold=home-routine]')?.setAttribute('open','');toast(add.length?'Micro-passos adicionados.':'Os passos já estão na lista ou o limite foi atingido.');
}
function summary(){
 const stack=document.querySelector('#content>.stack'),card=stack?.querySelector('.ui-summary');if(!card)return;
 const hero=stack.querySelector('.hero');if(hero){hero.classList.add('daily-hero');const h=hero.querySelector('h1');if(h)h.textContent='Hoje, um passo de cada vez.';const p=hero.querySelector('p');if(p)p.textContent='Estude no Goodnotes, no seu ritmo.';for(const b of hero.querySelectorAll('[data-act=startTask],[data-act=goFocus]'))b.remove()}
 const t=task(),b=block(),active=db.timer,n=totalDay(today()),g=effectiveGoal(),d=routineDay();
 const title=active?(active.kind==='break'?'Sua pausa':taskName(active.task)||topicName(active.topic)||db.cycle.find(x=>x.id===active.cycle)?.title||'Sua sessão'):b?.title||t?.title||'Estudo livre no Goodnotes';
 card.classList.add('daily-summary');
 card.innerHTML='<div class="daily-action"><div><div class="tiny gold">'+(active?'SESSÃO ABERTA':'PRÓXIMA AÇÃO')+'</div><h2>'+esc(title)+'</h2><p class="muted">'+(active?'Tempo registrado preservado.':b?'Próximo bloco do ciclo':t?esc(courseName(t.course))+' · '+t.minutes+' min planejados':'Sem precisar escolher matéria agora.')+'</p></div><button class="primary" data-daily="quick">'+I('play')+' '+(active?(active.running?'Voltar à sessão':'Retomar sessão'):'Só 5 minutos')+'</button></div><div class="daily-progress"><span class="mono">'+fmtMin(n)+' / '+g+' min</span><div class="bar" role="progressbar" aria-label="Meta diária" aria-valuemin="0" aria-valuemax="100" aria-valuenow="'+Math.min(100,Math.round(n/(g*60)*100))+'"><i style="width:'+Math.min(100,n/(g*60)*100)+'%"></i></div><span class="muted">'+(n>=g*60?'Meta alcançada':'Tempo líquido')+'</span></div>';
 const extra=document.createElement('section');extra.className='card daily-extra';
 const prev=routineDay(plusDays(today(),-1)),sessions=db.sessions.length;
 extra.innerHTML='<div class="row between"><b>Seu ritmo</b><span class="muted">'+(d.rest?'Descanso planejado':energyName(d.energy))+'</span></div><div class="row" role="group" aria-label="Energia de hoje">'+[['low','Baixa'],['normal','Moderada'],['high','Alta']].map(([k,l])=>'<button type="button" data-act="routineEnergy" data-energy="'+k+'" aria-pressed="'+(d.energy===k)+'">'+l+'</button>').join('')+(d.energy?'<button type="button" data-act="routineEnergy" data-energy="none">Limpar</button>':'')+'</div>'+(!active?'<div class="row"><button data-daily="split">Dividir tarefa</button><button data-daily="planned">'+I('play')+' '+(b||t?'Sessão planejada':quickMinutes()+' min')+'</button></div>':'')+(prefs().reward?'<p class="muted">Conquistas acumuladas: '+sessions+' sessões · '+Math.floor(sum(db.sessions)/60)+' minutos líquidos. Sem sequência a perder.</p>':'')+(prev.next?'<p class="muted">Passo de ontem: '+esc(prev.next)+'</p>':'')+'<details><summary>Preparar ou encerrar o dia</summary><div class="row"><button data-daily="ritualStart">Início</button><button data-daily="ritualEnd">Encerramento</button><button data-act="recoverMinimum">Meta mínima</button></div></details>';
 card.after(extra);
}
function settingsPanel(){
 const p=prefs();
 document.getElementById('content').insertAdjacentHTML('beforeend','<section class="card daily-prefs" aria-labelledby="dailyTitle"><h2 id="dailyTitle">Meu ritmo diário</h2><p class="muted">Automações opcionais, sem apagar ou transferir pendências.</p><form id="dailyForm" class="stack"><label for="dailyQuick">Duração sugerida sem tarefa</label><select id="dailyQuick" name="quick">'+[5,10,15,25,50,'adaptive'].map(v=>'<option value="'+v+'" '+(p.quick===v?'selected':'')+'>'+(v==='adaptive'?'Adaptar à energia':v+' min')+'</option>').join('')+'</select><label for="dailyFinish">Ao atingir o tempo de estudo</label><select id="dailyFinish" name="finish">'+[['stop','Encerrar e sugerir pausa'],['pause','Iniciar pausa (somente na tela visível)'],['extend','Continuar em tempo livre']].map(([v,l])=>'<option value="'+v+'" '+(p.finish===v?'selected':'')+'>'+l+'</option>').join('')+'</select>'+[['immersive','Começar em modo imersivo'],['cycle','Priorizar próximo bloco do ciclo na tela Hoje'],['autoPlan','Preparar um bloco nos dias vazios'],['soft','Conforto visual: sem movimento, vidro ou anel colorido'],['reward','Mostrar conquistas acumuladas (sem perder sequência)']].map(([k,l])=>'<label class="row"><input class="check" type="checkbox" name="'+k+'" '+(p[k]?'checked':'')+'> '+l+'</label>').join('')+'<p class="muted">O planejamento automático ocorre na abertura ou mudança de dia, se não houver tarefas, pendências, estudo, descanso planejado ou sessão. Nunca inicia estudo sozinho.</p><button class="primary" type="submit">Salvar meu ritmo</button></form></section>');
}
// Brown noise generated locally, without network or external media. Explicit user gesture only.
let audio=null,source=null,gain=null,volume=.15;
async function sound(){
 if(source){stopSound();return}
 const C=window.AudioContext||window.webkitAudioContext;if(!C){toast('Áudio não disponível neste navegador.');return}
 try{audio=new C();await audio.resume();const len=audio.sampleRate*4,buffer=audio.createBuffer(1,len,audio.sampleRate),a=buffer.getChannelData(0);let last=0;for(let i=0;i<len;i++){last=(last+.02*(Math.random()*2-1))/1.02;a[i]=Math.max(-1,Math.min(1,last*3))*(Math.min(1,i/256,(len-1-i)/256))}source=audio.createBufferSource();source.buffer=buffer;source.loop=true;gain=audio.createGain();gain.gain.value=volume;source.connect(gain).connect(audio.destination);source.start();soundStatus()}catch{stopSound();toast('Não foi possível iniciar o som.')}
}
function stopSound(){try{source?.stop();audio?.close().catch(()=>{})}catch{}source=null;audio=null;gain=null;soundStatus()}
function soundStatus(){const b=document.getElementById('dailySound');if(b){b.textContent=source?'Parar ruído marrom':'Reproduzir ruído marrom';b.setAttribute('aria-pressed',String(!!source))}}
function focusLayer(){
 document.body.classList.toggle('daily-clock-hidden',page==='focus'&&db.adhd.clockView==='hidden');
 if(page!=='focus'){if(source)stopSound();return}
 const section=document.querySelector('#content .focus-layout>section');if(!section)return;
 const ring=section.querySelector('#ring');const v=document.createElement('div');v.className='daily-visual';v.innerHTML='<div class="bar" aria-hidden="true"><i id="dailyRemaining" style="width:100%"></i></div><span class="muted" id="dailyVisualLabel">Tempo restante</span>';ring?.after(v);
 section.insertAdjacentHTML('beforeend','<details class="daily-audio"><summary>Som e ambiente de foco</summary><div class="row"><button id="dailySound" data-daily="sound" aria-pressed="false">Reproduzir ruído marrom</button></div><label for="dailyVolume">Volume</label><input id="dailyVolume" type="range" min="0" max="30" value="'+Math.round(volume*100)+'"><p class="muted">Som local, opcional. Use volume confortável. Para bloquear outros aplicativos e notificações, utilize o modo Foco/Não Perturbe do sistema; um site não pode impor esse bloqueio.</p></details>');
 soundStatus();visual();
}
function visual(){const el=document.getElementById('dailyRemaining'),label=document.getElementById('dailyVisualLabel');if(!el||!label)return;const t=db.timer,show=db.adhd.clockView!=='hidden'&&!prefs().soft&&t?.mode!=='free';el.parentElement.hidden=!show;label.hidden=!show;if(show)el.style.width=(t?Math.max(0,100-currentElapsed()/t.target*100):100)+'%'}
const oldRender=render;
render=function(){oldRender();document.body.classList.toggle('daily-soft',prefs().soft);if(page==='home')summary();if(page==='settings')settingsPanel();focusLayer()};
const oldTick=tick;
tick=function(){oldTick();visual()};
const oldFinish=finishTimer;
finishTimer=function(auto=false){const t=db.timer,p=prefs(),ended=auto&&t?.kind==='study'&&t.mode==='countdown'&&currentElapsed()>=t.target;
 if(ended&&p.finish==='extend'){t.mode='free';save();render();toast('Tempo previsto alcançado. Continue ou encerre quando quiser.');return}
 oldFinish(auto);if(source)stopSound();
 if(ended&&p.finish==='pause'&&page==='focus'&&document.visibilityState==='visible'&&!db.timer){startTimer('break',suggestedBreak(t.target,routineDay().energy||'normal'));toast('Estudo registrado. Pausa iniciada.')}
 else if(t?.kind==='study'&&p.reward&&db.sessions.some(s=>s.id===t.id))toast('Mais uma sessão registrada. Seu progresso continua acumulado.');
};
document.addEventListener('click',e=>{const b=e.target.closest('[data-daily]');if(!b||b.disabled)return;switch(b.dataset.daily){case 'quick':begin(5);break;case 'planned':begin('planned');break;case 'split':split();break;case 'sound':sound();break;case 'ritualStart':case 'ritualEnd':{go('routine');const k=b.dataset.daily==='ritualStart'?'start':'end',target=document.querySelector('[data-act=editRitual][data-kind='+k+']')?.closest('section');if(target){target.closest('details')?.setAttribute('open','');target.scrollIntoView({block:'nearest'});target.querySelector('input,button')?.focus({preventScroll:true})}break}}});
document.addEventListener('input',e=>{if(e.target.id==='dailyVolume'){volume=Number(e.target.value)/100;if(gain)gain.gain.value=volume}});
document.addEventListener('submit',e=>{if(e.target.id!=='dailyForm')return;e.preventDefault();const f=new FormData(e.target),q=f.get('quick'),p={...prefs(),quick:q==='adaptive'?q:Number(q),finish:f.get('finish'),...Object.fromEntries(['immersive','autoPlan','soft','reward','cycle'].map(k=>[k,f.has(k)]))};if(!validDaily21(p))return;db.daily21=p;save();render();toast('Preferências diárias salvas.')});
window.addEventListener('focus',rollover);document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')rollover()});setInterval(()=>{if(document.visibilityState==='visible')rollover();visual();if(source&&!db.timer&&page!=='focus')stopSound()},1000);
prepareDay();render();
})();
