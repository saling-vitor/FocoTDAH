/* Intentio — avisos com o app fechado.
   O aparelho se inscreve para receber notificações (Web Push) e manda à sua nuvem a agenda dos próximos avisos:
   fim da sessão, revisões do dia, prazos do edital e o mínimo do dia. Uma função na nuvem (Supabase) dispara
   cada aviso na hora, mesmo com o Intentio fechado. Sem a função instalada, nada disso é tentado.
   Como instalar a função: docs/AVISOS.md. */
'use strict';
window.AnimumAvisos=K=>{
const {P,A,I,b,esc,hoje,add,pl,fd,cur,curto,minDia,aviso,draw}=K;
const URL_='https://hapyzjfhbobtaellaejv.supabase.co',PUB='sb_publishable_C1DYi_orfah9EljItGs1Jw_kmSj93ym',FN=URL_+'/functions/v1/intentio-avisos',CH='intentio.avisos.v1',AUTH='meus-mapas-foco.cloud.auth.v1';
const ler=()=>{try{return{fim:1,rev:1,prazo:1,meta:1,on:0,...JSON.parse(localStorage.getItem(CH)||'{}')}}catch{return{fim:1,rev:1,prazo:1,meta:1,on:0}}};
let E=ler(),chave=null,estado='?',ult='',tm=0;
const grava=()=>{try{localStorage.setItem(CH,JSON.stringify(E))}catch{}};
const sessao=()=>{try{const s=JSON.parse(localStorage.getItem(AUTH)||'null');return s?.access_token&&s.expires_at*1000>Date.now()+30000?s:null}catch{return null}};
const suporta=()=>'serviceWorker' in navigator&&'PushManager' in window&&'Notification' in window;
const instalado=()=>matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
const ios=()=>/iP(hone|ad|od)/.test(navigator.userAgent)||navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1;
async function chama(corpo,metodo='POST'){const s=sessao();if(!s)throw Error('conta');const r=await fetch(FN,{method:metodo,headers:{apikey:PUB,Authorization:'Bearer '+s.access_token,'Content-Type':'application/json'},body:metodo==='GET'?undefined:JSON.stringify(corpo),keepalive:metodo!=='GET'});if(r.status===404)throw Error('servidor');if(!r.ok)throw Error('falha '+r.status);return r.json()}
/* a chave pública vem da própria função: sem função, sem chave, e o painel explica */
async function sonda(){/* a agenda da nuvem é uma por conta e fica com o Concurso */estado='vida';return;if(!suporta()){estado='sem';return}if(!sessao()){estado='conta';return}try{const j=await chama(null,'GET');chave=j.chave;estado=chave?'pronto':'servidor'}catch(e){estado=e.message==='conta'?'conta':'servidor'}}
const b64=s=>{const p='='.repeat((4-s.length%4)%4),r=atob((s+p).replace(/-/g,'+').replace(/_/g,'/'));return Uint8Array.from(r,c=>c.charCodeAt(0))};
async function inscreve(){const reg=await navigator.serviceWorker.ready;let s=await reg.pushManager.getSubscription();if(!s)s=await reg.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:b64(chave)});await chama({acao:'inscrever',sub:s.toJSON(),aparelho:navigator.userAgent.slice(0,120)});return s}
/* ---------- a agenda dos próximos sete dias ---------- */
const em=(d,h,m=0)=>{const[y,mo,da]=d.split('-').map(Number);return new Date(y,mo-1,da,h,m).toISOString()};
function agenda(){const S=K.S,L=[],agora=Date.now(),poe=(q,t,c,tag)=>{if(new Date(q).getTime()>agora+30000)L.push({quando:q,titulo:t,corpo:c,tag})};
 if(E.fim&&typeof db!=='undefined'&&db.timer?.running&&db.timer.mode==='countdown'){const t=db.timer,f=t.started+(t.target-(t.accum||0))*1000,T=P.tempo();poe(new Date(f).toISOString(),t.kind==='break'?'Fim da pausa':'Fim da sessão',t.kind==='break'?'Hora de voltar ao estudo.':(T?.titulo||'Estudo')+': tempo cumprido.','sessao')}
 for(let i=0;i<7;i++){const d=add(hoje(),i);
  if(E.rev){const r=S.tarefas.filter(x=>!x.feita&&!x.guardada&&x.tipo==='revisao'&&x.data===d);if(r.length)poe(em(d,19),pl(r.length,'revisão para hoje','revisões para hoje'),r.slice(0,3).map(x=>x.titulo).join(' · ').slice(0,140),'rev-'+d)}
  if(E.meta&&!(i===0&&minDia()>=1))poe(em(d,21),'Ainda dá tempo','Quinze minutos já contam como estudo de hoje.','meta-'+d)}
 if(E.prazo){const r=P.rumo();for(const c of S.cursos){const z=r.cam[c.id]||{},ds=Object.entries(z.d||{}).filter(([k])=>k!=='posse'&&!(k==='tit'&&z.semtit)).map(([k,v])=>[{insc:'Inscrição',pag:'Pagamento',hom:'Homologação',gab:'Gabarito e recurso',tit:'Prova de títulos',res:'Resultado final',posse:'Nomeação e posse'}[k]||k,v]);if(c.prova)ds.push(['Prova',c.prova]);
  for(const[n,d]of ds){if(!d||d<hoje())continue;const ti=n+' · '+curto(c);for(const a of [3,1,0]){const q=add(d,-a);if(q>=hoje()&&q<=add(hoje(),20))poe(em(q,9),a?`${n} em ${pl(a,'dia','dias')}`:`${n} é hoje`,curto(c)+', '+fd(d,{day:'numeric',month:'long'}),'prazo-'+c.id+'-'+n+'-'+a)}}}}
 return L.sort((x,y)=>x.quando<y.quando?-1:1).slice(0,48)}
