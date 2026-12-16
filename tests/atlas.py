"""Atlas candidate contracts: synthetic records only; no real account or network."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
from progress_navigation import progress_click
import os, json, hashlib
ROOT=Path(__file__).resolve().parents[1]
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=srv.serve_forever,daemon=True).start()
checks=[]
ART_SHA={"assets/atlas-medals/01.svg":"8148526bb28d7e4b422c0fdcefe4e8b6c67558036125cd46e5e17c46cd406907","assets/atlas-medals/02.svg":"2be368564d9e3f219e4f4c11cbc1e522b7cefb51e2c8b3d908e0433bc5580414","assets/atlas-medals/03.svg":"ed9fae2f575e98ef5aed3d31082062f338c9895d239ae491f4e5e7b06670ab71","assets/atlas-medals/04.svg":"3c0ddf91cc6c98b11b9694cbffdd5204b183d8e785967ebff380a9b6abb68ea1","assets/atlas-medals/05.svg":"c85d2d3694f89c0f3debc1bcc3736305e08c38015ba029cd6d7945224f386cd9","assets/atlas-medals/06.svg":"27bf884b392a1bf3708e212d0c42b03e1c320d5eca07b11b660ec6eb50a04610","assets/atlas-medals/07.svg":"669de10d1ee84137f918a5471b7e7a48a290c84457a0af66957e5e76a6f5b150","assets/atlas-medals/08.svg":"2d9ec96fb8edcd5ff893d10d8339dccc4408ec662ac255a2e8dec3c0bc16daf2","assets/atlas-medals/09.svg":"198ef72a865c26c51988146516fa835abf8c628bdfe6f4d362bb6f5d74bfc2c1","assets/atlas-medals/10.svg":"9e39977e8e3de06074a048da0ebc2d7a032c38e08be653152e3c93dd1e549a1c","assets/atlas-medals/11.svg":"826696a7196f61cd50e1f2511b5f884c8b3465481eecfc69c9bb1fad4b2a5a21","assets/atlas-medals/12.svg":"db1a952ffcf7707a9685cc8d27ac88ffc0ccbd23d2a9a8ff8aa61e00951d6a8b","assets/atlas-medals/13.svg":"a9a432eff3a41704862e7b128211d141fff3e68df4c3ec56a00d195db240ff57","assets/atlas-medals/14.svg":"7e2ba43f6767ebb4ec147c635affa16929d82c740a51afeba7a2c7412790e0bd","assets/atlas-medals/15.svg":"9b5841af6db2248086d77e3581a95df862921a993ae3d7d5768cd81d187dcce0","assets/atlas-medals/16.svg":"cb818480c7ff3dfbd5b189df33303adfbf8e796181fe30ecc6ddc94ed5453404","assets/atlas-medals/17.svg":"e1b02cc5cb87266e382e32fd5594e05deb1526ed2bd2a8bbe1e7b638d9be9223","assets/atlas-medals/18.svg":"97946ae1ab6e63d243d240e4b9cf13802cd43ab1d369e3306c38d03e93d2bba8","assets/atlas-medals/19.svg":"8929f77ed7d7688ab34b1826bc95c50b31f0d96eead1bbed790105feb58637a0","assets/atlas-medals/20.svg":"f303e5c7732458e4db79147581833ea43ef9a7eeaba5bfb52565eb7c8163a80e","assets/atlas-medals/21.svg":"dd030e55e50ac77d6dd4eefab85c5a8a9241e675c6b484cd72fd917a0b179183","assets/atlas-medals/22.svg":"2cde8ca8751befdbdff6153b1735a661d74edd6107b810c93affc1c5a22e7f1f","assets/atlas-medals/23.svg":"cba14975c6cc218d3a0158c8304362d9d71565343bca87cf8133c90fc3095c0c","assets/atlas-medals/24.svg":"b1efe9867fe5bcdeb0fc254a74af966929b47aa8abfbffa406fac871e578ee90"}
for path,expected in ART_SHA.items():
    assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==expected, ('Arte original divergente',path)
def check(name,ok):
    assert ok,name
    checks.append(name)
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
        ctx=browser.new_context(viewport={'width':1280,'height':900})
        ctx.route('https://**/*',lambda r:r.abort())
        page=ctx.new_page()
        errs=[]
        page.on('pageerror',lambda e:errs.append(str(e)))
        page.goto(f'http://127.0.0.1:{srv.server_port}/')
        page.wait_for_function('!!navigator.serviceWorker.controller')
        check('atlas scripts available',page.evaluate('!!window.FocoAtlas && !!window.FocoAtlasEngine'))
        check('legacy defaults accepted',page.evaluate('validateBackup(fresh()) && !FocoAtlasEngine.config(fresh()).enabled'))
        check('malformed extension rejected',page.evaluate('!validateBackup({...fresh(),atlasV3:{v:1,enabled:true}})'))
        check('legacy catalog unchanged',page.evaluate('FocoJourney.medals.length===24&&FocoJourney.identities.length===6&&FocoJourney.specializations.length===6&&FocoJourney.missions.length===5'))
        page.evaluate("""()=>{db.rewards23={enabled:true,feedback:true,visual:true,home:true};save();go('stats')}""")
        progress_click(page,'[data-final=stats-tab][data-value=journey]')
        check('opt-in visible',page.locator('[data-atlas=enable]').is_visible())
        check('original journey retained before activation',page.locator('#journey26').is_visible())
        page.locator('[data-atlas=enable]').click()
        check('atlas enabled via UI',page.evaluate('db.atlasV3.enabled&&validateBackup(db)'))
        check('catalog counts and unique IDs',page.evaluate('Object.values(FocoAtlas.checks()).every(Boolean)'))
        arts=page.evaluate("()=>['medals','identities','specs','specials'].flatMap(k=>FocoAtlas.catalog()[k].filter(x=>!x.legacy).map(x=>FocoAtlas.svg(x)))")
        check('114 provisional art designs exactly match approved source',len(arts)==114 and hashlib.sha256(json.dumps(arts,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()=='719a4ec4d4c6e0bec58a47771de24b8215e279df1e4d722dd4801a8fc2969611')
        check('15 minute mission uses post-accept time on an already studied date',page.evaluate("""()=>{const d={...fresh(),atlasV3:{...FocoAtlasEngine.defaults(),enabled:true},sessions:[{id:'pre',date:today(),created:1,seconds:120,course:'',topic:''}]};d.atlasV3=FocoAtlasEngine.begin(d,'pace15',2,'test-day-min');d.sessions.push({id:'post',date:today(),created:3,seconds:900,course:'',topic:''});return FocoAtlasEngine.missionProgress(d).value===1}"""))
        check('ten atlas tabs including specials',page.locator('#atlasGlobalNav button').count()==10 and page.locator('#atlasGlobalNav [data-value=specials]').count()==1)
        progress_click(page,'#atlasGlobalNav [data-value=missions]')
        page.locator('#atlasObjective').select_option('Avançar no edital')
        check('goal-specific missions',page.locator('#atlasPanel').get_by_text('Ponto no mapa',exact=True).count()>0 and page.locator('#atlasPanel .atlas-item').get_by_text('Começo possível',exact=True).count()==0)
        page.locator('[data-atlas=mission-clear]').click()
        progress_click(page,'#atlasGlobalNav [data-atlas=tab][data-value=missions]')
        page.locator('#atlasMissionQuery').fill('Começo possível')
        check('search result visible',page.locator('#atlasPanel').get_by_text('Começo possível',exact=True).count()>=1)
        page.locator('[data-atlas=accept][data-value=start]').first.click()
        check('mission persisted',page.evaluate("db.atlasV3.mission?.id==='start'"))
        check('legacy mission cannot run concurrently',page.evaluate("!FocoJourney.accept('one')"))
        page.evaluate("""()=>{window.fixtureSession=(id,seconds,course='',topic='',kind='study',date=today(),created=Date.now())=>({id,date,seconds,course,topic,studyKind:kind,created,label:'Fixture',manual:true});db.sessions.push(fixtureSession('s1',300));save();render()}""")
        check('one XP per liquid minute',page.evaluate('FocoJourney.progress().xp===5&&FocoAtlas.catalog().xp===5'))
        check('mission completed on real saved session',page.evaluate('FocoAtlasEngine.missionProgress(db).done'))
        page.locator('[data-atlas=archive]').click()
        check('archived once',page.evaluate("db.atlasV3.completed.length===1&&db.atlasV3.completed[0].id==='start'&&!db.atlasV3.mission"))
        page.evaluate("""()=>{db.courses=[{id:'c1',name:'Concurso 1',board:'FUNDATEC',role:'Arquiteto',exam:today()},{id:'c2',name:'Concurso 2',board:'FUNDATEC',role:'Arquiteto',exam:''}];db.topics=[{id:'t1',course:'c1',name:'Legislação',subject:'Direito',material:'',weight:3,difficulty:3,status:'studied',reviewCreated:false},{id:'t2',course:'c2',name:'Legislação',subject:'Direito',material:'',weight:3,difficulty:3,status:'studied',reviewCreated:false}];db.sessions.push(fixtureSession('s2',1200,'c1','t1'),fixtureSession('s3',1200,'c1','t1'),fixtureSession('s4',1200,'c1','t1','review'),fixtureSession('s5',3600,'c2','t2'));save();render()}""")
        progress_click(page,'#atlasGlobalNav [data-atlas=tab][data-value=campaigns]')
        page.locator('#atlasCourse').select_option('c1')
        page.locator('[data-atlas=activate]').click()
        page.locator('#atlasGoals [name=minutes]').fill('60')
        page.locator('#atlasGoals [name=sessions]').fill('3')
        page.locator('#atlasGoals [name=reviews]').fill('1')
        page.locator('#atlasGoals button[type=submit]').click()
        check('campaign criteria separate same-name topics',page.evaluate("FocoAtlasEngine.campaign(db,'c1').done===5&&FocoAtlasEngine.campaign(db,'c2').done<5"))
        check('expedition matches course and topic IDs',page.evaluate("FocoAtlasEngine.expedition(db,'c1','t1').done&&!FocoAtlasEngine.expedition(db,'c2','t2').done&&FocoAtlasEngine.expedition(db,'c2','t1')===null"))
        check('specials derived and XP unchanged',page.evaluate("FocoAtlas.catalog().metrics.campaigns===1&&FocoAtlas.catalog().metrics.exp===1&&FocoAtlas.catalog().xp===125"))
        progress_click(page,'#atlasGlobalNav [data-atlas=tab][data-value=missions]')
        page.locator('#atlasMissionQuery').fill('Três obstáculos superados')
        page.locator('[data-atlas=accept][data-value=errdone3]').click()
        page.evaluate("""()=>{db.errors.push({id:'e1',title:'Teste',course:'c1',topic:'t1',reason:'other',correction:'A',date:today(),resolved:true});save();db.errors[0].resolved=false;save();db.errors[0].resolved=true;db.errors[0].correction='B';save();render()}""")
        check('same error toggled or edited counts once',page.evaluate('FocoAtlasEngine.missionProgress(db).value===1'))
        page.locator('[data-atlas=dismiss]').click()
        progress_click(page,'#atlasGlobalNav [data-atlas=tab][data-value=gallery]')
        page.locator('[data-atlas=family][data-value=identities]').click()
        page.locator('#atlasQuery').fill('Origem')
        page.locator('[data-atlas=detail][data-value=identity-1]').click()
        page.locator('[data-atlas=favorite][data-value=identity-1]').click()
        check('original identity selectable in new collection',page.evaluate("db.atlasV3.identity==='identity-1'&&validateBackup(db)"))
        progress_click(page,'#atlasGlobalNav [data-atlas=tab][data-value=studio]')
        with page.expect_download() as dl:
            page.locator('[data-atlas=export-art]').first.click()
        check('SVG exported',dl.value.suggested_filename.endswith('.svg'))
        progress_click(page,'#atlasGlobalNav [data-atlas=tab][data-value=audit]')
        check('validation pane visible',page.locator('#atlasPanel').get_by_text('Validação interna',exact=True).is_visible())
        with page.expect_download() as dl:
            page.locator('[data-atlas=audit-export]').click()
        check('diagnostic exported',dl.value.suggested_filename.endswith('.json'))
        raw=page.evaluate('JSON.stringify(db.atlasV3)')
        page.reload()
        page.wait_for_function('!!window.FocoAtlas')
        check('persistent atlas state after reload',page.evaluate('JSON.stringify(db.atlasV3)')==raw)
        check('compact home preserved',page.locator('#rewardHome .atlas-home-next').is_visible())
        page.locator('[data-atlas-home=true]').click()
        check('home shortcut opens Atlas',page.locator('#focoAtlas').is_visible())
        check('single global navigation',page.locator('#content .atlas-unified-nav').count()==1 and page.locator('#focoAtlas .atlas-tabs').count()==0)
        for width in [320,390,768,1024,1440]:
            page.set_viewport_size({'width':width,'height':900})
            for tab in ['map','missions','gallery','campaigns','expeditions','compass','history','specials','studio','audit']:
                progress_click(page,f'#atlasGlobalNav [data-atlas=tab][data-value={tab}]')
                check(f'{width}px {tab} visible and no page overflow',page.locator('#atlasPanel').is_visible() and page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
        ctx.set_offline(True)
        page.reload()
        page.wait_for_function('!!window.FocoAtlas')
        check('offline atlas state retained',page.evaluate('db.atlasV3.enabled&&db.atlasV3.completed.length===1'))
        ctx.set_offline(False)
        check('no JavaScript exceptions',not errs)
        browser.close()
finally:
    srv.shutdown()
print(f'Atlas: {len(checks)}/{len(checks)} checks passed')
