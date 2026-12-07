"""Approved home composition compared with reference, real controls and isolated native data."""
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import os
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'home-approved-captures';out.mkdir(exist_ok=True)
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)));Thread(target=srv.serve_forever,daemon=True).start()
checks=[]
def check(n,v):
 assert v,n
 checks.append(n)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
  c=b.new_context(viewport={'width':1440,'height':900})
  page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(f'http://127.0.0.1:{srv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller')
  check('reference title and action in left column',page.locator('.home-approved-left h1').count()==1 and page.locator('.home-approved-left .daily-action').count()==1)
  check('reference full height metric',page.evaluate("Math.abs(document.querySelector('.home-approved-left').getBoundingClientRect().height-document.querySelector('.home-approved .ed-hero-metric').getBoundingClientRect().height)<2"))
  check('one visible primary action',page.locator('#content button.primary:visible').count()==1)
  check('empty state with real planning shortcut',page.locator('.home-approved-empty [data-home-approved=plan]').is_visible())
  page.locator('[data-home-approved=plan]').click();check('plan opens real task creation modal',page.locator('#dialog').is_visible() and page.locator('#f-title').is_visible());page.keyboard.press('Escape')
  check('adaptive planning retained',page.locator('#adaptivePanel details',has=page.locator('summary',has_text='Planejar até três blocos')).count()==1)
  page.locator('[data-home-approved=goal]').click();check('goal opens real controls',page.locator('[data-ui-fold=home-routine] [data-act=dailyGoal]').first.is_visible())
  check('opening controls does not mutate goal',page.evaluate('effectiveGoal()===db.settings.goal'))
  page.locator('[data-ui-fold=home-routine]>summary').click()
  check('redundant session expander removed',page.locator('.journey-daily-alternatives').count()==0)
  page.locator('[data-daily=custom]').click();check('personalization retains original controls',page.locator('[data-daily=planned]').is_visible() and page.locator('[data-daily=split]').is_visible())
  check('custom session opens native modal',page.locator('#dialog').is_visible() and page.locator('#dailyCustomMinutes').input_value()=='5')
  page.locator('#dailyCustomMinutes').fill('17');page.locator('#modalForm button[type=submit]').click()
  check('duration applied without starting timer',page.evaluate('!db.timer && FocoDailySession.minutes()===17') and '17 min' in page.locator('[data-daily=quick]').inner_text())
  page.locator('[data-daily=custom]').click();page.locator('#dailyCustomMinutes').fill('23');page.keyboard.press('Escape')
  check('cancel keeps previous duration',page.evaluate('FocoDailySession.minutes()===17 && !db.timer'))
  page.locator('[data-daily=custom]').click();page.locator('#dailyCustomMinutes').fill('5');page.locator('#modalForm button[type=submit]').click()
  check('energy choices retain labels and semantics',page.locator('.home-energy-grid [data-energy=low]').inner_text()=='Baixa' and page.locator('.home-energy-grid [data-energy=low]').get_attribute('aria-pressed')=='false')
  page.locator('.home-energy-grid [data-energy=low]').click();check('real energy engine',page.evaluate("routineDay().energy==='low'"))
  page.locator('.home-energy-grid [data-energy=none]').click();check('clear real energy',page.evaluate('routineDay().energy===null'))
  check('adaptive alternatives retained',page.locator('#adaptivePanel .journey-alternatives summary').is_visible())
  check('ritual moved without removing actions',page.locator('.home-approved-folds .home-approved-ritual').count()==1)
  check('other actions retained',page.locator('.home-approved-folds [data-ui-fold=home-actions]').count()==1)
  for w,h in [(320,640),(390,844),(820,1180),(1024,768),(1440,900)]:
   page.set_viewport_size({'width':w,'height':h});page.evaluate("go('home')")
   check(f'{w} width no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
   check(f'{w} primary visible',page.locator('.daily-action .primary').is_visible())
   if w in [390,820,1440]:
    page.evaluate('document.fonts.ready');page.screenshot(path=str(out/f'home_empty_{w}.png'),full_page=True)
  page.locator('.daily-action .primary').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})");check('one-click actual session',page.evaluate("page==='focus'&&db.timer.running"))
  page.evaluate("db.timer=null;save();db.tasks.push({id:'ref-real',title:'Legislação',date:today(),time:'',minutes:25,type:'study',priority:2,done:false,course:'',topic:''});save();go('home')")
  check('populated queue retains real record',page.locator('.ed-home-left .task').count()==1)
  check('next action real title',page.locator('.daily-action h2').inner_text()=='Legislação')
  for w,h in [(390,844),(820,1180),(1440,900)]:
   page.set_viewport_size({'width':w,'height':h});page.evaluate('document.fonts.ready');page.screenshot(path=str(out/f'home_filled_{w}.png'),full_page=True)
  c.set_offline(True);page.reload(wait_until='domcontentloaded');page.evaluate("go('home')")
  check('offline reference layout',page.locator('.home-approved-left').is_visible())
  check('offline original data',page.evaluate("db.tasks.some(t=>t.id==='ref-real')"))
  check('no JS errors',not errors)
  c.close();b.close()
finally:srv.shutdown()
print(f'Approved home r4: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
