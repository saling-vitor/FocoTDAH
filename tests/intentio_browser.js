'use strict';
/* INTENTIO V4.2 — homologação no Chromium: computador, iPad e celular.
   Usa um perfil descartável; nunca toca em dados reais. CHROMIUM_PATH opcional. */
const {chromium}=require('playwright');
const {spawn}=require('node:child_process');
const assert=require('node:assert/strict');
const PORT=8765,URL_='http://127.0.0.1:'+PORT+'/';
const seed=()=>{const P=window.AnimumPonte,S=P.ler(),d=n=>new Date(Date.now()+n*864e5).toISOString().slice(0,10);
 S.cursos.push({id:'vA',nome:'IFFar teste',banca:'FUNDATEC',cargo:'Arquiteto',prova:d(40)},{id:'vB',nome:'CAU teste',banca:'Quadrix',cargo:'Arquiteto',prova:''});
 const L=[['a1','vA','Legislação','Lei 8.112/1990 — regime jurídico federal',5,0,0,0],['a2','vA','Legislação','Constituição Federal — arts. 1 a 9',4,1,12,5],['a3','vA','Específicos','ABNT NBR 9050 — acessibilidade',5,1,20,15],['a4','vA','Específicos','Orçamento de obras',3,0,0,0],['b1','vB','Legislação','Regime Jurídico dos Servidores Públicos Civis da União',5,0,0,0],['b2','vB','Arquitetura','Desenho universal e acessibilidade',4,2,3,3]];
 for(const [id,curso,mat,nome,peso,st,qt,qa] of L)S.topicos.push({id,curso,mat,nome,peso,dif:2,st,parou:'',inc:'',qt,qa});
 S.sessoes.push({id:'s-a4',topico:'a4',curso:'vA',data:d(-1),min:25});
 S.erros.push({id:'e-a2',topico:'a2',curso:'vA',ok:false,texto:'confundi artigos'});
 P.gravar(S);
 // preferências da V4 anterior, para testar a migração
 const r=P.rumo();r.v4colors={a1:'#7298ba'};const k=JSON.stringify([['a3','ABNT NBR 9050 — acessibilidade','Específicos'],['b2','Desenho universal e acessibilidade','Arquitetura']]);r.v4dec={[k]:'descartado'};P.rumoGrava(r)};
