/* V2.3: optional, private and derived from saved study history.
   No streaks, leaderboard, audio, rewards for pauses or daily XP penalties. */
(()=>{
'use strict';
const defaults=()=>({enabled:false,feedback:true,visual:true,home:true});
const prefs=()=>db.rewards23&&validRewards23(db.rewards23)?db.rewards23:defaults();
const fmt=n=>n.toLocaleString('pt-BR');
const stages=[
 ['first','Primeiro passo','Uma sessão registrada',m=>m.count>=1],
 ['five','Cinco minutos','5 minutos líquidos acumulados',m=>m.seconds>=300],
 ['hour','Uma hora de estudo','60 minutos líquidos acumulados',m=>m.seconds>=3600],
 ['fivehours','Cinco horas de estudo','300 minutos líquidos acumulados',m=>m.seconds>=18000],
 ['tenhours','Dez horas de estudo','600 minutos líquidos acumulados',m=>m.seconds>=36000],
 ['ten','Dez sessões','10 sessões registradas',m=>m.count>=10],
 ['days','Ritmos diferentes','7 dias distintos com estudo, não consecutivos',m=>m.days>=7],
 ['twentyfive','Vinte e cinco sessões','25 sessões registradas',m=>m.count>=25],
 ['fiftyhours','Cinquenta horas de estudo','3.000 minutos líquidos acumulados',m=>m.seconds>=180000],
 ['hundred','Cem sessões','100 sessões registradas',m=>m.count>=100]
];
function progress(sessions=db.sessions){
 const seen=new Set(),dates=new Set();let seconds=0,count=0;
 for(const s of sessions){
  if(!s||typeof s.id!=='string'||!s.id||seen.has(s.id)||!Number.isFinite(s.seconds)||s.seconds<1||s.seconds>31536000||!validDate(s.date))continue;
  seen.add(s.id);for(const [date] of sessionDayEntries(s))dates.add(date);seconds+=s.seconds;count++;
 }
 const xp=Math.floor(seconds/60),level=1+Math.floor(xp/100),within=xp%100;
 const m={seconds,count,days:dates.size,xp,level,within};
 return {...m,earned:stages.filter(x=>x[3](m)).map(x=>x[0])};
}
function evolution(m){
 return '<div class="reward-evolution" aria-hidden="true">'+Array.from({length:10},(_,i)=>'<span class="'+(m.within>=(i+1)*10?'filled':'')+'"></span>').join('')+'</div>';
}
function levelInfo(m,p){
 return '<div class="reward-level"><div><div class="tiny">NÍVEL ACUMULADO</div><strong class="mono">Nível '+fmt(m.level)+'</strong></div><div><div class="tiny">XP TOTAL</div><strong class="mono">'+fmt(m.xp)+' XP</strong></div></div>'+ (p.visual?evolution(m):'')+'<div class="reward-meter" role="progressbar" aria-label="XP dentro do nível atual" aria-valuemin="0" aria-valuemax="100" aria-valuenow="'+m.within+'" aria-valuetext="'+m.within+' de 100 XP neste nível"><span style="width:'+m.within+'%"></span></div><p class="muted reward-caption">'+m.within+' de 100 XP neste nível · '+(100-m.within)+' XP até o próximo nível, sem prazo.</p>';
}
function compact(m,p){
 const node=document.createElement('section');node.className='card reward-card reward-compact';node.id='rewardHome';
 node.innerHTML='<div class="row between"><h2>'+I('chart')+' Minha jornada</h2><button type="button" data-nav="stats">Ver conquistas</button></div>'+levelInfo(m,p);
 return node;
}
function full(m,p){
 const earned=stages.filter(x=>m.earned.includes(x[0]));
 const node=document.createElement('section');node.className='card reward-card';node.id='rewardProgress';
 node.innerHTML='<div class="tiny gold">HISTÓRICO COMPLETO · TODOS OS CONCURSOS</div><h2>'+I('chart')+' Minha jornada</h2>'+levelInfo(m,p)+'<p class="muted">'+fmt(m.count)+' sessões · '+fmt(m.days)+' dias distintos com estudo · '+fmt(m.earned.length)+' conquistas.</p><details class="reward-achievements"><summary>Conquistas pessoais ('+earned.length+')</summary>'+(earned.length?earned.map(x=>'<div class="reward-achievement"><span class="gold" aria-hidden="true">'+I('check')+'</span><div><strong>'+x[1]+'</strong><p class="muted">'+x[2]+'</p></div></div>').join(''):'<p class="muted">Sua jornada começa quando você quiser. Não há metas obrigatórias.</p>')+'</details><details><summary>Como funciona</summary><p class="muted">1 XP por minuto líquido acumulado (frações são somadas); 100 XP por nível. O histórico inclui registros manuais e anteriores à ativação. Pausas e sessões descartadas não pontuam. Não há sequência, ranking, limite diário ou prazo. A exclusão intencional de sessões ou restauração de um histórico diferente recalcula os indicadores.</p></details>';
 return node;
}
function settings(){
 const p=prefs(),node=document.createElement('section');node.className='card reward-card reward-prefs';node.id='rewardSettings';
 node.innerHTML='<h2>'+I('chart')+' Motivação opcional</h2><p class="muted">Acompanhe conquistas pessoais, sem competir e sem cobranças. Desativar oculta a gamificação, mas não apaga seu histórico.</p><form id="rewardForm" class="stack">'+[['enabled','Ativar XP, níveis e conquistas'],['feedback','Mostrar confirmação discreta ao registrar estudo'],['visual','Mostrar evolução visual estática'],['home','Mostrar resumo na tela Hoje']].map(([k,l])=>'<label class="row"><input class="check" type="checkbox" name="'+k+'" '+(p[k]?'checked':'')+'>'+l+'</label>').join('')+'<p class="muted">Sem sons, animações, alertas adicionais ou perda de sequência. Todos os cálculos são locais.</p><button class="primary" type="submit">Salvar preferências de motivação</button></form>';
 document.getElementById('content').append(node);
}
function show(){
 const p=prefs(),root=document.getElementById('content');if(!root)return;
 if(page==='settings'){settings();return}
 if(!p.enabled)return;
 if(page==='home'&&p.home){const m=progress(),target=root.querySelector('.daily-extra')||root.querySelector('.ui-summary')||root.querySelector('.hero');if(target)target.after(compact(m,p))}
 if(page==='stats'){const m=progress(),stack=root.querySelector('.stack');if(stack)stack.prepend(full(m,p));else root.append(full(m,p))}
}
function announce(id,before){
 const p=prefs();if(!p.enabled||!p.feedback||!storageOK||!db.sessions.some(s=>s.id===id))return;
 const after=progress(),delta=after.xp-before.xp;
 const newEarned=after.earned.filter(k=>!before.earned.includes(k));
 let msg=delta>0?'+'+fmt(delta)+' XP.':'Seu tempo foi registrado.';
 if(after.level>before.level)msg+=' Nível '+fmt(after.level)+'.';
 else if(newEarned.length){const first=stages.find(x=>x[0]===newEarned[0]);msg+=' '+first[1]+'.'}
 const t=document.getElementById('toast');const prior=t&&!t.hidden?t.textContent.trim():'';
 toast((prior?prior+' ':'')+msg);
}
let manual=null;
const oldFinish=finishTimer;
finishTimer=function(auto=false){
 const t=db.timer,p=prefs(),eligible=t?.kind==='study'&&p.enabled&&p.feedback&&!db.sessions.some(s=>s.id===t.id);
 const before=eligible?progress():null;
 oldFinish(auto);
 if(before&&db.sessions.some(s=>s.id===t.id))announce(t.id,before);
};
const oldRender=render;
render=function(){
 oldRender();show();
 if(manual){const m=manual;manual=null;announce(m.id,m.before)}
};
document.addEventListener('submit',e=>{
 if(e.target.id!=='rewardForm')return;e.preventDefault();
 const f=new FormData(e.target),next=Object.fromEntries(['enabled','feedback','visual','home'].map(k=>[k,f.has(k)]));
 if(!validRewards23(next))return;
 db.rewards23=next;save();render();toast('Preferências de motivação salvas.');
});
window.FocoRewards={progress,markManual(id){if(prefs().enabled&&prefs().feedback)manual={id,before:progress(db.sessions.filter(s=>s.id!==id))}}};
render();
})();
