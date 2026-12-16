"""Atlas visual restoration: before/after render, canonical geometry, real controls and immutable study state."""
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
import json,os
from playwright.sync_api import sync_playwright
from progress_navigation import progress_click
ROOT=Path(__file__).resolve().parents[1]
BASE=Path(os.environ['ATLAS_VISUAL_BASE'])
OUT=ROOT/'atlas-visual-captures';OUT.mkdir(exist_ok=True)
checks=[];records=[];errors=[]
def check(n,v):
    checks.append({'control':n,'pass':bool(v)})
def server(root):
    s=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(root)))
    Thread(target=s.serve_forever,daemon=True).start();return s
servers=[server(BASE),server(ROOT)]
pages=['home','focus','calendar','week','routine','courses','cycle','reviews','errors','stats','settings','more']
tabs=['map','missions','gallery','campaigns','expeditions','compass','history','specials','studio','audit']
sizes=[(320,640),(390,844),(820,1180),(1024,768),(1194,834),(1440,900),(1920,1080)]
def fixture(pg,kind):
    pg.evaluate("""kind=>{db=fresh();FocoFinal.reset();RFC.resetView();db.rewards23={enabled:true,feedback:false,visual:true,home:true};db.atlasV3={...FocoAtlasEngine.defaults(),enabled:true};if(kind!=='empty'){db.courses=[{id:'av-c1',name:'Concurso de referência',board:'FUNDATEC',role:'Arquiteto',exam:''},{id:'av-c2',name:'Segundo concurso',board:'FUNDATEC',role:'Arquiteto',exam:''}];db.topics=[{id:'av-t1',course:'av-c1',name:'Legislação',subject:'Direito',material:'',weight:3,difficulty:3,status:'studied',reviewCreated:false},{id:'av-t2',course:'av-c1',name:'Conhecimentos específicos',subject:'Arquitetura',material:'',weight:3,difficulty:3,status:'new',reviewCreated:false}];let n=kind==='advanced'?120:8;db.sessions=Array.from({length:n},(_,i)=>({id:'av-s'+i,date:plusDays(today(),-Math.floor(i/3)),seconds:kind==='advanced'?3600:900,course:'av-c1',topic:'av-t1',studyKind:i%4===0?'review':'study',created:Date.now()-i*86400000,label:'Fixture',manual:true}));}save();go('home')}""",kind)
def snap(pg,stage,kind,w,name):
    folder=OUT/stage/kind/str(w);folder.mkdir(parents=True,exist_ok=True)
    pg.evaluate('document.fonts.ready')
    pg.evaluate('window.scrollTo(0,0)')
    pg.screenshot(path=str(folder/(name+'.png')),animations='disabled',timeout=20000)
    data=pg.evaluate("""()=>{const vis=e=>!!e.getClientRects().length&&!e.closest('[hidden]'),sel=['#content','.atlas-today-grid','.home-approved-left','.ed-hero-metric','.atlas-today-energy','#rewardHome','.atlas-today-mission','.atlas-map-hero','.atlas-hero-art .atlas-art-button','.atlas-route','.atlas-collection-grid','.atlas-exp-layout','#atlasGlobalNav','.atlas-page-head'];return {scroll:document.documentElement.scrollWidth,width:innerWidth,font:getComputedStyle(document.getElementById('content')).fontFamily,geometry:Object.fromEntries(sel.flatMap(s=>{const e=document.querySelector(s);if(!e||!vis(e))return [];const r=e.getBoundingClientRect(),c=getComputedStyle(e);return [[s,{x:r.x,y:r.y,w:r.width,h:r.height,cols:c.gridTemplateColumns,gap:c.gap}]]})),visibleAtlasControls:[...document.querySelectorAll('#focoAtlas button,#atlasGlobalNav button,.atlas-today-grid button')].filter(e=>vis(e)&&!e.disabled).map(e=>({label:e.innerText||e.getAttribute('aria-label'),w:e.getBoundingClientRect().width,h:e.getBoundingClientRect().height}))}}""")
    records.append({'stage':stage,'fixture':kind,'width':w,'screen':name,**data})
    if stage=='after':
        check(f'{kind} {w} {name} no overflow',data['scroll']<=w+1)
        check(f'{kind} {w} {name} Archivo','Archivo' in data['font'])
        if name.startswith('atlas_'):
            check(f'{kind} {w} {name} touch targets',all(x['h']>=43.9 and x['w']>=43.9 for x in data['visibleAtlasControls']))
    return data
