"""V4.2: real UI color tokens, 12 destinations, six settings and ten Atlas areas.
No application data is used; isolated synthetic fixtures only."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
from progress_navigation import progress_click
import os,json
ROOT=Path(__file__).resolve().parents[1]
PAGES={"home":"rgb(201, 173, 128)","focus":"rgb(128, 184, 173)","stats":"rgb(179, 160, 205)","calendar":"rgb(143, 175, 207)","reviews":"rgb(210, 161, 124)","routine":"rgb(166, 183, 138)","more":"rgb(175, 179, 176)","week":"rgb(129, 150, 207)","courses":"rgb(145, 183, 200)","cycle":"rgb(147, 170, 129)","errors":"rgb(211, 148, 131)","settings":"rgb(173, 185, 197)"}
SETTINGS={"study":"rgb(210, 161, 124)","interface":"rgb(143, 175, 207)","rhythm":"rgb(128, 184, 173)","motivation":"rgb(179, 160, 205)","data":"rgb(166, 183, 138)","app":"rgb(201, 173, 128)"}
ATLAS={"map":"rgb(201, 173, 128)","missions":"rgb(128, 184, 173)","gallery":"rgb(179, 160, 205)","history":"rgb(173, 185, 197)","campaigns":"rgb(143, 175, 207)","expeditions":"rgb(166, 183, 138)","compass":"rgb(129, 150, 207)","specials":"rgb(210, 161, 124)","studio":"rgb(211, 148, 168)","audit":"rgb(175, 179, 176)"}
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
    check(label+' accessible pigment on card',contrast(c,'rgb(10, 10, 9)')>=4.5)
    check(label+' accessible dark text on primary',contrast(c,'rgb(0, 0, 0)')>=4.5)
 check('12 distinct top-level colors',len(set(PAGES.values()))==12)
 check('10 distinct Atlas colors',len(set(ATLAS.values()))==10)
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
        if heading.count():check(f'{w} {key} heading pigment',color(heading.first)==c)
        check(f'{w} {key} fits',fits(pg))
        check(f'{w} {key} Nanquim retained',pg.evaluate("getComputedStyle(document.body).backgroundColor==='rgb(0, 0, 0)'"))
      pg.evaluate("go('more')")
      pg.locator('#finalToolSearch').fill('') 
      for key in ('courses','cycle','errors'):
        tool=pg.locator(f'#content [data-final-tool][data-nav={key}]')
        check(f'{w} {key} tool title',color(tool.locator('strong'))==PAGES[key])
        check(f'{w} {key} tool minimum target',tool.evaluate("e=>{const r=e.getBoundingClientRect();return e.hidden||r.height>=44}"))
      pg.evaluate("go('settings')")
      for key,c in SETTINGS.items():
        b=pg.locator(f'[data-final=setting-tab][data-value={key}]');b.click()
        pane=pg.locator(f'[data-setting-pane={key}]')
        check(f'{w} {key} preference color',pane.is_visible() and accent(pane)==c and color(pane.locator('.final-section-title h2'))==c)
        check(f'{w} {key} selected color',b.get_attribute('aria-pressed')=='true' and color(b.locator('strong'))==c)
        check(f'{w} {key} preference fit',fits(pg) and b.evaluate('e=>e.getBoundingClientRect().height>=44'))
      pg.evaluate("go('stats')")
      for key,c in ATLAS.items():
        progress_click(pg,f'#atlasGlobalNav [data-value={key}]')
        area=pg.locator('#focoAtlas')
        check(f'{w} {key} Atlas pigment',accent(area)==c and color(area.locator('.atlas-page-head h2'))==c)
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
    check('offline contextual pigment',accent(pg.locator('#content'))==PAGES['focus'])
    check('offline data preserved',pg.evaluate('localStorage.getItem(KEY)')==saved)
    check('no script errors',not errors)
    ctx.close();browser.close()
finally:srv.shutdown()
print(f'V4.2 contextual identity: {len(checks)}/{len(checks)} checks passed')
