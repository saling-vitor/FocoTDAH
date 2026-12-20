'use strict';
/* Música própria: simula o porteiro (Cloudflare Worker) e confere playlists, faixas, tocar/pausar,
   troca de faixa e de playlist, volume e as telas do Foco, menu e biblioteca. CHROMIUM_PATH opcional. */
const {chromium}=require('playwright');
const {spawn}=require('node:child_process');
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const PORT=8767,URL_=`http://127.0.0.1:${PORT}/`,BASE='https://intentio-musica.vitorsaling.workers.dev';
const wav=f=>{const sr=8000,n=sr*2,b=Buffer.alloc(44+n*2);b.write('RIFF',0);b.writeUInt32LE(36+n*2,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(1,22);b.writeUInt32LE(sr,24);b.writeUInt32LE(sr*2,28);b.writeUInt16LE(2,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(n*2,40);for(let i=0;i<n;i++)b.writeInt16LE(Math.round(3000*Math.sin(2*Math.PI*f*i/sr)),44+i*2);return b};
const lista={playlists:[
 {id:'Ruído Marrom - TDAH',nome:'Ruído Marrom',capa:null,faixas:[{key:'m/1.wav',nome:'01 Marrom grave',bytes:1,url:BASE+'/a/m1.wav?e=1&s=x'},{key:'m/2.wav',nome:'02 Marrom longo',bytes:1,url:BASE+'/a/m2.wav?e=1&s=x'}]},
 {id:'Ruídos da Natureza - TDAH',nome:'Ruídos da Natureza',capa:null,faixas:[{key:'n/1.wav',nome:'Chuva na mata',bytes:1,url:BASE+'/a/n1.wav?e=1&s=x'}]},
 {id:'Ruído Azul - TDAH',nome:'Ruído Azul',capa:null,faixas:Array.from({length:45},(_,k)=>({key:'z/'+k+'.wav',nome:(k+1)+'. Blue '+k,bytes:1,url:BASE+'/a/z'+k+'.wav?e=1&s=x'}))}],expira:Math.floor(Date.now()/1000)+21600};
(async()=>{const server=spawn('python3',['-m','http.server',String(PORT),'--bind','127.0.0.1'],{stdio:'ignore'});let browser;
try{await new Promise(r=>setTimeout(r,1200));
 browser=await chromium.launch({headless:true,args:['--autoplay-policy=no-user-gesture-required'],...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{})});
 for(const [nome,viewport] of [['computador',{width:1440,height:900}],['celular',{width:390,height:844}]]){
  const ctx=await browser.newContext({viewport,serviceWorkers:'block'}),page=await ctx.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  let pedidos=0,auth='';
  await ctx.route(BASE+'/lista',r=>{pedidos++;auth=r.request().headers().authorization||'';r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:JSON.stringify(lista)})});
  /* faixas do Marrom trazem capa embutida (ID3/APIC): o leitor pede só o começo do arquivo (Range fechado) */
  const png=Buffer.from('89504E470D0A1A0A0000000D49484452000000010000000108060000001F15C4890000000D4944415478DA63F8FFFF3F0005FE02FEA7D6A5A90000000049454E44AE426082','hex');
  const ss=n=>Buffer.from([(n>>21)&127,(n>>14)&127,(n>>7)&127,n&127]);
  const apic=Buffer.concat([Buffer.from([0]),Buffer.from('image/png\0'),Buffer.from([3]),Buffer.from('capa\0'),png,Buffer.alloc(300)]);
  const fr=Buffer.concat([Buffer.from('APIC'),ss(apic.length),Buffer.from([0,0]),apic]),id3=Buffer.concat([Buffer.from('ID3'),Buffer.from([4,0,0]),ss(fr.length),fr]);
  await ctx.route(BASE+'/a/**',r=>{const u=r.request().url(),rg=r.request().headers().range||'';
   if(/bytes=0-\d+$/.test(rg)&&/\/m\d/.test(u)){const m=/bytes=0-(\d+)/.exec(rg),fim=Math.min(+m[1]+1,id3.length);return r.fulfill({status:206,contentType:'audio/mpeg',headers:{'access-control-allow-origin':'*','content-range':`bytes 0-${fim-1}/${id3.length}`},body:id3.subarray(0,fim)})}
   r.fulfill({status:200,contentType:'audio/wav',headers:{'access-control-allow-origin':'*'},body:wav(u.includes('m2')?330:220)})});
  await ctx.route('**/*.supabase.co/**',r=>r.fulfill({status:200,contentType:'application/json',body:'[]'}));
  await ctx.addInitScript(()=>{localStorage.setItem('meus-mapas-foco.cloud.auth.v1',JSON.stringify({access_token:'tok-teste',refresh_token:'r',expires_at:Math.floor(Date.now()/1000)+3600,user:{id:'u1',email:'vitorsaling@gmail.com'}}))});
  await page.goto(URL_+'#foco',{waitUntil:'domcontentloaded'});await page.waitForFunction(()=>window.AnimumSom&&window.Animum);
  await page.waitForFunction(()=>window.AnimumSom.E.listas?.length===3,null,{timeout:10000});
  assert.equal(auth,'Bearer tok-teste','o porteiro recebe o login da nuvem');
  assert.equal(await page.evaluate(()=>!!document.body.innerText.match(/Spotify/)),false,'nenhum Spotify na tela');
  // cartão do Foco: capas das playlists
  await page.waitForSelector('#view .capas .cp',{timeout:5000});assert.equal(await page.locator('#view .capas .cp').count(),3);
  await page.locator('#view .capas .cp').first().click();
  await page.waitForFunction(()=>window.AnimumSom.E.tocando===true,null,{timeout:8000});
  assert.equal(await page.evaluate(()=>window.AnimumSom.E.faixa.nome),'01 Marrom grave');
  await page.waitForFunction(()=>window.AnimumSom.E.faixa?.img?.startsWith('blob:'),null,{timeout:6000});
  await page.waitForFunction(()=>window.AnimumSom.E.listas[0].img.startsWith('blob:')&&window.AnimumSom.E.listas[1].img.startsWith('data:'),null,{timeout:6000});
  // Paletas: capas sintéticas determinísticas, troca rápida e fallback.
  await page.evaluate(()=>{
   const img=document.querySelector('#musmini .mpc img');
   if(!img)throw Error('miniplayer sem capa');
   const cover=color=>'data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32"><rect width="32" height="32" fill="'+color+'"/></svg>');
   img.src=cover('#b06030');
  });
  await page.waitForFunction(()=>document.querySelector('#musmini').style.getPropertyValue('--mp-accent'));
  const warm=await page.locator('#musmini').evaluate(e=>e.style.getPropertyValue('--mp-accent'));
  await page.evaluate(()=>{document.querySelector('#musmini .mpc img').src='data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32"><rect width="32" height="32" fill="#3060b0"/></svg>')});
  await page.waitForFunction(old=>{const v=document.querySelector('#musmini').style.getPropertyValue('--mp-accent');return v&&v!==old},warm);
  await page.evaluate(()=>{document.querySelector('#musmini .mpc img').src='data:image/png;base64,invalid'});
  await page.waitForFunction(()=>!document.querySelector('#musmini').style.getPropertyValue('--mp-accent'));
  // próxima faixa e pausa
  await page.evaluate(()=>window.AnimumSom.pula(1));await page.waitForFunction(()=>window.AnimumSom.E.idx===1&&window.AnimumSom.E.tocando);
  await page.evaluate(()=>window.AnimumSom.alterna());await page.waitForFunction(()=>window.AnimumSom.E.tocando===false);
  // biblioteca com a lista de faixas
  await page.evaluate(()=>window.Animum.ir('hoje'));await page.waitForTimeout(200);
  await page.evaluate(()=>document.querySelector('[data-a="somd"]')?.click());await page.waitForSelector('#dlg .fxs .fx',{timeout:5000});
  assert.equal(await page.locator('#dlg .fxs .fx').count(),2,'faixas da playlist');
  await page.locator('#dlg [data-a="somver"][data-v="listas"]').click();await page.waitForTimeout(150);
  await page.locator('#dlg .pls .pl').nth(1).click();await page.waitForFunction(()=>window.AnimumSom.E.contexto==='Ruídos da Natureza - TDAH'&&window.AnimumSom.E.tocando);
  // playlist longa: número do arquivo some, 20 por vez, recolhe
  await page.locator('#dlg [data-a="somver"][data-v="listas"]').click();await page.waitForTimeout(150);
  await page.locator('#dlg .pls .pl').nth(2).click();await page.waitForFunction(()=>window.AnimumSom.E.contexto==='Ruído Azul - TDAH');await page.waitForTimeout(200);
  assert.equal(await page.locator('#dlg .fxs .fx').count(),20);assert.equal(await page.locator('#dlg .fxs .fx b').first().innerText(),'Blue 0');
  await page.locator('#dlg [data-a="somfxn"]').click();await page.waitForTimeout(150);assert.equal(await page.locator('#dlg .fxs .fx').count(),40);
  await page.locator('#dlg [data-a="somver"][data-v="listas"]').click();await page.waitForTimeout(150);assert.equal(await page.locator('#dlg .fxs').count(),0,'volta para as playlists');assert.equal(await page.locator('#dlg .pls .pl').count(),3);
  await page.locator('#dlg .pls .pl').nth(1).click();await page.waitForFunction(()=>window.AnimumSom.E.contexto==='Ruídos da Natureza - TDAH'&&window.AnimumSom.E.tocando);
  // Safari: "ended" falso logo depois de escolher a faixa não pode pular para outra
  await page.evaluate(()=>window.AnimumSom.vai(0));await page.waitForTimeout(300);
  await page.evaluate(()=>window.AnimumSom.audio.dispatchEvent(new Event('ended')));await page.waitForTimeout(400);
  assert.equal(await page.evaluate(()=>window.AnimumSom.E.idx),0,'fim falso não troca de faixa');
  // volume guardado
  await page.evaluate(()=>window.AnimumSom.volume(35));assert.equal(await page.evaluate(()=>JSON.parse(localStorage.getItem('animum.musica.pref')).vol),35);
  // em todas as telas: mini player no celular, vinil no menu do computador
  await page.keyboard.press('Escape');
  for(const t of ['hoje','foco','concursos','assuntos','semana']){await page.evaluate(t=>window.Animum.ir(t),t);await page.waitForTimeout(250);
   if(nome==='celular'){assert.ok(await page.locator('#musmini:not([hidden]) .mpi').isVisible(),'mini player em '+t);const r=await page.locator('#musmini').boundingBox(),q=await page.locator('#bot').boundingBox();assert.ok(r.y+r.height<=q.y+1,'mini player acima da barra em '+t)}
   else{assert.ok(await page.locator('#side .disco.vin.toca .lp').isVisible(),'vinil girando em '+t);assert.equal(await page.locator('#musmini').isVisible(),false)}}
  await page.waitForFunction(()=>[...document.querySelectorAll('[data-prog]')].some(e=>parseFloat(e.style.width)>0),null,{timeout:6000}).catch(async()=>{throw Error('progresso parado: '+JSON.stringify(await page.evaluate(()=>({t:AnimumSom.E.tocando,p:AnimumSom.E.pos,d:AnimumSom.E.dur,n:document.querySelectorAll('[data-prog]').length}))))});
  await page.evaluate(()=>window.AnimumSom.pausar());
  assert.deepEqual(errors,[]);console.log(nome+': música própria aprovada ('+pedidos+' pedido(s) de lista)');await ctx.close()}
}finally{if(browser)await browser.close();server.kill()}})().catch(e=>{console.error(e);process.exitCode=1});
