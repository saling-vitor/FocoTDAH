"""Deep audit regression: real PWA, keyboard, reduced stimulation, backup safety."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import os
ROOT=Path(__file__).resolve().parents[1]
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=srv.serve_forever,daemon=True).start()
checks=[]
def check(n,v):
 assert v,n
 checks.append(n)
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
  ctx=browser.new_context(viewport={'width':390,'height':844})
  page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(f'http://127.0.0.1:{srv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller')
  check('idle mini timer hidden',page.locator('#miniTimer').is_hidden())
  page.evaluate("go('focus');db.env22={sound:'brown',volume:15,visual:'bar',guard:false,calm:false};save();startTimer()")
  page.evaluate("go('calendar')")
  check('visual timer privacy in other pages',page.evaluate("!/[0-9]/.test(document.querySelector('#miniTimer').textContent) && !/[0-9]/.test(document.title)"))
  check('mini timer accessible action',page.locator('#miniTimer').get_attribute('aria-label')=='Voltar à sessão de foco')
  page.locator('#miniTimer').click()
  check('one-click return preserves timer',page.evaluate("page==='focus'&&db.timer.running"))
  page.evaluate("toggleTimer();go('calendar')")
  check('paused privacy',page.locator('#miniTimer').inner_text()=='Sessão pausada')
  page.locator('#miniTimer').click()
  check('return does not resume paused timer',page.evaluate('!db.timer.running'))
  page.evaluate("db.timer=null;save();go('calendar')")
  date=page.evaluate('today()')
  day=page.locator('[data-act=selectDay][data-date="'+date+'"]')
  day.focus();page.keyboard.press('Enter')
  check('calendar keyboard continuity',day.evaluate('e=>e===document.activeElement'))
  page.locator('[data-act=newTask]').first.click()
  page.locator('#f-title').fill('Auditoria teclado')
  page.locator('#modalForm button[type=submit]').click()
  check('dialog keyboard continuity',page.evaluate("document.activeElement.dataset.act==='newTask'||document.activeElement.id==='content'"))
  check('contextual edit name',page.locator('[data-act=editTask]').get_attribute('aria-label')=='Editar Auditoria teclado')
  check('contextual delete name',page.locator('[data-act=deleteTask]').get_attribute('aria-label')=='Excluir Auditoria teclado')
  task=page.locator('[data-toggle]').first
  task.focus();page.keyboard.press('Space')
  check('task keyboard continuity',task.evaluate('e=>e===document.activeElement') and task.is_checked())
  page.evaluate("go('routine')")
  check('more active when module unpinned',page.locator('#mobileNav [data-nav=more]').get_attribute('aria-current')=='location')
  page.evaluate("go('calendar')")
  check('pinned current exact',page.locator('#mobileNav [data-nav=calendar]').get_attribute('aria-current')=='page')
  page.evaluate("go('settings')")
  page.locator('[data-final=setting-tab][data-value=data]').click()
  panel=page.locator('#exchangeTransfer details').first
  panel.locator('summary').click()
  page.evaluate('render()')
  check('settings disclosure retained',panel.evaluate('e=>e.open'))
  page.evaluate("db.settings.goal=151;save();render()")
  page.wait_for_function("document.querySelector('#pwaCopies')?.options.length>=3")
  page.locator('[data-final=setting-tab][data-value=app]').click()
  page.locator('#pwaCopies').select_option(page.evaluate("today()+':recente'"))
  # Restore today's initial state after a distinct current state. A dedicated backup
  # must survive the automatic latest snapshot that follows restoration.
  page.locator('#pwaCopies').select_option(page.evaluate("today()+':inicio'"))
  page.once('dialog',lambda d:d.accept());page.locator('[data-pwa=restore]').click()
  page.wait_for_function("page==='home'")
  page.evaluate("go('settings')")
  page.wait_for_function("[...document.querySelector('#pwaCopies').options].some(o=>o.value.endsWith(':restore'))")
  page.locator('[data-final=setting-tab][data-value=app]').click()
  check('dedicated recovery copy visible',page.locator('#pwaCopies option',has_text='antes da restauração').count()==1)
  check('dedicated recovery retains prior data',page.evaluate("""async()=>{let d=await new Promise((ok,no)=>{let r=indexedDB.open('focotdah-backups-v2',1);r.onsuccess=()=>ok(r.result);r.onerror=no});let row=await new Promise((ok,no)=>{let r=d.transaction('snapshots').objectStore('snapshots').get(today()+':restore');r.onsuccess=()=>ok(r.result);r.onerror=no});d.close();return JSON.parse(row.raw).settings.goal===151}"""))
  for w in [320,390,820,1024,1440]:
   page.set_viewport_size({'width':w,'height':850})
   for name in ['home','routine','calendar','week','focus','courses','cycle','reviews','errors','stats','settings','more']:
    page.evaluate('(n)=>go(n)',name)
    check(f'{w} {name} no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
  ctx.set_offline(True);page.reload(wait_until='domcontentloaded')
  check('offline refinements available',page.evaluate("document.querySelector('#miniTimer').hidden && !!FocoJourney"))
  check('no JS errors',not errors)
  ctx.close();browser.close()
finally:srv.shutdown()
print(f'V2.6.1 usability: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