let indo=false;
async function sincroniza(forca){if(!E.on||estado!=='pronto'||indo)return;const l=agenda(),k=JSON.stringify(l);if(!forca&&k===ult)return;indo=true;try{await chama({acao:'agenda',itens:l});ult=k}catch{}finally{indo=false}}
const liga=()=>{clearInterval(tm);if(E.on)tm=setInterval(()=>sincroniza(),30000)};
/* ---------- painel em Ajustes › Avisos ---------- */
const MSG={vida:['Os avisos com o app fechado funcionam no modo Concurso.','No Vida, os avisos chegam com o app aberto.'],sem:['Este navegador não recebe avisos com o app fechado.',''],conta:['Entre na sua conta para receber avisos com o app fechado.','Os avisos são mandados pela sua nuvem.'],servidor:['A função de avisos ainda não está instalada na sua nuvem.','O passo a passo está em docs/AVISOS.md, no projeto. Depois disso, este botão passa a funcionar.'],'?':['Verificando…','']};
function painel(){const iosSem=ios()&&!instalado(),ok=estado==='pronto';
 const sw_=(k,l,s)=>`<button class="sw" role="switch" aria-checked="${!!E[k]}" data-a="avf" data-v="${k}" ${E.on?'':'disabled'}><span><b>${l}</b><small>${s}</small></span><i></i></button>`;
 return`<div class="avf"><div class="row bt"><div><b>Com o app fechado</b><small>${iosSem?'No iPhone e no iPad, instale o Intentio na Tela de Início (Compartilhar › Adicionar à Tela de Início) e abra por lá.':ok?(E.on?'Ligado neste aparelho.':'Fim da sessão, revisões, prazos e o mínimo do dia chegam mesmo com o Intentio fechado.'):esc(MSG[estado][0])}</small></div>${ok&&!iosSem?b('avon',E.on?'Desligar':'Ligar',{c:E.on?'sm':'p sm',i:E.on?'x':'sino'}):b('avsonda','Verificar',{c:'g sm',i:'ciclo'})}</div>${!ok&&MSG[estado][1]?`<small>${esc(MSG[estado][1])}</small>`:''}${E.on?`<div>${sw_('fim','Fim da sessão e da pausa','Na hora em que o tempo acaba.')}${sw_('rev','Revisões do dia','Às 19 h, se houver revisão aberta.')}${sw_('prazo','Prazos do edital','Três dias antes, na véspera e no dia, às 9 h.')}${sw_('meta','Mínimo do dia','Às 21 h, só se ainda não houve estudo.')}</div>`:''}</div>`}
A.avf=v=>{E[v]=E[v]?0:1;grava();sincroniza(1);draw()};
A.avsonda=async()=>{estado='?';draw();await sonda();draw()};
A.avon=async()=>{if(E.on){E.on=0;grava();liga();try{const reg=await navigator.serviceWorker.ready,s=await reg.pushManager.getSubscription();if(s){await chama({acao:'sair',endpoint:s.endpoint}).catch(()=>{});await s.unsubscribe()}}catch{}draw();aviso('Avisos com o app fechado desligados neste aparelho.');return}
 try{const p=await Notification.requestPermission();if(p!=='granted'){aviso('Sem permissão de notificação. Ela pode ser dada nos ajustes do navegador.');return}await inscreve();E.on=1;grava();liga();await sincroniza(1);aviso('Pronto. Os avisos chegam mesmo com o app fechado.')}catch(e){aviso('Não deu para ligar agora. Confira a conexão e tente de novo.')}draw()};
/* ao sair do app (trocar de app, bloquear a tela) a agenda vai atualizada */
document.addEventListener('visibilitychange',()=>sincroniza());
/* com os avisos da nuvem ligados, o teste também vai pela nuvem: chega com o app fechado e a tela bloqueada */
const teste0=A.notiteste;A.notiteste=(...a)=>{if(!(E.on&&estado==='pronto'))return teste0?.(...a);chama({acao:'teste'}).then(j=>{if(!j.aparelhos)aviso('Nenhum aparelho recebeu. Desligue e ligue os avisos de novo.')}).catch(()=>aviso('Não deu para mandar o teste agora. Confira a conexão.'));aviso('Saia do app ou bloqueie a tela agora. O teste chega em uns 10 segundos.')};
sonda().then(()=>{liga();sincroniza(1)});
return{painel,agenda,sincroniza}};
