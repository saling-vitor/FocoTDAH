"""Mineral: real UI color tokens, 12 destinations, six settings and ten Atlas areas.
No application data is used; isolated synthetic fixtures only."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
from progress_navigation import progress_click
import os,json
ROOT=Path(__file__).resolve().parents[1]
PAGES={"home":"rgb(176, 155, 117)","focus":"rgb(176, 155, 117)","stats":"rgb(140, 156, 133)","calendar":"rgb(130, 157, 168)","reviews":"rgb(130, 157, 168)","routine":"rgb(140, 156, 133)","more":"rgb(185, 178, 165)","week":"rgb(130, 157, 168)","courses":"rgb(173, 137, 119)","cycle":"rgb(140, 156, 133)","errors":"rgb(130, 157, 168)","settings":"rgb(225, 222, 213)"}
SETTINGS={"study":"rgb(130, 157, 168)","interface":"rgb(130, 157, 168)","rhythm":"rgb(176, 155, 117)","motivation":"rgb(140, 156, 133)","data":"rgb(140, 156, 133)","app":"rgb(176, 155, 117)"}
ATLAS={"map":"rgb(150, 138, 158)","missions":"rgb(150, 138, 158)","gallery":"rgb(150, 138, 158)","history":"rgb(150, 138, 158)","campaigns":"rgb(150, 138, 158)","expeditions":"rgb(150, 138, 158)","compass":"rgb(150, 138, 158)","specials":"rgb(150, 138, 158)","studio":"rgb(150, 138, 158)","audit":"rgb(150, 138, 158)"}
def luminance(rgb):
    a=[int(x.strip())/255 for x in rgb[4:-1].split(',')]
    return sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for w,v in zip((.2126,.7152,.0722),a))
def contrast(a,b):
    a,b=sorted([luminance(a),luminance(b)])
    return (b+.05)/(a+.05)
checks=[]
def check(n,ok):
    assert ok,n
    checks.append(n)
def color(loc):
    return loc.evaluate('e=>getComputedStyle(e).color')
def accent(loc):
    return loc.evaluate("""e=>{const s=document.createElement('span');s.style.color='var(--brass)';e.append(s);const c=getComputedStyle(s).color;s.remove();return c}""")
def fits(pg):
    return pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=srv.serve_forever,daemon=True).start()
try:
 for label,c in [*PAGES.items(),*SETTINGS.items(),*ATLAS.items()]:
    check(label+' accessible pigment on Mineral surface',contrast(c,'rgb(25, 27, 25)')>=4.5)
    check(label+' accessible Nanquim text on primary',contrast(c,'rgb(16, 17, 16)')>=4.5)
 check('destinations use at most six Mineral tones',len(set(PAGES.values()))<=6)
 check('all Atlas areas share the lavender mineral accent',len(set(ATLAS.values()))==1)
 with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    ctx=browser.new_context(viewport={'width':1440,'height':900},timezone_id='America/Sao_Paulo',reduced_motion='reduce')
    ctx.route('https://**/*',lambda r:r.abort())
    pg=ctx.new_page();errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/');pg.wait_for_function('!!navigator.serviceWorker.controller')
    pg.evaluate("demo();db.rewards23={enabled:true,feedback:false,visual:true,home:true};db.atlasV3={...FocoAtlasEngine.defaults(),enabled:true};save();go('home')")
    raw=pg.evaluate('JSON.stringify(db)')
    for w in (320,390,820,1024,1440):
      pg.set_viewport_size({'width':w,'height':900})
      for key,c in PAGES.items():
        pg.evaluate('(k)=>go(k)',key)
        content=pg.locator('#content')
        check(f'{w} {key} content pigment',accent(content)==c)
        heading=content.locator('.pageheading h1')
        if heading.count():check(f'{w} {key} heading remains neutral',color(heading.first)=='rgb(225, 222, 213)')
        check(f'{w} {key} fits',fits(pg))
        check(f'{w} {key} Nanquim retained',pg.evaluate("getComputedStyle(document.documentElement).backgroundColor==='rgb(16, 17, 16)'"))
      pg.evaluate("go('more')")
      pg.locator('#finalToolSearch').fill('') 
      for key in ('courses','cycle','errors'):
        tool=pg.locator(f'#content [data-final-tool][data-nav={key}]')
        check(f'{w} {key} tool title remains neutral',color(tool.locator('strong'))==tool.evaluate("e=>{const s=document.createElement('i');s.style.color='var(--mineral-muted)';e.append(s);const c=getComputedStyle(s).color;s.remove();return c}"))
        check(f'{w} {key} tool minimum target',tool.evaluate("e=>{const r=e.getBoundingClientRect();return e.hidden||r.height>=44}"))
      pg.evaluate("go('settings')")
      for key,c in SETTINGS.items():
        b=pg.locator(f'[data-final=setting-tab][data-value={key}]');b.click()
        pane=pg.locator(f'[data-setting-pane={key}]')
        check(f'{w} {key} preference color',pane.is_visible() and accent(pane)==c and color(pane.locator('.final-section-title h2'))=='rgb(225, 222, 213)')
        check(f'{w} {key} selected color',b.get_attribute('aria-pressed')=='true' and color(b.locator('strong'))==c)
        check(f'{w} {key} preference fit',fits(pg) and b.evaluate('e=>e.getBoundingClientRect().height>=44'))
      pg.evaluate("go('stats')")
      for key,c in ATLAS.items():
        progress_click(pg,f'#atlasGlobalNav [data-value={key}]')
        area=pg.locator('#focoAtlas')
        check(f'{w} {key} Atlas pigment',accent(area)==c and color(area.locator('.atlas-page-head h2'))=='rgb(225, 222, 213)')
        check(f'{w} {key} Atlas selected',pg.locator(f'#atlasGlobalNav [data-value={key}]').get_attribute('aria-pressed')=='true')
        check(f'{w} {key} Atlas fits',fits(pg))
      progress_click(pg,'#atlasGlobalNav [data-value=map]')
      pg.locator('.atlas-route [data-value=identity-2]').click()
      d=pg.locator('#atlasDetail')
      check(f'{w} compact modal preserved',d.is_visible() and d.locator('a[download]').count()==0 and d.locator('[data-atlas=close-detail]').evaluate('e=>{const r=e.getBoundingClientRect();return Math.abs(r.width-44)<=1&&Math.abs(r.height-44)<=1}'))
      check(f'{w} modal pigment',accent(d)==ATLAS['map'])
      pg.keyboard.press('Escape');check(f'{w} modal closed',d.count()==0)
      check(f'{w} presentation does not modify records',pg.evaluate('JSON.stringify(db)')==raw)
    pg.evaluate("go('focus')")
    check('focus primary uses module pigment',pg.locator('#content .rfc-start').evaluate("e=>getComputedStyle(e).backgroundColor")==PAGES['focus'])
    for mode in ('ui-quiet','ui-contrast'):
      pg.evaluate('(m)=>document.body.classList.add(m)',mode)
      check(mode+' retains contrast and context',accent(pg.locator('#content'))==PAGES['focus'] and fits(pg))
      pg.evaluate('(m)=>document.body.classList.remove(m)',mode)
    saved=pg.evaluate('localStorage.getItem(KEY)');ctx.set_offline(True);pg.reload();pg.evaluate("go('focus')")
    check('offline contextual stylesheet cached',pg.evaluate("caches.match(new URL('assets/css/design-system/foco-contextual.css',location.href).href).then(Boolean)"))
    check('offline Mineral stylesheet cached',pg.evaluate("caches.match(new URL('assets/css/design-system/mineral.css',location.href).href).then(Boolean)"))
    check('offline contextual pigment',accent(pg.locator('#content'))==PAGES['focus'])
    check('offline data preserved',pg.evaluate('localStorage.getItem(KEY)')==saved)
    check('no script errors',not errors)
    ctx.close();browser.close()
finally:srv.shutdown()
print(f'V4.2 contextual identity: {len(checks)}/{len(checks)} checks passed')
