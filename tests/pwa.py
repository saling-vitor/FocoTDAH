from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
import tempfile, shutil, os, json
from playwright.sync_api import sync_playwright
import re, json
ROOT=Path(__file__).resolve().parents[1]
VERSION=re.search(r"const CACHE=PREFIX\+'([^']+)'",(ROOT/'sw.js').read_text()).group(1)
CACHE='foco-tdah-shell-'+VERSION
with tempfile.TemporaryDirectory() as tmp:
    target=Path(tmp)/'FocoTDAH'
    target.mkdir()
    for name in ['index.html','sw.js','manifest.webmanifest']:
        shutil.copy(ROOT/name,target/name)
    shutil.copytree(ROOT/'assets',target/'assets')
    srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=tmp))
    Thread(target=srv.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{srv.server_port}/FocoTDAH/'
    try:
      with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
        ctx=browser.new_context()
        page=ctx.new_page()
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(url)
        page.evaluate('navigator.serviceWorker.ready')
        page.wait_for_function('!!navigator.serviceWorker.controller')
        manifest=page.request.get(url+'manifest.webmanifest').json()
        assert manifest['scope']=='./' and manifest['display']=='standalone'
        assert manifest['background_color']=='#101110' and manifest['theme_color']=='#101110'
        for icon in manifest['icons']:
            r=page.request.get(url+icon['src'])
            assert r.ok and r.body().startswith(b'\x89PNG')
            size=int(icon['sizes'].split('x')[0])
            assert int.from_bytes(r.body()[16:20],'big')==size
        assert page.evaluate("name=>caches.keys().then(k=>k.includes(name))",CACHE)
        assert page.evaluate("caches.match(new URL('assets/css/design-system/mineral.css',location.href).href).then(Boolean)")
        page.evaluate("db.settings.goal=137;save();go('settings')")
        page.locator('[data-final=setting-tab][data-value=app]').click()
        page.wait_for_function("document.querySelector('#pwaCopies').options.length>=3")
        assert page.evaluate("JSON.parse(localStorage.getItem(KEY)).settings.goal===137")
        page.reload()
        page.wait_for_function("db.settings.goal===137")
        ctx.set_offline(True)
        page.reload(wait_until='domcontentloaded')
        page.wait_for_function("typeof go==='function' && db.settings.goal===137")
        assert page.evaluate("getComputedStyle(document.documentElement).backgroundColor==='rgb(16, 17, 16)' && !!document.querySelector('link[href*=\"mineral.css\"]')?.sheet")
        page.evaluate("go('settings')")
        page.locator('[data-final=setting-tab][data-value=app]').click()
        page.wait_for_function("document.querySelector('#pwaCopies').options.length>=3")
        page.evaluate("go('home')")
        page.locator('.ui-summary [data-daily=quick]').click()
        page.wait_for_timeout(1200)
        assert page.evaluate('db.timer.running && currentElapsed()>=1')
        page.locator('[data-act=toggleTimer]').click()
        page.wait_for_function('db.timer && !db.timer.running')
        assert page.evaluate('!db.timer.running')
        page.reload()
        assert page.evaluate('db.timer && !db.timer.running')
        page.evaluate("go('focus')")
        page.locator('[data-act=toggleTimer]').click()
        page.wait_for_function('db.timer && db.timer.running')
        page.locator('[data-act=finishTimer]').click()
        page.wait_for_function('db.timer===null && db.sessions.length===1')
        assert page.evaluate('db.sessions.length===1')
        page.evaluate("go('settings')")
        page.locator('[data-final=setting-tab][data-value=app]').click()
        page.wait_for_function("document.querySelector('#pwaCopies').options.length>=3")
        assert page.locator('#pwaPanel').is_visible()
        # Restore the day's first snapshot, after recording a new session.
        first=page.locator('#pwaCopies option').evaluate_all("opts=>opts.find(o=>o.value.endsWith(':inicio')).value")
        page.locator('#pwaCopies').select_option(first)
        page.once('dialog',lambda d:d.accept())
        page.locator('[data-pwa=restore]').click()
        page.wait_for_function('db.settings.goal===137 && db.sessions.length===0')
        page.evaluate("go('settings')")
        page.locator('[data-final=setting-tab][data-value=app]').click()
        page.wait_for_function("document.querySelector('#pwaCopies').options.length>=3")
        page.once('dialog',lambda d:d.accept())
        page.locator('[data-pwa=erase]').click()
        page.wait_for_function("document.querySelector('#pwaCopies').options.length===1")
        assert page.evaluate('db.settings.goal===137')
        assert not errors, errors
        ctx.set_offline(False)
        ctx.close()
        browser.close()
        print('PWA native storage, icons, service worker, offline reload, backup list, restore, erase and timer: OK')
    finally:
      srv.shutdown()
