from pathlib import Path
from playwright.sync_api import sync_playwright
import sys, os, tempfile
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text()
for name in ('atlas-catalog','atlas-engine','preparation-state'):
 html=html.replace(f'<script src="assets/js/{name}.js"></script>','<script>'+ (ROOT/f'assets/js/{name}.js').read_text()+'</script>')
for name in ('app','interface'):
 html=html.replace(f'<link rel="stylesheet" href="assets/css/{name}.css">','<style>'+ (ROOT/f'assets/css/{name}.css').read_text()+'</style>').replace(f'<script src="assets/js/{name}.js"></script>','<script>'+ (ROOT/f'assets/js/{name}.js').read_text()+'</script>')
checks=[]
def check(name,v):
 assert v,name
 checks.append(name)
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox'])
 context=browser.new_context(viewport={'width':1440,'height':900})
 # Serve only the existing inlined smoke fixture at an isolated trustworthy origin.
 # All other requests remain blocked; only app/interface and their required Atlas and V4 state validation dependencies are loaded.
 fixture_url='http://127.0.0.1:18765/__smoke__'
 context.route('**/*',lambda route:route.fulfill(status=200,content_type='text/html; charset=utf-8',body=html) if route.request.url==fixture_url else route.abort())
 page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(fixture_url,wait_until='domcontentloaded')
 # Use actual empty localStorage and IndexedDB in this ephemeral browser profile.
 # The fixture URL is fulfilled locally by Playwright; no external service is contacted.
 check('default simple',page.locator('body').evaluate("e=>e.classList.contains('ui-simple')"))
 check('five nav buttons',page.locator('#nav button').count()==5)
 check('home disclosures closed',page.locator('details[data-ui-fold][open]').count()==0)
 check('home quick start visible',page.locator('.ui-summary button').is_visible())
 page.locator('.ui-summary button').click();page.wait_for_function('db.timer && db.timer.running && db.timer.target===300');check('timer actually running',page.evaluate('db.timer.running && db.timer.target===300'))
 page.wait_for_timeout(1250);check('elapsed time',page.evaluate('currentElapsed()>=1'))
 page.locator('[data-act=toggleTimer]').click();page.wait_for_function('db.timer && !db.timer.running');check('paused',page.evaluate('!db.timer.running'))
 page.locator('[data-act=toggleTimer]').click();page.wait_for_function('db.timer && db.timer.running');check('resumed',page.evaluate('db.timer.running'))
 page.locator('[data-act=finishTimer]').click();page.wait_for_function('db.sessions.length===1 && db.timer===null');check('session registered',page.evaluate('db.sessions.length===1 && db.timer===null'))
 for name in ['home','routine','calendar','week','focus','courses','cycle','reviews','errors','stats','settings','more']:
  page.evaluate('(n)=>go(n)',name);check('render '+name,page.locator('#content').inner_text().strip()!='')
 check('all tools available',page.locator('#content [data-nav]').count()==9)
 page.evaluate("go('settings')")
 page.locator('#uiForm [name=quiet]').check();page.locator('#uiForm [name=large]').check();page.locator('#uiForm [name=contrast]').check();page.locator('#uiForm [value=stats]').uncheck();page.locator('#uiForm [value=week]').check();page.locator('#uiForm button[type=submit]').click()
 check('custom pin',page.locator('#nav [data-nav=week]').count()==1 and page.locator('#nav [data-nav=stats]').count()==0)
 check('quiet',page.locator('body.ui-quiet').count()==1);check('large',page.locator('body.ui-large').count()==1);check('contrast',page.locator('body.ui-contrast').count()==1)
 check('prefs persisted',page.evaluate("JSON.parse(localStorage.getItem(KEY)).ui.pins.includes('week')"))
 check('backup v14 accepted',page.evaluate('validateBackup(fresh())'))
 check('V4 optional state accepted in isolated core',page.evaluate('validateBackup({...fresh(),focoV4:FocoV4State.defaults()})'))
 check('V4 invalid state rejected in isolated core',page.evaluate("!validateBackup({...fresh(),focoV4:{...FocoV4State.defaults(),profile:'invalid'}})"))
 page.locator('#uiForm [name=simple]').uncheck();page.locator('#uiForm button[type=submit]').click();check('full navigation restored',page.locator('#nav button').count()==11)
 page.locator('[data-ui-reset]').click();check('reset UI only',page.evaluate('db.sessions.length===1 && db.ui.simple'))
 page.evaluate("go('home')");page.locator('[data-ui-fold=home-routine] summary').click();check('reveal microtasks',page.locator('#adhdMicroForm').is_visible())
 page.locator('#adhdMicroForm input').fill('Preparar mesa');page.locator('#adhdMicroForm button').click();check('microtask retained',page.evaluate('dayMicros().length===1'));check('fold remains open',page.locator('[data-ui-fold=home-routine]').evaluate('e=>e.open'))
 page.evaluate("go('routine')");page.locator('[data-act=routineEnergy][data-energy=low]').click();check('energy',page.evaluate("routineDay().energy==='low'"))
 page.evaluate("go('home')");page.wait_for_timeout(3600);page.screenshot(path=str(Path(tempfile.gettempdir())/'foco15-desktop.png'),full_page=True)
 page.set_viewport_size({'width':390,'height':844});check('mobile no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'));check('mobile nav visible',page.locator('#mobileNav').is_visible());page.screenshot(path=str(Path(tempfile.gettempdir())/'foco15-mobile.png'),full_page=True)
 check('no runtime errors',not errors)
 browser.close()
print(f'{len(checks)}/{len(checks)} checks passed');print('\n'.join(checks))
