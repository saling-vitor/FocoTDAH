/* Intentio — capa viva: o dia passa na capa.
   Cada gravura foi separada em camadas: o céu é desenhado aqui com a luz da hora (sol, lua na fase do dia,
   estrelas e nuvens) e o terreno com o emblema vem por cima, escurecendo à noite. Fogo, farol e janelas acendem.
   A hora mexe em variáveis do documento uma vez por minuto; nenhuma animação contínua roda sem necessidade. */
'use strict';
window.IntentioCapa=(()=>{
const TEMA=/*TEMAS*/{"orgao-agro":[84,50,23],"orgao-ambiente":[22,67,47],"orgao-arquitetura":[23,65,75],"orgao-aviacao":[35,57,85],"orgao-banco":[45,56,23],"orgao-bombeiros":[94,51,26],"orgao-conselho":[30,52,79],"orgao-contas":[27,62,50],"orgao-correio":[78,46,21],"orgao-cultura":[57,34,89],"orgao-educacao":[25,59,101],"orgao-energia":[42,47,98],"orgao-engenharia":[79,46,21],"orgao-estado":[68,51,27],"orgao-estrada":[29,63,101],"orgao-habitacao":[52,65,28],"orgao-industria":[43,50,54],"orgao-instituto":[38,78,56],"orgao-justica":[86,29,40],"orgao-militar":[53,66,28],"orgao-patrimonio":[81,49,22],"orgao-petroleo":[66,69,66],"orgao-plenario":[78,33,75],"orgao-porto":[27,70,79],"orgao-prefeitura":[90,42,19],"orgao-saneamento":[24,66,76],"orgao-saude":[30,69,56],"orgao-seguranca":[30,52,79],"orgao-tecnologia":[35,41,93],"orgao-territorio":[67,50,27],"orgao-trem":[84,29,38],"orgao-universidade":[24,57,98],"capa-1":[84,37,15],"capa-10":[83,49,22],"capa-11":[19,63,73],"capa-12":[89,40,17],"capa-13":[25,72,51],"capa-14":[24,60,104],"capa-15":[35,42,97],"capa-16":[36,60,89],"capa-17":[90,32,42],"capa-18":[84,27,37],"capa-2":[28,67,54],"capa-3":[20,62,72],"capa-4":[60,34,94],"capa-5":[85,50,22],"capa-6":[25,70,80],"capa-7":[23,58,102],"capa-8":[29,68,55],"capa-9":[56,33,91],"hoje-barco":[30,65,107],"hoje-farol":[34,77,85],"hoje-fogueira":[98,52,26],"hoje-lanterna":[67,77,41],"hoje-lua":[41,63,89],"hoje-planeta":[60,36,93],"hoje-sol":[46,40,34],"hoje-cidade":[34,50,76],"hoje-observatorio":[40,34,74],"hoje-serra":[28,56,52],"orgao-federal":[30,27,19]};
/* luzes e água de cada gravura, em fração do quadro 1300x440 */
const CFG={
 'hoje-sol':{fg:'hoje-sol',dunas:1},
 'hoje-farol':{l:['frente','acende'],luz:[['farol',.8,.143]],agua:.682},
 'hoje-barco':{l:['boia','frente','acende'],agua:.685},
 'hoje-fogueira':{l:['semp','acende'],luz:[['fogo',.8,.64]]},
 'hoje-lanterna':{l:['semp','acende'],luz:[['lanterna',.757,.47]]},
 'hoje-lua':{l:['acende'],agua:.682},
 'hoje-planeta':{l:['-astro']},
 'hoje-cidade':{luz:[['janelas']]},
 'hoje-observatorio':{luz:[['cupula']]},
 'hoje-serra':{luz:[['casa',.824,.665],['fumaca',.834,.49]]},
 'orgao-porto':{agua:.68},'orgao-petroleo':{agua:.68,luz:[['brasa',.7,.23]]},'orgao-bombeiros':{luz:[['brasa',.8,.33]]},'orgao-energia':{luz:[['raio',.8,.4]]},
 'capa-13':{agua:.69},'capa-6':{agua:.69},'capa-16':{luz:[['farol',.81,.2]]}};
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
const LUZ={farol:(x,y)=>`<i class="v-l v-farol" style="left:${x*100}%;top:${y*100}%"><b></b><b></b></i>`,fogo:(x,y)=>`<i class="v-l v-fogo" style="left:${x*100}%;top:${y*100}%"></i>`,lanterna:(x,y)=>`<i class="v-l v-lant" style="left:${x*100}%;top:${y*100}%"></i>`,luar:(x,y)=>`<i class="v-l v-luar" style="left:${x*100}%;top:${y*100}%"></i>`,brasa:(x,y)=>`<i class="v-l v-brasa" style="left:${x*100}%;top:${y*100}%"></i>`,raio:(x,y)=>`<i class="v-l v-raio" style="left:${x*100}%;top:${y*100}%"></i>`,
 janelas:(x,y,k)=>`<i class="v-img v-acende" style="background-image:url(assets/animum/viva/${k}-luz.webp)"></i>`,cupula:(x,y,k)=>`<i class="v-img v-abre" style="background-image:url(assets/animum/viva/${k}-noite.webp)"></i><i class="v-img v-acende" style="background-image:url(assets/animum/viva/${k}-luz.webp)"></i>`,
 casa:(x,y,k)=>`<i class="v-img v-acende" style="background-image:url(assets/animum/viva/${k}-luz.webp)"></i><i class="v-l v-lant pq" style="left:${x*100}%;top:${y*100}%"></i>`,fumaca:(x,y)=>`<i class="v-fum" style="left:${x*100}%;top:${y*100}%"><b></b><b></b><b></b></i>`};
/* a linha dourada das dunas segue a crista e avança com a meta do dia */
const CRISTA=/*CRISTA*/'M0 358 L60 358 L120 357 L180 353 L240 347 L300 344 L360 349 L420 360 L480 371 L540 378 L600 379 L660 377 L720 378 L780 381 L840 384 L900 383 L960 375 L1020 362 L1080 352 L1140 348 L1200 350 L1260 354 L1320 355';
function cena(k,o={}){const c=CFG[k]||{},tm=TEMA[k]||[40,44,60],img=`assets/animum/viva/${c.fg||k}.webp`,e=estado();
 return`<div class="sc capa viva${o.ouro?' ouro':''}" aria-hidden="true" data-v="${k}" style="--tema:${tm.join(',')}"><div class="vv">
 <i class="v-ceu"></i><i class="v-est"></i><i class="v-brilho"></i>${c.semSol?'':`<i class="v-sol"></i>`}${c.semLua?'':`<svg class="v-lua" viewBox="0 0 100 100" data-f="${e.f.toFixed(2)}">${lua(e.f)}</svg>`}<i class="v-nuv"></i>
 ${(c.l||[]).filter(n=>n[0]==='-').map(n=>`<i class="v-img v-${n.slice(1)}" style="background-image:url(assets/animum/viva/${c.fg||k}-${n.slice(1)}.webp)"></i>`).join('')}
 ${c.agua?`<i class="v-ref" style="top:${c.agua*100}%"></i>`:''}
 <i class="v-img v-fg" style="background-image:url(${img})"></i><i class="v-img v-tom" style="-webkit-mask-image:url(${img});mask-image:url(${img})"></i>
${(c.l||[]).filter(n=>n[0]!=='-').map(n=>`<i class="v-img v-${n}" style="background-image:url(assets/animum/viva/${c.fg||k}-${n}.webp)"></i>`).join('')}
 ${(c.luz||[]).map(([t,x,y,rx,ry])=>t==='aceso'?`<i class="v-img v-aceso" style="background-image:url(${img});-webkit-mask-image:radial-gradient(${rx}% ${ry}% at ${x*100}% ${y*100}%,#000 55%,#0000);mask-image:radial-gradient(${rx}% ${ry}% at ${x*100}% ${y*100}%,#000 55%,#0000)"></i>`:LUZ[t](x,y,k)).join('')}
 ${c.dunas&&o.meta!=null?`<svg class="v-meta" viewBox="0 0 1300 440" preserveAspectRatio="none"><path d="${CRISTA}" pathLength="100" style="stroke-dasharray:${(o.meta*100).toFixed(1)} 100"/></svg>`:''}
 ${o.cadente?'<i class="v-cad"></i>':''}</div></div>`}
let tm=0;const liga=()=>{aplica();clearInterval(tm);tm=setInterval(aplica,60000)};
document.addEventListener('visibilitychange',()=>{if(!document.hidden)aplica()});
liga();
return{cena,estado,aplica,CFG,TEMA,fase,set hora(h){forcada=h;aplica()}}})();
