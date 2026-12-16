"""REV02 production integration. Original 84 local controls, native PWA and full 12-page sweep."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
from progress_navigation import progress_click
import os
ROOT=Path(__file__).resolve().parents[1]
out=ROOT/'final-captures';out.mkdir(exist_ok=True)
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=srv.serve_forever,daemon=True).start()
checks=[]
def check(n,v):
 assert v,n
 checks.append(n)
fixture="function(sample){const p=page;FocoFinal.reset();RFC.resetView();db=fresh();focusCourse=focusTopic=focusTask=focusCycle='';courseFilter=weekCourse='all';errorFilter='all';mode='countdown';duration=25;minimal=false;if(sample){demo();const c=db.courses[0],t=db.topics;for(const [i,date,done] of [[0,plusDays(today(),-2),false],[1,today(),false],[2,plusDays(today(),3),false],[3,plusDays(today(),-1),true]])db.tasks.push({id:id(),title:'Revisar · '+t[i].name,date,time:'',course:c.id,topic:t[i].id,type:'review',minutes:15,priority:2,done});db.errors.push({id:id(),title:'Confundir coesão e coerência',course:c.id,topic:t[1].id,reason:'interpretation',correction:'Identificar os mecanismos de ligação e distinguir a unidade de sentido.',date:plusDays(today(),-1),resolved:true});db.errors.push({id:id(),title:'Aplicar proporção inversa incorretamente',course:c.id,topic:t[3].id,reason:'attention',correction:'Verificar se o aumento de uma grandeza reduz a outra antes de calcular.',date:today(),resolved:false});db.rewards23={enabled:true,feedback:false,visual:true,home:true};}save();go(['cycle','reviews','errors','stats','settings','more'].includes(p)?p:'cycle');document.getElementById('toast').hidden=true}"
def sample(page,on=True):
 page.evaluate(fixture,on)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox','--disable-dev-shm-usage'])
  c=b.new_context(viewport={'width':1440,'height':900},timezone_id='America/Sao_Paulo')
  page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(f'http://127.0.0.1:{srv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller')
  sample(page)
  check('base sem erros de inicialização',not errors)
  check('ciclo: composição',page.locator('.final-cycle').count()==1)
  check('ciclo: quatro blocos',page.locator('.final-cycle-queue .task').count()==4)
  check('ciclo: painel adaptativo preservado',page.locator('#adaptivePanel').is_visible())
  old=page.evaluate('db.cycle[0].id');page.locator('[data-act=moveCycle][data-dir="1"]').first.click();check('ciclo: reordenar nativamente',page.evaluate('db.cycle[1].id')==old)
  page.locator('[data-act=newCycle]').click();page.locator('#f-title').fill('Novo bloco');page.locator('#modalForm button[type=submit]').click();check('ciclo: cadastrar',page.evaluate('db.cycle.length===5'))
  page.locator('.final-cycle-overview [data-act=startCycle]').click();check('ciclo: encaminhar ao foco',page.evaluate("page==='focus'&&!!focusCycle"))
  sample(page);page.evaluate("go('reviews')")
  check('revisões: quatro categorias',page.locator('[data-final=reviews-tab]').count()==4)
  check('revisões: para hoje',page.locator('.final-review-row').count()==1)
  for tab in ['late','future','done','due']:
   page.locator(f'[data-final=reviews-tab][data-value={tab}]').click();check('revisões: '+tab,page.locator('.final-review-row').count()==1)
  page.locator('#finalReviewSearch').fill('inexistente');check('revisões: busca vazia',page.locator('.final-review-row').count()==0);page.locator('#finalReviewSearch').fill('');check('revisões: limpar busca',page.locator('.final-review-row').count()==1)
  page.locator('[data-toggle]').first.click();check('revisões: concluir',page.evaluate("db.tasks.filter(t=>t.type==='review'&&t.done).length===2"));page.locator('[data-final=reviews-tab][data-value=done]').click();check('revisões: concluídas atualizadas',page.locator('.final-review-row').count()==2)
  page.locator('[data-act=newTask]').click();check('revisões: tipo padrão',page.locator('#f-type').input_value()=='review');page.evaluate("document.getElementById('dialog').close()")
  page.evaluate("go('errors')");check('erros: três registros',page.locator('.final-error-list button').count()==3)
  page.locator('#finalErrorSearch').fill('coesao');check('erros: busca sem acento',page.locator('.final-error-list button').count()==1);page.locator('#finalErrorSearch').fill('');page.locator('#finalErrorReason').select_option('attention');check('erros: filtro de motivo',page.locator('.final-error-list button').count()==1)
  page.locator('#finalErrorReason').select_option('all');page.locator('#errorFilter').select_option('resolved');check('erros: superados',page.locator('.final-error-list button').count()==1);page.locator('#errorFilter').select_option('all')
  page.locator('.final-error-list button').first.click();before=page.evaluate('db.tasks.length');page.locator('[data-act=reviewError]').click();check('erros: agendamento original',page.evaluate('db.tasks.length')==before+1);page.locator('[data-act=reviewError]').click();check('erros: sem revisão duplicada',page.evaluate('db.tasks.length')==before+1)
  page.locator('[data-act=editError]').click();page.locator('#f-correction').fill('Correção de teste');page.locator('#modalForm button[type=submit]').click();check('erros: editar correção',page.locator('.error-copy').inner_text()=='Correção de teste')
  page.locator('[data-act=toggleError]').click();check('erros: situação alterada',page.evaluate("db.errors.some(e=>e.correction==='Correção de teste'&&e.resolved)"))
  page.evaluate("go('stats')");check('progresso: visão geral',page.locator('[data-final-panel=overview]').is_visible());check('progresso: quatro métricas',page.locator('[data-final-panel=overview] .metric').count()==4)
  page.locator('#period').select_option('30');check('progresso: período nativo',page.evaluate('period===30'))
  progress_click(page,'[data-final=stats-tab][data-value=journey]');check('progresso: jornada original',page.locator('#journey26').is_visible());check('progresso: filtros não confundem XP global',page.locator('.final-stats-filters').is_hidden())
  page.screenshot(path=str(out/'stats_jornada_1440.png'),full_page=True)
  progress_click(page,'[data-final=stats-tab][data-value=history]');check('progresso: histórico',page.locator('[data-final-panel=history]').is_visible());page.locator('[data-act=manualLog]').click();check('progresso: formulário original',page.locator('#dialog').is_visible());page.evaluate("document.getElementById('dialog').close()")
  page.evaluate("go('settings')");check('ajustes: seis categorias',page.locator('[data-final=setting-tab]').count()==6)
  page.locator('#goal').fill('145');page.locator('[data-final=setting-tab][data-value=interface]').click();check('ajustes: interface original',page.locator('#uiForm').is_visible());page.locator('[data-final=setting-tab][data-value=study]').click();check('ajustes: rascunho preservado ao alternar',page.locator('#goal').input_value()=='145');page.locator('#settingsForm button[type=submit]').click();check('ajustes: salvar meta',page.evaluate('db.settings.goal===145'))
  for k,sel in [('rhythm','#dailyForm'),('motivation','#rewardForm'),('data','#exchangeTransfer')]:
   page.locator(f'[data-final=setting-tab][data-value={k}]').click();check('ajustes: '+k,page.locator(sel).is_visible())
  page.screenshot(path=str(out/'settings_dados_1440.png'),full_page=True)
  page.locator('[data-final=setting-tab][data-value=app]').click();check('ajustes: painel nativo substitui limite da prévia',page.locator('#pwaPanel').is_visible())
  page.evaluate("go('more')");check('mais: onze destinos pesquisáveis',page.locator('[data-final-tool]').count()==11);check('mais: apenas ferramentas sem atalho na navegação',page.locator('[data-final-tool]:visible').evaluate_all("a=>a.every(b=>!document.querySelector((innerWidth<=700?'#mobileNav':'#nav')+' [data-nav='+b.dataset.nav+']')&&b.dataset.nav!=='settings'&&b.dataset.nav!=='week')"));page.locator('#finalToolSearch').fill('revisoes');check('mais: pesquisa sem acento',page.locator('[data-final-tool]:visible').count()==1);page.locator('[data-final-tool]:visible').click();check('mais: navegação real',page.evaluate("page==='reviews'"))
  sample(page);check('modelo válido',page.evaluate('validateBackup(db)'))
  for w,h in [(320,640),(390,844),(820,1180),(1024,768),(1440,900)]:
   page.set_viewport_size({'width':w,'height':h})
   for name in ['home','calendar','week','routine','focus','courses','cycle','reviews','errors','stats','settings','more']:
    page.evaluate('(n)=>go(n)',name);check(f'{name} {w}px sem overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    if w in [390,820,1440]:
     page.evaluate('document.fonts.ready');page.screenshot(path=str(out/f'{name}_{w}.png'),full_page=True)
  sample(page,False)
  for name in ['cycle','reviews','errors','stats','settings','more']:
   page.evaluate('(n)=>go(n)',name);check('vazio '+name,page.locator('#content').inner_text().strip()!='')
  page.evaluate("go('stats');db.rewards23={enabled:false,feedback:false,visual:false,home:false};save();render()");check('gamificação desativada oculta jornada',page.locator('[data-final=stats-tab][data-value=journey]').count()==0)
  check('visão geral disponível sem gamificação',page.locator('[data-final-panel=overview]').is_visible())
  check('nenhum erro JS',not errors)
  # Extra native regression: no preview artifacts, persistence, PWA and CTA.
  check('no preview code in production',page.locator('.final-preview-bar').count()==0 and page.evaluate("typeof previewFixture==='undefined' && typeof previewStore==='undefined'"))
  sample(page);page.evaluate("go('home')")
  page.locator('#rewardHome [data-nav=stats]').click();check('home CTA opens actual Journey',page.locator('#journey26').is_visible())
  check('local storage real',page.evaluate("validateBackup(JSON.parse(localStorage.getItem(KEY))) && JSON.parse(localStorage.getItem(KEY)).errors.length===3"))
  page.evaluate("go('settings')");page.locator('[data-final=setting-tab][data-value=app]').click()
  page.wait_for_function("document.querySelector('#pwaCopies')?.options.length>=3")
  check('native backups populated',page.locator('#pwaCopies').is_visible())
  c.set_offline(True);page.reload(wait_until='domcontentloaded');page.evaluate("go('errors')")
  check('offline data and editor',page.locator('.final-error-list button').count()==3)
  page.evaluate("go('settings')");page.locator('[data-final=setting-tab][data-value=app]').click()
  check('offline native PWA controls',page.locator('#pwaPanel').is_visible())
  check('no errors after offline reload',not errors)
  c.close();b.close()
finally:srv.shutdown()
print(f'V2.7.2 final editorial: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
