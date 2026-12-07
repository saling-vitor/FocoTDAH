"""Cross-screen editorial audit; production PWA, synthetic isolated data."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import os,json,statistics
ROOT=Path(__file__).resolve().parents[1]
out=ROOT/'consolidation-captures';out.mkdir(exist_ok=True)
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=srv.serve_forever,daemon=True).start()
checks=[];measure=[]
def check(n,v):
 assert v,n
 checks.append(n)
pages=['home','calendar','week','routine','focus','courses','cycle','reviews','errors','stats','settings','more']
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
  c=b.new_context(viewport={'width':820,'height':1180},timezone_id='America/Sao_Paulo')
  page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(f'http://127.0.0.1:{srv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller')
  page.evaluate("db=fresh();demo();db.rewards23={enabled:true,feedback:false,visual:true,home:true};db.settings.goal=180;save();go('home')")
  check('today numeric value separate',page.locator('.audit-time-value').count()==1)
  check('today goal separate',page.locator('.audit-time-goal').inner_text()=='Meta flexível · 180 min')
  check('today goal semantic unchanged',page.locator('.daily-progress [role=progressbar]').get_attribute('aria-valuenow')=='0')
  check('today no unit line split at 820',page.locator('.audit-time-goal').evaluate("e=>{let r=document.createRange();r.selectNodeContents(e);return r.getClientRects().length===1}"))
  check('today one primary',page.locator('#content button.primary:visible').count()==1)
  page.locator('.daily-action .primary').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})");check('today one click starts real session',page.evaluate("page==='focus'&&!!db.timer&&db.timer.running"))
  page.evaluate("db.timer=null;save();go('courses')")
  page.set_viewport_size({'width':390,'height':844})
  check('courses mobile title independent row',page.evaluate("let a=document.querySelector('.pageheading h1').getBoundingClientRect(),b=document.querySelector('.pageheading .primary').getBoundingClientRect();b.top>=a.bottom"))
  check('courses one click opens native dialog',page.locator('[data-act=newCourse]').count()==1)
  page.locator('[data-act=newCourse]').click();check('courses form open',page.locator('#dialog').is_visible());page.evaluate("document.getElementById('dialog').close()")
  page.evaluate("go('errors')")
  check('error actions 44px',page.locator('.final-error-detail .row>button').evaluate_all("a=>a.length>=4&&a.every(e=>e.getBoundingClientRect().height>=44&&e.getBoundingClientRect().width>=44)"))
  page.locator('.final-error-list button').first.focus();page.keyboard.press('Enter')
  check('error selection keyboard focus detail',page.locator('.final-error-detail h2').evaluate('e=>e===document.activeElement'))
  page.locator('[data-audit-back=errors]').click()
  check('error return restores selected item',page.locator('.final-error-list [aria-pressed=true]').evaluate('e=>e===document.activeElement'))
  page.evaluate("go('settings')")
  page.locator('#goal').fill('145')
  page.locator('[data-final=setting-tab][data-value=data]').focus();page.keyboard.press('Enter')
  check('settings category keyboard focus',page.locator('[data-setting-pane=data] h2').first.evaluate('e=>e===document.activeElement'))
  check('settings category one click transfer',page.locator('#exchangeTransfer').is_visible())
  page.locator('[data-setting-pane=data] [data-audit-back=settings]').click()
  check('settings return restores selected category',page.locator('[data-final=setting-tab][data-value=data]').evaluate('e=>e===document.activeElement'))
  page.locator('[data-final=setting-tab][data-value=study]').click()
  check('settings unsaved fields retained',page.locator('#goal').input_value()=='145')
  check('settings no implicit save',page.evaluate('db.settings.goal===180'))
  page.evaluate("go('home')");page.locator('#rewardHome [data-nav=stats]').click()
  check('home journey one click',page.locator('#rewardProgress').is_visible())
  page.evaluate("go('more')");page.locator('#finalToolSearch').fill('revisoes');page.locator('[data-final-tool]:visible').click()
  check('more search direct navigation',page.evaluate("page==='reviews'"))
  page.evaluate("FocoFinal.reset();RFC.resetView();go('home')")
  for w,h in [(320,640),(390,844),(820,1180),(1024,768),(1440,900)]:
   page.set_viewport_size({'width':w,'height':h})
   for name in pages:
    page.evaluate('(n)=>go(n)',name)
    check(f'{w} {name} no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    check(f'{w} {name} visible heading',page.locator('#content h1').first.is_visible())
    measure.append({'width':w,'page':name,**page.evaluate("""()=>{let a=[];for(let i=0;i<5;i++){let t=performance.now();render();document.body.offsetHeight;a.push(performance.now()-t)}a.sort((a,b)=>a-b);return {medianRenderMs:a[2],nodes:document.getElementById('content').querySelectorAll('*').length,height:document.documentElement.scrollHeight}}""")})
    if w in [390,820,1440]:
     page.evaluate('document.fonts.ready');page.screenshot(path=str(out/f'{name}_{w}.png'),full_page=True)

  # Cross-screen visual geometry: retain the previous tests and add spacing checks.
  for fixture in ['empty','populated']:
   page.evaluate("db=fresh();save()")
   if fixture=='populated': page.evaluate("demo()")
   page.evaluate("db.rewards23={enabled:true,feedback:false,visual:true,home:true};db.settings.goal=180;save()")
   for w,h in [(320,640),(390,844),(820,1180),(1024,768),(1440,900)]:
    page.set_viewport_size({'width':w,'height':h})
    for name in pages:
     page.evaluate('(n)=>go(n)',name)
     check(f'geometry {fixture} {w} {name} no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
     bad=page.evaluate("""()=>[...document.querySelectorAll('#content button,#content summary')].filter(e=>{let r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility==='visible'&&r.height<43.9}).map(e=>({text:e.textContent.trim().slice(0,60),height:e.getBoundingClientRect().height}))""")
     check(f'geometry {fixture} {w} {name} 44px control heights {bad}',not bad)
     if w in [390,820,1440]:
      page.evaluate('document.fonts.ready')
      page.screenshot(path=str(out/f'geometry_{fixture}_{name}_{w}.png'),full_page=True)
    page.evaluate("go('home')")
    check(f'geometry {fixture} {w} rhythm gap',page.locator('.home-energy-grid').evaluate("e=>parseFloat(getComputedStyle(e).gap)>=8"))
    check(f'geometry {fixture} {w} adaptive inset',page.locator('#adaptivePanel').evaluate("e=>parseFloat(getComputedStyle(e).paddingTop)>=12"))
    ritual=page.locator('.home-approved-ritual')
    if not ritual.evaluate('e=>e.open'): ritual.locator('summary').click()
    check(f'geometry {fixture} {w} ritual breathing room',ritual.locator(':scope>.row').evaluate("e=>parseFloat(getComputedStyle(e).paddingTop)>=12&&parseFloat(getComputedStyle(e).paddingBottom)>=12"))
    page.evaluate("go('focus')")
    interrupt=page.locator('[data-rfc-fold=focus-interrupt]')
    if not interrupt.evaluate('e=>e.open'): interrupt.locator('summary').click()
    check(f'geometry {fixture} {w} interruption inset',interrupt.evaluate("e=>parseFloat(getComputedStyle(e).paddingLeft)>=12&&parseFloat(getComputedStyle(e).paddingRight)>=12"))
    check(f'geometry {fixture} {w} interruption controls separated',interrupt.locator('.adhd-quickform').evaluate("e=>parseFloat(getComputedStyle(e).gap)>=8"))
    if w in [390,820,1440]:
     page.screenshot(path=str(out/f'geometry_{fixture}_focus_open_{w}.png'),full_page=True)
  page.evaluate("db=fresh();demo();db.rewards23={enabled:true,feedback:false,visual:true,home:true};db.settings.goal=180;save();go('home')")
  page.set_viewport_size({'width':390,'height':844});page.evaluate("db.ui={simple:true,pins:['calendar','routine'],quiet:false,large:true,contrast:true};go('courses')")
  check('large contrast courses no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
  check('contrast fallback preserved',page.evaluate("getComputedStyle(document.querySelector('.topbar')).backdropFilter==='none'"))
  c.set_offline(True);page.reload(wait_until='domcontentloaded');page.evaluate("go('home')")
  check('offline editorial metric',page.locator('.audit-time-value').is_visible())
  check('offline data intact',page.evaluate('db.settings.goal===180&&db.courses.length>0'))
  # Validate the residual touch target, including the original 820px finding.
  page.evaluate("go('routine')")
  page.locator('.rfc-energy [data-energy=normal]').click()
  clear=page.locator('.rfc-energy button[data-energy=none]')
  for w,h in [(320,640),(390,844),(820,1180),(1024,768),(1440,900)]:
   page.set_viewport_size({'width':w,'height':h})
   check(f'clear energy {w}px touch target',clear.evaluate('e=>{const r=e.getBoundingClientRect();return r.height>=44&&r.width>=44}'))
   if w==820:
    page.screenshot(path=str(out/'routine_clear_820.png'),full_page=True)
  page.set_viewport_size({'width':820,'height':1180})
  before=page.evaluate('JSON.stringify([db.tasks,db.sessions,db.settings.goal])')
  clear.focus();page.keyboard.press('Enter')
  check('clear energy keyboard action',page.evaluate('routineDay().energy===null') and clear.count()==0)
  check('clear energy preserves tasks sessions and goal',page.evaluate('JSON.stringify([db.tasks,db.sessions,db.settings.goal])')==before)
  page.reload(wait_until='domcontentloaded');page.evaluate("go('routine')")
  check('cleared energy persists offline',page.evaluate('routineDay().energy===null') and page.locator('.rfc-energy button[data-energy=none]').count()==0)
  check('no runtime errors',not errors)
  (out/'metrics.json').write_text(json.dumps(measure,indent=2))
  c.close();b.close()
finally:srv.shutdown()
print(f'V2.7.3 consolidation: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
