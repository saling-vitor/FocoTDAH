/* Intentio — capa viva: o dia passa na capa.
   Cada gravura foi separada em camadas: o céu é desenhado aqui com a luz da hora (sol, lua na fase do dia,
   estrelas e nuvens) e o terreno com o emblema vem por cima, escurecendo à noite. Fogo, farol e janelas acendem.
   A hora mexe em variáveis do documento uma vez por minuto; nenhuma animação contínua roda sem necessidade. */
'use strict';
window.IntentioCapa=(()=>{
const TEMA=/*TEMAS*/{"orgao-agro":[84,50,23],"orgao-ambiente":[22,67,47],"orgao-arquitetura":[23,65,75],"orgao-aviacao":[35,57,85],"orgao-banco":[45,56,23],"orgao-bombeiros":[94,51,26],"orgao-conselho":[30,52,79],"orgao-contas":[27,62,50],"orgao-correio":[78,46,21],"orgao-cultura":[57,34,89],"orgao-educacao":[25,59,101],"orgao-energia":[42,47,98],"orgao-engenharia":[79,46,21],"orgao-estado":[68,51,27],"orgao-estrada":[29,63,101],"orgao-habitacao":[52,65,28],"orgao-industria":[43,50,54],"orgao-instituto":[38,78,56],"orgao-justica":[86,29,40],"orgao-militar":[53,66,28],"orgao-patrimonio":[81,49,22],"orgao-petroleo":[66,69,66],"orgao-plenario":[78,33,75],"orgao-porto":[27,70,79],"orgao-prefeitura":[90,42,19],"orgao-saneamento":[24,66,76],"orgao-saude":[30,69,56],"orgao-seguranca":[30,52,79],"orgao-tecnologia":[35,41,93],"orgao-territorio":[67,50,27],"orgao-trem":[84,29,38],"orgao-universidade":[24,57,98],"capa-1":[84,37,15],"capa-10":[83,49,22],"capa-11":[19,63,73],"capa-12":[89,40,17],"capa-13":[25,72,51],"capa-14":[24,60,104],"capa-15":[35,42,97],"capa-16":[36,60,89],"capa-17":[90,32,42],"capa-18":[84,27,37],"capa-2":[28,67,54],"capa-3":[20,62,72],"capa-4":[60,34,94],"capa-5":[85,50,22],"capa-6":[25,70,80],"capa-7":[23,58,102],"capa-8":[29,68,55],"capa-9":[56,33,91],"hoje-barco":[30,65,107],"hoje-farol":[34,77,85],"hoje-fogueira":[98,52,26],"hoje-lanterna":[67,77,41],"hoje-lua":[41,63,89],"hoje-planeta":[60,36,93],"hoje-sol":[46,40,34],"hoje-cidade":[34,50,76],"hoje-observatorio":[40,34,74],"hoje-serra":[28,56,52],"orgao-federal":[30,27,19]};
/* luzes e água de cada gravura, no desenho original (x de -200 a 1500, y de 0 a 440).
   Cada capa tem dois quadros pintados: largo (computador e iPad) e estreito (celular), e o quadro estreito vale até 639 px de largura. */
const QD={l:[20,1240],s:[620,840]};
const CFG={
 'hoje-sol':{dunas:1},
 'hoje-farol':{luz:[['farol',1040,88]],agua:.682},
 'hoje-barco':{agua:.685},
 'hoje-fogueira':{luz:[['fogo',1040,236]]},
 'hoje-lanterna':{luz:[['lanterna',1040,182]]},
 'hoje-lua':{},
 'hoje-planeta':{},
 'hoje-cidade':{l:['acende']},
 'hoje-observatorio':{l:['acende']},
 'hoje-serra':{l:['acende'],luz:[['fumaca',986,184]]}};
const CEU=[[0,'6,7,15','16,18,36'],[4.6,'10,12,26','30,27,48'],[5.8,'28,30,52','112,66,58'],[6.8,'48,58,86','196,128,78'],[8.5,'54,84,122','176,162,128'],[12,'58,96,138','166,170,150'],[16,'56,86,124','178,150,108'],[17.6,'48,54,86','206,126,70'],[18.5,'36,30,56','168,78,50'],[19.4,'18,18,40','66,40,58'],[21,'8,9,22','22,21,44'],[24,'6,7,15','16,18,36']];
const mix=(a,b,k)=>a.split(',').map((v,i)=>Math.round(+v+(+b.split(',')[i]-v)*k)).join(',');
const ceu=h=>{const i=CEU.findIndex(x=>x[0]>h),a=CEU[i-1],z=CEU[i],k=(h-a[0])/(z[0]-a[0]);return[mix(a[1],z[1],k),mix(a[2],z[2],k)]};
const noite=h=>h<5||h>=20.4?1:h<7?1-(h-5)/2:h>17.6?(h-17.6)/2.8:0;
/* fase da lua: 0 nova, .5 cheia */
const fase=(t=Date.now())=>((t-Date.UTC(2000,0,6,18,14))/864e5%29.530588+29.530588)%29.530588/29.530588;
let forcada=null;
const hora=()=>{if(forcada!=null)return forcada;const d=new Date();return d.getHours()+d.getMinutes()/60};
/* o arco passa do meio para a direita, longe do texto da esquerda */
const arco=p=>[38+p*58,86-Math.sin(Math.PI*Math.min(1,Math.max(0,p)))*72];
function estado(h=hora()){const n=noite(h),[t,o]=ceu(h),sp=(h-5.8)/(18.7-5.8),mp=((h+24-18.3)%24)/11.6,f=fase(),cheia=1-Math.abs(f-.5)*2,[sx,sy]=arco(sp),[mx,my]=arco(mp),dourada=Math.max(0,1-Math.abs(h-6.6)/1.3)+Math.max(0,1-Math.abs(h-18)/1.3);
 return{h,n,t,o,sx,sy,mx,my,so:sp>0&&sp<1?1:0,mo:mp>0&&mp<1&&f>.04&&f<.96?(.3+.7*n):0,f,cheia,dourada:Math.min(1,dourada),sp}}
function aplica(){const e=estado(),r=document.documentElement.style,s=(k,v)=>r.setProperty(k,v);
 s('--ct',e.t);s('--ch',e.o);s('--vn',e.n.toFixed(3));s('--vd',(1-e.n).toFixed(3));s('--vsx',e.sx.toFixed(2)+'%');s('--vsy',e.sy.toFixed(2)+'%');s('--vmx',e.mx.toFixed(2)+'%');s('--vmy',e.my.toFixed(2)+'%');
 s('--vso',e.so);s('--vmo',e.mo.toFixed(2));s('--vgo',e.dourada.toFixed(2));
 /* o terreno: de dia, a cor da gravura; no fim da tarde, ouro; à noite, azul e mais escuro, menos no luar */
 s('--vfb',(1-.46*e.n+.12*e.n*e.cheia).toFixed(3));s('--vfs',(1-.32*e.n).toFixed(3));s('--vtc',e.n>.5?'40,56,120':'232,140,70');s('--vto',(e.n>.5?.34*e.n:.26*e.dourada).toFixed(3));
 document.querySelectorAll('.viva .v-lua').forEach(l=>{if(l.dataset.f!==e.f.toFixed(2)){l.dataset.f=e.f.toFixed(2);l.innerHTML=lua(e.f)}})}
function lua(p){const c=Math.cos(p*2*Math.PI),cr=p<.5,rx=Math.abs(c)*44;return`<defs><radialGradient id="lg_" cx="42%" cy="38%"><stop offset="0" stop-color="#fff4d6"/><stop offset="1" stop-color="#d2b27a"/></radialGradient></defs><circle cx="50" cy="50" r="44" fill="#1c2036" opacity=".5"/><path fill="url(#lg_)" stroke="#e9d3a3" stroke-width="1.2" d="M50 6A44 44 0 0 ${cr?1:0} 50 94A${rx.toFixed(1)} 44 0 0 ${(cr?c>0:c<0)?1:0} 50 6Z"/><g fill="#a88754" opacity=".32"><circle cx="${cr?64:36}" cy="38" r="6"/><circle cx="${cr?57:43}" cy="64" r="4"/><circle cx="${cr?70:30}" cy="58" r="3"/></g>`}
const LUZ={farol:(x,y)=>`<i class="v-l v-farol" style="left:${x*100}%;top:${y*100}%"><b></b><b></b></i>`,fogo:(x,y)=>`<i class="v-l v-fogo" style="left:${x*100}%;top:${y*100}%"></i>`,lanterna:(x,y)=>`<i class="v-l v-lant" style="left:${x*100}%;top:${y*100}%"></i>`,luar:(x,y)=>`<i class="v-l v-luar" style="left:${x*100}%;top:${y*100}%"></i>`,brasa:(x,y)=>`<i class="v-l v-brasa" style="left:${x*100}%;top:${y*100}%"></i>`,raio:(x,y)=>`<i class="v-l v-raio" style="left:${x*100}%;top:${y*100}%"></i>`,fumaca:(x,y)=>`<i class="v-fum" style="left:${x*100}%;top:${y*100}%"><b></b><b></b><b></b></i>`};
/* a linha dourada das dunas segue a crista e avança com a meta do dia */
const CRISTA={l:'M0 343 L20 341 L40 340 L60 338 L80 337 L100 335 L120 334 L140 334 L160 333 L180 333 L200 333 L220 334 L240 335 L260 337 L280 339 L300 341 L320 343 L340 346 L360 349 L380 351 L400 354 L420 357 L440 360 L460 362 L480 364 L500 366 L520 367 L540 368 L560 369 L580 369 L600 370 L620 369 L640 369 L660 369 L680 368 L700 367 L720 367 L740 366 L760 366 L780 365 L800 365 L820 365 L840 365 L860 365 L880 365 L900 365 L920 365 L940 365 L960 365 L980 365 L1000 365 L1020 365 L1040 364 L1060 363 L1080 361 L1100 360 L1120 358 L1140 356 L1160 353 L1180 351 L1200 348 L1220 346 L1240 343',s:'M0 370 L20 369 L40 369 L60 369 L80 368 L100 367 L120 367 L140 366 L160 366 L180 365 L200 365 L220 365 L240 365 L260 365 L280 365 L300 365 L320 365 L340 365 L360 365 L380 365 L400 365 L420 365 L440 364 L460 363 L480 361 L500 360 L520 358 L540 356 L560 353 L580 351 L600 348 L620 346 L640 343 L660 340 L680 338 L700 336 L720 334 L740 333 L760 332 L780 332 L800 331 L820 332 L840 332'};
/* as camadas só aparecem juntas, já decodificadas: nada surge aos pedaços */
const PRONTA=new Set(),ESPERA=new Map();
function prepara(urls,id){const f=urls.filter(u=>!PRONTA.has(u));if(!f.length)return true;
 Promise.all(f.map(u=>{const i=new Image();i.src=u;return(i.decode?i.decode():Promise.resolve()).catch(()=>{})})).then(()=>{f.forEach(u=>PRONTA.add(u));document.querySelectorAll(`.vv.esp[data-q="${id}"]`).forEach(v=>v.classList.remove('esp'))});return false}
function quadro(k,q,c,o,e){const[x0,w]=QD[q],su=q==='s'?'-s':'',base=`assets/animum/viva/${k}`,img=`${base}${su}.webp`,cam=(c.l||[]).map(n=>`${base}-${n}${su}.webp`),id=k+su,ok=prepara([img,...cam],id);
 return`<div class="vv ${q}${ok?'':' esp'}" data-q="${id}">
 <i class="v-ceu"></i><i class="v-est"></i><i class="v-brilho"></i><i class="v-sol"></i><svg class="v-lua" viewBox="0 0 100 100" data-f="${e.f.toFixed(2)}">${lua(e.f)}</svg><i class="v-nuv"></i>
 ${c.agua?`<i class="v-ref" style="top:${c.agua*100}%"></i>`:''}
 <i class="v-img v-fg" style="background-image:url(${img})"></i><i class="v-img v-tom" style="-webkit-mask-image:url(${img});mask-image:url(${img})"></i>
 ${cam.map((u,i)=>`<i class="v-img v-${c.l[i]}" style="background-image:url(${u})"></i>`).join('')}
 ${(c.luz||[]).map(([t,x,y])=>LUZ[t]((x-x0)/w,y/440,k)).join('')}
 ${c.dunas&&o.meta!=null?`<svg class="v-meta" viewBox="0 0 ${w} 440" preserveAspectRatio="none"><path d="${CRISTA[q]}" pathLength="100" style="stroke-dasharray:${(o.meta*100).toFixed(1)} 100"/></svg>`:''}
 ${o.cadente?'<i class="v-cad"></i>':''}</div>`}
function cena(k,o={}){const c=CFG[k]||{},tm=TEMA[k]||[40,44,60],e=estado();
 return`<div class="sc capa viva${o.ouro?' ouro':''}" aria-hidden="true" data-v="${k}" style="--tema:${tm.join(',')}">${quadro(k,'l',c,o,e)}${quadro(k,'s',c,o,e)}</div>`}
let tm=0;const liga=()=>{aplica();clearInterval(tm);tm=setInterval(aplica,60000)};
document.addEventListener('visibilitychange',()=>{if(!document.hidden)aplica()});
liga();
return{cena,estado,aplica,CFG,TEMA,fase,set hora(h){forcada=h;aplica()}}})();
