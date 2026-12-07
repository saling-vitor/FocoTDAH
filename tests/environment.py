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
    page.goto(f'http://127.0.0.1:{srv.server_port}/')
    page.wait_for_function('!!navigator.serviceWorker.controller')
    check('old backups',page.evaluate('validateBackup(fresh())'))
    check('reject invalid environment',page.evaluate("!validateBackup({...fresh(),env22:{sound:'invalid'}})"))
    page.evaluate("go('focus')")
    page.locator('#envPanel summary').click()
    check('silent by default',page.evaluate('!FocoEnvironment.info().playing'))
    for sound in ['brown','pink','white','rain']:
        page.locator('#envSoundType').select_option(sound)
        page.locator('#dailySound').click()
        page.wait_for_function("FocoEnvironment.info().playing")
        check('play '+sound,page.evaluate("FocoEnvironment.info().type")==sound)
        check('finite bounded '+sound,page.evaluate("(s)=>{let a=FocoEnvironment.samples(s,1000);return a.length===12000&&a.every(x=>Number.isFinite(x)&&Math.abs(x)<=.851)&&a.some(x=>Math.abs(x)>.001)}",sound))
        page.locator('#dailySound').click()
        check('stop '+sound,page.evaluate('!FocoEnvironment.info().playing'))
    page.locator('#dailyVolume').fill('22')
    page.locator('#dailyVolume').dispatch_event('change')
    check('volume persisted',page.evaluate('db.env22.volume===22'))
    page.locator('#envVisual').select_option('bar')
    check('bar without numbers',page.locator('#envMeter').is_visible() and page.locator('#clock').inner_text()=='Pronto')
    page.evaluate("duration=5;mode='countdown';startTimer();db.timer.started=Date.now()-100000;tick()")
    check('decreasing visual bar',page.evaluate("parseFloat(document.getElementById('envFill').style.width)<70"))
    check('no time digits in title',not any(c.isdigit() for c in page.title()))
    page.locator('#envVisual').select_option('ring')
    check('ring mode',page.locator('.env-disc').is_visible())
    page.locator('#envVisual').select_option('none')
    check('hidden mode',not page.locator('#envMeter').is_visible())
    page.locator('#envCalm').check()
    check('calm mode',page.locator('body.env-calm').count()==1)
    page.locator('#envGuard').check()
    page.once('dialog',lambda d:d.dismiss())
    page.locator('#mobileNav [data-nav=home]').click()
    check('navigation guard',page.evaluate("page==='focus' && db.timer.running"))
    page.once('dialog',lambda d:d.accept())
    page.locator('#mobileNav [data-nav=home]').click()
    check('guard allows explicit departure',page.evaluate("page==='home' && db.timer.running"))
    page.evaluate("go('focus');toggleTimer()")
    page.reload()
    check('timer and preferences persist',page.evaluate("db.timer && !db.timer.running && db.env22.sound==='rain' && db.env22.visual==='none' && db.env22.volume===22"))
    ctx.set_offline(True);page.reload(wait_until='domcontentloaded')
    page.evaluate("go('focus')")
    page.locator('#envPanel summary').click()
    page.locator('#dailySound').click()
    page.wait_for_function("FocoEnvironment.info().playing")
    check('offline audio',page.evaluate('FocoEnvironment.info().type==="rain"'))
    page.locator('[data-act=finishTimer]').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})")
    check('audio stops on finish',page.evaluate('!FocoEnvironment.info().playing && db.timer===null'))
    check('mobile no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    check('official icon geometry',page.evaluate("icons.headphones.includes('M3 14h3')"))
    check('no JS errors',not errors)
    ctx.close();browser.close()
finally:
 srv.shutdown()
print(f'V2.2 environment: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
