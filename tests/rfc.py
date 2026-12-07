"""Lote 02 REV02: browser regression with the real PWA, isolated profile.
No fixtures are shipped in the application. Captures are generated only in CI."""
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
fixture="""()=>{RFC.resetView();db=fresh();focusCourse=focusTopic=focusTask=focusCycle='';courseFilter=weekCourse='all';mode='countdown';duration=25;minimal=false;demo();const c={id:id(),name:'Prefeitura — Concurso demonstrativo',board:'FUNDATEC',role:'Arquiteto e Urbanista',exam:plusDays(today(),21)};db.courses.push(c);for(const [subject,name,status] of [['Legislação','Lei Orgânica','done'],['Legislação','Regime jurídico','studied'],['Português','Coesão e coerência','new'],['Conhecimentos específicos','Acessibilidade e desenho universal','new']])db.topics.push({id:id(),course:c.id,subject,name,status,weight:3,difficulty:3,incidence:null,reviewCreated:status!=='new',material:''});const d=routineDay(today(),true);d.energy='normal';d.done=['start-desk'];db.adhd.micro=[{id:id(),date:today(),text:'Abrir a apostila no Goodnotes',done:false}];save();go('routine');render()}"""
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox','--disable-dev-shm-usage'])
  ctx=b.new_context(viewport={'width':1440,'height':900},timezone_id='America/Sao_Paulo')
  page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(f'http://127.0.0.1:{srv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller')
  check('no demo toolbar or memory shim',page.locator('#rfcDemoBar').count()==0 and page.evaluate("typeof rfcStore==='undefined'"))
  page.evaluate(fixture)
  check('routine composition',page.locator('.rfc-grid').count()==1)
  check('energy initial',page.evaluate("routineDay().energy==='normal'"))
  page.locator('[data-act=routineEnergy][data-energy=low]').click();check('energy change',page.evaluate("routineDay().energy==='low'"))
  page.locator('[data-ritual=start-goodnotes]').check();check('ritual completion',page.evaluate("routineDay().done.includes('start-goodnotes')"))
  page.locator('[data-rfc-fold=routine-end] summary').click();page.locator('#nextStep').fill('Abrir Goodnotes');page.locator('#routineNext button').click();check('next step saved',page.evaluate("routineDay().next==='Abrir Goodnotes'"));check('disclosure stays open',page.locator('[data-rfc-fold=routine-end]').evaluate('e=>e.open'))
  page.locator('[data-rfc-fold=routine-micro] summary').click();page.locator('#adhdMicroForm input').fill('Separar água');page.locator('#adhdMicroForm button').click();check('microtask',page.evaluate("dayMicros().some(x=>x.text==='Separar água')"))
  page.locator('[data-act=recoverMinimum]').click();check('flexible minimum',page.evaluate('effectiveGoal()===db.settings.minimum'))
  before=page.evaluate('db.tasks.length');page.locator('[data-act=recoverRest]').click();check('rest without deletion',page.evaluate('routineDay().rest&&db.tasks.length=== '+str(before)))
  page.locator('[data-act=recoverRest]').click();check('remove rest',not page.evaluate('routineDay().rest'))
  page.locator('[data-rfc-fold=routine-quality] summary').click();page.locator('[data-act=rateRoutine][data-quality="4"]').click();check('quality rating',page.evaluate('db.routine.ratings.some(x=>x.quality===4)'))
  page.locator('[data-rfc-fold=routine-patterns] > summary').click();page.locator('[data-act=routinePeriod][data-period="28"]').click();check('patterns 28 days',page.evaluate('routinePeriod===28'))
  page.evaluate("go('focus')");check('focus composition',page.locator('.rfc-timer').count()==1);check('focus timer ready',page.locator('#clock').is_visible());check('spotify still available',page.locator('#spotifyDetails summary').is_visible())
  page.locator('[data-rfc=audio]').click();check('audio shortcut opens local controls',page.locator('#envPanel').evaluate('e=>e.open'));page.locator('#envVisual').select_option('bar');check('bar visual mode',page.evaluate("db.env22.visual==='bar'"));page.locator('#envVisual').select_option('legacy');check('thought parking',page.locator('#noteForm').is_visible())
  setup=page.locator('[data-ui-fold=focus-setup]')
  if not setup.evaluate('e=>e.open'):setup.locator('summary').click()
  page.locator('[data-act=preset][data-min="5"]').click();check('duration 5',page.evaluate('duration===5'))
  page.locator('[data-act=toggleTimer]').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})");check('start',page.evaluate('db.timer.running'));page.wait_for_timeout(1100);page.locator('[data-act=toggleTimer]').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})");check('pause',page.evaluate('!db.timer.running&&currentElapsed()>0'));page.locator('[data-act=toggleTimer]').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})");check('resume',page.evaluate('db.timer.running'))
  page.locator('#noteForm textarea').fill('Lembrar depois');page.locator('#noteForm button').click();check('thought saved while running',page.evaluate("db.timer.running&&db.notes.some(n=>n.text==='Lembrar depois')"))
  page.locator('[data-rfc-fold=focus-mode] summary').click();page.locator('[data-act=clockView][data-view=hidden]').click();check('hidden clock',page.evaluate("db.adhd.clockView==='hidden'&&!/\\d/.test(document.getElementById('clock').textContent)"))
  n=page.evaluate('db.sessions.length');page.locator('[data-act=finishTimer]').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})");check('finish single record',page.evaluate('!db.timer&&db.sessions.length=== '+str(n+1)))
  page.evaluate("go('courses')");check('two real courses',page.locator('.rfc-course-button').count()==2);check('course details',page.locator('.rfc-course-detail').count()==1)
  page.locator('.rfc-course-button').nth(1).click();check('selection',page.locator('.rfc-course-head h2').inner_text().startswith('Prefeitura'));page.locator('#rfcSubject').select_option('Legislação');check('subject filter',page.locator('.rfc-topic').count()==2);page.locator('#rfcStatus').select_option('done');check('status filter',page.locator('.rfc-topic').count()==1);page.locator('#rfcStatus').select_option('all');page.locator('#rfcSubject').select_option('all');page.locator('#rfcSearch').fill('coesao');check('accent insensitive search',page.locator('.rfc-topic').count()==1);page.locator('#rfcSearch').fill('')
  old_reviews=page.evaluate("db.tasks.filter(t=>t.type==='review').length");page.locator('.rfc-topic [data-topic-status]').last.select_option('studied');check('native automatic revisions',page.evaluate("db.tasks.filter(t=>t.type==='review').length")==old_reviews+4);check('status saved',page.evaluate("db.topics.some(t=>t.course===RFC.selectedCourse&&t.status==='studied')"))
  page.evaluate(fixture);page.evaluate("go('courses')")
  page.locator('.rfc-course-button').nth(1).click()
  captures=ROOT/'rfc-captures';captures.mkdir(exist_ok=True)
  for w,h in [(320,640),(390,844),(820,1180),(1024,768),(1440,900)]:
   page.set_viewport_size({'width':w,'height':h})
   for name in ['routine','focus','courses']:
    page.evaluate('(n)=>go(n)',name)
    check(f'{w} {name} no overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
   if w in [390,820,1440]:
    for name in ['home','calendar','week','routine','focus','courses']:
     page.evaluate('(n)=>go(n)',name);page.evaluate('document.fonts.ready');page.screenshot(path=str(captures/f'{name}_{w}.png'),full_page=True)
  page.evaluate("RFC.resetView();db=fresh();save();go('courses')")
  check('empty course state',page.locator('.rfc-courses-empty').count()==1);page.locator('[data-rfc=new-course]').click();check('native course dialog',page.locator('#dialog').is_visible());page.locator('#f-name').fill('Novo concurso');page.locator('#modalForm button[type=submit]').click();check('new course',page.evaluate("db.courses.length===1&&db.courses[0].name==='Novo concurso'"));check('valid model',page.evaluate('validateBackup(db)'));page.locator('[data-act=newTopic]').click();page.locator('#f-subject').fill('Português');page.locator('#f-name').fill('Interpretação');page.locator('#modalForm button[type=submit]').click();check('native topic creation',page.evaluate("db.topics.some(t=>t.name==='Interpretação')"));page.locator('[data-act=studyTopic]').click();check('native topic focus link',page.evaluate("page==='focus'&&focusTopic===db.topics[0].id"))
  page.evaluate(fixture)
  check('REV02 energy three visual choices',page.locator('.rfc-energy-level').count()==3)
  progress=page.locator('.rfc-ritual-group > .rfc-ritual [role=progressbar]')
  check('ritual progress initial',progress.get_attribute('aria-valuenow')=='1')
  page.locator('[data-ritual=start-goodnotes]').check();check('ritual progress updates',progress.get_attribute('aria-valuenow')=='2')
  page.locator('[data-act=recoverRest]').click();check('rest pressed semantics',page.locator('[data-act=recoverRest]').get_attribute('aria-pressed')=='true')
  page.locator('[data-act=recoverRest]').click();check('rest deselection semantics',page.locator('[data-act=recoverRest]').get_attribute('aria-pressed')=='false')
  page.evaluate("go('focus')");check('idle finish hidden',page.locator('[data-act=finishTimer]').is_hidden());check('idle discard hidden',page.locator('[data-act=cancelTimer]').is_hidden())
  setup=page.locator('[data-ui-fold=focus-setup]')
  if not setup.evaluate('e=>e.open'):setup.locator('summary').click()
  page.locator('[data-act=preset][data-min="15"]').click();check('setup survives duration change',setup.evaluate('e=>e.open'))
  page.locator('[data-act=toggleTimer]').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})");check('active save and discard available',page.locator('[data-act=finishTimer]').is_visible() and page.locator('[data-act=cancelTimer]').is_visible());page.locator('[data-act=toggleTimer]').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})");check('paused controls available',page.locator('[data-act=finishTimer]').is_visible() and not page.evaluate('db.timer.running'))
  page.once('dialog',lambda d:d.dismiss());page.locator('[data-act=cancelTimer]').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})");check('cancel confirmation protects session',page.evaluate('!!db.timer'))
  page.once('dialog',lambda d:d.accept());page.locator('[data-act=cancelTimer]').click();page.evaluate("navigator.locks.request('meus-mapas-foco-timer-v1',()=>{})");check('discard returns idle',page.evaluate('!db.timer') and page.locator('[data-act=finishTimer]').is_hidden())
  page.evaluate("go('courses')");page.set_viewport_size({'width':390,'height':844});check('mobile select replaces list',page.locator('#rfcCourseSelect').is_visible() and page.locator('.rfc-course-button').first.is_hidden());page.locator('#rfcCourseSelect').select_option(index=1);check('mobile selector native state',page.evaluate('RFC.selectedCourse===db.courses[1].id'));check('mobile selector focus',page.locator('#rfcCourseSelect').evaluate('e=>document.activeElement===e'));check('coverage segments',page.locator('.rfc-cover-bar i').count()==2 and page.locator('.rfc-cover-legend span').count()==3)
  page.locator('#rfcSearch').fill('nao existe');check('search result count',page.locator('.rfc-filter-results [role=status]').inner_text()=='0 de 4 tópicos');page.locator('[data-rfc=clear-filters]').click();check('clear filters restores all',page.locator('.rfc-topic').count()==4 and page.locator('#rfcSearch').input_value()=='');check('clear restores search focus',page.locator('#rfcSearch').evaluate('e=>document.activeElement===e'));check('model still valid',page.evaluate('validateBackup(db)'))
  page.set_viewport_size({'width':820,'height':1180});page.evaluate("go('focus')");check('tablet focus two columns',page.locator('.focus-layout').evaluate("e=>getComputedStyle(e).gridTemplateColumns.split(' ').length===2"));page.locator('[data-act=minimal]').click();check('immersive preserves timer',page.locator('#clock').is_visible());page.keyboard.press('Escape');check('escape exits immersive',page.evaluate('!minimal'))
  # Native persistence and offline shell are added to the prototype checks.
  check('native storage preserves model',page.evaluate("JSON.parse(localStorage.getItem(KEY)).courses.length===2"))
  ctx.set_offline(True);page.reload(wait_until='domcontentloaded');page.evaluate("go('courses')")
  check('offline courses intact',page.evaluate('db.courses.length===2') and page.locator('.rfc-course-detail').is_visible())
  page.evaluate("go('routine')")
  check('offline routine layout',page.locator('.rfc-grid').is_visible())
  check('zero JS errors',not errors)
  ctx.close();b.close()
finally:srv.shutdown()
print(f'V2.7.1 RFC: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
