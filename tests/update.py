from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import os, tempfile, shutil
import re, json
ROOT=Path(__file__).resolve().parents[1]
VERSION=re.search(r"const CACHE=PREFIX\+'([^']+)'",(ROOT/'sw.js').read_text()).group(1)
CACHE='foco-tdah-shell-'+VERSION
# SimpleHTTPRequestHandler uses second-resolution Last-Modified. During the
# simulated deployment, sw.js can change twice in the same second. Serve
# the worker unconditionally so a stale 304 cannot hide the new bytes.
class UpdateHandler(SimpleHTTPRequestHandler):
    def send_head(self):
        if self.path.split('?',1)[0].endswith('/sw.js'):
            for key in ('If-Modified-Since','If-None-Match'):
                if key in self.headers:
                    del self.headers[key]
        return super().send_head()
    def end_headers(self):
        if self.path.split('?',1)[0].endswith('/sw.js'):
            self.send_header('Cache-Control','no-store')
        super().end_headers()
checks=[]
def check(name,ok):
    assert ok,name
    checks.append(name)
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)/'FocoTDAH';root.mkdir()
    for name in ['index.html','vida.html','sw.js','manifest.webmanifest']:shutil.copy(ROOT/name,root/name)
    shutil.copytree(ROOT/'assets',root/'assets')
    srv=ThreadingHTTPServer(('127.0.0.1',0),partial(UpdateHandler,directory=tmp))
    Thread(target=srv.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
        ctx=browser.new_context(viewport={'width':1280,'height':800})
        # This regression suite exercises the legacy shell; Animum has its own
        # PWA update-flow coverage in tests/animum.py.
        ctx.add_init_script("localStorage.setItem('foco.interface','classica')")
        page=ctx.new_page();errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        url=f'http://127.0.0.1:{srv.server_port}/FocoTDAH/'
        page.goto(url);page.wait_for_function('!!navigator.serviceWorker.controller')
        check('desktop update visible',page.locator('.app-update').is_visible())
        check('version shown','V15.1' in page.locator('.app-update').inner_text())
        page.locator('.app-update').click()
        page.wait_for_function("!document.querySelector('.app-update').disabled")
        check('no update no reload',page.locator('#toast').is_visible())
        ctx.set_offline(True);page.locator('.app-update').click()
        check('offline status','Sem conexão' in page.locator('#toast').inner_text())
        ctx.set_offline(False)
        page.evaluate("db.settings.goal=151;save();go('focus');duration=5;startTimer()")
        page.evaluate("minimal=false;render()")
        # Publish a test-only successor with a distinct cache version.
        sw=root/'sw.js';NEXT=VERSION+'-test-next';sw.write_text(sw.read_text().replace("'"+VERSION+"'","'"+NEXT+"'"))
        page.locator('.app-update').click()
        page.wait_for_function("document.querySelector('.app-update').dataset.ready==='true'",timeout=35000)
        page.wait_for_function("!document.querySelector('.app-update').disabled")
        check('update waits for active timer',page.evaluate('!!db.timer') and 'sessão' in page.locator('#toast').inner_text())
        page.evaluate("toggleTimer()")
        page.locator('.app-update').click()
        page.wait_for_function("!document.querySelector('.app-update').disabled")
        check('paused timer protected',page.evaluate('db.timer && !db.timer.running'))
        page.evaluate("db.timer=null;save();go('home')")
        second=ctx.new_page();second.goto(url)
        second.wait_for_function("typeof db!=='undefined'");second.evaluate("const t=document.createElement('textarea');document.body.append(t);t.focus()")
        page.once('dialog',lambda d:d.accept())
        page.locator('.app-update').click()
        page.wait_for_function("!document.querySelector('.app-update').disabled")
        check('other window protected','outras janelas' in page.locator('#toast').inner_text())
        second.evaluate("document.activeElement.blur()")
        page.once('dialog',lambda d:d.dismiss())
        page.locator('.app-update').click()
        page.wait_for_function("!document.querySelector('.app-update').disabled")
        check('cancel leaves update waiting',page.evaluate("navigator.serviceWorker.getRegistration().then(r=>!!r.waiting)"))
        # dados vindos da nuvem: mesmos valores, campos em outra ordem; ao reabrir, isso não pode travar a atualização
        page.evaluate("(()=>{const v=o=>Array.isArray(o)?o.map(v):o&&typeof o==='object'?Object.fromEntries(Object.keys(o).sort().map(k=>[k,v(o[k])])):o;localStorage.setItem(KEY,JSON.stringify(v(db)))})()")
        page.reload();page.wait_for_function("typeof db!=='undefined'&&navigator.serviceWorker.controller")
        check('cloud field order differs',page.evaluate("localStorage.getItem(KEY)!==JSON.stringify(db)"))
        # mudança só na memória é gravada antes da troca
        page.evaluate("db.settings.minimum=20");page.wait_for_function("document.querySelector('.app-update').dataset.ready==='true'")
        second.evaluate("window.marca=1")
        page.once('dialog',lambda d:d.accept())
        page.locator('.app-update').click()
        page.wait_for_function("caches.keys().then(k=>k.includes("+json.dumps('foco-tdah-shell-'+NEXT)+")&&!k.includes("+json.dumps(CACHE)+"))",timeout=35000)
        page.wait_for_function("typeof db!=='undefined' && db.settings.goal===151 && !document.body.inert")
        check('explicit activation preserves records',page.evaluate("db.settings.goal===151 && !db.timer"))
        check('unsaved change is kept',page.evaluate("db.settings.minimum===20"))
        second.wait_for_function("!window.marca&&typeof db!=='undefined'&&db.settings.minimum===20");check('other window follows',True);second.close()
        page.set_viewport_size({'width':390,'height':844})
        check('mobile update visible',page.locator('.app-update-mobile').is_visible())
        check('mobile no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        check('no runtime errors',not errors)
        ctx.close();browser.close()
    finally:srv.shutdown()
print(f'V7.3 update: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
