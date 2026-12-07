"""FO first candidate: run in actual browser, no real user data."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import os,json
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'fo-captures';OUT.mkdir(exist_ok=True)
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)));Thread(target=srv.serve_forever,daemon=True).start()
checks=[]
def check(n,v):
 assert v,n
 checks.append(n)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
  ctx=b.new_context(viewport={'width':1440,'height':900},timezone_id='America/Sao_Paulo');page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(f'http://127.0.0.1:{srv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller')
  page.locator('[data-daily=custom]').click();page.locator('#dailyCustomMinutes').fill('17');page.locator('#modalForm button[type=submit]').click()
  page.reload();check('FO01 custom persists',page.evaluate('FocoDailySession.minutes()===17') and '17 min' in page.locator('[data-daily=quick]').inner_text())
  page.locator('[data-daily=quick]').click();check('FO08 one click with actual preference',page.evaluate('db.timer.running&&db.timer.target===1020'))
  page.evaluate('db.timer.started=Date.now()-73000;save();tick()')
  page.reload();check('FO04 timer recovery',page.evaluate('db.timer.running&&currentElapsed()>=73'))
  page.evaluate("go('home')")
  check('FO02 live time not counted as history',page.evaluate('totalDay(today())===0&&activeDay(today())>=73') and 'Em andamento' in page.locator('[data-fo-time-detail]').inner_text())
  detail=page.locator('[data-fo-time-detail]');initial=detail.inner_text()
  page.wait_for_function("old=>document.querySelector('[data-fo-time-detail]').textContent!==old",arg=initial)
  check('FO02 live display advances without rerender',detail.inner_text()!=initial)
  page.evaluate("go('focus');toggleTimer()")
  check('FO04 paused recovery',page.evaluate('!db.timer.running&&currentElapsed()>=73'))
  page.reload();check('FO04 pause survives reload',page.evaluate('!db.timer.running&&currentElapsed()>=73'))
  page.evaluate("go('focus')")
  check('FO06 manual blocked during session',page.locator('[data-act=manualLog]').is_disabled())
  check('FO11 one thought form',page.locator('#noteForm').count()==1 and page.locator('#adhdThoughtForm').count()==0)
  page.locator('#noteForm textarea').fill('Guardar para depois');page.locator('#noteForm button').click()
  check('FO11 note saved without changing timer',page.evaluate("db.notes.some(x=>x.text==='Guardar para depois')&&!db.timer.running"))
  page.evaluate("minimal=true;render()");page.locator('[data-rfc-fold=focus-interrupt] summary').click()
  check('FO11 same form in immersive',page.locator('#noteForm').count()==1 and page.locator('#noteForm').is_visible())
  page.evaluate("minimal=false;render();toggleTimer();db.timer.started=Date.now()-12000;finishTimer()")
  check('FO02 finish counts exactly once',page.evaluate('db.sessions.length===1&&totalDay(today())===db.sessions[0].seconds&&!db.timer&&activeDay(today())===0'))
  # Synthetic civil-midnight split with one session ID, pauses and legacy compatibility.
  check('FO03 civil midnight exact allocation',page.evaluate("""()=>{const t={date:'2026-12-05',accum:0,running:true,started:new Date(2026,11,5,23,59,0).getTime()};return JSON.stringify(timerDayEntries(t,120))===JSON.stringify([['2026-12-05',60],['2026-12-06',60]])}"""))
  check('FO03 pause not assigned to next day',page.evaluate("""()=>{const t={date:'2026-12-05',accum:30,daySeconds:[['2026-12-05',30]],running:true,started:new Date(2026,11,6,0,30,0).getTime()};return JSON.stringify(timerDayEntries(t,42))===JSON.stringify([['2026-12-05',30],['2026-12-06',12]])}"""))
  page.evaluate("""db=fresh();db.sessions=[{id:'midnight',date:'2026-12-05',created:Date.now(),seconds:120,course:'',topic:'',label:'Virada',manual:false,daySeconds:[['2026-12-05',60],['2026-12-06',60]]}];save()""")
  check('FO03 total per day and one session',page.evaluate("db.sessions.length===1&&totalDay('2026-12-05')===60&&totalDay('2026-12-06')===60&&sessionsInPeriod('2026-12-06','2026-12-06')[0].seconds===60"))
  check('FO03 backup preserves allocation',page.evaluate('validateBackup(db)&&validateBackup(JSON.parse(JSON.stringify(db)))'))
  check('FO03 invalid sum rejected',page.evaluate("!validateBackup({...db,sessions:[{...db.sessions[0],daySeconds:[['2026-12-05',119]]}]})"))
  check('FO03 legacy backup retained',page.evaluate("validateBackup({...db,sessions:[{...db.sessions[0],daySeconds:undefined}]})"))
  check('FO26 day achievements keep session identity',page.evaluate("FocoRewards.progress().count===1&&FocoRewards.progress().days===2"))
  page.evaluate("db=fresh();save();go('settings')");page.locator('[data-final=setting-tab][data-value=app]').click()
  check('FO07 accurate cloud message',page.locator('#pwaPanel').inner_text().find('Conta e nuvem')>=0)
  page.evaluate("go('home')")
  for w in [320,390,820,1024,1440]:
   page.set_viewport_size({'width':w,'height':900});page.screenshot(path=str(OUT/f'home_{w}.png'),full_page=True)
   check(f'FO shell {w} no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
   if w>950:
    check(f'FO shell {w} width',page.locator('#sidebar').evaluate("e=>e.getBoundingClientRect().width")== (218 if w>1100 else 200))
    check(f'FO shell {w} content clear',page.evaluate("document.querySelector('.main').getBoundingClientRect().left>=document.getElementById('sidebar').getBoundingClientRect().right"))
   else:check(f'FO shell {w} mobile/tablet unchanged',page.locator('#sidebar').is_hidden() and page.locator('#mobileNav').is_visible() and page.locator('.main').evaluate('e=>getComputedStyle(e).marginLeft')=='0px')
   page.evaluate("go('focus')");page.screenshot(path=str(OUT/f'focus_{w}.png'),full_page=True);page.evaluate("go('home')")
  # Same-browser tabs share the stored timer; do not simulate unrelated accounts.
  page.set_viewport_size({'width':1440,'height':900})
  page.evaluate("db=fresh();save();go('home')")
  other=ctx.new_page();other.goto(f'http://127.0.0.1:{srv.server_port}/');other.wait_for_function('!!navigator.serviceWorker.controller')
  page.locator('[data-daily=quick]').click();other.wait_for_function('db.timer?.running===true')
  sid=page.evaluate('db.timer.id')
  check('FO05 second tab sees same timer',other.evaluate('db.timer.id')==sid)
  other.evaluate("go('focus');toggleTimer()");page.wait_for_function('db.timer?.running===false')
  check('FO05 pause propagates across tabs',page.evaluate('db.timer.id')==sid)
  page.evaluate('toggleTimer()');other.wait_for_function('db.timer?.running===true')
  page.wait_for_timeout(1200);page.evaluate('finishTimer()');other.wait_for_function('db.timer===null&&db.sessions.length===1')
  check('FO05 one saved session after tab handoff',other.evaluate('db.sessions[0].id')==sid)
  check('FO29 saved snapshot valid on both tabs',page.evaluate('validateBackup(db)') and other.evaluate('validateBackup(db)'))
  other.close()
  page.evaluate("go('stats')")
  check('FO18 central saved time summary',page.locator('#foStudyTotals').is_visible() and page.locator('#foStudyTotals .fo-study-totals-grid>div').count()==3)
  check('FO28 desktop primary focus navigation',page.locator('#nav [data-nav]').evaluate_all("a=>a.slice(0,3).map(x=>x.dataset.nav).join(',')==='home,focus,stats'"))
  page.screenshot(path=str(OUT/'progress_time.png'),full_page=True)
  page.evaluate("db.rewards23={enabled:true,feedback:false,visual:true,home:true};save();go('stats')")
  page.locator('[data-final=stats-tab][data-value=journey]').click();page.locator('[data-journey-tab=medals]').click()
  page.evaluate("Promise.all([...document.querySelectorAll('.journey-art')].map(x=>x.decode()))")
  check('FO25 art decoded',page.locator('.journey-art').evaluate_all("a=>a.length>0&&a.every(x=>x.complete&&x.naturalWidth===1254)"))
  page.screenshot(path=str(OUT/'medals_decoded.png'),full_page=True)
  check('FO30 no runtime errors',not errors)
  ctx.close();b.close()
finally:
 (OUT/'checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2))
 srv.shutdown()
print(f'FO focus priority: {len(checks)}/{len(checks)} checks passed')
