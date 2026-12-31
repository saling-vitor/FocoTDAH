/* Animum intendere — ponte entre a interface nova e os registros existentes.
   A chave, o formato e as validações do banco local continuam os mesmos. A interface lê uma cópia
   traduzida (ler) e devolve só o que mudou (escrever), linha por linha, preservando campos que não conhece.
   Campos novos e opcionais: tarefa.passo, tarefa.quando, sessao.previsto, sessao.obra, timer.previsto, timer.obra e db.animum. */
'use strict';
window.AnimumPonte=(()=>{
if(!window.FocoV5?.animum)return null;
const E=FocoAtlasEngine,APARELHO='animum.aparelho',AVISOS='foco.avisos';
const le=(k,d)=>{try{return {...d,...JSON.parse(localStorage.getItem(k)||'{}')}}catch{return {...d}}},gr=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch{}};
const TIPO={study:'estudo',review:'revisao',event:'compromisso'},ST={new:0,studied:1,done:2},NIVEL={low:1,normal:2,high:3};
const inv=o=>Object.fromEntries(Object.entries(o).map(([a,b])=>[b,a])),deTipo=inv(TIPO),deSt=inv(ST),deNivel=inv(NIVEL);
const MOTIVO={content:'Não sabia',memory:'Esqueci',attention:'Li rápido demais',interpretation:'Interpretei errado',time:'Faltou tempo',other:'Outro'},deMotivo=inv(MOTIVO);
const dif3=n=>n<=2?1:n===3?2:3,de3=n=>({1:2,2:3,3:4})[n];
const IDS=['origem','explorador','cartografo','navegador','estrategista','horizonte'];
const ext=()=>db.animum&&typeof db.animum==='object'&&!Array.isArray(db.animum)?db.animum:{};
const obj=x=>x&&typeof x==='object'&&!Array.isArray(x)?x:{};
/* campo da interface: [campo do banco, para a interface, para o banco, opcional] */
const id_=v=>v,num0=v=>Number.isSafeInteger(v)&&v>0?v:0,T={
 cursos:['courses',{nome:['name'],banca:['board'],cargo:['role'],prova:['exam'],capa:['capa',v=>v||'',id_,1]},()=>({name:'',board:'',role:'',exam:''})],
 topicos:['topics',{nome:['name'],mat:['subject'],peso:['weight'],dif:['difficulty',dif3,de3],st:['status',v=>ST[v]??0,v=>deSt[v]],curso:['course'],inc:['incidence',v=>v??'',v=>v?+v:null],marcada:['reviewCreated',v=>v===true],parou:['parou',v=>v||'',id_,1],qt:['questoes',num0,id_,1],qa:['acertos',num0,id_,1]},()=>({name:'',subject:'',weight:3,difficulty:3,material:'',status:'new',course:'',reviewCreated:false})],
 tarefas:['tasks',{titulo:['title'],data:['date'],hora:['time'],min:['minutes'],tipo:['type',v=>TIPO[v]||'estudo',v=>deTipo[v]],topico:['topic'],curso:['course'],feita:['done'],prio:['priority'],parou:['parou',v=>v||'',id_,1],guardada:['guardada',v=>v===true,id_,1],passo:['passo',null,id_],quando:['quando',v=>v||'',id_,1],erro:['error',v=>v||'',id_,1],esqueci:['esqueci',v=>v===true,id_,1],anterior:['anterior',v=>v||'',id_,1],uid:['icsUid',v=>v||'',id_,1]},()=>({title:'',date:today(),time:'',course:'',topic:'',type:'study',minutes:25,priority:2,done:false})],
 sessoes:['sessions',{data:['date'],seg:['seconds'],topico:['topic'],curso:['course'],tipo:['studyKind',v=>v==='review'?'revisao':'estudo',v=>deTipo[v]],nota:['label'],prev:['previsto',v=>v||0,id_,1],obra:['obra',v=>v||'',id_,1]},()=>({date:today(),created:Date.now(),seconds:60,course:'',topic:'',label:'',manual:true,studyKind:'study'})],
 erros:['errors',{texto:['title'],topico:['topic'],curso:['course'],motivo:['reason',v=>MOTIVO[v]||'Outro',v=>deMotivo[v]||'other'],certo:['correction'],ok:['resolved'],data:['date']},()=>({title:'',course:'',topic:'',reason:'content',correction:'',date:today(),resolved:false})],
 notas:['notes',{texto:['text'],data:['date']},()=>({text:'',date:today()})],
 ciclo:['cycle',{mat:['title'],min:['minutes'],curso:['course'],topico:['topic']},()=>({title:'',course:'',topic:'',minutes:25})]};
let base=null;
const linhas=(S)=>Object.fromEntries(Object.keys(T).map(k=>[k,new Map(S[k].map(x=>[x.id,JSON.stringify(x)]))]));
function cfg(){
 const x=obj(ext().cfg),a=le(APARELHO,{letra:1,parado:false,acesa:false}),v=le(AVISOS,{som:true,vibrar:true,notificar:false,nivel:2,insistir:false,calar:true}),s=db.settings,n=db.foco5?.revisoesDia;
 const cap=Array.isArray(x.cap)&&x.cap.length===7&&x.cap.every(q=>Number.isInteger(q)&&q>=0&&q<=720)?x.cap.slice():Array(7).fill(s.goal);
 return {meta:s.goal,minimo:s.minimum,pausa:s.breakMin,calmo:s.calm,rev1:s.autoReview,teto:Number.isInteger(n)&&n>=1&&n<=30?n:5,som:v.som,vibrar:v.vibrar,notificar:v.notificar,nivel:[1,2,3].includes(v.nivel)?v.nivel:2,insistir:!!v.insistir,calar:v.calar!==false,luzhora:x.luzhora!==false,fundo:x.fundo&&typeof x.fundo==='object'?{k:String(x.fundo.k||''),tp:Number.isFinite(x.fundo.tp)?x.fundo.tp:null}:null,obra:x.obra!==false,abas:typeof x.abas==='string'?x.abas:'',avenida:x.avenida!==false,letra:[1,1.12,1.25].includes(a.letra)?a.letra:1,parado:!!a.parado,capamov:['vivo','calmo','parado'].includes(x.capamov)?x.capamov:'vivo',acesa:!!a.acesa,capa:['sol','farol','fogueira','barco','lua','lanterna','compasso','cidade','observatorio','serra','planeta','trem','ponte','bonde','cristal','planalto','torre','quintana','gasometro','masp','pampulha','catedral','mac','elevador','olinda','amazonas','veropeso','ouropreto','missoes','itaipu','xingu','dia','identidade','concurso','il-barco','il-farol','il-lua','il-fogueira','il-lanterna','il-cidade','il-observatorio','il-planeta','il-serra'].includes(x.capa)?x.capa:'dia',
 numeros:x.numeros!==false&&E.config(db).numbers!==false,jornada:x.jornada!==false,dur:Number.isInteger(x.dur)&&x.dur>=1&&x.dur<=720?x.dur:25,cap,estrategia:['equilibrado','reta','recuperar','manter','hiper'].includes(x.estrategia)?x.estrategia:'equilibrado',oculto:db.adhd.clockView==='hidden'};
}
let memo={db:null,raw:null,v:null};
/* durante o desenho de uma tela nada muda no banco: a conta das conquistas é feita uma vez só */
let lote=0,contada=null;
function metricas(d=db){if(lote&&d===db&&contada)return contada;const r=conta_(d);if(lote&&d===db)contada=r;return r}
function conta_(d){const c=FocoAtlas.catalog(d),$={};for(const f of ['medals','identities','specs','specials'])for(const x of c[f])$[x.id]=x.value;return {...c.metrics,xp:c.xp,missionBreadth:new Set(E.config(d).completed.map(x=>x.id)).size,$}}
const sem=k=>metricas({...db,sessions:db.sessions.filter(s=>s.id!==k)});
function ler(){
 const S={v:1},feitas=new Map();
 for(const k in T){const [tab,f]=T[k];S[k]=db[tab].map(r=>{const o={id:r.id};for(const c in f){const [d,para]=f[c];o[c]=para?para(r[d]):para===null?r[d]:r[d]}return o})}
 for(const t of db.tasks)if(t.type==='review'&&t.done&&t.topic&&t.esqueci!==true)feitas.set(t.topic,(feitas.get(t.topic)||0)+1);
 for(const t of S.tarefas)if(!Number.isInteger(t.passo)||t.passo<0||t.passo>4)t.passo=t.tipo==='revisao'?Math.min(4,feitas.get(t.topico)||0):0;
 const marcados=new Set(db.tasks.map(t=>t.error).filter(Boolean)),cr=new Map(db.sessions.map(s=>[s.id,s.created]));
 for(const t of S.tarefas)if(t.tipo==='compromisso'&&t.erro)t.erro='';
 base={...linhas(S),ordem:S.ciclo.map(x=>x.id).join()};
 for(const e of S.erros)e.rev=marcados.has(e.id);base.erros=new Map(S.erros.map(x=>[x.id,JSON.stringify(x)]));
 for(const x of S.ciclo)x.feito=Math.floor(cycleSeconds(db.cycle.find(c=>c.id===x.id))/60);base.ciclo=new Map(S.ciclo.map(x=>[x.id,JSON.stringify(x)]));
 S.sessoes.sort((a,b)=>a.data<b.data?-1:a.data>b.data?1:(cr.get(a.id)||0)-(cr.get(b.id)||0));S.notas.reverse();S.erros.sort((a,b)=>a.data<b.data?1:a.data>b.data?-1:0);
 S.dias={};const brk=new Map();for(const x of db.routine.breaks)brk.set(x.date,(brk.get(x.date)||0)+1);const dis=new Map();for(const x of db.adhd.interruptions)dis.set(x.date,(dis.get(x.date)||0)+1);
 const M=db.routine.templates;S.ritos={inicio:M.start.map(x=>[x.text,x.id]),fim:M.end.map(x=>[x.text,x.id])};
 for(const d of db.routine.days){const L=k=>M[k].map((x,i)=>d.done.includes(x.id)?i:-1).filter(i=>i>=0);S.dias[d.date]={energia:NIVEL[d.energy]||0,descanso:d.rest,inicioL:L('start'),fimL:L('end'),proximo:d.next}}
 for(const [k,n] of brk)(S.dias[k]??={}).pausas=n;for(const [k,n] of dis)(S.dias[k]??={}).distr=n;
 const ult=ultimaHoje();if(ult)(S.dias[today()]??={}).atencao=ult.q==null?0:ult.q<=2?1:ult.q===3?2:3;
 const a=E.config(db),m=metricas(),p=obj(ext().perfil),c=conta(),lib=i=>(m.$['identity-'+i]??0)>=(ALVO[i]??Infinity);
 let ident=IDS.includes(a.identity)?'identity-'+(IDS.indexOf(a.identity)+1):a.identity;if(!ident||!lib(+ident.split('-')[1])){let i=36;while(i>1&&!lib(i))i--;ident='identity-'+i}
 S.perfil={conectado:!!c.email,email:c.email,nome:typeof p.nome==='string'?p.nome.slice(0,40):'',lema:typeof p.lema==='string'?p.lema.slice(0,80):'',meses:obj(p.meses),foto:obj(p.foto),id:ident,vitrine:Array.isArray(p.vitrine)?p.vitrine.slice(0,6).map(x=>/^((medal|spec|special)-\d+|mission-[\w-]+)$/.test(x)?x:null):[a.medal,a.specialization].filter(Boolean),desde:db.sessions.reduce((k,s)=>s.date<k?s.date:k,today())};
 S.missoes=Object.fromEntries(a.completed.map(x=>['mission-'+x.id,1]));S.entregas={};for(const x of a.completed){const e=S.entregas['mission-'+x.id]??={n:0,at:x.at};e.n++;e.at=Math.max(e.at,x.at)}const pr=E.missionProgress(db);S.missao=pr?{id:'mission-'+pr.def.id,v:pr.value,done:pr.done}:null;
 S.cfg=cfg();base.cfg=JSON.stringify(S.cfg);S.metricas=m;S.nuvem=c;return S;
}
const ALVO={};for(const x of FocoAtlas.catalog().identities)ALVO[+x.id.split('-')[1]]=x.target;
function escrever(S){
 if(!base)return;
 for(const k in T){const [tab,f,novo]=T[k],b=base[k],vistos=new Set(),por=new Map(db[tab].map(r=>[r.id,r])),add=[];
  for(const o of S[k]){vistos.add(o.id);const antes=b.get(o.id);if(antes!==undefined&&antes===JSON.stringify(o))continue;
   const a=antes?JSON.parse(antes):null;let r=por.get(o.id);if(!r){if(a)continue;r={id:o.id,...novo()};add.push(r)}
   for(const c in f){if(o[c]===undefined||a&&JSON.stringify(a[c])===JSON.stringify(o[c]))continue;const [d,,para=id_,opc]=f[c];const v=para(o[c]);if(opc&&!v)delete r[d];else r[d]=v}
   if(k==='sessoes'&&a&&(a.data!==o.data||a.seg!==o.seg))delete r.daySeconds;}
  const fora=[...b.keys()].filter(i=>!vistos.has(i));
  if(fora.length){const s=new Set(fora);db[tab]=db[tab].filter(r=>!s.has(r.id));if(k==='sessoes')db.routine.ratings=db.routine.ratings.filter(x=>!s.has(x.session))}
  if(add.length)db[tab].push(...add);
 }
 const ord=S.ciclo.map(x=>x.id).join();if(ord!==base.ordem){const pos=new Map(S.ciclo.map((x,i)=>[x.id,i]));db.cycle.sort((a,b)=>(pos.get(a.id)??1e9)-(pos.get(b.id)??1e9))}
 const c=S.cfg,o=JSON.parse(base.cfg),mud=k=>JSON.stringify(c[k])!==JSON.stringify(o[k]);
 if(mud('meta')){db.settings.goal=c.meta;if(db.settings.minimum>c.meta)db.settings.minimum=c.meta}if(mud('minimo')){db.settings.minimum=c.minimo;if(db.settings.goal<c.minimo)db.settings.goal=c.minimo}
 if(mud('pausa'))db.settings.breakMin=c.pausa;if(mud('calmo'))db.settings.calm=c.calmo;if(mud('rev1'))db.settings.autoReview=c.rev1;if(mud('teto'))db.foco5={...obj(db.foco5),revisoesDia:c.teto};if(mud('oculto'))db.adhd.clockView=c.oculto?'hidden':'remaining';
 if(['som','vibrar','notificar','nivel','insistir','calar'].some(mud))gr(AVISOS,{...le(AVISOS,{}),som:c.som,vibrar:c.vibrar,notificar:c.notificar,nivel:c.nivel,insistir:c.insistir,calar:c.calar});if(['letra','parado','acesa'].some(mud))gr(APARELHO,{...le(APARELHO,{}),letra:c.letra,parado:c.parado,acesa:c.acesa});
 const x={};for(const k of ['numeros','jornada','dur','cap','estrategia','capa','capamov','luzhora','obra','avenida','fundo','abas'])if(mud(k))x[k]=c[k];if(Object.keys(x).length)db.animum={...ext(),v:1,cfg:{...obj(ext().cfg),...x}};
}
const gravar=S=>{if(S)escrever(S);save()};
/* ---------- conta ---------- */
function conta(){const a=le('meus-mapas-foco.cloud.auth.v1',{}),t=k=>document.getElementById(k)?.textContent||'';return {email:a.user?.email||'',titulo:t('sidebarStorageText')||'Dados locais',sub:t('focoCloudSideMeta'),estado:document.getElementById('sidebarStorage')?.dataset.cloudState||'idle'}}
const perfil=x=>{db.animum={...ext(),v:1,perfil:{...obj(ext().perfil),...x}};save()};
/* dia em que cada conquista chegou, para o verso gravado: [data, minutos estudados até ali, 1 se já era sua antes do registro] */
const datas=()=>obj(ext().datas);
function marcaDatas(ids,min,antes){const d={...datas()};let n=0;for(const i of ids)if(!Array.isArray(d[i])){d[i]=antes?[today(),0,1]:[today(),Math.round(min)||0];n++}if(n){db.animum={...ext(),v:1,datas:d};save()}return n}
/* ---------- rumo: caminho dos concursos, provas registradas e retratos da semana ---------- */
function rumo(){const r=structuredClone(obj(ext().rumo));r.cam=obj(r.cam);r.ret=obj(r.ret);for(const k in r.cam){const z=obj(r.cam[k]);r.cam[k]={...z,d:obj(z.d),f:obj(z.f),ck:obj(z.ck),...(Array.isArray(z.docs)?{docs:z.docs.filter(x=>Array.isArray(x)&&typeof x[0]==='string')}:{docs:undefined})}}
 r.provas=(Array.isArray(r.provas)?r.provas:[]).filter(p=>p&&typeof p==='object'&&/^\d{4}-\d\d-\d\d$/.test(p.data)&&Array.isArray(p.l)&&p.l.length&&p.l.every(x=>Array.isArray(x)&&typeof x[0]==='string'&&x[1]>0&&x[2]>=0&&x[2]<=x[1]&&x[3]>0)).map(p=>({...p,id:String(p.id),nome:String(p.nome||'Prova'),min:+p.min||0}));return r}
const rumoGrava=r=>{db.animum={...ext(),v:1,rumo:r};save()};
/* volta ao início sem mexer em ajustes, conta e nome. No modo progresso, concursos e assuntos ficam, sem histórico. */
function recomecar(modo){
 if(db.timer||!preserveHistory())return false;const n={...fresh(),animum:{modo:'vida'}},e=ext(),p=obj(e.perfil),r=obj(e.rumo);
 n.settings={...db.settings};n.routine.templates=structuredClone(db.routine.templates);n.adhd.clockView=db.adhd.clockView;if(db.foco5)n.foco5=structuredClone(db.foco5);
 n.animum={v:1,...(e.cfg?{cfg:e.cfg}:{}),perfil:{...(p.nome?{nome:p.nome}:{}),...(p.lema?{lema:p.lema}:{}),vitrine:[]}};
 if(modo==='progresso'){const zera=x=>{const y={...x};for(const k of ['parou','questoes','acertos'])delete y[k];return y};
  n.courses=structuredClone(db.courses);n.topics=db.topics.map(x=>({...zera(x),status:'new',reviewCreated:false}));n.notes=structuredClone(db.notes);n.cycle=structuredClone(db.cycle);
  n.tasks=db.tasks.filter(t=>!t.done&&t.type!=='review').map(t=>{const y=zera(t);for(const k of ['passo','quando','esqueci','anterior','error'])delete y[k];return y});
  if(r.cam)n.animum.rumo={cam:Object.fromEntries(Object.entries(r.cam).map(([k,z])=>[k,{d:obj(z.d),docs:z.docs}]))}}
 if(!validateBackup(JSON.parse(JSON.stringify(n))))return false;db=n;energy='normal';save();return true}
/* ---------- conquistas ---------- */
const poe=n=>{if(!E.validate(n))return false;db.atlasV3=n;save();return true};
const identidade=k=>poe({...E.config(db),identity:k});
function missao(k){const a=E.config(db),antes=db.atlasV3;db.atlasV3={...a,enabled:true,mission:null};const n=E.begin(db,k.replace('mission-',''),Date.now(),id());if(!n){db.atlasV3=antes;return false}return poe(n)}
const largar=()=>poe({...E.config(db),mission:null}),guardarMissao=()=>{const n=E.archive(db,Date.now());return n?poe(n):false};
/* ---------- rotina ---------- */
const dia=()=>routineDay(today(),true);
const energia=n=>{dia().energy=n?deNivel[n]:null;energy=n?deNivel[n]:'normal';save()};
const descanso=()=>{const d=dia();d.rest=!d.rest;d.recovery=d.rest?'rest':null;save();return d.rest};
const rito=(k,i)=>{const x=db.routine.templates[k==='inicio'?'start':'end'][i],d=dia();if(!x)return;d.done=d.done.includes(x.id)?d.done.filter(q=>q!==x.id):d.done.length<200?[...d.done,x.id]:d.done;save()};
const ritoMais=(k,t)=>{const a=db.routine.templates[k==='inicio'?'start':'end'];t=t.trim().slice(0,160);if(!t||a.length>=12||a.some(x=>x.text===t))return false;a.push({id:id(),text:t});save();return true};
const ritoMenos=(k,i)=>{db.routine.templates[k==='inicio'?'start':'end'].splice(i,1);save()};
const amanha=t=>{dia().next=String(t).trim().slice(0,300);save()};
function ultimaHoje(){const s=db.sessions.filter(x=>x.date===today()).sort((a,b)=>b.created-a.created)[0];return s?{id:s.id,q:db.routine.ratings.find(x=>x.session===s.id)?.quality??null}:null}
function atencao(n){const u=ultimaHoje();if(!u)return false;let r=db.routine.ratings.find(x=>x.session===u.id);if(!r){r={session:u.id,date:today(),energy:null,hour:null,quality:null};db.routine.ratings.push(r)}r.quality={1:2,2:3,3:4}[n];save();return true}
function distracao(){const t=db.timer;if(db.adhd.interruptions.length>=10000)db.adhd.interruptions.shift();db.adhd.interruptions.push({id:id(),date:today(),session:t?.id||'',at:t?currentElapsed():0});save()}
/* ---------- tempo: usa o motor, as travas e os registros de sempre ---------- */
function tempo(){const t=db.timer;if(!t)return null;const k=db.tasks.find(x=>x.id===t.task),tp=topic(t.topic),c=db.cycle.find(x=>x.id===t.cycle);return {id:t.id,titulo:t.kind==='break'?'Pausa':k?.title||(c&&tp?c.title+': '+tp.name:tp?.name||c?.title)||'Estudo livre',tarefa:t.task,topico:t.topic,curso:t.course,tipo:t.studyKind==='review'?'revisao':'estudo',dur:t.target/60,livre:t.mode==='free',parou:k?.parou||tp?.parou||'',run:t.running,pausa:t.kind==='break',ciclo:t.cycle||'',obra:t.obra||'',base:t.base||0}}
const trava=f=>afWithTimerLock(f);
/* Civitas: a obra escolhida no início fica no timer e passa para a sessão ao encerrar (campo opcional sessao.obra). */
if(typeof finishTimer==='function'&&!finishTimer.civ){const fim=finishTimer;finishTimer=function(...a){const t=db.timer,r=fim.apply(this,a);if(t?.obra){const x=db.sessions.find(y=>y.id===t.id);if(x){x.obra||=t.obra;save()}}return r};finishTimer.civ=1}
const comecar=o=>trava(()=>{if(db.timer){render();return false}focusCourse=o.curso||'';focusTopic=o.topico||'';focusTask=o.tarefa||'';focusCycle=o.ciclo||'';duration=Math.max(1,Math.min(720,Math.round(o.min||25)));mode=o.livre?'free':'countdown';minimal=false;page='focus';startTimer();if(db.timer&&!o.livre){db.timer.previsto=duration;save()}return true});
const pausa=n=>trava(()=>{if(db.timer)return false;page='focus';startTimer('break',Math.max(1,Math.min(120,n)));return true});
const alternar=()=>trava(()=>{if(db.timer)toggleTimer()});
const encerrar=()=>trava(()=>{if(db.timer)finishTimer(false)});
const estender=n=>trava(()=>{const t=db.timer;if(!t||t.mode!=='countdown')return;t.target=Math.min(43200,t.target+n*60);save();render()});
const ajustar=n=>trava(()=>{const t=db.timer;if(!t||t.mode!=='countdown')return;t.target=Math.max(60,Math.min(43200,Math.ceil(currentElapsed()/60)*60+n*60));save();if(!t.running)toggleTimer();else render()});
/* depois do fim, o mesmo cronômetro continua: a sessão sai da lista e volta a correr de onde parou, com o mesmo id. Descartar devolve o que já estava guardado */
const continuar=(t0,sid,n)=>trava(()=>{const i=db.sessions.findIndex(x=>x.id===sid);if(db.timer||i<0||!t0)return false;const s=db.sessions[i];db.sessions.splice(i,1);db.timer={...t0,id:s.id,course:s.course,topic:s.topic,mode:n?'countdown':'free',target:n?Math.min(43200,Math.max(60,s.seconds+n*60)):Math.max(60,Math.min(43200,t0.target||3600)),accum:s.seconds,started:Date.now(),running:true,base:Math.max(1,t0.base||s.seconds),guardada:s};if(Array.isArray(s.daySeconds))db.timer.daySeconds=s.daySeconds;else delete db.timer.daySeconds;if(s.obra)db.timer.obra=s.obra;afClockAnchor(db.timer,false);page='focus';save();render();return true});
/* tira do fim o tempo em que ninguém estava */
const corta=seg=>trava(()=>{const t=db.timer;if(!t)return;if(t.running)toggleTimer();const a=Math.max(1,t.accum-Math.max(0,seg));if(Array.isArray(t.daySeconds)){let r=a;t.daySeconds=t.daySeconds.map(([d,v])=>{const k=Math.min(v,r);r-=k;return[d,k]}).filter(x=>x[1]>0)}t.accum=a;save();render()});
let solto=null;
const descartar=()=>trava(()=>{const t=db.timer;if(!t)return;const n=currentPrecise();solto={...t,accum:n,running:false,started:null,...(t.kind==='study'?{daySeconds:timerDayEntries(t,n)}:{})};const g=t.guardada;if(g&&!db.sessions.some(x=>x.id===g.id))db.sessions.push(g);db.timer=null;save();render()});
const recuperar=()=>trava(()=>{if(db.timer||!solto)return false;db.timer=solto;if(solto.guardada)db.sessions=db.sessions.filter(x=>x.id!==solto.guardada.id);solto=null;page='focus';save();render();return true});
/* ---------- revisões ---------- */
function dataRevisao(n,curso,teto){const prova=course(curso)?.exam,q=new Map();for(const t of db.tasks)if(t.type==='review'&&!t.done)q.set(t.date,(q.get(t.date)||0)+1);let d=plusDays(today(),n);for(let i=0;i<60&&(q.get(d)||0)>=teto;i++)d=plusDays(d,1);return prova&&prova>today()&&d>=prova?null:d}
/* ---------- desfazer ---------- */
const foto=()=>JSON.stringify(db);
function voltar(raw){const x=JSON.parse(raw),tem=new Set(x.sessions.map(s=>s.id));x.timer=db.timer;void tem;if(!validateBackup(x))return false;db=x;save();return true}
/* ---------- cópias, agenda e aparelho ---------- */
const backup=()=>download('INTENTIO_COPIA_'+today()+'.json',JSON.stringify(db,null,2),'application/json'),restaurar=()=>document.getElementById('importFile').click(),csv=()=>exportCSV();
const ics=dias=>download('INTENTIO_AGENDA_'+today()+'.ics',FocoExchange.exportICS(today(),plusDays(today(),dias),false,true),'text/calendar;charset=utf-8');
function icsEntra(txt){const p=FocoExchange.parseICS(txt,60),n=FocoExchange.newEvents(p.rows).add;if(n.length)db.tasks.push(...n.map(r=>({id:id(),title:r.title,date:r.date,time:r.time||'',course:'',topic:'',type:'event',minutes:r.minutes||60,priority:2,done:false,icsUid:r.icsUid})));if(n.length)save();return {novos:n.length,fora:p.skipped.length,repetidos:p.rows.length-n.length}}
const cmd=sel=>document.querySelector(sel)?.click();
return {lote:v=>{lote=v;contada=null},ler,gravar,rumo,rumoGrava,datas,marcaDatas,recomecar,metricas,sem,tempo,decorrido:()=>currentPrecise(),comecar,pausa,alternar,encerrar,estender,continuar,corta,ajustar,descartar,recuperar,dataRevisao,foto,voltar,identidade,missao,largar,guardarMissao,perfil,energia,descanso,rito,ritoMais,ritoMenos,amanha,atencao,distracao,conta,preservar:()=>preserveHistory(),backup,restaurar,csv,ics,icsEntra,
 sessoesDe:k=>db.sessions.filter(s=>s.tarefa===k),giro(){if(db.timer||!db.cycle.length)return false;db.cycleRound++;save();return true},volta:()=>db.cycleRound||1,
 minutos:k=>(totalDay(k)+activeDay(k))/60,meta:()=>effectiveGoal(),obra(v){const t=db.timer;if(t&&t.kind==='study'&&!t.obra&&typeof v==='string'&&v){t.obra=v;save()}},previsto(k,n){const s=db.sessions.find(x=>x.id===k);if(s&&n){s.previsto=n;save()}},
 ocupado:()=>!!db.timer,MOTIVOS:Object.values(MOTIVO),id:()=>id(),atualizar:()=>cmd('.app-update'),versao:()=>document.querySelector('.app-update [data-update-status]')?.textContent||'',
 instalar:()=>window.focoPwa?.instalar?.(),instalavel:()=>!!window.focoPwa?.instalavel,
 get page(){return page},set page(v){page=v},alvo:()=>({tarefa:focusTask,min:duration}),aviso:f=>{const o=toast;toast=t=>f(t)||o(t)},tela(f){const o=render;render=()=>f(o);return ()=>o()},tique(f){const o=tick;tick=()=>{o();f()}},
 toastSolta:()=>clearTimeout(toastTimeout)};
})();
