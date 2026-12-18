/* Intentio — capa animada de Hoje.
   Cada gravura foi pintada no motor das medalhas em dois quadros: largo (computador e iPad) e estreito (celular).
   Sem dia e noite: cada capa tem o movimento dela. O farol gira a luz, o barco navega, a fogueira solta faíscas,
   a lanterna balança, as janelas acendem, a fumaça sobe. Tudo em CSS, parado quando o sistema pede menos movimento. */
'use strict';
window.IntentioCapa=(()=>{
const TEMA=/*TEMAS*/{"orgao-agro":[84,50,23],"orgao-ambiente":[22,67,47],"orgao-arquitetura":[23,65,75],"orgao-aviacao":[35,57,85],"orgao-banco":[45,56,23],"orgao-bombeiros":[94,51,26],"orgao-conselho":[30,52,79],"orgao-contas":[27,62,50],"orgao-correio":[78,46,21],"orgao-cultura":[57,34,89],"orgao-educacao":[25,59,101],"orgao-energia":[42,47,98],"orgao-engenharia":[79,46,21],"orgao-estado":[68,51,27],"orgao-estrada":[29,63,101],"orgao-habitacao":[52,65,28],"orgao-industria":[43,50,54],"orgao-instituto":[38,78,56],"orgao-justica":[86,29,40],"orgao-militar":[53,66,28],"orgao-patrimonio":[81,49,22],"orgao-petroleo":[66,69,66],"orgao-plenario":[78,33,75],"orgao-porto":[27,70,79],"orgao-prefeitura":[90,42,19],"orgao-saneamento":[24,66,76],"orgao-saude":[30,69,56],"orgao-seguranca":[30,52,79],"orgao-tecnologia":[35,41,93],"orgao-territorio":[67,50,27],"orgao-trem":[84,29,38],"orgao-universidade":[24,57,98],"capa-1":[84,37,15],"capa-10":[83,49,22],"capa-11":[19,63,73],"capa-12":[89,40,17],"capa-13":[25,72,51],"capa-14":[24,60,104],"capa-15":[35,42,97],"capa-16":[36,60,89],"capa-17":[90,32,42],"capa-18":[84,27,37],"capa-2":[28,67,54],"capa-3":[20,62,72],"capa-4":[60,34,94],"capa-5":[85,50,22],"capa-6":[25,70,80],"capa-7":[23,58,102],"capa-8":[29,68,55],"capa-9":[56,33,91],"hoje-barco":[30,65,107],"hoje-farol":[34,77,85],"hoje-fogueira":[98,52,26],"hoje-lanterna":[67,77,41],"hoje-lua":[41,63,89],"hoje-planeta":[60,36,93],"hoje-sol":[46,40,34],"hoje-cidade":[34,50,76],"hoje-observatorio":[40,34,74],"hoje-serra":[28,56,52],"orgao-federal":[30,27,19]};

/* caixa do emblema em cada quadro: [x0,y0,x1,y1] em fração */
const BX={"lua":{"l":[0.7718,0.1818,0.8875,0.5466],"s":[0.3997,-0.0184,0.6282,0.4039]},"lanterna":{"l":[0.7819,0.1545,0.8629,0.5773],"s":[0.4196,-0.05,0.5796,0.4395]},"fogueira":{"l":[0.7661,0.3545,0.8786,0.7614],"s":[0.3885,0.1816,0.6107,0.6526]},"observatorio":{"l":[0.7456,0.3648,0.8992,0.7591],"s":[0.3479,0.1934,0.6513,0.65]},"serra":{"l":[0.7488,0.4784,0.898,0.7648],"s":[0.3543,0.325,0.6489,0.6566]},"barco":{"l":[0.7476,0.3659,0.8972,0.725],"s":[0.3519,0.1947,0.6473,0.6105]},"cidade":{"l":[0.6734,0.3477,0.9706,0.7045],"s":[0.2054,0.1737,0.7922,0.5868]},"planeta":{"l":[0.7593,0.2091,0.8855,0.4989],"s":[0.375,0.0132,0.6242,0.3487]},"farol":{"l":[0.7665,0.2716,0.8782,0.7534],"s":[0.3893,0.0855,0.6099,0.6434]}};
/* camadas: obj = emblema solto (anima por cima do fundo); acende = luz das janelas */
const CFG={'hoje-sol':{dunas:1},'hoje-farol':{obj:1},'hoje-barco':{obj:1},'hoje-fogueira':{},'hoje-lua':{obj:1},'hoje-lanterna':{obj:1},'hoje-planeta':{obj:1},'hoje-cidade':{acende:1},'hoje-observatorio':{acende:1},'hoje-serra':{acende:1}};
const CRISTA={l:'M0 343 L20 341 L40 340 L60 338 L80 337 L100 335 L120 334 L140 334 L160 333 L180 333 L200 333 L220 334 L240 335 L260 337 L280 339 L300 341 L320 343 L340 346 L360 349 L380 351 L400 354 L420 357 L440 360 L460 362 L480 364 L500 366 L520 367 L540 368 L560 369 L580 369 L600 370 L620 369 L640 369 L660 369 L680 368 L700 367 L720 367 L740 366 L760 366 L780 365 L800 365 L820 365 L840 365 L860 365 L880 365 L900 365 L920 365 L940 365 L960 365 L980 365 L1000 365 L1020 365 L1040 364 L1060 363 L1080 361 L1100 360 L1120 358 L1140 356 L1160 353 L1180 351 L1200 348 L1220 346 L1240 343',s:'M0 280 L20 279 L40 279 L60 278 L80 278 L100 278 L120 278 L140 278 L160 278 L180 278 L200 278 L220 278 L240 278 L260 278 L280 278 L300 278 L320 277 L340 276 L360 275 L380 274 L400 272 L420 270 L440 268 L460 266 L480 263 L500 260 L520 258 L540 255 L560 253 L580 251 L600 249 L620 247'};
const p=(x,y)=>`left:${(x*100).toFixed(2)}%;top:${(y*100).toFixed(2)}%`;
const brilhos=q=>(q==='s'?[[.12,.14],[.3,.08],[.72,.1],[.88,.22],[.2,.3]]:[[.36,.1],[.48,.22],[.6,.07],[.7,.18],[.93,.12],[.98,.3]]).map(([x,y],i)=>`<i class="v-tw" style="${p(x,y)};--d:${(i*1.3).toFixed(1)}s"></i>`).join('');
const cadente='<i class="v-cad2"></i>';
/* efeitos de cada capa, posicionados pela caixa do emblema */
const FX={
 sol:(b,q)=>`<i class="v-l v-calor" style="${p(q==='s'?.07:.605,q==='s'?.534:.66)}"></i><i class="v-areia"></i>`,
 farol:([a,c,d,e])=>`<i class="v-l v-farol" style="${p((a+d)/2,c+(e-c)*.12)}"><b></b><b></b></i>`,
 fogueira:([a,c,d,e])=>`<i class="v-l v-fogo" style="${p((a+d)/2,c+(e-c)*.5)}"></i><i class="v-fa" style="${p((a+d)/2,c+(e-c)*.3)}"><b></b><b></b><b></b><b></b><b></b></i>`,
 barco:([a,c,d,e])=>`<i class="v-rasto" style="${p((a+d)/2,e-.02)}"></i>`,
 lua:()=>'',lanterna:()=>'',planeta:()=>cadente,
 cidade:()=>'',observatorio:()=>cadente,
 serra:([a,c,d,e])=>`<i class="v-fum" style="${p(a+(d-a)*.59,c+(e-c)*.07)}"><b></b><b></b><b></b></i>`};
/* as camadas só aparecem juntas, já decodificadas: nada surge aos pedaços */
const PRONTA=new Set();
function prepara(urls,id){const f=urls.filter(u=>!PRONTA.has(u));if(!f.length)return true;
 Promise.all(f.map(u=>{const i=new Image();i.src=u;return(i.decode?i.decode():Promise.resolve()).catch(()=>{})})).then(()=>{f.forEach(u=>PRONTA.add(u));document.querySelectorAll(`.vv.esp[data-q="${id}"]`).forEach(v=>v.classList.remove('esp'))});return false}
function quadro(k,q,c,o){const n=k.slice(5),su=q==='s'?'-s':'',base=`assets/animum/viva/${k}`,bg=`${base}${su}.webp`,ob=c.obj?`${base}-obj${su}.webp`:'',ac=c.acende?`${base}-acende${su}.webp`:'',b=BX[n]?.[q]||[.75,.3,.9,.75],id=k+su,ok=prepara([bg,ob,ac].filter(Boolean),id);
 const objeto=ob?`<div class="v-mov m-${n}" style="transform-origin:${(((b[0]+b[2])/2)*100).toFixed(2)}% ${(b[1]*100).toFixed(2)}%"><i class="v-img" style="background-image:url(${ob})"></i>${n==='lanterna'?`<i class="v-l v-lant" style="${p((b[0]+b[2])/2,b[1]+(b[3]-b[1])*.58)}"></i>`:''}</div>`:'';
 return`<div class="vv ${q}${ok?'':' esp'}" data-q="${id}">
 <i class="v-img v-fundo" style="background-image:url(${bg})"></i>${brilhos(q)}${ac?`<i class="v-img v-acende" style="background-image:url(${ac})"></i>`:''}${objeto}${(FX[n]||(()=>''))(b,q)}
 ${c.dunas&&o.meta!=null?`<svg class="v-meta" viewBox="0 0 ${q==='s'?628:1240} ${q==='s'?380:440}" preserveAspectRatio="none"><path d="${CRISTA[q]}" pathLength="100" style="stroke-dasharray:${(o.meta*100).toFixed(1)} 100"/></svg>`:''}
 ${o.cadente?'<i class="v-cad"></i>':''}</div>`}
function cena(k,o={}){const c=CFG[k]||{},tm=TEMA[k]||[40,44,60];
 return`<div class="sc capa viva${o.ouro?' ouro':''}" aria-hidden="true" data-v="${k}" style="--tema:${tm.join(',')}">${quadro(k,'l',c,o)}${quadro(k,'s',c,o)}</div>`}
return{cena,CFG,TEMA}})();
