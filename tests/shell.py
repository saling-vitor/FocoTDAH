"""V2.7.3-r4: three shell requests, exact canonical topography and accessible storage failure."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import os,hashlib
ROOT=Path(__file__).resolve().parents[1]
out=ROOT/'shell-captures';out.mkdir(exist_ok=True)
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=srv.serve_forever,daemon=True).start()
checks=[]
def check(n,v):
 assert v,n
 checks.append(n)
def blob(p):
 b=p.read_bytes();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
pages=['home','calendar','week','routine','focus','courses','cycle','reviews','errors','stats','settings','more']
try:
 check('canonical SVG exact Git blob',blob(ROOT/'assets/ui/topographic-lines-v15-48-1.svg')=='b64854a11f4a36f4aace5f3f53fb0cd6d5384c3f')
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
  c=b.new_context(viewport={'width':1440,'height':900})
  page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(f'http://127.0.0.1:{srv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller')
  check('footer note removed',page.locator('.footer-note').count()==0)
  check('storage status concise',page.locator('#sidebarStorageText').inner_text()=='Dados locais')
  check('library removed from sidebar',page.locator('.shell-library-link').count()==0)
  check('update reference tile',page.locator('.sidebar .app-update-icon').evaluate("e=>e.getBoundingClientRect().width===28&&getComputedStyle(e).borderRadius==='8px'"))
  check('canonical Anton exact Git blob',blob(ROOT/'assets/fonts/anton-latin-400-normal.woff2')=='69d48b9af8be985ae9ac4808be7c70a2c833405a')
  check('canonical IBM medium exact Git blob',blob(ROOT/'assets/fonts/ibm-plex-mono-latin-500-normal.woff2')=='090f82f7ec7997047324e07650865305a099969a')
  check('release visible',page.locator('[data-update-status]').inner_text()=='Você está na V7.4.0')
  check('no duplicated hero texture',page.evaluate("getComputedStyle(document.querySelector('.hero'),'::after').display==='none'"))
  page.evaluate('demo()')
  for w,h in [(1440,900),(820,1180),(390,844)]:
   page.set_viewport_size({'width':w,'height':h})
   for name in pages:
    page.evaluate('(n)=>go(n)',name)
    check(f'{w} {name} no normal footer',page.locator('#storageStatus').is_hidden() and page.locator('#storageStatus').text_content()=='')
    check(f'{w} {name} continuous background',page.evaluate("""()=>{let s=getComputedStyle(document.body,'::before');return s.backgroundImage.includes('topographic-lines-v15-48-1.svg')&&s.position==='fixed'&&s.backgroundRepeat==='no-repeat'&&s.pointerEvents==='none'&&parseFloat(s.opacity)>0&&s.display!=='none'}"""))
    check(f'{w} {name} no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    check(f'{w} {name} full viewport Nanquim base',page.evaluate("document.body.getBoundingClientRect().height>=innerHeight && getComputedStyle(document.documentElement).backgroundColor==='rgb(16, 17, 16)' && getComputedStyle(document.body).backgroundAttachment.split(',').every(x=>x.trim()==='fixed')"))
   page.evaluate("go('courses');document.fonts.ready")
   page.screenshot(path=str(out/f'courses_{w}.png'),full_page=True)
   page.evaluate("storageOK=false;updateStorage()")
   check(f'{w} storage failure remains visible',page.locator('#storageStatus').is_visible() and 'ARMAZENAMENTO INDISPONÍVEL' in page.locator('#storageStatus').inner_text())
   check(f'{w} status reflects failure',page.locator('#sidebarStorageText').text_content()=='Falha no armazenamento')
   page.evaluate("storageOK=true;updateStorage()")
   check(f'{w} recovery hides warning',page.locator('#storageStatus').is_hidden())
  page.set_viewport_size({'width':1440,'height':900})
  for name,expr in [('quiet',"db.ui={simple:true,pins:['calendar','routine'],quiet:true}"),('calm',"db.ui=undefined;db.settings.calm=true"),('daily',"db.settings.calm=false;db.daily21={quick:5,immersive:true,autoPlan:false,finish:'stop',soft:true,reward:false,cycle:false,days:[]}"),('environment',"db.daily21=undefined;db.env22={sound:'brown',volume:15,visual:'legacy',guard:false,calm:true}"),('contrast',"db.env22=undefined;db.ui={simple:true,pins:['calendar','routine'],contrast:true}")]:
   page.evaluate(expr+";go('home')")
   check(name+' no global texture',page.evaluate("getComputedStyle(document.body,'::before').display==='none'"))
  page.evaluate("db.ui=undefined;db.settings.calm=false;db.daily21=undefined;db.env22=undefined;go('focus');minimal=true;render()")
  check('immersive no global texture',page.evaluate("getComputedStyle(document.body,'::before').display==='none'"))
  page.evaluate("go('home')")
  page.emulate_media(contrast='more')
  check('OS contrast attenuated',page.evaluate("parseFloat(getComputedStyle(document.body,'::before').opacity)<=.025"))
  page.emulate_media(contrast='no-preference',forced_colors='active')
  check('forced colors hidden',page.evaluate("getComputedStyle(document.body,'::before').display==='none'"))
  page.emulate_media(forced_colors='none')
  page.evaluate("save();go('courses')")
  c.set_offline(True);page.reload(wait_until='domcontentloaded');page.evaluate("go('courses')")
  check('offline background asset cached',page.evaluate("caches.match(new URL('assets/ui/topographic-lines-v15-48-1.svg',location.href).href).then(Boolean)"))
  check('offline Mineral stylesheet cached',page.evaluate("caches.match(new URL('assets/css/design-system/mineral.css',location.href).href).then(Boolean)"))
  check('offline Mineral base applied',page.evaluate("getComputedStyle(document.documentElement).backgroundColor==='rgb(16, 17, 16)'"))
  check('offline normal footer hidden',page.locator('#storageStatus').is_hidden())
  check('offline model valid',page.evaluate('validateBackup(db)'))
  check('zero JS errors',not errors)
  c.close();b.close()
finally:srv.shutdown()
print(f'V7.4.0 Mineral shell: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
