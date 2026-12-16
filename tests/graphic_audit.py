"""AG visual evidence: real Chromium, same synthetic fixtures and viewport for base and candidate.
No user data or live authentication. Existing functional suites remain independent."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
from progress_navigation import progress_click
import os,json
ROOT=Path(__file__).resolve().parents[1]
BASE=Path(os.environ['AG_BASELINE'])
OUT=ROOT/'ag-captures';OUT.mkdir(exist_ok=True)
checks=[];measure=[];errors=[]
def check(name,ok):
 assert ok,name
 checks.append(name)
def server(path):
 s=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(path)))
 Thread(target=s.serve_forever,daemon=True).start()
 return s
servers=[server(BASE),server(ROOT)]
pages=['home','calendar','week','focus','routine','reviews','stats','courses','cycle','errors','settings','more']
sizes=[(320,640),(390,844),(820,1180),(1024,768),(1440,900)]
def snap(page,stage,fixture,width,label):
 folder=OUT/stage/fixture/str(width);folder.mkdir(parents=True,exist_ok=True)
 page.evaluate('document.fonts.ready')
 page.screenshot(path=str(folder/(label+'.png')),full_page=True,animations='disabled')
def metrics(page):
 return page.evaluate("""()=>{const c=document.querySelector('#content'),r=c.getBoundingClientRect(),s=getComputedStyle(c),vis=e=>!!e.getClientRects().length&&!e.closest('[hidden]');return {width:innerWidth,scroll:document.documentElement.scrollWidth,rail:[r.x,r.width],font:s.fontFamily,controls:[...c.querySelectorAll('button,summary,input,select,textarea')].filter(vis).length,cardCount:[...c.querySelectorAll('.card')].filter(vis).length,muted:getComputedStyle(document.body).getPropertyValue('--muted').trim()}}""")
def capture(page,stage,fixture,w,label):
 snap(page,stage,fixture,w,label)
 data=metrics(page);measure.append(dict(stage=stage,fixture=fixture,viewport=w,screen=label,**data))
 if stage=='after':
  check(f'AG27 {fixture} {w} {label} no overflow',data['scroll']<=w)
  check(f'AG06 {fixture} {w} {label} Archivo', 'Archivo' in data['font'])
def hover(page,stage,fixture,w):
 page.evaluate("go('more')")
 rows=page.locator('.final-tool-group:not([hidden]) button:visible')
 for i in range(rows.count()):
  b=rows.nth(i)
  page.mouse.move(0,0)
  b.evaluate('e=>{if(document.activeElement===e)e.blur()}')
  idle=b.evaluate("e=>{const s=getComputedStyle(e);return [s.borderTopColor,s.borderRightColor,s.borderBottomColor,s.borderLeftColor]}")
  before=b.bounding_box()
  if stage=='after':check(f'AG01 {fixture} {w} more {i} idle border invisible',idle==['rgba(0, 0, 0, 0)']*4)
  b.hover()
  st=b.evaluate("""e=>{const s=getComputedStyle(e);return {widths:[s.borderTopWidth,s.borderRightWidth,s.borderBottomWidth,s.borderLeftWidth],radii:[s.borderTopLeftRadius,s.borderBottomLeftRadius],bg:s.backgroundColor,hover:e.matches(':hover')}}""")
  after=b.bounding_box()
  measure.append(dict(stage=stage,fixture=fixture,viewport=w,screen='hover-more',index=i,style=st,before=before,after=after))
  if stage=='after':
   check(f'AG01 {fixture} {w} more {i} complete hover border',st['hover'] and st['widths']==['1px']*4)
   check(f'AG15 {fixture} {w} more {i} geometry stable',abs(before['width']-after['width'])<.1 and abs(before['height']-after['height'])<.1)
  if i==rows.count()-1:snap(page,stage,fixture,w,'more_hover_last')
  page.mouse.move(0,0)
  released=b.evaluate("e=>{const s=getComputedStyle(e);return [s.borderTopColor,s.borderRightColor,s.borderBottomColor,s.borderLeftColor]}")
  if stage=='after':check(f'AG01 {fixture} {w} more {i} hover release clears border',released==['rgba(0, 0, 0, 0)']*4)
  measure.append(dict(stage=stage,fixture=fixture,viewport=w,screen='idle-more',index=i,idle=idle,released=released))
 page.mouse.move(0,0)
 snap(page,stage,fixture,w,'more_idle')
 if rows.count():
  rows.last.focus();page.keyboard.press('Tab');page.keyboard.press('Shift+Tab')
  st=rows.last.evaluate("""e=>{const s=getComputedStyle(e);return {focused:e===document.activeElement,width:s.outlineWidth,offset:s.outlineOffset,bottom:s.borderBottomWidth}}""")
  measure.append(dict(stage=stage,fixture=fixture,viewport=w,screen='keyboard-more',style=st))
  if stage=='after':check(f'AG15 {fixture} {w} keyboard complete',st['focused'] and st['width']=='2px' and st['offset']=='-3px' and st['bottom']=='1px')
  snap(page,stage,fixture,w,'more_keyboard')
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
  for stage,sv in zip(['before','after'],servers):
   ctx=browser.new_context(viewport={'width':1440,'height':900},timezone_id='America/Sao_Paulo',reduced_motion='reduce')
   page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(f'http://127.0.0.1:{sv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller')
   for fixture in ['empty','populated']:
    page.evaluate("db=fresh();FocoFinal.reset();RFC.resetView();save();go('home')")
    if fixture=='populated':page.evaluate('demo()')
    page.evaluate("db.rewards23={enabled:true,feedback:false,visual:true,home:true};save();render()")
    for w,h in sizes:
     page.set_viewport_size({'width':w,'height':h})
     for name in pages:
      page.evaluate('(n)=>go(n)',name)
      capture(page,stage,fixture,w,name)
     page.evaluate("go('calendar')")
     page.locator('[data-editorial=agenda-month]').click()
     pos=[]
     for mode in ['month','list','week']:
      page.locator('[data-editorial=agenda-'+mode+']').click()
      capture(page,stage,fixture,w,'agenda_'+mode)
      pos.append(page.locator('.ux-agenda-tabs').evaluate("e=>{let r=e.getBoundingClientRect(),c=document.getElementById('content').getBoundingClientRect();return [r.left-c.left,r.width,e.parentElement.id]}"))
     if stage=='after':
      check(f'AG13 {fixture} {w} agenda same rail',max(x[0] for x in pos)-min(x[0] for x in pos)<1 and max(x[1] for x in pos)-min(x[1] for x in pos)<1)
     hover(page,stage,fixture,w)
     page.evaluate("go('settings')")
     for k in ['study','interface','rhythm','motivation','data','app']:
      page.locator('[data-final=setting-tab][data-value='+k+']').click()
      capture(page,stage,fixture,w,'settings_'+k)
     page.evaluate("go('reviews')")
     values=page.locator('[data-final=reviews-tab]').evaluate_all('a=>a.map(e=>e.dataset.value)')
     for k in values:
      page.locator('[data-final=reviews-tab][data-value='+k+']').click()
      capture(page,stage,fixture,w,'reviews_'+k)
     page.evaluate("go('stats')")
     for k in ['overview','history','journey']:
      progress_click(page,'[data-final=stats-tab][data-value='+k+']')
      capture(page,stage,fixture,w,'stats_'+k)
     for k in ['map','medals','emblems','missions']:
      page.locator('[data-journey-tab='+k+']').click()
      capture(page,stage,fixture,w,'journey_'+k)
     page.evaluate("go('home')")
     page.locator('[data-daily=custom]').click()
     capture(page,stage,fixture,w,'modal_session')
     if stage=='after':check(f'AG25 {fixture} {w} session dialog fits',page.locator('#dialog').evaluate('e=>{let r=e.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=innerHeight+1}'))
     page.keyboard.press('Escape')
     page.evaluate("go('courses')")
     page.locator('[data-act=newCourse]').click()
     capture(page,stage,fixture,w,'modal_course')
     page.keyboard.press('Escape')
     page.evaluate("go('calendar')")
     page.locator('[data-act=newTask]').first.click()
     capture(page,stage,fixture,w,'modal_activity')
     page.keyboard.press('Escape')
   ctx.close()
  browser.close()
 check('AG30 no JS errors',not errors)
finally:
 for s in servers:s.shutdown()
 (OUT/'measurements.json').write_text(json.dumps(measure,ensure_ascii=False,indent=2))
 (OUT/'checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2))
print(f'AG graphic audit: {len(checks)}/{len(checks)} checks passed')
