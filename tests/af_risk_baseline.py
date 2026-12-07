"""Characterize AF02/03 against the unmodified published commit in Chromium.
Intentional delayed storage events reproduce the stale-view condition; no real account."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import os,json
ROOT=Path(os.environ['AF_BASELINE']);OUT=Path(__file__).resolve().parents[1]/'af-captures';OUT.mkdir(exist_ok=True)
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)));Thread(target=srv.serve_forever,daemon=True).start()
results={}
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox']);ctx=b.new_context()
  ctx.add_init_script("window.afHoldStorage=false;window.addEventListener('storage',e=>{if(window.afHoldStorage)e.stopImmediatePropagation()},true)")
  a=ctx.new_page();a.goto(f'http://127.0.0.1:{srv.server_port}/');a.wait_for_function('!!navigator.serviceWorker.controller')
  a.evaluate("db=fresh();save();go('focus')")
  results['clock']=a.evaluate("""()=>{const old=Date.now;let wall=old();Date.now=()=>wall;try{mode='free';startTimer();wall+=60000;const normal=currentElapsed();wall+=3600000;const forward=currentElapsed();wall-=3661000;const backward=currentElapsed();return {normal,forward,backward}}finally{Date.now=old;db=fresh();save();render()}}""")
  assert results['clock']=={'normal':60,'forward':3660,'backward':0},results
  other=ctx.new_page();other.goto(f'http://127.0.0.1:{srv.server_port}/');other.wait_for_function('!!navigator.serviceWorker.controller')
  a.evaluate('afHoldStorage=true');other.evaluate('afHoldStorage=true')
  a.evaluate("go('focus');mode='free';startTimer()")
  other.evaluate("go('focus');mode='free';startTimer()")
  results['delayed_storage']={'first':a.evaluate('db.timer.id'),'second':other.evaluate('db.timer.id'),'stored':a.evaluate('JSON.parse(localStorage.getItem(KEY)).timer.id')}
  assert results['delayed_storage']['first']!=results['delayed_storage']['second'] and results['delayed_storage']['stored']==results['delayed_storage']['second'],results
  a.evaluate('db.timer.started=Date.now()-3000;finishTimer()');other.evaluate('db.timer.started=Date.now()-3000;finishTimer()')
  results['stored_sessions']=a.evaluate('JSON.parse(localStorage.getItem(KEY)).sessions.map(x=>x.id)')
  assert len(results['stored_sessions'])==1,results
  ctx.close();b.close()
finally:
 (OUT/'baseline_risks.json').write_text(json.dumps(results,ensure_ascii=False,indent=2));srv.shutdown()
print('AF02/AF03 baseline characterization: '+json.dumps(results))
