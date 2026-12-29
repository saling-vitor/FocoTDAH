/* Intentio — música própria (substitui o Spotify).
   As playlists ficam num bucket privado da Cloudflare (R2). Um porteiro (Worker) confere o login da nuvem do
   Intentio e devolve links que expiram em 6 h; o áudio toca por streaming, sem guardar nada no aparelho.
   Cada pasta do bucket é uma playlist; capa.jpg/png/webp dentro da pasta vira a capa.
   A interface (animum.js) usa a mesma API do módulo antigo: E, tocar, alterna, pula, volume, foco, ouvir… */
'use strict';
window.AnimumSom=(()=>{
const BASE='https://intentio-musica.vitorsaling.workers.dev',PREF='animum.musica.pref',AUTH='meus-mapas-foco.cloud.auth.v1';
const le=(k,d=null)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch{return d}},gr=(k,v)=>{try{v==null?localStorage.removeItem(k):localStorage.setItem(k,JSON.stringify(v))}catch{}};
const apple=/iPad|iPhone|iPod/.test(navigator.userAgent)||navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1;
const movel=apple||/Android/i.test(navigator.userAgent);
const logado=()=>!!le(AUTH)?.refresh_token;
const E={ligado:logado(),nome:'',plano:'',faixa:null,tocando:false,listas:null,faixas:[],idx:0,aparelhos:[],aparelho:null,aviso:'',ocupado:false,mudo:false,movel,apple,volume:null,contexto:null,carregando:false};
const pref=()=>({junto:false,lista:null,vol:70,...le(PREF,{})}),setPref=x=>{gr(PREF,{...pref(),...x});muda()};
let ouvir=()=>{};const muda=()=>{try{ouvir(E)}catch(e){console.error('Som',e)}};
const diz=(m='')=>{E.aviso=m;muda()};
E.volume=pref().vol;

/* ---------- capas em gravura, quando a pasta não traz capa própria ---------- */
const TOM=[[/marrom/i,'#b08560','#3b2618','marrom'],[/azul/i,'#93b5de','#1c2c3f','azul'],[/rosa/i,'#cda4b0','#3a2229','rosa'],[/branco/i,'#d8cfbe','#3a362f','branco'],[/preto/i,'#a0a8b8','#0f0f12','preto'],[/natureza|chuva|mata|rio|floresta/i,'#97c7a4','#1d2d20','natureza']];
function capa(nome){const t=TOM.find(([r])=>r.test(nome))||[0,'#c9ad80','#2a2216','marrom'],[,c,bg,tipo]=t,L=[];let s=0;for(const ch of nome)s=(s*31+ch.charCodeAt(0))>>>0;const r=i=>{const x=Math.sin(i*12.9898+s%97)*43758.5453;return x-Math.floor(x)};
 if(tipo==='marrom'||tipo==='rosa')for(let k=0;k<9;k++){let d=`M0 ${30+k*7}`;for(let x=0;x<=100;x+=10)d+=` Q${x+5} ${(30+k*7+Math.sin(x/16+k)*6).toFixed(1)} ${x+10} ${(30+k*7+Math.sin((x+10)/16+k)*3).toFixed(1)}`;L.push(`<path d="${d}" stroke="${c}" stroke-opacity="${(.25+k*.07).toFixed(2)}" fill="none" stroke-width="1.4"/>`)}
 if(tipo==='azul')for(let k=0;k<16;k++){let d=`M0 ${(22+k*4.6).toFixed(1)}`;for(let x=0;x<=100;x+=4)d+=` L${x} ${(22+k*4.6+Math.sin(x/2.6+k)*1.6).toFixed(1)}`;L.push(`<path d="${d}" stroke="${c}" stroke-opacity="${(.18+k*.035).toFixed(2)}" fill="none" stroke-width=".8"/>`)}
 if(tipo==='branco')for(let i=0;i<260;i++)L.push(`<circle cx="${(r(i)*100).toFixed(1)}" cy="${(r(i+999)*100).toFixed(1)}" r="${(.35+r(i+77)*.7).toFixed(2)}" fill="#efe7d6" fill-opacity="${(.25+r(i+5)*.6).toFixed(2)}"/>`);
 if(tipo==='preto'){L.push(`<circle cx="70" cy="30" r="11" fill="none" stroke="${c}" stroke-opacity=".7"/><circle cx="74" cy="27" r="10" fill="${bg}"/><path d="M0 72 Q25 70 50 72 T100 72" stroke="${c}" stroke-opacity=".55" fill="none"/>`);for(let i=0;i<14;i++)L.push(`<circle cx="${(r(i)*100).toFixed(1)}" cy="${(r(i+50)*55).toFixed(1)}" r=".5" fill="#fff" fill-opacity=".6"/>`)}
 if(tipo==='natureza'){for(let i=0;i<60;i++){const x=r(i)*100,y=r(i+40)*60;L.push(`<path d="M${x.toFixed(1)} ${y.toFixed(1)} l-2 7" stroke="#cfe3d6" stroke-opacity=".45" stroke-width=".7"/>`)}for(let k=0;k<4;k++){let d=`M0 ${70+k*7}`;for(let x=0;x<=100;x+=12)d+=` Q${x+6} ${(64+k*7+r(x+k)*6).toFixed(1)} ${x+12} ${70+k*7}`;L.push(`<path d="${d}" stroke="${c}" stroke-opacity="${(.35+k*.15).toFixed(2)}" fill="none" stroke-width="1.3"/>`)}}
 const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><radialGradient id="v" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-opacity="0"/><stop offset="1" stop-opacity=".55"/></radialGradient></defs><rect width="100" height="100" fill="${bg}"/>${L.join('')}<rect width="100" height="100" fill="url(#v)"/></svg>`;
 return 'data:image/svg+xml,'+encodeURIComponent(svg)}

/* lê a capa embutida no começo do arquivo de áudio: ID3v2 (mp3) e covr (m4a/aac/mp4) */
const capaEmbutida=async(url,pega=(u,a,b)=>fetch(u,{headers:{Range:`bytes=${a}-${b}`}}).then(r=>r.ok?r.arrayBuffer():null))=>{
 const tipo=(b,o)=>b[o]===0x89&&b[o+1]===0x50?'image/png':b[o]===0x52&&b[o+1]===0x49?'image/webp':'image/jpeg';
 let h=await pega(url,0,9);if(!h)return null;let b=new Uint8Array(h);
 if(b[0]===0x49&&b[1]===0x44&&b[2]===0x33){/* ID3v2 */
  const v=b[3],tam=(b[6]&127)<<21|(b[7]&127)<<14|(b[8]&127)<<7|(b[9]&127);if(tam>12e6)return null;
  const buf=await pega(url,0,tam+9);if(!buf)return null;b=new Uint8Array(buf);let o=10;
  if(b[5]&64){const x=v===4?((b[10]&127)<<21|(b[11]&127)<<14|(b[12]&127)<<7|(b[13]&127)):(b[10]<<24|b[11]<<16|b[12]<<8|b[13])+4;o+=x}
  const fim=Math.min(b.length,tam+10);
  while(o+(v===2?6:10)<=fim){
   let id,fs,hd;
   if(v===2){id=String.fromCharCode(b[o],b[o+1],b[o+2]);fs=b[o+3]<<16|b[o+4]<<8|b[o+5];hd=6}
   else{id=String.fromCharCode(b[o],b[o+1],b[o+2],b[o+3]);fs=v===4?((b[o+4]&127)<<21|(b[o+5]&127)<<14|(b[o+6]&127)<<7|(b[o+7]&127)):(b[o+4]<<24|b[o+5]<<16|b[o+6]<<8|b[o+7]);hd=10}
   if(!/^[A-Z0-9]{3,4}$/.test(id)||fs<=0)break;
   const ini=o+hd,fimF=Math.min(ini+fs,fim);
   if(id==='APIC'||id==='PIC'){let p=ini;const enc=b[p++];
    if(id==='PIC')p+=3;else{while(p<fimF&&b[p]!==0)p++;p++}
    p++;/* tipo da imagem */
    if(enc===1||enc===2){while(p+1<fimF&&!(b[p]===0&&b[p+1]===0))p+=2;p+=2}else{while(p<fimF&&b[p]!==0)p++;p++}
    if(p<fimF)return new Blob([b.slice(p,fimF)],{type:tipo(b,p)})}
   o=ini+fs}
  return null}
 /* MP4: procura o átomo covr nos primeiros 2 MB */
 const buf=await pega(url,0,2*1024*1024-1);if(!buf)return null;b=new Uint8Array(buf);
 for(let i=4;i<b.length-24;i++){if(b[i]===0x63&&b[i+1]===0x6f&&b[i+2]===0x76&&b[i+3]===0x72){
  const d=i+4;if(b[d+4]===0x64&&b[d+5]===0x61&&b[d+6]===0x74&&b[d+7]===0x61){const sz=b[d]<<24|b[d+1]<<16|b[d+2]<<8|b[d+3],a=d+16,z=Math.min(b.length,d+sz);if(z>a)return new Blob([b.slice(a,z)],{type:tipo(b,a)})}}}
 return null};
const CAPAS=new Map();/* chave do arquivo → endereço da capa (ou '' se não tem) */
/* A cor da capa colore somente os controles de música. A amostragem local não envia pixels nem dados ao servidor. */
const PALETA_PADRAO={r:176,g:133,b:96};E.paleta={...PALETA_PADRAO};let urlTema='',seqTema=0;
function aplicaPaleta(p){E.paleta=p;const r=document.documentElement;r.style.setProperty('--music-accent',`rgb(${p.r} ${p.g} ${p.b})`);r.style.setProperty('--music-accent-rgb',`${p.r}, ${p.g}, ${p.b}`)}
function rgbHsl(r,g,b){r/=255;g/=255;b/=255;const mx=Math.max(r,g,b),mn=Math.min(r,g,b),d=mx-mn;let h=0;if(d){if(mx===r)h=((g-b)/d+(g<b?6:0))*60;else if(mx===g)h=((b-r)/d+2)*60;else h=((r-g)/d+4)*60}return[h,mx===0?0:d/(1-Math.abs(2*((mx+mn)/2)-1)),(mx+mn)/2]}
function hslRgb(h,s,l){const c=(1-Math.abs(2*l-1))*s,x=c*(1-Math.abs((h/60)%2-1)),m=l-c/2;let r=0,g=0,b=0;if(h<60){r=c;g=x}else if(h<120){r=x;g=c}else if(h<180){g=c;b=x}else if(h<240){g=x;b=c}else if(h<300){r=x;b=c}else{r=c;b=x}return{r:Math.round((r+m)*255),g:Math.round((g+m)*255),b:Math.round((b+m)*255)}}
function paletaPixels(data){const bins=Array.from({length:24},()=>({w:0,r:0,g:0,b:0}));for(let i=0;i<data.length;i+=4){const r=data[i],g=data[i+1],b=data[i+2],a=data[i+3],lum=(r*299+g*587+b*114)/1000,[h,s]=rgbHsl(r,g,b);if(a<160||lum<22||lum>246||s<.16)continue;const w=s*(.45+Math.min(lum,255-lum)/255),q=bins[Math.min(23,Math.floor(h/15))];q.w+=w;q.r+=r*w;q.g+=g*w;q.b+=b*w}const q=bins.reduce((a,b)=>b.w>a.w?b:a,{w:0});if(!q.w)return{...PALETA_PADRAO};const [h,s,l]=rgbHsl(q.r/q.w,q.g/q.w,q.b/q.w);return hslRgb(h,Math.max(.40,Math.min(.78,s)),Math.max(.44,Math.min(.68,l)))}
function temaDaCapa(url){url=url||'';if(url===urlTema)return;urlTema=url;const seq=++seqTema;if(!url){aplicaPaleta({...PALETA_PADRAO});return}const im=new Image();if(/^https?:/i.test(url))im.crossOrigin='anonymous';im.onload=()=>{if(seq!==seqTema)return;try{const c=document.createElement('canvas');c.width=c.height=24;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0,24,24);aplicaPaleta(paletaPixels(x.getImageData(0,0,24,24).data))}catch{aplicaPaleta({...PALETA_PADRAO})}};im.onerror=()=>{if(seq===seqTema)aplicaPaleta({...PALETA_PADRAO})};im.src=url}
async function capaDe(f){if(!f?.key)return'';if(CAPAS.has(f.key))return CAPAS.get(f.key);let u='';try{const b=await capaEmbutida(f.url);if(b&&b.size>200)u=URL.createObjectURL(b)}catch{}CAPAS.set(f.key,u);return u}
/* playlists sem capa.jpg usam a capa embutida da primeira faixa */
async function capasDasListas(){for(const l of E.listas||[]){if(l.propria||!l.faixas[0])continue;const u=await capaDe(l.faixas[0]);if(u&&E.listas?.includes(l)){l.img=u;l.embutida=1;muda()}}}
/* ---------- acesso: o login da nuvem do Intentio vale para as músicas ---------- */
async function token(){const C=window.FocoCloud;if(C?.sessao){const s=await C.sessao();E.nome=s.email||'';return s.token}const a=le(AUTH);if(!a?.access_token)throw Error('Entre na nuvem do Intentio para ouvir.');E.nome=a.user?.email||'';return a.access_token}
let expira=0,buscando=null;
async function listas(){
 E.ligado=logado();if(!E.ligado){E.listas=null;muda();return []}
 if(buscando)return buscando;
 buscando=(async()=>{try{
  if(!navigator.onLine)throw Error('Sem internet. As músicas tocam online.');
  const t=await token(),r=await fetch(BASE+'/lista',{headers:{Authorization:'Bearer '+t},cache:'no-store'}),j=await r.json().catch(()=>({}));
  if(r.status===401)throw Error('Esta conta não tem acesso às músicas do Intentio.');
  if(!r.ok)throw Error(j.erro||'Não foi possível buscar as playlists.');
  expira=(j.expira||0)*1000;
  E.listas=(j.playlists||[]).map(p=>({uri:p.id,nome:p.nome,n:p.faixas.length,img:p.capa||(E.listas?.find(x=>x.uri===p.id&&x.embutida)?.img)||capa(p.nome),propria:!!p.capa,faixas:p.faixas.map(f=>({key:f.key,nome:(f.nome.replace(/^\s*\d{1,3}\s*[.)\-–_]+\s*/,'').trim()||f.nome),url:f.url,bytes:f.bytes}))}));
  setTimeout(capasDasListas,400);
  E.plano='própria';if(E.aviso&&!/Tocando/.test(E.aviso))E.aviso='';
  /* links renovados: a faixa atual continua de onde estava */
  if(E.contexto){const l=E.listas.find(x=>x.uri===E.contexto);if(l){E.faixas=l.faixas}}
 }catch(e){diz(e.message||String(e))}finally{buscando=null;muda()}return E.listas||[]})();
 return buscando}
const vencido=()=>!expira||Date.now()>expira-10*60e3;

/* ---------- o tocador ---------- */
/* mesa de som: três pratos. Na troca de faixa, a que sai escurece e se afasta enquanto a que entra clareia e chega,
   uma por cima da outra, com um sopro de ar que cresce e some no meio da passagem.
   No iPhone e no iPad o sistema não deixa a página mexer no volume; lá toca um prato só e o sopro cobre a troca. */
const PRATOS=Array.from({length:3},()=>{const a=new Audio();a.preload='auto';return a});let au=PRATOS[0];
const MIX=9,PASSA=4600,mesa=(()=>{if(apple)return false;const a=PRATOS[2];a.volume=.5;const ok=Math.abs(a.volume-.5)<.01;a.volume=1;return ok})();
let inicio=0,vez=0,inicioFaixa=0;
/* o estúdio: cada prato passa por um filtro e um ganho próprios. Com ele a rampa é contínua até com o app em segundo plano */
let ctx=null,semCors=false,ruido=null;const LIMPO=20000,fino=mesa&&!movel;
async function estudio(){const C=window.AudioContext||window.webkitAudioContext;if(!C)return null;try{ctx=ctx||new C({latencyHint:'playback'});if(ctx.state!=='running')await Promise.race([ctx.resume(),new Promise(k=>setTimeout(k,250))])}catch{}return ctx?.state==='running'?ctx:null}
function capta(d){if(!fino||semCors||d.g||!d.crossOrigin||ctx?.state!=='running')return;try{const n=ctx.createMediaElementSource(d),f=ctx.createBiquadFilter(),g=ctx.createGain();f.type='lowpass';f.Q.value=.5;f.frequency.value=LIMPO;g.gain.value=d.volume;n.connect(f).connect(g).connect(ctx.destination);d.f=f;d.g=g;d._n=d.volume;d.volume=1}catch(e){console.error('Som',e)}}
const quanto=(r,k)=>r.de+(r.para-r.de)*(r.para>r.de?Math.sin(k*Math.PI/2):1-Math.cos(k*Math.PI/2));
const nv=d=>!d.g?d.volume:d._r?quanto(d._r,Math.min(1,(performance.now()-d._r.t0)/d._r.ms)):d._n;
/* sobe em seno e desce em cosseno: a soma das duas fica constante, sem buraco no meio */
function rampa(d,v,ms=600){clearInterval(d._f);clearTimeout(d._f);d._f=0;const de=nv(d),para=Math.max(0,Math.min(1,v)),t0=performance.now(),r={de,para,t0,ms};d._ok?.(0);d._ok=null;
 if(d.g){const a=d.g.gain,n=ctx.currentTime;a.cancelScheduledValues(0);a.setValueAtTime(de,n);d._n=para;d._r=null;if(ms<=0){a.setTargetAtTime(para,n,.012);return Promise.resolve(1)}d._r=r;
  for(let i=1;i<=48;i++)a.linearRampToValueAtTime(quanto(r,i/48),n+ms/1000*i/48);
  return new Promise(ok=>{d._ok=ok;d._f=setTimeout(()=>{d._f=0;d._ok=null;d._r=null;ok(1)},ms)})}
 if(ms<=0){d.volume=para;return Promise.resolve(1)}
 return new Promise(ok=>{d._ok=ok;d._f=setInterval(()=>{const k=Math.min(1,(performance.now()-t0)/ms);d.volume=Math.max(0,Math.min(1,quanto(r,k)));if(k>=1){clearInterval(d._f);d._f=0;d._ok=null;ok(1)}},40)})}
/* abre ou fecha o timbre do prato: quem sai fica abafado, como atrás de uma porta; quem entra vai clareando */
function timbre(d,de,para,ms){if(!d.f)return;const a=d.f.frequency,n=ctx.currentTime;a.cancelScheduledValues(0);a.setValueAtTime(de,n);a.exponentialRampToValueAtTime(para,n+ms/1000)}
/* o sopro: ruído rosa que sobe do grave ao agudo, abre para os lados e se desfaz antes de a nova faixa ficar cheia */
function sopro(ms){if(pref().ar===false||ctx?.state!=='running'||volUser()<=0)return;try{const R=ctx.sampleRate;
 if(!ruido){ruido=ctx.createBuffer(2,R*4,R);for(let c=0;c<2;c++){const o=ruido.getChannelData(c);let a=0,b=0,e=0;for(let i=0;i<o.length;i++){const w=Math.random()*2-1;a=.99765*a+w*.099;b=.963*b+w*.2965;e=.57*e+w*1.0527;o[i]=(a+b+e+w*.1848)*.12}}}
 const n=ctx.currentTime+.02,T=ms/1000,cume=n+T*.46,fim=n+T,src=ctx.createBufferSource(),bp=ctx.createBiquadFilter(),ha=ctx.createBiquadFilter(),g=ctx.createGain();src.buffer=ruido;src.loop=true;bp.type='bandpass';bp.Q.value=.6;ha.type='highpass';ha.frequency.value=220;
 bp.frequency.setValueAtTime(380,n);bp.frequency.exponentialRampToValueAtTime(5200,cume);bp.frequency.exponentialRampToValueAtTime(1500,fim);
 const L=1.15*volUser();g.gain.setValueAtTime(0,n);for(let i=1;i<=40;i++){const k=i/40,x=k<.46?Math.pow(k/.46,2.2):Math.pow(1-(k-.46)/.54,1.8);g.gain.linearRampToValueAtTime(L*x,n+T*k)}
 src.connect(bp).connect(ha).connect(g).connect(ctx.destination);src.start(n,Math.random()*3);src.stop(fim+.05);E.sopros=(E.sopros||0)+1}catch(e){console.error('Som',e)}}
const nivel=(v,ms)=>rampa(au,v,ms);
/* o prato que sai: escurece, abaixa e só então para */
const solta=(d,ms)=>{if(ms>1500)timbre(d,LIMPO,420,ms);return rampa(d,0,ms).then(ok=>{if(ok&&d!==au)d.pause()})};
const livre=url=>{const L=PRATOS.filter(d=>d!==au);return L.find(d=>d.paused&&d._url===url)||L.find(d=>d.paused)||L.sort((a,b)=>nv(a)-nv(b))[0]};
const poe=(d,url)=>{if(d._url!==url||d.error){if(fino&&!semCors)d.crossOrigin='anonymous';d._url=url;d.src=url}d._saiu=0};
const volUser=()=>(pref().vol??70)/100;
function info(){const l=E.listas?.find(x=>x.uri===E.contexto),f=E.faixas[E.idx],fc=f&&CAPAS.get(f.key);E.faixa=f?{nome:f.nome,quem:l?.nome||'',img:fc||l?.img||'',url:''}:null;temaDaCapa(E.faixa?.img||'');
 if('mediaSession' in navigator&&f){try{navigator.mediaSession.metadata=new MediaMetadata({title:f.nome,artist:l?.nome||'Intentio',album:'Intentio · Foco',artwork:E.faixa?.img&&!E.faixa.img.startsWith('data:')?[{src:E.faixa.img,sizes:'512x512'}]:[]})}catch{}}}
async function carrega(i,seguir=true,ms=PASSA){const eu=++vez;if(seguir)estudio();
 if(!E.faixas.length)return;E.idx=(i+E.faixas.length)%E.faixas.length;info();
 if(vencido())await listas();if(eu!==vez)return;
 const f=E.faixas[E.idx];if(!f)return;inicio=Date.now();if(!CAPAS.has(f.key))capaDe(f).then(u=>{if(u&&E.faixas[E.idx]===f){info();muda()}});
 const mix=mesa&&seguir&&au._url&&!au.paused,de=au,d=mix?livre(f.url):au;
 if(!mix)for(const p of PRATOS)if(p!==au&&!p.paused)solta(p,500);
 rampa(d,mesa?0:1,0);poe(d,f.url);d.loop=E.faixas.length===1&&!mesa;try{if(mix&&d.currentTime>.05)d.currentTime=0}catch{}au=d;
 if(!seguir)return;
 E.carregando=true;muda();const troca=!!inicioFaixa;inicioFaixa=1;if(!mesa&&troca)sopro(3200);try{await estudio();if(eu!==vez)return;await d.play();capta(d);if(eu!==vez||au!==d){if(d!==au)solta(d,400);return}E.tocando=true;if(mix){sopro(ms);timbre(d,520,LIMPO,ms*.8)}else timbre(d,900,LIMPO,900);for(const p of PRATOS)if(p!==d&&!p.paused)solta(p,p===de?ms:Math.min(ms,900));if(mesa)rampa(d,volUser(),mix?ms*.86:1400)}
 catch(e){if(eu!==vez)return;for(const p of PRATOS)if(p!==d&&!p.paused)solta(p,500);E.tocando=false;if(e.name!=='AbortError')diz(e.name==='NotAllowedError'?'Toque em tocar para começar a música.':'Não foi possível tocar esta faixa.')}finally{if(eu===vez){E.carregando=false;muda()}}
}
async function tocar(uri){
 if(!E.ligado){diz('Entre na nuvem do Intentio para ouvir.');return}
 if(!E.listas)await listas();if(!E.listas?.length){if(!E.aviso)diz('Nenhuma música no seu acervo ainda.');return}
 const id=uri||E.contexto||pref().lista||E.listas[0].uri,l=E.listas.find(x=>x.uri===id)||E.listas[0];
 if(uri||l.uri!==E.contexto||!au._url){E.contexto=l.uri;E.faixas=l.faixas;setPref({lista:l.uri});await carrega(0,true,5200);return}
 if(vencido()){const t=au.currentTime;await listas();await carrega(E.idx,false);try{au.currentTime=t}catch{}}
 try{const d=au;if(mesa)rampa(d,0,0);await estudio();await d.play();capta(d);E.tocando=true;timbre(d,700,LIMPO,1100);if(mesa&&d===au)nivel(volUser(),1400)}catch{diz('Toque em tocar para começar a música.')}muda()}
async function pausar(){if(!E.tocando)return;const d=au,eu=++vez;E.tocando=false;E.carregando=false;muda();for(const p of PRATOS)if(p!==d&&!p.paused)solta(p,500);if(mesa){timbre(d,LIMPO,600,900);await rampa(d,0,900)};if(eu!==vez||E.tocando)return;d.pause()}
const alterna=()=>E.tocando?pausar():tocar();
const pula=s=>E.faixas.length?carrega(E.idx+s,true):tocar();
const vai=i=>carrega(i,true);
function volume(v){E.volume=+v;setPref({vol:+v});if(E.tocando)nivel(v/100,120)}
/* a próxima faixa já vem carregada, para a mistura começar sem espera */
function prepara(){if(vencido()||!E.faixas.length)return;const f=E.faixas[(E.idx+1)%E.faixas.length],d=PRATOS.find(p=>p!==au&&p.paused);if(f&&d&&d._url!==f.url){poe(d,f.url);d.load()}}
for(const d of PRATOS){
d.addEventListener('timeupdate',()=>{if(d!==au)return;const t=d.currentTime||0,D=isFinite(d.duration)?d.duration:0,falta=D-t;E.pos=t;E.dur=D;
 if(!mesa||!E.tocando||D<30||d._saiu)return;if(falta<34&&!d._pre){d._pre=1;prepara()}if(falta<=MIX&&Date.now()-inicio>4000){d._saiu=1;d._pre=0;carrega(E.idx+1,true,Math.max(1200,falta*1000-250))}});
/* só passa para a próxima quando a faixa chegou mesmo ao fim. No Safari (iPhone/iPad) a troca de faixa pode
   disparar um "ended" falso logo no começo; nesse caso a faixa escolhida continua. */
d.addEventListener('ended',()=>{if(d!==au||d.loop)return;const D=d.duration,t=d.currentTime,cedo=Date.now()-inicio<4000;
 if(cedo||!(isFinite(D)&&D>0&&t>=D-2)){if(E.tocando)d.play().catch(()=>{});return}carrega(E.idx+1,true)});
d.addEventListener('pause',()=>{if(d===au&&E.tocando&&!d.ended){E.tocando=false;muda()}});
d.addEventListener('play',()=>{if(d===au&&!E.tocando&&!E.carregando){E.tocando=true;muda()}});
d.addEventListener('error',()=>{if(d!==au){d._url='';return}if(!d._url)return;/* o acervo não deixou passar pelo estúdio: toca direto, só com a mistura de volume */if(d.crossOrigin&&!PRATOS.some(x=>x.g)&&!semCors){semCors=true;for(const x of PRATOS)x.removeAttribute('crossorigin')}/* link vencido ou rede: renova uma vez e tenta de novo */if(!d.__tentou){d.__tentou=1;expira=0;const c=E.tocando||E.carregando;d._url='';carrega(E.idx,c).finally(()=>{d.__tentou=0})}else{E.tocando=false;diz('A música parou: sem conexão com o acervo.');d.__tentou=0}})}
if('mediaSession' in navigator){const ms=navigator.mediaSession;try{ms.setActionHandler('play',()=>tocar());ms.setActionHandler('pause',()=>pausar());ms.setActionHandler('nexttrack',()=>pula(1));ms.setActionHandler('previoustrack',()=>pula(-1))}catch{}}

/* acompanha o foco: começa com o estudo, para na pausa e no fim (se ligado nos Ajustes) */
let antes=null;
function foco(t){const a=t&&t.run&&!t.pausa,id=a?'estudo':t?'parado':'nada';if(antes===null){antes=id;return}if(id===antes)return;antes=id;if(!E.ligado||!pref().junto)return;if(id==='estudo'&&!E.tocando)tocar();else if(id!=='estudo'&&E.tocando)pausar()}
/* no aviso do fim da sessão, a música abaixa e volta */
document.addEventListener('foco-aviso',async e=>{if(!e.detail?.calar||!E.tocando)return;await nivel(volUser()*.15,250);setTimeout(()=>nivel(volUser(),900),3500)});
addEventListener('storage',e=>{if(e.key===AUTH){E.ligado=logado();if(!E.ligado){pausar();E.listas=null}else listas();muda()}});
addEventListener('online',()=>{if(E.ligado&&!E.listas)listas()});
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible'){const l=logado();if(l!==E.ligado){E.ligado=l;l?listas():(pausar(),E.listas=null);muda()}}});

/* compatibilidade com a interface antiga: não há conta externa nem aparelhos */
const conectar=()=>{try{window.Animum?.ir?.('ajustes')}catch{}};
const sair=()=>{pausar();E.listas=null;muda()};
const aparelhos=async()=>[],mover=()=>{},liga=async()=>null,volta=()=>{};
const pronto=Promise.resolve().then(()=>{if(E.ligado)setTimeout(listas,1200)});
return {/* pula para um ponto da faixa, de 0 a 1 */em(k){try{if(isFinite(au.duration)&&au.duration){au.currentTime=k*au.duration;E.pos=au.currentTime}}catch{}},get audio(){return au},pratos:PRATOS,E,pref,setPref,conectar,sair,tocar,pausar,alterna,pula,vai,volume,mover,aparelhos,listas,liga,foco,volta,pronto,capa,ouvir:f=>{ouvir=f;muda()}};
})();
