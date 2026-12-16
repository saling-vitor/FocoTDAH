"""V4.1 real HTTP: protected home, categorized progress and native persistence."""
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
from progress_navigation import progress_click
import os
ROOT=Path(__file__).resolve().parents[1]
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=srv.serve_forever,daemon=True).start()
checks=[]
def check(label,ok):
    assert ok,label
    checks.append(label)
try:
 with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':1440,'height':900},timezone_id='America/Sao_Paulo')
    ctx.route('https://**/*',lambda r:r.abort())
    pg=ctx.new_page();errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/');pg.wait_for_function('!!navigator.serviceWorker.controller')
    check('no automatic demo',pg.evaluate('db.courses.length===0&&db.tasks.length===0&&db.sessions.length===0'))
    check('production key unchanged',pg.evaluate("KEY==='meus-mapas-foco-standalone-v14'"))
    check('legacy backup accepted',pg.evaluate('validateBackup(fresh())'))
    pg.evaluate("demo();db.rewards23={enabled:true,feedback:false,visual:true,home:true};db.atlasV3={...FocoAtlasEngine.defaults(),enabled:true};save();go('home')")
    check('fixture valid',pg.evaluate('validateBackup(db)'))
    for w in (320,390,820,1024,1440):
      pg.set_viewport_size({'width':w,'height':900});pg.evaluate("go('home')")
      check(f'{w} home queue preserved',pg.locator('.atlas-today-queue').is_visible())
      check(f'{w} home action preserved',pg.locator('.atlas-today-main [data-daily=quick]').is_visible())
      check(f'{w} home preparation preserved',pg.locator('#integrated-home').count()==1)
      check(f'{w} home no oval',pg.locator('.atlas-tag,.tag,.badge,.chip,.pill,.tiny-pill').evaluate_all('es=>es.filter(e=>e.getClientRects().length).every(e=>parseFloat(getComputedStyle(e).borderTopLeftRadius)<=10)'))
      pg.evaluate("go('stats')");raw=pg.evaluate('JSON.stringify(db)')
      check('four categories',pg.locator('[data-progress-category]').count()==4)
      for cat,items in [('study',['overview','learning','history']),('journey',['map','missions','history']),('strategy',['campaigns','expeditions','compass']),('collection',['gallery','specials','studio','audit'])]:
        pg.locator(f'[data-progress-category={cat}]').click()
        for item in items:
          selector=f'[data-final=stats-tab][data-value={item}]' if cat=='study' else f'#atlasGlobalNav [data-value={item}]'
          target=pg.locator(selector);check(f'{w} {cat}/{item} visible',target.is_visible());target.click()
          check(f'{w} {cat}/{item} active',pg.locator(selector).get_attribute('aria-pressed')=='true')
          check(f'{w} {cat}/{item} fits',pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
          check(f'{w} {cat}/{item} contextual filters',pg.locator('.final-stats-filters').is_visible()==(cat=='study' and item!='learning'))
      check(f'{w} navigation preserves records',pg.evaluate('JSON.stringify(db)')==raw)
      for dest in ('home','focus','stats','calendar','reviews','routine','week','courses','cycle','errors','settings','more'):
        pg.evaluate('(n)=>go(n)',dest);check(f'{w} {dest} fits',pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
    pg.evaluate("go('stats')");progress_click(pg,'[data-final=stats-tab][data-value=learning]');pg.locator('#labPeriod').select_option('28')
    check('learning retains panel',pg.locator('[data-final-panel=learning]').is_visible());check('learning period',pg.locator('#labPeriod').input_value()=='28')
    pg.locator('summary',has_text='Consultar valores por dia').click();check('28 exact day values',pg.locator('.evo-chart-table .lab-row').count()==28)
    pg.evaluate("go('home')");pg.keyboard.press('Control+k');check('search opens',pg.locator('#r05Search').is_visible());pg.locator('#r05Query').fill('fundamentais direitos');check('search token order',pg.locator('#r05Results .r05-result',has_text='Direitos fundamentais').count()>=1);pg.keyboard.press('Escape')
    check('Escape closes populated search',not pg.locator('#r05Search').is_visible())
    pg.keyboard.press('Control+k');check('search reopens after Escape',pg.locator('#r05Search').is_visible())
    pg.locator('[data-r05-close]').click();check('search close button works',not pg.locator('#r05Search').is_visible())
    # Controlled fixtures: exercise the actual confirmation and linked-session protection.
    pg.evaluate("""()=>{const c=db.courses[0],t=db.topics[0];db.tasks.push({id:'v41-overdue',title:'Revisão atrasada de teste',date:plusDays(today(),-1),time:'',course:c.id,topic:t.id,type:'review',minutes:120,priority:2,done:false});save();go('week')}""")
    pg.locator('[data-integrated-fold=recover-plan] summary').click()
    notices=[]
    def cancel(d):
        notices.append(d.message);d.dismiss()
    pg.once('dialog',cancel)
    pg.locator('[data-lab=moveTask][data-value=v41-overdue]').click()
    check('overload explicitly warned',len(notices)==1 and 'acima da capacidade' in notices[0])
    check('cancel preserves original date',pg.evaluate("db.tasks.find(t=>t.id==='v41-overdue').date===plusDays(today(),-1)"))
    pg.locator('[data-integrated-fold=recover-plan]').evaluate('e=>e.open=true')
    pg.once('dialog',lambda d:d.accept())
    pg.locator('[data-lab=moveTask][data-value=v41-overdue]').click()
    check('confirm preserves task identity',pg.evaluate("db.tasks.filter(t=>t.id==='v41-overdue').length===1&&db.tasks.find(t=>t.id==='v41-overdue').date===plusDays(today(),1)"))
    pg.evaluate("""()=>{const c=db.courses[0],t=db.topics[1];const make=id=>({id,title:'Bloco '+id,date:plusDays(today(),2),time:'',course:c.id,topic:t.id,type:'study',minutes:25,priority:2,done:false});const a=make('v41-linked'),z=make('v41-unlinked');db.tasks.push(a,z);db.sessions.push({id:'v41-linked-session',date:today(),created:Date.now(),seconds:300,course:c.id,topic:t.id,task:a.id,label:'Sessão ligada',manual:true});db.focoV4=FocoV4State.read(db.focoV4);db.focoV4.planIds=[a,z].map(x=>({id:x.id,signature:afSessionSignature(x)}));save();go('week')}""")
    pg.locator('[data-integrated-fold=recover-plan]').evaluate('e=>e.open=true')
    pg.once('dialog',lambda d:d.accept());pg.locator('[data-lab=undoPlan]').click()
    check('linked activity protected',pg.evaluate("db.tasks.some(t=>t.id==='v41-linked')&&db.sessions.some(s=>s.id==='v41-linked-session')"))
    check('unstarted unlinked removed',pg.evaluate("!db.tasks.some(t=>t.id==='v41-unlinked')"))
    check('backup valid before reload',pg.evaluate('validateBackup(db)'))
    persisted=pg.evaluate('localStorage.getItem(KEY)');ctx.set_offline(True);pg.reload();check('native data offline retained',pg.evaluate('localStorage.getItem(KEY)')==persisted)
    check('V41 offline scripts and styles',pg.evaluate("""async()=> (await Promise.all(['assets/css/experience-r05.css','assets/css/progress-organized.css','assets/css/evolucao-profissional.css','assets/js/intelligence-r05.js','assets/js/experience-r05.js','assets/js/progress-organized.js'].map(x=>caches.match(new URL(x,location.href).href)))).every(Boolean)"""))
    check('no page errors: '+str(errors),not errors);ctx.close();b.close()
finally: srv.shutdown()
print(f'V4.1 evolution: {len(checks)}/{len(checks)} checks passed')
