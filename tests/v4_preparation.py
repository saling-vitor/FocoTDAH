"""V4 native backup, real browser persistence and integrated geometry."""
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
def check(label,ok):
    assert ok,label
    checks.append(label)
try:
 with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    ctx=browser.new_context(viewport={'width':1440,'height':900},timezone_id='America/Sao_Paulo')
    ctx.route('https://**/*',lambda r:r.abort())
    page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(f'http://127.0.0.1:{srv.server_port}/')
    page.wait_for_function('!!navigator.serviceWorker.controller')
    check('no production fixture',page.evaluate("db.courses.length===0&&db.sessions.length===0&&db.tasks.length===0"))
    check('legacy valid',page.evaluate("validateBackup(fresh())"))
    check('native V4 valid',page.evaluate("validateBackup({...fresh(),focoV4:FocoV4State.defaults()})"))
    check('invalid profile rejected',page.evaluate("!validateBackup({...fresh(),focoV4:{...FocoV4State.defaults(),profile:'bad'}})"))
    check('invalid dates rejected',page.evaluate("!validateBackup({...fresh(),focoV4:{...FocoV4State.defaults(),reviews:{x:{topic:'x',result:'hard',interval:1,next:'2026-02-30',date:'2026-02-28'}}}})"))
    page.evaluate("db.focoV4={...FocoV4State.defaults(),profile:'low'};save();go('home')")
    page.reload();check('native persistence after reload',page.evaluate("db.focoV4.profile==='low'&&validateBackup(db)"))
    check('modules available',page.evaluate("typeof FocoPreparation.compute==='function'&&typeof FocoPreparation.diagnose==='function'"))
    for enabled in (False,True):
        page.evaluate("(enabled)=>{db.rewards23={enabled:true,feedback:false,visual:true,home:true};db.atlasV3={...FocoAtlasEngine.defaults(),enabled};go('home')}",enabled)
        check(f'queue precedes preparation Atlas={enabled}',page.evaluate("""()=>{const prep=document.getElementById('integrated-home'),left=document.querySelector('.ed-home-left'),q=left&&[...left.children].find(e=>e.querySelector('h2')?.textContent.trim()==='Fila de estudos');return !!(q&&prep&&(q.compareDocumentPosition(prep)&Node.DOCUMENT_POSITION_FOLLOWING))}"""))
    page.evaluate("db.atlasV3.enabled=false;save();go('home')")
    for width in (320,390,820,1024,1440):
        page.set_viewport_size({'width':width,'height':900})
        for name in ('home','focus','stats','calendar','week','reviews','routine','courses','cycle','errors','settings','more'):
            page.evaluate('(n)=>go(n)',name)
            check(f'{width} {name} no overflow',page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"))
    ctx.set_offline(True);page.reload();check('offline V4 state and engine',page.evaluate("db.focoV4.profile==='low'&&typeof FocoPreparation.compute==='function'"))
    check('new cache includes all five resources',page.evaluate("""async()=>{const names=['assets/css/lab.css','assets/css/refinamento-r2.css','assets/js/preparation-state.js','assets/js/preparation-engine.js','assets/js/preparation-ui.js'];return (await Promise.all(names.map(x=>caches.match(new URL(x,location.href).href)))).every(Boolean)}"""))
    check('no runtime errors',not errors)
    ctx.close();browser.close()
finally:
 srv.shutdown()
print(f'V4 preparation: {len(checks)}/{len(checks)} checks passed')
