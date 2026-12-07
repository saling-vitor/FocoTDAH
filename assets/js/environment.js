/* V2.2 — local sensory environment, no external media or OS blocking. */
(()=>{
'use strict';
const defaults=()=>({sound:'brown',volume:15,visual:'legacy',guard:false,calm:false});
const prefs=()=>db.env22&&validEnv22(db.env22)?db.env22:defaults();
const types={brown:'Ruído marrom',pink:'Ruído rosa',white:'Ruído branco',rain:'Chuva suave'};
let audio=null,source=null,gain=null,serial=0,busy=false,lock=null,lockPending=false,lockSerial=0,panelOpen=false,prevTimer=null;
function update(p){db.env22={...prefs(),...p};save()}
function samples(type,rate){
 const n=rate*12,a=new Float32Array(n);let brown=0,b0=0,b1=0,b2=0,b3=0,b4=0,b5=0,b6=0,rain=0,drop=0,phase=0;
 for(let i=0;i<n;i++){
  const w=Math.random()*2-1;let v=0;
  if(type==='white')v=w*.28;
  else if(type==='brown'){brown=(brown+.02*w)/1.02;v=brown*3}
  else if(type==='pink'){b0=.99886*b0+w*.0555179;b1=.99332*b1+w*.0750759;b2=.969*b2+w*.153852;b3=.8665*b3+w*.3104856;b4=.55*b4+w*.5329522;b5=-.7616*b5-w*.016898;v=(b0+b1+b2+b3+b4+b5+b6+w*.5362)*.09;b6=w*.115926}
  else {rain=.88*rain+.12*w;if(Math.random()<34/rate){drop=.09+Math.random()*.11;phase=0}phase+=.5+Math.random()*.1;drop*=.995;v=rain*.58+drop*Math.sin(phase)}
  a[i]=Math.max(-.85,Math.min(.85,v))*Math.min(1,i/256,(n-1-i)/256);
 }return a;
}
function sync(){
 const b=document.getElementById('dailySound');if(b){b.textContent=source?'Parar som':busy?'Preparando som…':'Reproduzir '+types[prefs().sound].toLowerCase();b.setAttribute('aria-pressed',String(!!source));b.disabled=busy}
 const v=document.getElementById('envVolumeValue');if(v)v.textContent=prefs().volume+'%';
 const w=document.getElementById('envWakeStatus');if(w)w.textContent=lock?'Tela ativa enquanto visível.':lockPending?'Solicitando tela ativa…':'Tela ativa desligada ou indisponível.';
 const f=document.getElementById('envFull');if(f)f.textContent=document.fullscreenElement?'Sair da tela cheia':'Tela cheia';
}
function stop(){serial++;busy=false;try{source?.stop()}catch{}try{audio?.close().catch(()=>{})}catch{}source=null;audio=null;gain=null;sync()}
async function play(){
 if(source||busy){stop();return}
 const C=window.AudioContext||window.webkitAudioContext;if(!C){toast('Áudio indisponível neste navegador.');return}
 const token=++serial;busy=true;sync();
 try{const ctx=new C();audio=ctx;await ctx.resume();if(token!==serial||page!=='focus'){await ctx.close().catch(()=>{});return}
 const a=samples(prefs().sound,ctx.sampleRate),buffer=ctx.createBuffer(1,a.length,ctx.sampleRate);buffer.copyToChannel(a,0);
 source=ctx.createBufferSource();source.buffer=buffer;source.loop=true;gain=ctx.createGain();gain.gain.value=0;gain.gain.linearRampToValueAtTime(prefs().volume/100,ctx.currentTime+.15);source.connect(gain).connect(ctx.destination);source.start();busy=false;sync()
 }catch{if(token===serial){stop();toast('Não foi possível reproduzir o som.')}}
}
function releaseWake(){lockSerial++;lockPending=false;const old=lock;lock=null;if(old)old.release().catch(()=>{});sync()}
async function requestWake(){
 if(lock||lockPending){releaseWake();return}
 if(!navigator.wakeLock||document.visibilityState!=='visible'){toast('Tela ativa indisponível neste navegador ou janela.');return}
 lockPending=true;const token=++lockSerial;sync();
 try{const next=await navigator.wakeLock.request('screen');if(token!==lockSerial||page!=='focus'||document.visibilityState!=='visible'){await next.release();return}lock=next;lock.addEventListener('release',()=>{if(lock===next){lock=null;sync()}})}catch{if(token===lockSerial)toast('O sistema não autorizou manter a tela ativa.')}finally{if(token===lockSerial){lockPending=false;sync()}}
}
function applyVisual(){
 const p=prefs(),t=db.timer,visual=p.visual;
 document.body.classList.toggle('env-calm',p.calm);
 for(const k of ['bar','ring','none'])document.body.classList.toggle('env-'+k,page==='focus'&&visual===k);
 if(visual==='legacy')return;
 // The mini timer and browser title must also respect a non-numeric display outside Focus.
 if(page!=='focus'){const mini=document.getElementById('miniTimer');if(mini)mini.textContent=t?(t.kind==='break'?'Pausa':'Sessão')+(t.running?' em andamento':' pausada'):'';document.title='MEUS MAPAS FOCO · '+(t?'Sessão':'Central de estudos');return;}
 const c=document.getElementById('clock'),state=document.getElementById('timerState'),mini=document.getElementById('miniTimer');
 if(c)c.textContent=t?(t.running?'Em foco':'Pausado'):'Pronto';if(state)state.textContent=t?.kind==='break'?'PAUSA':'FOCO';
 if(mini)mini.textContent=t?(t.kind==='break'?'Pausa':'Sessão')+(t.running?' em andamento':' pausada'):'';
 document.title='MEUS MAPAS FOCO · '+(t?'Sessão':'Central de estudos');
 const remaining=t&&t.mode==='countdown'?Math.max(0,1-currentElapsed()/t.target):1;
 const el=document.getElementById('envMeter'),fill=document.getElementById('envFill');
 if(el){el.hidden=visual==='none'||(t?.mode||mode)==='free';el.style.setProperty('--remaining',remaining*360+'deg');el.setAttribute('aria-label',t?'Tempo visual da sessão':'Sessão pronta')}
 if(fill)fill.style.width=remaining*100+'%';
}
function mount(section){
 const p=prefs();if(prevTimer&&!db.timer)stop();prevTimer=db.timer?.id||null;
 const el=document.createElement('details');el.className='daily-audio env-panel';el.id='envPanel';el.open=panelOpen;
 el.innerHTML='<summary>'+I('headphones')+' Ambiente de concentração</summary><div class="env-controls"><label for="envSoundType">Som de fundo</label><select id="envSoundType">'+Object.entries(types).map(([k,v])=>'<option value="'+k+'" '+(p.sound===k?'selected':'')+'>'+v+'</option>').join('')+'</select><button id="dailySound" data-daily="sound" aria-pressed="false">Reproduzir som</button><label for="dailyVolume">Volume do som · <span id="envVolumeValue">'+p.volume+'%</span></label><input id="dailyVolume" type="range" min="0" max="30" value="'+p.volume+'"><label for="envVisual">Representação visual do tempo</label><select id="envVisual">'+[['legacy','Usar exibição numérica selecionada'],['bar','Barra visual, sem números'],['ring','Círculo visual, sem números'],['none','Sem números nem progresso']].map(([k,v])=>'<option value="'+k+'" '+(p.visual===k?'selected':'')+'>'+v+'</option>').join('')+'</select><label class="row"><input class="check" type="checkbox" id="envCalm" '+(p.calm?'checked':'')+'> Conforto sensorial (sem movimento e texturas)</label><label class="row"><input class="check" type="checkbox" id="envGuard" '+(p.guard?'checked':'')+'> Confirmar saída da tela de foco durante estudo</label><div class="row"><button id="envFull" data-env="full">Tela cheia</button><button data-env="wake">'+I('sun')+' Tela ativa</button></div><p class="muted" id="envWakeStatus"></p><p class="muted">Som sintético local, sem streaming. Volume confortável; o limite é relativo ao volume do sistema. Use o Não Perturbe/Foco do dispositivo para bloquear notificações externas. O FOCO não controla outros aplicativos, não impede abrir o Goodnotes e não monitora sites visitados.</p></div>';
 el.addEventListener('toggle',()=>{if(el.isConnected)panelOpen=el.open});section.append(el);
 const meter=document.createElement('div');meter.id='envMeter';meter.className='env-meter';meter.hidden=true;meter.setAttribute('role','img');meter.innerHTML='<div class="env-track"><i id="envFill"></i></div><div class="env-disc"></div><span class="muted">Tempo da sessão</span>';
 section.querySelector('#ring')?.after(meter);sync();applyVisual();
}
function leave(){if(source||busy)stop();if(lock||lockPending)releaseWake();if(document.fullscreenElement)document.exitFullscreen?.().catch(()=>{});panelOpen=false;prevTimer=null}
document.addEventListener('change',e=>{
 const el=e.target;
 if(el.id==='envSoundType'&&Object.hasOwn(types,el.value)){const active=!!source||busy;stop();update({sound:el.value});if(active)play();sync()}
 if(el.id==='dailyVolume'){update({volume:Math.max(0,Math.min(30,Math.round(Number(el.value))))});sync()}
 if(el.id==='envVisual'){update({visual:el.value});panelOpen=true;render();document.getElementById('envVisual')?.focus({preventScroll:true})}
 if(el.id==='envCalm'){update({calm:el.checked});applyVisual()}
 if(el.id==='envGuard'){update({guard:el.checked});sync()}
});
document.addEventListener('input',e=>{if(e.target.id==='dailyVolume'){const value=Math.max(0,Math.min(30,Math.round(Number(e.target.value))));if(gain&&audio)gain.gain.setTargetAtTime(value/100,audio.currentTime,.03);const v=document.getElementById('envVolumeValue');if(v)v.textContent=value+'%'}});
document.addEventListener('click',e=>{
 const b=e.target.closest('[data-env]');if(!b)return;
 if(b.dataset.env==='wake')requestWake();
 if(b.dataset.env==='full'){if(document.fullscreenElement)document.exitFullscreen?.().catch(()=>{});else if(document.documentElement.requestFullscreen)document.documentElement.requestFullscreen().catch(()=>toast('Tela cheia não autorizada.'));else toast('Tela cheia indisponível; use o modo imersivo.')}
});
document.addEventListener('fullscreenchange',sync);
document.addEventListener('visibilitychange',()=>{if(document.visibilityState!=='visible'&&(lock||lockPending))releaseWake()});
window.addEventListener('pagehide',leave);
document.addEventListener('click',e=>{const b=e.target.closest('[data-nav],a[href]');if(page!=='focus'||!prefs().guard||!db.timer||db.timer.kind!=='study'||!b)return;if(b.dataset.nav==='focus'||b.getAttribute('href')?.startsWith('#'))return;if(!confirm('Sair da tela de foco? O cronômetro continuará até você pausar ou encerrar.')){e.preventDefault();e.stopImmediatePropagation()}},true);
document.addEventListener('click',e=>{if(e.target.closest('[data-act=clockView]')&&prefs().visual!=='legacy')update({visual:'legacy'})},true);
const oldClock=updateAdhdClock;updateAdhdClock=function(...args){oldClock(...args);applyVisual()};
window.FocoEnvironment={mount,play,stop,leave,applyVisual,sync,samples,active:()=>!!source||busy,info:()=>({playing:!!source,type:prefs().sound,volume:prefs().volume,wake:!!lock})};
})();
