"""AF candidate checks on actual Chromium, synthetic data only."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import os,json,csv
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'af-captures';OUT.mkdir(exist_ok=True)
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
  result=page.evaluate("""()=>{const old=Date.now;let wall=old(),mono=0;Date.now=()=>wall;Object.defineProperty(performance,'now',{configurable:true,value:()=>mono});try{db=fresh();mode='free';startTimer();for(let i=0;i<10;i++){wall+=900;mono+=900;toggleTimer();wall+=100;mono+=100;if(i<9)toggleTimer()}const accum=db.timer.accum;finishTimer();return {accum,n:db.sessions[0]?.seconds,valid:validateBackup(db),parts:db.sessions[0]?.daySeconds}}finally{Date.now=old;delete performance.now}}""")
  check('AF01 ten fractional intervals accumulate',result['accum']==9 and result['n']==9 and result['valid'] and sum(x[1] for x in result['parts'])==9)
  check('AF01 fractional midnight conserved',page.evaluate("""()=>{const t={date:'2026-12-05',accum:0,started:new Date(2026,11,5,23,59,59,500).getTime()};const a=wholeDayEntries(t,2);return a.length===1&&a[0][0]==='2026-12-06'&&a[0][1]===2}"""))
  check('AF05 nine seconds visible',page.evaluate("fmtStudyTime(9)==='9 s'"))
  check('AF05 seconds retained beyond one minute',page.evaluate("fmtStudyTime(90)==='0h 01min 30s'&&fmtStudyTime(3661)==='1h 01min 01s'&&fmtStudyTime(60)==='0h 01min'"))
  page.evaluate("db=fresh();save();go('home')")
  page.locator('[data-daily=custom]').click();page.locator('#dailyCustomMinutes').fill('17');page.locator('#modalForm button[type=submit]').click()
  page.evaluate("go('settings')");page.locator('[data-final=setting-tab][data-value=rhythm]').click()
  page.locator('#dailyForm [name=reward]').check();page.locator('#dailyForm button[type=submit]').click()
  check('AF09 unrelated preference preserves custom',page.evaluate("FocoDailySession.minutes()===17&&db.daily21.reward"))
  page.evaluate("go('focus')")
  check('AF10 shared initial preference',page.locator('#customDuration').input_value()=='17')
  page.evaluate("go('settings')");page.locator('[data-final=setting-tab][data-value=rhythm]').click();page.locator('[data-daily=resetDuration]').click()
  check('AF09 explicit reset only',page.evaluate("FocoDailySession.minutes()===5&&db.daily21.customMinutes===undefined&&db.daily21.reward"))
  page.evaluate("""db=fresh();db.sessions=[{id:'boundary',date:plusDays(today(),-28),created:Date.now(),seconds:120,course:'',topic:'',label:'Virada',manual:false,daySeconds:[[plusDays(today(),-28),60],[plusDays(today(),-27),60]]}];db.routine.ratings=[{session:'boundary',date:plusDays(today(),-28),energy:'normal',hour:9,quality:4}];save()""")
  check('AF04 includes session overlapping 28 days',page.evaluate("FocoAdaptive.durationAdvice('normal').count===1"))
  page.evaluate("""db=fresh();db.sessions=[{id:'editme',date:plusDays(today(),-7),created:Date.now(),seconds:120,course:'',topic:'',label:'Virada',manual:false,daySeconds:[[plusDays(today(),-7),60],[plusDays(today(),-6),60]]}];save();go('stats')""")
  page.locator('[data-final=stats-tab][data-value=history]').click()
  check('AF07 partial label',page.locator('.af-partial').inner_text()=='Parcela no período')
  page.locator('[data-act=editSession]').click();page.locator('#f-part0').fill('30');page.locator('#f-part1').fill('90');page.locator('#f-label').fill('Corrigida');page.locator('#modalForm button[type=submit]').click()
  check('AF06 stable id and day allocations',page.evaluate("db.sessions.length===1&&db.sessions[0].id==='editme'&&db.sessions[0].label==='Corrigida'&&db.sessions[0].seconds===120&&db.sessions[0].daySeconds[0][1]===30&&db.sessions[0].daySeconds[1][1]===90&&validateBackup(db)"))
  check('AF06 original preserved',page.evaluate("Object.keys(localStorage).filter(k=>k.startsWith('meus-mapas-foco.history.recovery.')).some(k=>JSON.parse(localStorage.getItem(k)).sessions.some(s=>s.id==='editme'&&s.label==='Virada'&&s.daySeconds[0][1]===60))"))
  with page.expect_download() as dl:
   page.locator('[data-act=exportCSVFiltered]').click()
  rows=list(csv.DictReader(dl.value.path().read_text(encoding='utf-8-sig').splitlines(),delimiter=';'))
  check('AF08 filtered CSV one allocation',len(rows)==1 and rows[0]['Segundos líquidos']=='90')
  with page.expect_download() as dl:
   page.locator('[data-act=exportCSV]').click()
  rows=list(csv.DictReader(dl.value.path().read_text(encoding='utf-8-sig').splitlines(),delimiter=';'))
  check('AF08 full export retained',len(rows)==2 and sum(int(x['Segundos líquidos']) for x in rows)==120)
  check('AF05 exact duration in history',page.locator('[data-act=editSession]').locator('..').inner_text().find('30s')>=0)
  page.screenshot(path=str(OUT/'history.png'),full_page=True)
  messages=[]
  page.once('dialog',lambda x:(messages.append(x.message),x.dismiss()))
  page.locator('[data-act=deleteSession]').click()
  check('AF07 full deletion explained and cancelled','INTEGRAL' in messages[0] and page.evaluate('db.sessions.length===1'))
  page.evaluate("localStorage.setItem('meus-mapas-foco.cloud.recovery.af-fixture',JSON.stringify(db));go('settings')")
  page.locator('[data-final=setting-tab][data-value=data]').click();page.locator('#afRecovery summary').click()
  check('AF26 cloud and history recovery visible',page.locator('#afRecovery [data-af-export]').count()>=2)
  with page.expect_download() as dl:
   page.locator('[data-af-export="meus-mapas-foco.cloud.recovery.af-fixture"]').click()
  check('AF26 export valid exact copy',json.loads(dl.value.path().read_text())['sessions'][0]['id']=='editme')
  page.screenshot(path=str(OUT/'recovery.png'),full_page=True)
  for w in [320,390,820,1024,1440]:
   page.set_viewport_size({'width':w,'height':900});page.evaluate("go('calendar')")
   check(f'AF17 Agenda {w} no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
   if w<=390:check(f'AF17 Agenda {w} action separate',page.evaluate("document.querySelector('.pageheading button').getBoundingClientRect().top>=document.querySelector('.pageheading h1').getBoundingClientRect().bottom"))
   page.screenshot(path=str(OUT/f'agenda_{w}.png'),full_page=True)
  result=page.evaluate("""()=>{const old=Date.now;let wall=old(),mono=0;Date.now=()=>wall;Object.defineProperty(performance,'now',{configurable:true,value:()=>mono});try{db=fresh();save();go('focus');mode='free';startTimer();wall+=60000;mono+=60000;const normal=currentElapsed();wall+=3600000;const forward=currentElapsed();wall-=3661000;const backward=currentElapsed();const review=afClockReview();finishTimer();return {normal,forward,backward,review,saved:db.sessions[0]?.seconds,flag:db.sessions[0]?.clockReview}}finally{Date.now=old;delete performance.now}}""")
  check('AF02 monotonic across clock changes',result=={'normal':60,'forward':60,'backward':60,'review':True,'saved':60,'flag':True})
  result=page.evaluate("""()=>{const old=Date.now;let wall=old(),mono=0;Date.now=()=>wall;Object.defineProperty(performance,'now',{configurable:true,value:()=>mono});try{db=fresh();save();go('focus');mode='free';startTimer();wall+=30000;mono+=30000;wall+=3600000;toggleTimer();const persisted=JSON.parse(localStorage.getItem(KEY)).timer.clockReview===true;toggleTimer();wall+=30000;mono+=30000;finishTimer();return {persisted,seconds:db.sessions[0]?.seconds,review:db.sessions[0]?.clockReview}}finally{Date.now=old;delete performance.now}}""")
  check('AF02 clock review survives pause and resume',result=={'persisted':True,'seconds':60,'review':True})
  page.evaluate("go('stats')")
  page.locator('[data-final=stats-tab][data-value=history]').click()
  page.locator('[data-act=editSession]').click();page.locator('#f-part0').fill('61');page.locator('#modalForm button[type=submit]').click()
  check('AF02 explicit history correction clears review',page.evaluate("db.sessions[0].clockReview===false&&db.sessions[0].seconds===61&&validateBackup(db)"))
  page.evaluate("db=fresh();save();go('focus');mode='free';window.addEventListener('storage',e=>e.stopImmediatePropagation(),true)")
  other=ctx.new_page();other.add_init_script("window.addEventListener('storage',e=>e.stopImmediatePropagation(),true)");other.goto(f'http://127.0.0.1:{srv.server_port}/');other.wait_for_function('!!navigator.serviceWorker.controller')
  page.evaluate('startTimer()');sid=page.evaluate('db.timer.id')
  other.evaluate("go('focus');mode='free';startTimer()")
  check('AF03 stale start cannot replace first timer',other.evaluate('db.timer.id')==sid and page.evaluate('JSON.parse(localStorage.getItem(KEY)).timer.id')==sid)
  page.evaluate('db.timer.started=Date.now()-3000;finishTimer()')
  other.evaluate('finishTimer()')
  check('AF03 stale finish cannot duplicate or erase record',page.evaluate('db.sessions.length===1&&db.sessions[0].id')==sid and other.evaluate('db.sessions.length===1&&db.sessions[0].id')==sid)
  # Both real tabs schedule native clicks on the same absolute deadline.
  page.evaluate("db=fresh();save();go('focus');mode='free'")
  other.reload();other.evaluate("go('focus');mode='free'")
  when=page.evaluate("Date.now()+800")
  for tab in [page,other]:
   tab.evaluate("""when=>{const button=document.querySelector('[data-act=toggleTimer]');setTimeout(()=>{button.click();window.afClickDone=true},Math.max(0,when-Date.now()))}""",when)
  for tab in [page,other]:tab.wait_for_function('window.afClickDone===true')
  check('AF03 concurrent UI starts share one running identity',page.evaluate('db.timer?.id')==other.evaluate('db.timer?.id')==page.evaluate('JSON.parse(localStorage.getItem(KEY)).timer?.id') and page.evaluate('!!db.timer?.running') and other.evaluate('!!db.timer?.running'))
  page.wait_for_timeout(1300)
  when=page.evaluate("Date.now()+800")
  for tab in [page,other]:
   tab.evaluate("""when=>{window.afClickDone=false;const button=document.querySelector('[data-act=finishTimer]');setTimeout(()=>{button.click();window.afClickDone=true},Math.max(0,when-Date.now()))}""",when)
  for tab in [page,other]:tab.wait_for_function('window.afClickDone===true')
  check('AF03 concurrent UI finishes save exactly once',page.evaluate('JSON.parse(localStorage.getItem(KEY)).sessions.length===1') and page.evaluate('db.sessions.length===1&&!db.timer') and other.evaluate('db.sessions.length===1&&!db.timer'))
  other.evaluate("db.notes.push({id:'other-note',text:'Registro da outra aba',date:today()})")
  page.evaluate("db.notes.push({id:'first-note',text:'Primeiro registro',date:today()});save()")
  other.evaluate("save()")
  check('AF03 stale generic write preserves recovery',page.evaluate("JSON.parse(localStorage.getItem(KEY)).notes.some(n=>n.id==='first-note')&&Object.keys(localStorage).filter(k=>k.startsWith('meus-mapas-foco.history.recovery.')).some(k=>JSON.parse(localStorage.getItem(k)).notes.some(n=>n.id==='other-note'))"))
  other.close()
  page.evaluate("""db=fresh();db.sessions=Array.from({length:20000},(_,i)=>({id:String(i),date:plusDays(today(),-(i%84)),created:Date.now(),seconds:60,course:'',topic:'',label:'Synthetic',manual:false}))""")
  check('AF29 one-pass daily totals equal original for 84 dates',page.evaluate("""()=>{const map=dayTotalsFor();return Array.from({length:84},(_,i)=>plusDays(today(),-i)).every(d=>(map.get(d)||0)===totalDay(d))}"""))
  page.evaluate("db=fresh()")
  check('AF30 no JS errors',not errors)
  ctx.close();b.close()
finally:
 (OUT/'checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2));srv.shutdown()
print(f'AF priority: {len(checks)}/{len(checks)} checks passed')
