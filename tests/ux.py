"""UX video contract and actual inventory across empty and populated routes. All legacy functional suites remain in CI."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import os,json
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'ux-captures';OUT.mkdir(exist_ok=True)
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)));Thread(target=srv.serve_forever,daemon=True).start()
checks=[]; inventory=[]
def check(n,v):
 assert v,n
 checks.append(n)
pages=['home','calendar','week','focus','routine','reviews','stats','courses','cycle','errors','settings','more']
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
  c=b.new_context(viewport={'width':1440,'height':900});page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(f'http://127.0.0.1:{srv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller')
  check('only one session customization entry',page.locator('[data-daily=custom]').count()==1 and page.locator('.journey-daily-alternatives').count()==0)
  check('only one visible new activity entry in empty queue',page.locator('.ed-home-left .home-approved-empty [data-home-approved=plan]').is_visible() and page.locator('.ed-home-left [data-act=newTask]').count()==0)
  check('no duplicate energy control on Hoje',page.locator('#content [data-act=routineEnergy][data-energy=low]').count()==1)
  page.locator('[data-home-approved=plan]').click();check('planning direct creation',page.locator('#f-title').is_visible())
  page.locator('#f-title').fill('UX — atividade');page.locator('#modalForm button[type=submit]').click()
  check('planning saves actual task',page.evaluate("db.tasks.some(t=>t.title==='UX — atividade')"))
  page.evaluate("go('calendar')")
  for view in ['week','list','month','week','month']:
   page.locator('[data-editorial=agenda-'+view+']').click()
   check('Agenda '+view+' selected',page.locator('[data-editorial=agenda-'+view+']').get_attribute('aria-pressed')=='true')
   check('Agenda '+view+' nav active',page.locator('#nav [data-nav=calendar]').get_attribute('aria-current')=='page')
   check('Agenda '+view+' title',page.locator('.pageheading h1').text_content()=='Agenda')
  page.evaluate("go('more')")
  check('default desktop More hides primary duplicates',page.locator('[data-final-tool]:visible').evaluate_all("a=>a.map(b=>b.dataset.nav).sort().join(',')==='courses,cycle,errors'"))
  check('AF13 desktop retains Routine and Progress',page.locator('#nav [data-nav=routine]').is_visible() and page.locator('#nav [data-nav=stats]').is_visible())
  page.set_viewport_size({'width':390,'height':844});page.evaluate("go('more')")
  check('AF13 mobile default order',page.locator('#mobileNav [data-nav]').evaluate_all("a=>a.map(b=>b.dataset.nav).join(',')==='home,focus,stats,calendar,more'"))
  check('AF13 mobile More exposes Routine but not primary duplicates',page.locator('[data-final-tool][data-nav=routine]').is_visible() and page.locator('[data-final-tool]:visible').evaluate_all("a=>a.every(b=>!document.querySelector('#mobileNav [data-nav='+b.dataset.nav+']'))"))
  page.set_viewport_size({'width':1440,'height':900});page.evaluate("go('more')")
  page.locator('#finalToolSearch').fill('revisoes');check('explicit search can find secondary destination',page.locator('[data-final-tool]:visible').count()==1)
  page.locator('[data-final-tool]:visible').click();check('search opens real destination',page.evaluate("page==='reviews'"))
  for fixture in ['empty','populated']:
   page.evaluate("db=fresh();save();FocoFinal.reset();go('home')")
   if fixture=='populated':page.evaluate('demo()')
   for width in [390,820,1440]:
    page.set_viewport_size({'width':width,'height':900})
    for name in pages:
     page.evaluate('(n)=>go(n)',name)
     check(f'{fixture} {width} {name} no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
     controls=page.locator('button,summary,input,select,textarea,a[href]').evaluate_all("""a=>a.map(e=>({tag:e.tagName, label:(e.innerText||e.getAttribute('aria-label')||e.getAttribute('placeholder')||e.name||e.id||'').trim().slice(0,180),id:e.id, data:{...e.dataset},type:e.type||null,disabled:!!e.disabled,visible:!!e.getClientRects().length&&!e.closest('[hidden]')}))""")
     inventory.append({'fixture':fixture,'width':width,'route':name,'controls':controls})
     if width==1440 and name in ['home','calendar','week','more']:page.screenshot(path=str(OUT/f'{fixture}_{name}.png'),full_page=True)
   page.evaluate("go('calendar')")
   page.locator('[data-editorial=agenda-week]').click()
   check(f'{fixture} unified agenda mobile',page.locator('#mobileNav [data-nav=calendar]').get_attribute('aria-current')=='page')
  check('no runtime errors',not errors)
  c.close();b.close()
finally:
 (OUT/'control-inventory.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2))
 srv.shutdown()
print(f'UX video: {len(checks)}/{len(checks)} checks passed')
print('\\n'.join(checks))
