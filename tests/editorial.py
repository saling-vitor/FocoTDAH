"""Real application integration: no demo data or separate data store in the UI adapter."""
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
  ctx=browser.new_context(viewport={'width':1440,'height':900})
  page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(f'http://127.0.0.1:{srv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller')
  check('home editorial grid',page.locator('.ed-home-grid').count()==1)
  check('real daily action',page.locator('.hero .daily-summary [data-daily=quick]').is_visible())
  check('queue before secondary tools',page.locator('.ed-home-left h2').first.inner_text()=='Fila de estudos')
  check('desktop shortcut reviews',page.locator('#nav [data-nav=reviews]').is_visible())
  check('desktop shortcut progress',page.locator('#nav [data-nav=stats]').is_visible())
  page.evaluate("""db.tasks=[{id:'e1',title:'Estudo real',date:today(),time:'09:00',minutes:25,type:'study',priority:2,done:false,course:'',topic:''},{id:'e2',title:'Revisão real',date:today(),time:'10:00',minutes:15,type:'review',priority:2,done:false,course:'',topic:''},{id:'e3',title:'Compromisso real',date:today(),time:'11:00',minutes:30,type:'event',priority:2,done:false,course:'',topic:''}];save();go('calendar')""")
  check('category markers',page.locator('.ed-calendar .sel .ed-marker').count()==3)
  check('real activities visible',page.locator('.ed-day-list .task').count()==3)
  check('pending study total',page.locator('.ed-day-metrics strong').first.inner_text()=='40 min')
  check('external calendar preserved',page.locator('#exchangeCalendar').is_visible())
  page.locator('#edAgendaKind').select_option('review')
  check('category filter',page.locator('.ed-day-list .task').count()==1)
  check('global total unchanged by filter',page.locator('.ed-day-metrics strong').first.inner_text()=='40 min')
  page.locator('[data-editorial=agenda-list]').click()
  check('month list',page.locator('.ed-list-day').count()==1)
  page.locator('[data-editorial=agenda-month]').click();page.locator('#edAgendaKind').select_option('all')
  day=page.locator('.ed-calendar .sel');day.focus();page.keyboard.press('ArrowRight')
  check('keyboard next date',page.evaluate("selected===plusDays(today(),1)&&document.activeElement.dataset.date===selected"))
  page.locator('[data-act=today]').click()
  page.locator('[data-act=newTask]').first.click();page.locator('#f-title').fill('Nova atividade editorial');page.locator('#modalForm button[type=submit]').click()
  check('native CRUD',page.evaluate("db.tasks.some(t=>t.title==='Nova atividade editorial')"))
  page.evaluate("go('week');weekStart=plusDays(monday(today()),7);weekBudget=60;weekDays=5;weekEnergy='normal';render()")
  check('seven day summaries',page.locator('.ed-week-tile').count()==7)
  check('canonical planner parity',page.evaluate("FocoEditorial.draft().flatMap(x=>x.blocks).length===buildWeek().flatMap(x=>x.blocks).length"))
  check('initial all selected',page.evaluate("FocoEditorial.selectedBlocks(FocoEditorial.draft()).length>0"))
  # V4.1 keeps the original planner in an optional disclosure. Navigate as a user.
  classic=page.locator('#r05ClassicPlan')
  if classic.count():
   check('classic planner disclosure visible',classic.locator('summary').is_visible())
   if not classic.evaluate('e=>e.open'): classic.locator('summary').click()
   check('classic planner opened',classic.evaluate('e=>e.open'))
  check('clear selection visible',page.locator('[data-editorial=select-none]').is_visible())
  page.locator('[data-editorial=select-none]').click()
  check('empty selection disables apply',page.locator('[data-act=applyWeek]').is_disabled())
  page.locator('.ed-week-tile').first.click()
  page.locator('[data-ed-block]').first.check()
  check('partial selection',page.evaluate("FocoEditorial.selectedBlocks(FocoEditorial.draft()).length===1"))
  before=page.evaluate("db.tasks.length")
  page.once('dialog',lambda d:d.dismiss());page.locator('[data-act=applyWeek]').click()
  check('cancel no mutation',page.evaluate('db.tasks.length')==before)
  page.once('dialog',lambda d:d.accept());page.locator('[data-act=applyWeek]').click()
  check('only chosen added',page.evaluate('db.tasks.length')==before+1)
  check('old records preserved',page.evaluate("['e1','e2','e3'].every(id=>db.tasks.some(t=>t.id===id))"))
  for w in [320,390,820,1024,1440]:
   page.set_viewport_size({'width':w,'height':850})
   for name in ['home','calendar','week']:
    page.evaluate('(n)=>go(n)',name)
    check(f'{w} {name} overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
   if w==820:check('tablet mobile nav',page.locator('#mobileNav').is_visible())
  ctx.set_offline(True);page.reload(wait_until='domcontentloaded')
  check('offline module and saved records',page.evaluate("!!FocoEditorial&&db.tasks.length===5"))
  check('no runtime errors',not errors)
  ctx.close();browser.close()
finally:srv.shutdown()
print(f'V2.7 editorial: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
