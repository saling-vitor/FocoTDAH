"""Opt-in, lifecycle, offline fallback and responsive embedding; Spotify network is mocked."""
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
def check(name,ok):
    assert ok,name
    checks.append(name)
try:
 with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    ctx=browser.new_context(viewport={'width':390,'height':844})
    requests=[]
    def mock(route):
        requests.append(route.request.url)
        route.fulfill(status=200,content_type='text/html',body='<html><body>Mock external Spotify player</body></html>')
    ctx.route('https://open.spotify.com/**',mock)
    page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(f'http://127.0.0.1:{srv.server_port}/')
    page.wait_for_function('!!navigator.serviceWorker.controller')
    check('hidden outside focus',not page.locator('#spotifyPanel').is_visible())
    page.evaluate("go('focus')")
    check('visible in focus',page.locator('#spotifyPanel').is_visible())
    check('collapsed default',not page.locator('#spotifyDetails').evaluate('e=>e.open'))
    page.locator('#spotifyDetails summary').click()
    check('no external request before consent',not requests and page.locator('#spotifyHost iframe').count()==0)
    page.locator('#spotifyLoad').click()
    page.wait_for_function("document.querySelector('#spotifyHost iframe')?.src.includes('1hCny8jEmgP1ilo4yfHSOo')")
    page.frame_locator('#spotifyHost iframe').get_by_text('Mock external Spotify player').wait_for()
    check('correct playlist requested',len(requests)==1 and '/embed/playlist/1hCny8jEmgP1ilo4yfHSOo?theme=0' in requests[0])
    check('accessible iframe',page.locator('#spotifyHost iframe').get_attribute('title') is not None)
    page.evaluate("window.testSpotifyFrame=document.querySelector('#spotifyHost iframe');render()")
    check('stable on rerender',page.evaluate("window.testSpotifyFrame===document.querySelector('#spotifyHost iframe')") and len(requests)==1)
    check('fits narrow viewport',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    page.locator('#spotifyUnload').click()
    check('explicit close',page.locator('#spotifyHost iframe').count()==0)
    page.evaluate("FocoEnvironment.play()")
    page.wait_for_function('FocoEnvironment.info().playing')
    page.locator('#spotifyLoad').click()
    check('local sound stopped by Spotify',page.evaluate('!FocoEnvironment.info().playing'))
    page.evaluate('FocoEnvironment.play()')
    page.wait_for_function('FocoEnvironment.info().playing')
    check('Spotify closed by local sound',page.locator('#spotifyHost iframe').count()==0)
    page.evaluate("FocoEnvironment.stop();duration=5;mode='countdown';startTimer()")
    page.locator('#spotifyLoad').click()
    page.locator('[data-act=toggleTimer]').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})")
    check('pause closes player',page.locator('#spotifyHost iframe').count()==0)
    page.locator('#spotifyLoad').click()
    page.locator('[data-act=finishTimer]').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})")
    check('finish closes player',page.locator('#spotifyHost iframe').count()==0)
    page.locator('#spotifyLoad').click()
    page.evaluate("go('home')")
    check('navigation unloads player',page.locator('#spotifyHost iframe').count()==0 and not page.locator('#spotifyPanel').is_visible())
    ctx.set_offline(True);page.reload(wait_until='domcontentloaded');page.evaluate("go('focus')")
    page.locator('#spotifyDetails summary').click()
    check('offline disables network player',page.locator('#spotifyLoad').is_disabled() and page.locator('#spotifyHost iframe').count()==0)
    page.evaluate('FocoEnvironment.play()')
    page.wait_for_function('FocoEnvironment.info().playing')
    check('offline local audio remains available',True)
    check('no runtime errors',not errors)
    ctx.close();browser.close()
finally:srv.shutdown()
print(f'V2.5.2 Spotify: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
