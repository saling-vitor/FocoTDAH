/* Intentio — marca: "Do traço à cor". O mesmo hexágono e a mesma chama; à esquerda a linha, à direita a pintura fosca.
   Folha de 64 x 96. desenho(id) é a marca inteira; sinal(id) é só a chama, só onde a marca fica pequena;
   enche(q,id,tom) é a chama que enche e viva(q,id,tom) é a marca inteira enchendo de baixo para cima com o andamento de 0 a 1. O id precisa ser diferente em cada lugar da tela, porque os recortes são por nome.
   Cores e regras de uso: docs/MARCA.md */
'use strict';
window.AnimumMarca=(()=>{
/* o desenho é um só; a cor diz o modo: brasa no Concurso, folha no Vida */const VD=window.__MODO==='vida';
const HX='M32 3L59 22.600V73.400L32 93L5 73.400V22.600z',F1='M35.600 17.500C41 29.500 49.200 40 49.200 56.500C49.200 70.500 42 80 32 80C21.500 80 14.800 70.500 14.800 58.500C14.800 48.500 20 42 24.700 34.300C27.200 36.800 27.600 40.600 30.300 40.600C33 38.500 34.700 29 35.600 17.500z',
F2='M38.200 37.600C41.800 44 44.700 51 44.700 58.500C44.700 69 39.500 76 32 76C24.300 76 19.400 69 19.400 61.300C19.400 54.500 21.400 50.200 23.900 46.200C28.800 46.300 31.200 44.600 33.200 42.200C34.800 40.300 36.400 38.800 38.200 37.600z',GO='M33.500 47.500C34.500 54 39.300 57.500 39.300 64.300C39.300 69.300 36 72.600 32 72.600C28 72.600 24.700 69.300 24.700 65C24.700 58.500 31 55.500 33.500 47.500z',DIR='M32 0H64V96H32z';
const COR={linha:'#d4ad70',brasa:'#c4643f',mel:'#d99a56',marfim:'#f3e4c2',tinta:'#161f26',preto:'#0e0c0a',ceu:VD?['#10232e','#1f5450','#6f9f74']:['#241534','#5a3348','#a8604e']};
/* cores de estado: brasa no dia a dia, ardósia no Foco, sálvia quando algo foi concluído */
const TONS={brasa:VD?['#3f8f68','#a3c97c']:['#c4643f','#d99a56'],foco:['#4b6d88','#8fabc4'],feito:['#5f7f64','#9db58f']};
const ln=(d,w,c=COR.linha,x='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"${x}/>`,ch=(d,c,x='')=>`<path d="${d}" fill="${c}"${x}/>`,op=o=>` opacity="${o}"`,svg=(m,x='')=>`<svg class="mrc" viewBox="0 0 64 96" aria-hidden="true"${x}>${m}</svg>`;
const linha=(k=1)=>ln(F1,2.200*k)+ln(F2,1.890*k)+ln(GO,1.720*k);
const chama=([A,B]=TONS.brasa)=>ch(F1,A)+ln(F1,2,COR.tinta)+ch('M36.500 21C47 39 46.500 63 31 80C42 80 49.200 70.500 49.200 56.500C49.200 40 41.500 30 36.500 21z','#120a18',op(.26))+ch('M35.300 22C35 30 33.500 38 30.500 41.500C33.800 39.500 36 31 36.300 24z','#fff0d2',op(.3))+ch('M16.600 60C16.600 50.500 21 44 24.900 37.500C19.500 46 15.500 51.500 15.800 59.500z','#fff0d2',op(.5))
 +ch(F2,B)+ln(F2,1.700,COR.tinta)+ch('M38.600 39.500C42 46 44.700 51.500 44.700 58.500C44.700 69 39.500 76 32 76C40 70 42 54 37 42z','#120a18',op(.17))+ch('M21.500 61C21.500 55 23 51.500 25.200 48.300C29 48.200 31.800 46.800 34 44.200C31.500 48.500 27 50 25.800 50.500C23.500 54 22.500 57 22.800 62z','#fff0d2',op(.34))
 +ch(GO,COR.marfim)+ln(GO,1.500,COR.tinta)+ch('M33.700 49.500C34.700 55 39.300 58 39.300 64.300C39.300 69.300 36 72.600 32 72.600C36.500 68.500 36.500 58 33 52z','#120a18',op(.13));
const ceu=(id,e=1)=>`<linearGradient id="${id}c" gradientUnits="userSpaceOnUse" x1="0" y1="4" x2="0" y2="92">${COR.ceu.map((c,i)=>`<stop offset="${[0,.55,1][i]}" stop-color="${c}"/>`).join('')}</linearGradient>${ch('M0 0H64V96H0z',`url(#${id}c)`)}${e?[[45,24,.85],[53,33,.6],[39,14,.6],[51,46,.85]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#fff0d0" opacity=".8"/>`).join(''):''}`;
const recorta=(id,d,m)=>`<clipPath id="${id}"><path d="${d}"/></clipPath><g clip-path="url(#${id})">${m}</g>`;
const duplo=ln(HX,6,'#0b0a09')+ln(HX,1.100,COR.linha,' transform="translate(-1.100 -1.650) scale(1.0345)"')+ln(HX,1.100,COR.linha,' transform="translate(1.100 1.650) scale(.9655)"'),faixa=ln(HX,5.800,COR.tinta)+ln(HX,3.200);
/* grão fosco: um quadro de ruído feito uma vez no aparelho */
let gr='';const grao=()=>{if(gr)return gr;try{const c=document.createElement('canvas');c.width=c.height=192;const x=c.getContext('2d'),d=x.createImageData(192,192);let z=7;for(let i=0;i<d.data.length;i+=4){z=z*16807%2147483647;const v=z/2147483647;d.data[i]=d.data[i+1]=d.data[i+2]=v>.5?255:10;d.data[i+3]=Math.abs(v-.5)*(v>.5?46:92)}x.putImageData(d,0,0);gr=c.toDataURL()}catch{}return gr};
const fosco=(id,d)=>grao()?`<pattern id="${id}g" patternUnits="userSpaceOnUse" width="32" height="32"><image href="${grao()}" width="32" height="32"/></pattern>${recorta(id+'q',d,`<path d="${HX}" fill="url(#${id}g)" stroke="url(#${id}g)" stroke-width="3.200"/>`)}`:'';
const metades=(id,d,g,t)=>recorta(id+'h',HX,ch('M0 0H64V96H0z',COR.preto)+linha()+recorta(id+'d',d,ceu(id,d===DIR)+chama(TONS[t])))+duplo+recorta(id+'a',d,faixa)+(g?fosco(id,d):'');
const desenho=(id,g=1)=>svg(metades(id,DIR,g));
const traco=()=>svg(recorta('mtr',HX,ch('M0 0H64V96H0z',COR.preto))+linha()+duplo);
/* uma cor só, sobre papel, carimbo ou bordado: c é a tinta, n é o fundo */
const umaCor=(c,n)=>svg(ln(HX,3,c)+`<g transform="translate(5.800 9.300) scale(.82)">${ln(F1,3.400,c)}${recorta('muc',DIR,ch(F1,c))}${ch(GO,c)}${recorta('mud',DIR,ln(GO,2.200,n)+ch(GO,n))}</g>`);
/* a chama sozinha: a versão reduzida, só para lugares pequenos (topo, menu, carteira, avisos). q de 0 a 1 enche de baixo para cima; sem q, vale a metade pintada. c fixa uma cor só */
const VIVO={brasa:VD?'#4f9e74':'#c4643f',foco:'#6f9ab8',feito:'#86a884',concurso:'#c4643f',vida:'#4f9e74'};
const sinal=(id,t='brasa',c='',q)=>{q=q==null?null:Math.max(0,Math.min(1,q));const y=81-(q||0)*64,d=q==null?DIR:`M0 ${y.toFixed(1)}C12 ${(y-2.500).toFixed(1)} 20 ${(y+2.500).toFixed(1)} 32 ${y.toFixed(1)}C44 ${(y-2.500).toFixed(1)} 52 ${(y+2.500).toFixed(1)} 64 ${y.toFixed(1)}V96H0z`;return`<svg class="mrc s" viewBox="4 21 56 56" aria-hidden="true"${q==null?'':` data-q="${Math.round(q*100)}"`}><g transform="translate(3.200 8) scale(.9 .84)">${ln(F1,4,c||COR.marfim)}${recorta(id,q>.985?'M0 0H64V96H0z':d,ch(F1,c||VIVO[t]))}${ch(GO,c||COR.marfim)}</g></svg>`};
const enche=(q,id,t)=>sinal(id,t,'',q||0);
/* a marca inteira enchendo, para lugares grandes */
const viva=(q,id,t)=>{q=Math.max(0,Math.min(1,q||0));const y=93-q*90,d=q>.985?'M0 0H64V96H0z':`M0 ${y.toFixed(1)}C12 ${(y-3).toFixed(1)} 20 ${(y+3).toFixed(1)} 32 ${y.toFixed(1)}C44 ${(y-3).toFixed(1)} 52 ${(y+3).toFixed(1)} 64 ${y.toFixed(1)}V96H0z`;return svg(metades(id,d,0,t),' data-q="'+Math.round(q*100)+'"')};
/* abertura: o traço se desenha, a cor entra na metade dela e o app aparece. Só na primeira vez de cada sessão */
let tela=null,t0=0,espera=1150;
/* veio de uma troca de modo: a marca inteira enche na cor do modo, e o nome dele entra no fim */
const chegou=()=>{let t=0;try{t=+localStorage.getItem('intentio.troca')||0;localStorage.removeItem('intentio.troca')}catch{}if(!t||Date.now()-t>12000||!document.documentElement.classList.contains('an'))return false;try{sessionStorage.setItem('intentio.abriu','1')}catch{}
 const mv=!matchMedia('(prefers-reduced-motion:reduce)').matches;tela=document.createElement('div');tela.id='abre';tela.className='troca '+(VD?'vida':'concurso');tela.setAttribute('role','status');tela.innerHTML=`<div><div class="abre9">${viva(mv?0:1,'abv')}</div><b>Intentio</b><span class="${mv?'nao':''}">${VD?'Vida':'Concurso'}</span></div>`;document.body.append(tela);t0=performance.now();espera=mv?1500:300;setTimeout(fecha,6000);
 if(mv){const c=tela.querySelector('.abre9'),n=tela.querySelector('span');const anda=()=>{const q=Math.min(1,(performance.now()-t0)/980),e=1-Math.pow(1-q,2.2);c.innerHTML=viva(e,'abv');if(q>.72)n.classList.remove('nao');if(q<1)requestAnimationFrame(anda)};requestAnimationFrame(anda)}return true};
const abre=()=>{if(chegou())return;const h=document.documentElement;try{if(!h.classList.contains('an')||sessionStorage.getItem('intentio.abriu')||matchMedia('(prefers-reduced-motion:reduce)').matches)return;sessionStorage.setItem('intentio.abriu','1')}catch{return}
 tela=document.createElement('div');tela.id='abre';tela.setAttribute('aria-hidden','true');tela.innerHTML=`<div><div class="abre9">${svg(recorta('abh',HX,ch('M0 0H64V96H0z',COR.preto))+[F1,F2,GO,HX].map((d,i)=>ln(d,[2.200,1.900,1.700,1.500][i],COR.linha,' pathLength="1"')).join(''))}${desenho('ab1')}</div><b>Intentio</b><span>${VD?'Vida':'Focu'}</span></div>`;document.body.append(tela);t0=performance.now();setTimeout(fecha,5000)};
function fecha(){if(!tela)return;const e=tela;tela=null;setTimeout(()=>{e.classList.add('vai');setTimeout(()=>e.remove(),420)},Math.max(0,espera-(performance.now()-t0)))}
/* a marca como imagem, para a prancha de compartilhar */
const imagem=()=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(desenho('img',0).replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" width="256" height="384" '))});
abre();
return{umaCor,desenho,traco,sinal,enche,viva,imagem,fecha,COR}})();