const ir=(p,t)=>p.evaluate(t=>{location.hash=t;window.dispatchEvent(new HashChangeEvent('hashchange'))},t).then(()=>p.waitForTimeout(500));
const prefs=p=>p.evaluate(()=>window.AnimumPonte.rumo().propostaV3||{});
(async()=>{const server=spawn('python3',['-m','http.server',String(PORT),'--bind','127.0.0.1'],{stdio:'ignore'});let browser;
try{await new Promise(r=>setTimeout(r,1500));
 browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{})});
 for(const [nome,viewport] of [['computador',{width:1440,height:900}],['iPad',{width:820,height:1180}],['celular',{width:390,height:844}]]){
  const ctx=await browser.newContext({viewport,serviceWorkers:'block'}),page=await ctx.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto(URL_,{waitUntil:'domcontentloaded'});await page.waitForFunction(()=>window.AnimumPonte&&window.IntentioTemas);
  await page.evaluate(seed);await page.reload();await page.waitForFunction(()=>window.AnimumPonte&&window.IntentioTemas);await page.waitForTimeout(800);
  // migração: cor individual e decisão antigas passam para o formato novo, uma única vez
  await ir(page,'assuntos');
  let x=await prefs(page);assert.equal(x.assuntos?.a1,'#7298ba','cor antiga migrada');assert.ok(Object.values(x.decisoes||{}).some(d=>d.status==='descartado'),'decisão antiga migrada');assert.equal(x.migradoV4,1);
  // Assuntos: página própria dentro de Edital, com filtros e indicadores
  await page.waitForSelector('.lab-subjects .lab-summary',{state:'visible'});
  assert.equal(await page.locator('[data-a="ir"][data-v="assuntos"][aria-current="page"]').count()>=1,true,'área Assuntos ativa no menu');
  assert.equal(await page.locator('.topic-row').count(),4,'só os assuntos do concurso ativo');
  // cor da matéria persiste após recarregar
  await page.locator('[data-a="labMatColor"][data-v="Legislação"]').click();await page.locator('.lab-swatch').nth(3).click();
  await page.waitForFunction(()=>window.AnimumPonte.rumo().propostaV3?.materias?.legislacao==='#93b5de');
  await page.reload();await page.waitForTimeout(600);await ir(page,'assuntos');
  assert.equal((await prefs(page)).materias.legislacao,'#93b5de','cor da matéria salva');
  // seleção coletiva por matéria e peso em lote
  await page.locator('[data-a="labToggle"]').click();await page.locator('[data-a="labSelGroup"][data-v="Específicos"]').click();
  await page.locator('[data-a="labBatchWeight"]').click();await page.locator('[data-a="labDoWeight"][data-v="2"]').click();await page.waitForTimeout(300);
  assert.deepEqual(await page.evaluate(()=>window.AnimumPonte.ler().topicos.filter(t=>t.mat==='Específicos'&&t.curso==='vA').map(t=>t.peso)),[2,2],'peso em lote');
  // exclusão múltipla com confirmação, preservando sessões e erros
  await page.locator('[data-a="labToggle"]').click();await page.locator('[data-a="labSel"][data-v="a4"]').click();await page.locator('[data-a="labSel"][data-v="a2"]').click();
  await page.locator('[data-a="labBatchDelete"]').click();await page.locator('[data-a="labDoDelete"]').click();await page.waitForTimeout(300);
  const S=await page.evaluate(()=>window.AnimumPonte.ler());
  assert.ok(!S.topicos.some(t=>['a2','a4'].includes(t.id)),'assuntos excluídos');
  assert.equal(S.sessoes.find(s=>s.id==='s-a4')?.topico,'','sessão preservada e desvinculada');
  assert.equal(S.erros.find(s=>s.id==='e-a2')?.topico,'','erro preservado e desvinculado');
  // Concursos: Melhor próximo estudo e Por quê?
  await ir(page,'concursos');await page.locator('.lab-section [data-a="labWhy"]').first().click();
  await page.waitForSelector('#dialog[open] .fato, dialog[open] .fato',{timeout:5000}).catch(async()=>assert.ok(await page.locator('.fato').count(),'Por quê? abre a explicação'));
  await page.keyboard.press('Escape');await page.waitForTimeout(200);
  // Em comum: confirmar par 8.112 × RJU sem copiar acertos
  await ir(page,'comum');const card=page.locator('.lab-pair-card',{hasText:'Regime Jurídico dos Servidores'}).first();
  await card.locator('[data-a="labPairOpen"]').click();await page.locator('[data-a="labPairDecision"]').first().click();
  await page.waitForFunction(()=>Object.values(window.AnimumPonte.rumo().propostaV3?.decisoes||{}).some(d=>d.status==='confirmado'));
  await page.reload();await page.waitForTimeout(500);assert.ok(Object.values((await prefs(page)).decisoes).some(d=>d.status==='confirmado'),'decisão persiste');
  const b1=await page.evaluate(()=>window.AnimumPonte.ler().topicos.find(t=>t.id==='b1'));assert.equal(b1.qt,0);assert.equal(b1.st,0,'nada transferido ao outro edital');
  // painéis das demais telas
  for(const [tela,txt] of [['caminho','Capacidade até a prova'],['provas','Diagnóstico por assunto'],['erros','Ciclo de recuperação'],['cidade','Do mapa à ação'],['hoje','Acesso direto aos assuntos']]){await ir(page,tela);assert.ok((await page.locator('#view').innerText()).includes(txt),tela+': '+txt)}
  assert.deepEqual(errors,[]);console.log(nome+': V4.2 aprovada');await ctx.close()}
}finally{if(browser)await browser.close();server.kill()}})().catch(e=>{console.error(e);process.exitCode=1});