def nav(pg,stage,k):
    if stage=='after':
        progress_click(pg,'#atlasGlobalNav [data-value='+k+']')
    else:
        pg.locator('#focoAtlas .atlas-tabs [data-value='+k+']').click()
    pg.evaluate('window.scrollTo(0,0)')
try:
  with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    for stage,sv in zip(['before','after'],servers):
      ctx=browser.new_context(viewport={'width':1440,'height':900},timezone_id='America/Sao_Paulo',reduced_motion='reduce')
      ctx.route('https://**/*',lambda r:r.abort())
      pg=ctx.new_page();pg.on('pageerror',lambda e:errors.append(str(e)))
      pg.goto(f'http://127.0.0.1:{sv.server_port}/');pg.wait_for_function('!!navigator.serviceWorker.controller')
      for kind in ['empty','mid','advanced']:
        fixture(pg,kind)
        for w,h in sizes:
          if kind=='advanced' and w not in [390,1440]:continue
          pg.set_viewport_size({'width':w,'height':h})
          for name in (pages if kind!='advanced' else ['home','focus','stats']):
            pg.evaluate('(n)=>go(n)',name);data=snap(pg,stage,kind,w,name)
            if stage=='after' and name=='home':
              g=data['geometry']
              check(f'H01 {kind} {w} independent cards',all(k in g for k in ['.atlas-today-grid','.home-approved-left','.ed-hero-metric','.atlas-today-energy','#rewardHome','.atlas-today-mission']))
              check(f'H06 {kind} {w} distinct mission and identity',pg.locator('#rewardHome .atlas-today-identity').count()==1 and pg.locator('.atlas-today-mission').count()==1 and pg.locator('#rewardHome .atlas-today-mission').count()==0)
              check(f'H07 {kind} {w} next art',pg.locator('#rewardHome .atlas-home-next img').count()>=1)
              check(f'H02 {kind} {w} one native quick action',pg.locator('.atlas-today-main [data-daily=quick]').count()==1 and pg.locator('.atlas-today-main [data-daily=quick]').is_visible())
              check(f'H03 {kind} {w} native energy choices',pg.locator('.atlas-today-energy [data-energy=low]').count()==1 and pg.locator('.atlas-today-energy [data-energy=normal]').count()==1 and pg.locator('.atlas-today-energy [data-energy=high]').count()==1)
              check(f'H04 {kind} {w} three metric cells',pg.locator('.atlas-today-status > div').count()==3)
              check(f'H05 {kind} {w} queue independent',pg.locator('.atlas-today-queue').is_visible())
              check(f'H08 {kind} {w} mission navigation',pg.locator('.atlas-today-mission [data-atlas-home=missions]').count()>=1)
              check(f'H09 {kind} {w} distinct journey/gallery links',pg.locator('#rewardHome [data-atlas-home=true]').count()==1 and pg.locator('#rewardHome [data-atlas-home=gallery]').count()==1)
              check(f'H10 {kind} {w} complementary controls',pg.locator('.home-approved-folds [data-ui-fold=home-routine]').count()==1)
              check(f'H11 {kind} {w} resume control',pg.locator('.atlas-today-resume #routineNext').count()==1 and pg.locator('.atlas-today-resume summary').is_visible())
              if w>=1194:
                cols=[float(x.replace('px','')) for x in g['.atlas-today-grid']['cols'].split()]
                check(f'H01 {kind} {w} column ratio',len(cols)==2 and abs(cols[0]/cols[1]-1.45)<.03)
              else:
                check(f'H02 {kind} {w} real quick start',pg.locator('.daily-action [data-daily=quick]').is_visible())
          pg.evaluate("go('stats')")
          if stage=='before':progress_click(pg,'[data-final=stats-tab][data-value=journey]')
          raw=pg.evaluate('JSON.stringify(db)')
          for tab in tabs:
            if stage=='before' and tab=='specials':continue
            nav(pg,stage,tab)
            if stage=='after' and tab=='gallery':
              pg.locator('[data-atlas=family][data-value=medals]').click()
              pg.locator('[data-atlas=gallery-clear]').click()
              pg.locator('#atlasGalleryMode').select_option('grid')
            data=snap(pg,stage,kind,w,'atlas_'+tab)
            if stage=='after' and tab=='map':
              check(f'J04 {kind} {w} legacy summary hidden',pg.locator('#rewardProgress > .reward-level').is_hidden())
              check(f'J05 {kind} {w} 3 regions / 18 nodes',pg.locator('.atlas-route').count()==3 and pg.locator('.atlas-route-node').count()==18)
              check(f'J07 {kind} {w} one identity current',pg.locator('.atlas-route-node.atlas-current').count()==1)
              check(f'J08 {kind} {w} future states',pg.locator('.atlas-route-node.atlas-future').count()==18-pg.evaluate('FocoAtlas.catalog().identities.filter(x=>x.value>=x.target).length'))
              check(f'J01 {kind} {w} title and preferences',pg.locator('.atlas-page-head [data-atlas=prefs]').is_visible())
              check(f'J02 {kind} {w} hero',pg.locator('.atlas-map-hero').is_visible())
              check(f'J06 {kind} {w} milestone circles',pg.locator('.atlas-route .atlas-dot').count()==18)
              check(f'J09 {kind} {w} three region labels',pg.locator('.atlas-phase h3').all_text_contents()==['Expedição inicial','Territórios avançados','Horizontes do atlas'])
              check(f'J10 {kind} {w} choose identity',pg.locator('[data-atlas=choose-identity]').is_visible())
              check(f'J11 {kind} {w} missions action',pg.locator('.atlas-map-hero [data-value=missions]').is_visible())
              check(f'J12 {kind} {w} XP separate from route',pg.locator('.atlas-map-hero [role=progressbar]').count()==1 and pg.locator('.atlas-next-territory [role=progressbar]').count()<=1)
              check(f'J13 {kind} {w} showcase',pg.locator('#atlasPanel').get_by_text('Vitrine pessoal',exact=True).is_visible())
              check(f'J14 {kind} {w} next specialization',pg.locator('[data-atlas=open-specs]').is_visible())
              check(f'J16 {kind} {w} unified navigation',pg.locator('#atlasGlobalNav').count()==1 and pg.locator('#focoAtlas .atlas-tabs').count()==0)
              check(f'J03 {kind} {w} art and caption contained without overlap',pg.locator('.atlas-hero-art').evaluate("""e=>{const b=e.querySelector('.atlas-art-button'),a=b.querySelector('.atlas-art'),c=e.querySelector('.atlas-caption'),r=e.closest('.atlas-map-hero').getBoundingClientRect(),q=b.getBoundingClientRect(),i=a.getBoundingClientRect(),t=c.getBoundingClientRect();return i.width>0&&i.height>0&&i.top>=q.top-1&&i.bottom<=q.bottom+1&&i.left>=q.left-1&&i.right<=q.right+1&&t.top>=q.bottom+8&&t.bottom<=r.bottom+1&&q.top>=r.top-1&&q.right<=r.right+1&&q.left>=r.left-1}"""))
              if w>=1440:
                check(f'J03 {kind} {w} hero dimensions',abs(data['geometry']['.atlas-hero-art .atlas-art-button']['w']-176)<1 and abs(data['geometry']['.atlas-hero-art .atlas-art-button']['h']-208)<1)
                check(f'J05 {kind} {w} six columns',len(data['geometry']['.atlas-route']['cols'].split())==6)
            if stage=='after' and tab=='gallery' and w>=1440:
              check(f'AV collection {kind} {w} four columns',len(data['geometry']['.atlas-collection-grid']['cols'].split())==4)
            if stage=='after' and tab=='specials':
              check(f'AV {kind} {w} specials 12',pg.locator('.atlas-special-grid .atlas-collect').count()==12)
          check(f'{stage} {kind} {w} UI navigation does not modify records',pg.evaluate('JSON.stringify(db)')==raw)
        if stage=='after':
          nav(pg,stage,'map')
          opener=pg.locator('.atlas-route [data-value=identity-1]')
          opener.click()
          check('J15 modal opens in current map',pg.locator('#atlasDetail').is_visible() and pg.locator('.atlas-percurso').count()==1)
          pg.keyboard.press('Escape')
          check('J15 Escape and focus restored',pg.locator('#atlasDetail').count()==0 and opener.evaluate('e=>document.activeElement===e'))
          nav(pg,stage,'gallery');pg.locator('#atlasQuery').fill('Origem')
          pg.locator('[data-atlas=family][data-value=identities]').click()
          pg.locator('#atlasQuery').fill('Origem')
          pg.locator('#atlasPanel [data-atlas=detail][data-value=identity-1]').click()
          pg.locator('#atlasDetail [data-atlas=close-detail]').click()
          check('J15 filter retained',pg.locator('#atlasQuery').input_value()=='Origem')
      if stage=='after':
        pg.set_viewport_size({'width':390,'height':844})
        fixture(pg,'mid')
        check('special states actual viewport',pg.evaluate('innerWidth')==390)
        pg.locator('.atlas-today-resume summary').click()
        pg.locator('#atlasNextStep').fill('Continuar na página 12')
        pg.locator('#routineNext button').click()
        check('H11 native save and validation',pg.evaluate("routineDay().next==='Continuar na página 12'&&validateBackup(db)"))
        pg.reload(wait_until='domcontentloaded');pg.wait_for_function('!!window.FocoAtlas')
        check('H11 native reload',pg.evaluate("routineDay().next==='Continuar na página 12'"))
        pg.evaluate("go('home')")
        pg.evaluate("db.rewards23.visual=false;db.atlasV3.numbers=false;save();go('home')")
        check('visual preference respected on Today',pg.locator('#rewardHome img').count()==0)
        snap(pg,stage,'visual_off',390,'home')
        pg.evaluate("go('stats')");nav(pg,stage,'map')
        check('visual preference respected on map',pg.locator('#atlasPanel img').count()==0)
        snap(pg,stage,'visual_off',390,'atlas_map')
        pg.evaluate("db.rewards23.home=false;save();go('home')")
        check('home preference preserved',pg.locator('#rewardHome').count()==0 and pg.locator('.atlas-today-grid').count()==1)
        pg.evaluate("db.rewards23.home=true;db.rewards23.visual=true;db.atlasV3.numbers=true;save();go('home')")
        # Activate a genuine mission and capture, then add only synthetic session.
        pg.evaluate("db.atlasV3=FocoAtlasEngine.begin(db,'start',Date.now(),'av-mission');save();go('home')")
        snap(pg,stage,'mission_active',390,'home')
        pg.evaluate("db.sessions.push({id:'av-extra',date:today(),seconds:300,course:'',topic:'',studyKind:'study',created:Date.now(),label:'Fixture',manual:true});save();render()")
        snap(pg,stage,'mission_complete',390,'home')
        check('mission completion from saved session',pg.evaluate('FocoAtlasEngine.missionProgress(db).done'))
        pg.evaluate("go('stats')");nav(pg,stage,'map')
        ctx.set_offline(True);pg.reload(wait_until='domcontentloaded');pg.wait_for_function('!!window.FocoAtlas')
        check('offline state retained',pg.evaluate('db.atlasV3.enabled&&validateBackup(db)'))
        ctx.set_offline(False)
      ctx.close()
    browser.close()
  check('no page errors',not errors)
finally:
  for s in servers:s.shutdown()
  (OUT/'measurements.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
  (OUT/'checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2))
  (OUT/'errors.json').write_text(json.dumps(errors,ensure_ascii=False,indent=2))
failed=[x for x in checks if not x['pass']]
print(f'Atlas visual: {len(checks)-len(failed)}/{len(checks)} checks passed')
assert not failed,failed[:30]
