/* V2.6 — Minha Jornada. Approved catalog; no separate XP ledger.
   Additional Lucide paths from official 0.456.0 SVGs, ISC license already in repository. */
(()=>{
'use strict';
Object.assign(icons,{
 'map-pin':'<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0" /><circle cx="12" cy="10" r="3" />',
 compass:'<path d="m16.24 7.76-1.804 5.411a2 2 0 0 1-1.265 1.265L7.76 16.24l1.804-5.411a2 2 0 0 1 1.265-1.265z" /><circle cx="12" cy="12" r="10" />',
 map:'<path d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z" /><path d="M15 5.764v15" /><path d="M9 3.236v15" />',
 route:'<circle cx="6" cy="19" r="3" /><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15" /><circle cx="18" cy="5" r="3" />',
 mountain:'<path d="m8 3 4 8 5-5 5 15H2L8 3z" />',
 flag:'<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z" /><line x1="4" x2="4" y1="22" y2="15" />',
 award:'<path d="m15.477 12.89 1.515 8.526a.5.5 0 0 1-.81.47l-3.58-2.687a1 1 0 0 0-1.197 0l-3.586 2.686a.5.5 0 0 1-.81-.469l1.514-8.526" /><circle cx="12" cy="8" r="6" />',
 footprints:'<path d="M4 16v-2.38C4 11.5 2.97 10.5 3 8c.03-2.72 1.49-6 4.5-6C9.37 2 10 3.8 10 5.5c0 3.11-2 5.66-2 8.68V16a2 2 0 1 1-4 0Z" /><path d="M20 20v-2.38c0-2.12 1.03-3.12 1-5.62-.03-2.72-1.49-6-4.5-6C14.63 6 14 7.8 14 9.5c0 3.11 2 5.66 2 8.68V20a2 2 0 1 0 4 0Z" /><path d="M16 17h4" /><path d="M4 13h4" />'
});
const identities=[['origem','Origem',0,'map-pin'],['explorador','Explorador',100,'compass'],['cartografo','Cartógrafo',500,'map'],['navegador','Navegador',1000,'route'],['estrategista','Estrategista',2500,'mountain'],['horizonte','Horizonte',5000,'flag']];
const medals=[
 ['first','Primeiro passo','Sessões',1,'count','footprints'],['five','Cinco minutos','Tempo',5,'xp','timer'],['hour','Uma hora de estudo','Tempo',60,'xp','clock'],['fivehours','Cinco horas de estudo','Tempo',300,'xp','compass'],['tenhours','Dez horas de estudo','Tempo',600,'xp','sun'],['ten','Dez sessões','Sessões',10,'count','check'],['days','Ritmos diferentes','Dias distintos',7,'days','calendar'],['twentyfive','Vinte e cinco sessões','Sessões',25,'count','route'],['fiftyhours','Cinquenta horas de estudo','Tempo',3000,'xp','flag'],['hundred','Cem sessões','Sessões',100,'count','award'],
 ['half-hour','Meia hora','Tempo',30,'xp','clock'],['twohours','Duas horas','Tempo',120,'xp','timer'],['twentyhours','Vinte horas','Tempo',1200,'xp','mountain'],['hundredhours','Cem horas','Tempo',6000,'xp','award'],['three-sessions','Três passos','Sessões',3,'count','route'],['fifty-sessions','Cinquenta sessões','Sessões',50,'count','award'],['two-days','Dois dias distintos','Dias distintos',2,'days','calendar'],['fifteen-days','Quinze dias distintos','Dias distintos',15,'days','calendar'],['thirty-days','Trinta dias distintos','Dias distintos',30,'days','calendar'],['sixty-days','Sessenta dias distintos','Dias distintos',60,'days','calendar'],['two-topics','Novos territórios','Assuntos',2,'topics','map-pin'],['five-topics','Mapa de assuntos','Assuntos',5,'topics','map'],['ten-topics','Horizontes de estudo','Assuntos',10,'topics','flag'],['three-reviews','Revisão em ação','Revisões',3,'reviews','repeat']
];
const missions=[['start','Começo possível',5,'xp','Acumular cinco minutos líquidos'],['one','Um passo de cada vez',1,'count','Registrar uma sessão'],['three','Três pequenos passos',3,'count','Registrar três sessões'],['review','Revisitar o conteúdo',1,'reviews','Registrar uma revisão'],['topic','Explorar outro assunto',1,'newtopics','Estudar um assunto novo para seu histórico']];
// Conquistas complementares, derivadas exclusivamente das sessões salvas.
const specializations=[
 ['foco-profundo','Foco profundo','Uma sessão de 60 minutos líquidos',3600,'foco'],
 ['constancia','Constância','Quatro dias de estudo em qualquer período de sete dias',4,'dias'],
 ['multidisciplinar','Multidisciplinar','Três assuntos distintos no mesmo dia',3,'assuntos'],
 ['memoria-ativa','Memória ativa','Dez sessões de revisão registradas',10,'revisoes'],
 ['recomeco','Recomeço','Retornar após sete dias completos sem estudar',7,'intervalo'],
 ['equilibrio','Equilíbrio','Estudo e revisão no mesmo dia',1,'equilibrio']
];
const palette={'Tempo':'#C3AA84','Sessões':'#A3AD8A','Dias distintos':'#8FA1B3','Assuntos':'#A294B4','Revisões':'#B98A8A'};
const config=()=>db.journey26||{v:1,selectedEmblem:null,mission:null};
const enabled=()=>db.rewards23?.enabled===true;
function validSessions(rows=db.sessions){
 const seen=new Set();
 return rows.filter(s=>{if(!s||typeof s.id!=='string'||!s.id||seen.has(s.id)||!Number.isFinite(s.seconds)||s.seconds<1||s.seconds>31536000||!validDate(s.date))return false;seen.add(s.id);return true});
}
function measure(rows=db.sessions){
 const a=validSessions(rows),seconds=a.reduce((n,s)=>n+s.seconds,0),topics=new Set(a.map(s=>s.topic).filter(t=>typeof t==='string'&&t));
 return {seconds,xp:Math.floor(seconds/60),count:a.length,days:new Set(a.flatMap(s=>sessionDayEntries(s).map(x=>x[0]))).size,topics:topics.size,reviews:a.filter(s=>s.studyKind==='review').length};
}
function progress(rows=db.sessions){const m=measure(rows);return {...m,level:1+Math.floor(m.xp/100),within:m.xp%100,earned:medals.filter(x=>m[x[4]]>=x[3]).map(x=>x[0])}}
function specializationProgress(rows=db.sessions){
 const sessions=validSessions(rows),daily=new Map();
 let foco=0,revisoes=0,assuntos=0,equilibrio=0;
 for(const s of sessions){
  foco=Math.max(foco,s.seconds);
  if(s.studyKind==='review')revisoes++;
  for(const [date,seconds] of sessionDayEntries(s)){
   if(seconds<=0)continue;
   let day=daily.get(date);
   if(!day){day={topics:new Set(),study:false,review:false};daily.set(date,day)}
   if(typeof s.topic==='string'&&s.topic)day.topics.add(s.topic);
   if(s.studyKind==='study')day.study=true;
   if(s.studyKind==='review')day.review=true;
   assuntos=Math.max(assuntos,day.topics.size);
  }
 }
 const dates=[...daily.keys()].sort().map(date=>Date.parse(date+'T00:00:00Z')/86400000);
 let dias=0,intervalo=0,left=0;
 for(let right=0;right<dates.length;right++){
  while(dates[right]-dates[left]>6)left++;
  dias=Math.max(dias,right-left+1);
  if(right)intervalo=Math.max(intervalo,dates[right]-dates[right-1]-1);
 }
 for(const day of daily.values())if(day.study&&day.review)equilibrio++;
 const values={foco,dias,assuntos,revisoes,intervalo,equilibrio};
 return {values,earned:specializations.filter(x=>values[x[4]]>=x[3]).map(x=>x[0])};
}
function emblem(m=progress()){return identities.find(x=>x[0]===config().selectedEmblem&&x[2]<=m.xp)||identities.filter(x=>x[2]<=m.xp).at(-1)}
function missionProgress(m=config().mission,rows=db.sessions){
 if(!m)return null;const def=missions.find(x=>x[0]===m.id);if(!def)return null;
 const baseline=new Set(m.baseline),topics=new Set(m.topics);
 const recent=validSessions(rows).filter(s=>!baseline.has(s.id)&&Number.isFinite(s.created)&&s.created>m.accepted);
 const a=measure(recent);a.newtopics=new Set(recent.map(s=>s.topic).filter(t=>typeof t==='string'&&t&&!topics.has(t))).size;
 return {id:m.id,value:Math.min(def[2],a[def[3]]),target:def[2],done:a[def[3]]>=def[2]};
}
function persist(next){
 if(!validJourney26(next)||!storageOK){toast('Não foi possível salvar esta preferência.');return false}
 const old=db.journey26;db.journey26=next;save();
 if(!storageOK){if(old===undefined)delete db.journey26;else db.journey26=old;save();toast('Armazenamento indisponível. Exporte um backup.');return false}
 return true;
}
function accept(id){
 if(db.atlasV3?.mission){toast('Conclua ou dispense a missão do Atlas primeiro.');return false}if(!enabled()||config().mission||!missions.some(x=>x[0]===id))return false;
 const rows=validSessions();return persist({...config(),mission:{id,accepted:Date.now(),baseline:rows.map(s=>s.id),topics:[...new Set(rows.map(s=>s.topic).filter(t=>typeof t==='string'&&t))]}});
}
function choose(id){if(!enabled()||id!==null&&!identities.some(x=>x[0]===id&&progress().xp>=x[2]))return false;return persist({...config(),selectedEmblem:id})}
function dismiss(){return enabled()&&persist({...config(),mission:null})}
let tab='map',category='Todas',filter='all',homeAlternatives=false,dailyAlternatives=false;
const tabs=[['map','Mapa'],['medals','Medalhas'],['emblems','Identidades'],['specializations','Especializações'],['missions','Missões']];
function seal(glyph,color,kind='medal',number=''){return '<span class="journey-seal '+kind+'" style="--pigment:'+color+'" aria-hidden="true">'+I(glyph)+(number!==''?'<span class="journey-seal-number">'+number+'</span>':'')+'</span>'}
// Artes originais fornecidas pelo usuário; regras e XP permanecem intactos.
function identitySeal(x,kind='emblem'){
 return '<span class="journey-seal '+kind+' identity-artwork" aria-hidden="true"><img class="journey-identity-art" alt="" src="assets/atlas-v5/mini/identity-'+(identities.findIndex(y=>y[0]===x[0])+1)+'.webp" width="256" height="423" decoding="sync"></span>';
}
// V2.7.3-r4: original artwork by family; thresholds, glyphs and labels unchanged.
const medalArt={'Tempo':'tempo','Sessões':'sessoes','Dias distintos':'dias','Assuntos':'assuntos','Revisões':'revisoes'};
function artSeal(x){
 return '<span class="journey-seal medal artwork" aria-hidden="true"><img class="journey-art" alt="" src="assets/atlas-v5/mini/medal-'+(medals.findIndex(y=>y[0]===x[0])+1)+'.webp" width="256" height="423" decoding="sync"></span>';
}
function specializationSeal(x){
 return '<span class="journey-seal specialization-artwork" aria-hidden="true"><img class="journey-specialization-art" src="assets/atlas-v5/mini/spec-'+(['constancia','memoria-ativa','multidisciplinar','recomeco','foco-profundo','equilibrio'].indexOf(x[0])+1)+'.webp" alt="" width="256" height="423" decoding="sync"></span>';
}
function specializationCard(x,sp,visual){
 const achieved=sp.earned.includes(x[0]),value=Math.min(x[3],sp.values[x[4]]),unit=x[4]==='foco'?'min':x[4]==='dias'||x[4]==='intervalo'?'dias':x[4]==='assuntos'?'assuntos':x[4]==='revisoes'?'revisões':'dia';
 const display=x[4]==='foco'?Math.floor(value/60)+' / 60 '+unit:value+' / '+x[3]+' '+unit;
 return '<article class="journey-medal journey-specialization '+(achieved?'earned':'pending')+'" data-specialization="'+x[0]+'">'+(visual?specializationSeal(x):'')+'<strong>'+x[1]+'</strong><small>'+x[2]+'</small><span class="journey-status '+(achieved?'complete':'')+'">'+(achieved?'Conquistada':'Marco disponível')+'</span><div class="journey-mini-meter" role="progressbar" aria-label="Progresso de '+x[1]+'" aria-valuemin="0" aria-valuemax="'+x[3]+'" aria-valuenow="'+value+'" aria-valuetext="'+display+'"><span style="width:'+Math.min(100,value/x[3]*100)+'%"></span></div><small class="mono">'+display+'</small></article>';
}
function sectionHead(name,summary,target,label){
 return '<div class="journey-section-head"><div><h3>'+name+'</h3><p class="muted">'+summary+'</p></div><button type="button" data-journey-open="'+target+'">'+label+'</button></div>';
}
function mapContent(m,p,e){
 const sp=specializationProgress(),next=identities.find(x=>x[2]>m.xp);
 const n=identities.filter(x=>m.xp>=x[2]).length;
 const sorted=[...medals.filter(x=>m.earned.includes(x[0])),...medals.filter(x=>!m.earned.includes(x[0]))].slice(0,6);
 const route=identities.map(x=>'<div class="journey-node '+(m.xp>=x[2]?'earned':'')+(e[0]===x[0]?' current':'')+'">'+(p.visual?identitySeal(x,'mini'):'')+'<strong>'+x[1]+'</strong><small class="mono">'+x[2].toLocaleString('pt-BR')+' XP</small><span class="journey-status '+(m.xp>=x[2]?'complete':'')+'">'+(e[0]===x[0]?'Identidade atual':m.xp>=x[2]?'Disponível':'Marco futuro')+'</span></div>').join('');
 const preview=sorted.map(x=>'<article class="journey-medal '+(m.earned.includes(x[0])?'earned':'pending')+'" data-medal-preview="'+x[0]+'">'+(p.visual?artSeal(x):'')+'<strong>'+x[1]+'</strong><small>'+criterion(x)+'</small><span class="journey-status '+(m.earned.includes(x[0])?'complete':'')+'">'+(m.earned.includes(x[0])?'Conquistada':'Marco disponível')+'</span></article>').join('');
 return '<div class="journey-map">'+(p.visual?identitySeal(e):'')+'<div class="journey-hero-text"><div class="tiny gold">IDENTIDADE ATUAL</div><h3>'+e[1]+'</h3><p class="muted">'+m.earned.length+' de 24 medalhas · '+m.count+' sessões · '+m.days+' dias distintos</p><p class="journey-next">'+(next?'Próxima identidade: '+next[1]+' · faltam '+(next[2]-m.xp).toLocaleString('pt-BR')+' XP':'Todas as identidades disponíveis')+'</p></div></div><div class="journey-overview-metrics"><div><strong class="mono">'+n+'/6</strong><small>Identidades</small></div><div><strong class="mono">'+m.earned.length+'/24</strong><small>Medalhas</small></div><div><strong class="mono">'+sp.earned.length+'/6</strong><small>Especializações</small></div></div>'+sectionHead('Identidades','Sua evolução pelo tempo líquido.','emblems','Escolher identidade')+'<div class="journey-route">'+route+'</div>'+sectionHead('Medalhas',m.earned.length+' de 24 conquistadas. Catálogo disponível desde o início.','medals','Ver todas')+'<div class="journey-preview-grid">'+preview+'</div>'+sectionHead('Especializações',sp.earned.length+' de 6 conquistadas. Sem XP extra, prazo ou penalidade.','specializations','Ver conquistas')+'<div class="journey-preview-grid">'+specializations.map(x=>specializationCard(x,sp,p.visual)).join('')+'</div>';
}
function criterion(x){return x[3].toLocaleString('pt-BR')+' '+({xp:'min líquidos',count:'sessões',days:'dias distintos',topics:'assuntos',reviews:'revisões'}[x[4]])}
function content(m){
 const p=db.rewards23,e=emblem(m),mp=missionProgress();
 if(tab==='map')return mapContent(m,p,e);
 if(tab==='medals'){
  const a=medals.filter(x=>(category==='Todas'||category===x[2])&&(filter==='all'||m.earned.includes(x[0])));
  return '<div class="row"><label for="journeyCategory">Categoria</label><select id="journeyCategory">'+['Todas',...Object.keys(palette)].map(x=>'<option '+(category===x?'selected':'')+'>'+x+'</option>').join('')+'</select><label for="journeyFilter">Mostrar</label><select id="journeyFilter"><option value="earned" '+(filter==='earned'?'selected':'')+'>Conquistadas</option><option value="all" '+(filter==='all'?'selected':'')+'>Catálogo completo</option></select></div><div class="journey-collection">'+a.map(x=>'<article class="journey-medal '+(m.earned.includes(x[0])?'earned':'pending')+'" data-medal="'+x[0]+'">'+(p.visual?artSeal(x):'')+'<strong>'+x[1]+'</strong><small>'+criterion(x)+'</small><small>'+(m.earned.includes(x[0])?'Conquistada':'Marco disponível')+'</small></article>').join('')+'</div>'+(a.length?'':'<p class="muted">Ainda não há medalhas neste filtro. O primeiro passo pode ser pequeno.</p>')+'<p class="muted">Revisões anteriores sem classificação explícita não contam para esta categoria.</p>';
 }
 if(tab==='emblems')return '<div class="journey-collection">'+identities.map(x=>'<article class="journey-medal" data-emblem="'+x[0]+'">'+(p.visual?identitySeal(x):'')+'<strong>'+x[1]+'</strong><small>'+x[2].toLocaleString('pt-BR')+' XP</small><button type="button" data-journey-emblem="'+x[0]+'" '+(m.xp<x[2]?'disabled':'')+' aria-pressed="'+(config().selectedEmblem===x[0])+'">'+(m.xp<x[2]?'Marco futuro':config().selectedEmblem===x[0]?'Selecionado':'Usar emblema')+'</button></article>').join('')+'</div><button data-journey-emblem="auto" aria-pressed="'+(config().selectedEmblem===null)+'">Usar automaticamente o mais recente</button>';
 if(tab==='specializations'){const sp=specializationProgress();return '<div class="journey-section-head"><div><h3>Especializações</h3><p class="muted">'+sp.earned.length+' de 6 conquistadas. Calculadas pelo histórico completo, sem XP adicional ou prazo.</p></div></div><div class="journey-collection">'+specializations.map(x=>specializationCard(x,sp,p.visual)).join('')+'</div><p class="muted">Constância considera qualquer janela de sete dias. Recomeço exige retorno após sete dias completos sem estudo; não é uma meta de ausência. Equilíbrio utiliza registros explicitamente classificados como estudo e revisão. Alterações do histórico recalculam as conquistas.</p>'}
 return mp?'<div class="journey-mission"><h3>'+missions.find(x=>x[0]===mp.id)[1]+'</h3><p>'+mp.value+' / '+mp.target+' · '+(mp.done?'Concluída':'Em andamento, sem prazo')+'</p><button data-journey-dismiss>'+(mp.done?'Encerrar missão':'Dispensar missão')+'</button></div>':'<p class="muted">Escolha uma missão se fizer sentido. Sem XP extra, prazo ou penalidade.</p><div class="journey-missions">'+missions.map(x=>'<div class="journey-mission"><strong>'+x[1]+'</strong><p class="muted">'+x[4]+'</p><button data-journey-mission="'+x[0]+'">Escolher</button></div>').join('')+'</div>';
}
function draw(){
 const root=document.querySelector('#rewardProgress');if(!root)return;const m=progress();
 root.querySelector('.reward-evolution')?.remove();
 let node=root.querySelector('#journey26');
 if(!node){node=document.createElement('section');node.id='journey26';root.querySelector('.reward-achievements').before(node)}
 node.innerHTML='<div class="journey-tabs" role="group" aria-label="Seções da jornada">'+tabs.map(([k,l])=>'<button type="button" data-journey-tab="'+k+'" aria-pressed="'+(tab===k)+'">'+l+'</button>').join('')+'</div><div id="journeyContent">'+content(m)+'</div>';
 const old=root.querySelector('.reward-achievements summary');if(old)old.textContent='Conquistas originais (V2.3)';
}
function foldActions(target,klass,label,opened){
 if(!target)return;const d=document.createElement('details');d.className=klass;
 const s=document.createElement('summary');s.textContent=label;d.append(s);target.before(d);d.append(target);d.open=opened;
}
function organize(){
 if(page==='home'){
  const root=document.getElementById('content'),panel=root.querySelector('#adaptivePanel');
  if(root.querySelector('.daily-action')&&panel){panel.querySelector('[data-adaptive=start]')?.classList.remove('primary');foldActions(panel.querySelector('.adaptive-actions'),'journey-alternatives','Outras formas de começar',homeAlternatives)}
  const main=root.querySelector('.daily-action .primary')||root.querySelector('.hero [data-act=startTask],.hero [data-act=goFocus]');
  if(main)for(const b of root.querySelectorAll('button.primary'))if(b!==main)b.classList.remove('primary');
  const extra=root.querySelector('.daily-extra');if(extra)foldActions(extra.querySelector('[data-daily=planned]')?.parentElement,'journey-daily-alternatives','Preparar outra sessão',dailyAlternatives);
  const reward=root.querySelector('#rewardHome');if(reward){reward.querySelector('.reward-evolution')?.remove();const m=progress(),e=emblem(m),sp=specializationProgress(),summary=document.createElement('div');summary.className='journey-home-summary';summary.innerHTML=(db.rewards23.visual?identitySeal(e,'mini'):'')+'<div><strong>'+e[1]+'</strong><small class="muted">'+m.earned.length+' de 24 medalhas · '+sp.earned.length+' de 6 especializações</small></div>';reward.querySelector('.reward-level')?.before(summary);const mp=missionProgress();if(mp){const line=document.createElement('p');line.className='muted';line.textContent=missions.find(x=>x[0]===mp.id)[1]+' · '+mp.value+'/'+mp.target+(mp.done?' · Concluída':' · Sem prazo');reward.append(line)}}
 }else if(page==='reviews'){
  const grid=document.querySelector('#content>.grid');if(grid&&!db.tasks.some(t=>t.type==='review')){const notice=document.createElement('p');notice.className='muted';notice.textContent='Nenhuma revisão cadastrada. Você pode criar uma atividade de revisão quando quiser.';grid.before(notice);for(const e of grid.querySelectorAll('.empty'))e.remove()}
 }else if(page==='routine'){
  for(const d of document.querySelectorAll('[data-ui-fold^=routine-]')){const h=d.querySelector('.ui-content>section>h2');if(h&&h.textContent.trim()===d.querySelector('summary').textContent.trim()){h.classList.add('journey-duplicate-heading');d.classList.add('journey-flat')}}
 }else if(page==='settings'){
  const root=document.getElementById('content'),groups=[['Interface','#uiForm'],['Estudo','#settingsForm'],['Ritmo e foco','#dailyForm'],['Motivação','#rewardForm'],['Dados e calendário','#exchangeTransfer'],['Aplicativo','#pwaPanel']];
  const nav=document.createElement('nav');nav.className='card journey-settings-nav';nav.setAttribute('aria-label','Categorias de ajustes');
  for(const [name,sel] of groups){const target=root.querySelector(sel);if(!target)continue;const b=document.createElement('button');b.type='button';b.textContent=name;b.addEventListener('click',()=>{target.scrollIntoView({block:'start'});target.querySelector('input,button,select')?.focus({preventScroll:true})});nav.append(b)}
  root.querySelector('.pageheading')?.after(nav);if(!nav.isConnected)root.prepend(nav);
 }else if(page==='focus'){
  const s=document.querySelector('#spotifyPanel'),local=document.querySelector('#envPanel');
  if(s&&local){s.prepend(local);s.setAttribute('aria-label','Ambiente de concentração e música');local.querySelector('summary').innerHTML=I('headphones')+' Sons locais e conforto';}
 }
}
function feedback(before,missionBefore){
 if(!enabled()||!db.rewards23.feedback||!storageOK)return;
 const now=progress(),mp=missionProgress(),legacy=new Set(['first','five','hour','fivehours','tenhours','ten','days','twentyfive','fiftyhours','hundred']);
 const newMedal=medals.find(x=>!legacy.has(x[0])&&now.earned.includes(x[0])&&!before.earned.includes(x[0]));
 const message=mp?.done&&!missionBefore?.done?'Missão concluída.':newMedal?'Medalha: '+newMedal[1]+'.':'';
 if(message){const t=document.getElementById('toast');toast((t&&!t.hidden?t.textContent+' ':'')+message)}
}
let manual=null;
const oldManual=FocoRewards.markManual;FocoRewards.markManual=function(id){oldManual(id);const rows=db.sessions.filter(s=>s.id!==id);manual={id,before:progress(rows),mp:missionProgress(config().mission,rows)}};
const oldFinish=finishTimer;finishTimer=function(...a){const t=db.timer,before=progress(),mp=missionProgress();oldFinish(...a);if(t?.kind==='study'&&db.sessions.some(s=>s.id===t.id))feedback(before,mp)};
const oldRender=render;render=function(){
 const d=document.querySelector('.journey-alternatives'),e=document.querySelector('.journey-daily-alternatives');
 if(d)homeAlternatives=d.open;if(e)dailyAlternatives=e.open;
 // Keep only one local panel; the external Spotify iframe is never moved or recreated.
 document.querySelector('#spotifyPanel>#envPanel')?.remove();
 oldRender();if(page==='stats'&&enabled())draw();organize();
 if(manual){const x=manual;manual=null;if(db.sessions.some(s=>s.id===x.id))feedback(x.before,x.mp)}
};
document.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b||b.disabled||!enabled())return;
 if(b.dataset.journeyTab||b.dataset.journeyOpen){tab=b.dataset.journeyTab||b.dataset.journeyOpen;if(b.dataset.journeyOpen==='medals'){category='Todas';filter='all'}draw();document.querySelector('[data-journey-tab="'+tab+'"]')?.focus();return}
 if(b.dataset.journeyEmblem){choose(b.dataset.journeyEmblem==='auto'?null:b.dataset.journeyEmblem);draw();document.querySelector('[data-journey-emblem="'+b.dataset.journeyEmblem+'"]')?.focus();return}
 if(b.dataset.journeyMission){if(accept(b.dataset.journeyMission)){draw();document.querySelector('[data-journey-dismiss]')?.focus()}return}
 if(b.hasAttribute('data-journey-dismiss')){dismiss();draw();document.querySelector('[data-journey-mission]')?.focus()}
});
document.addEventListener('change',e=>{if(e.target.id==='journeyCategory'){category=e.target.value;draw();document.getElementById('journeyCategory')?.focus()}if(e.target.id==='journeyFilter'){filter=e.target.value;draw();document.getElementById('journeyFilter')?.focus()}});
window.FocoJourney={progress,emblem,missionProgress,accept,choose,dismiss,medals,identities,missions,specializations,specializationProgress};
render();
})();
