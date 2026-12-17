"""Real browser acceptance of the integrated assets; synthetic isolated profile only."""
import os,json,hashlib,re
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
from progress_navigation import progress_click
ROOT=Path(__file__).resolve().parents[1]
registry=json.loads(re.search(r'const FINAL_ART=Object.freeze\((\{.*?\})\);',(ROOT/'assets/js/atlas-ui.js').read_text()).group(1))
assert len(registry)==114
rev=json.loads((ROOT/'docs/ATLAS_REV07_ART_MANIFEST.json').read_text(encoding='utf-8'))
assert len(rev['sha256'])==352
for v in registry.values():assert hashlib.sha256((ROOT/v['path']).read_bytes()).hexdigest()==v['sha256']
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=srv.serve_forever,daemon=True).start()
checks=[]
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
  ctx=browser.new_context(viewport={'width':1440,'height':900},accept_downloads=True)
  ctx.route('https://**/*',lambda route:route.abort())
  page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(f'http://127.0.0.1:{srv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000)
  page.evaluate("db.rewards23={enabled:true,feedback:false,visual:true,home:true};save();go('stats')")
  progress_click(page,'[data-final=stats-tab][data-value=journey]');page.locator('[data-atlas=enable]').click()
  assert page.evaluate('validateBackup(db)&&FocoAtlas.catalog().xp===0')
  original=page.evaluate('JSON.stringify(db)')
  for offline in (False,True):
   if offline:
    ctx.set_offline(True);page.reload(wait_until='domcontentloaded');page.wait_for_function('!!window.FocoAtlas&&db.atlasV3.enabled');page.evaluate("go('stats')")
   progress_click(page,'#atlasGlobalNav [data-value=map]')
   identity=json.loads((ROOT/'docs/ATLAS_INTEGRATED_MANIFEST.json').read_text(encoding='utf-8'))['identity_art']
   route=page.locator('.atlas-route-node img.atlas-art')
   assert route.count()==18
   assert route.evaluate_all("(imgs)=>imgs.map(i=>i.getAttribute('src'))")==[f'assets/atlas-v5/mini/identity-{i}.webp' for i in range(1,19)]
   assert page.evaluate("""async paths=>{const loaded=await Promise.all(paths.map(async p=>{const i=new Image();i.src=p;await i.decode();return i.naturalWidth===620&&i.naturalHeight===1024}));return loaded.every(Boolean)}""",[x['path'] for x in identity.values()])
   assert page.locator('.atlas-map-hero img.atlas-art').get_attribute('src')=='assets/atlas-v5/mini/identity-1.webp'
   v5=json.loads((ROOT/'docs/ATLAS_INTEGRATED_MANIFEST.json').read_text(encoding='utf-8'))['v5_art'];flat=[[x['path'],*x['size']] for x in v5.values()]+[[x['mini'],*x['mini_size']] for x in v5.values()]
   for start in range(0,len(flat),24):assert page.evaluate("""async a=>(await Promise.all(a.map(async([p,w,h])=>{const i=new Image();i.src=p;await i.decode();return i.naturalWidth===w&&i.naturalHeight===h}))).every(Boolean)""",flat[start:start+24])
   checks.append(f'202/202 V5 artworks and thumbnails decoded {"offline" if offline else "online"}')
   checks.append(f'18/18 current identities decoded {"offline" if offline else "online"}')
   new_medals=json.loads((ROOT/'docs/ATLAS_INTEGRATED_MANIFEST.json').read_text(encoding='utf-8'))['medal_art']
   progress_click(page,'#atlasGlobalNav [data-value=gallery]')
   page.locator('[data-atlas=family][data-value=medals]').click()
   page.locator('[data-atlas=gallery-clear]').click()
   page.locator('#atlasSeries').select_option('original')
   page.locator('#atlasOrder').select_option('catalog')
   while page.locator('.atlas-collection [data-atlas=more]').count(): page.locator('.atlas-collection [data-atlas=more]').click()
   cards=page.locator('.atlas-collection-grid .atlas-item')
   assert cards.count()==24
   for i in range(1,25):
       card=cards.filter(has=page.locator(f'[data-atlas=detail][data-value=medal-{i}]'))
       assert card.count()==1 and card.locator('img.atlas-art').get_attribute('src')==f'assets/atlas-v5/mini/medal-{i}.webp'
   page.locator('#atlasSeries').select_option('extra')
   while page.locator('.atlas-collection [data-atlas=more]').count(): page.locator('.atlas-collection [data-atlas=more]').click()
   cards=page.locator('.atlas-collection-grid .atlas-item')
   assert cards.count()==72
   for i in range(25,97):
       card=cards.filter(has=page.locator(f'[data-atlas=detail][data-value=medal-{i}]'))
       assert card.count()==1 and card.locator('img.atlas-art').get_attribute('src')==f'assets/atlas-v5/mini/medal-{i}.webp'
   assert page.evaluate("""async paths=>(await Promise.all(paths.map(async p=>{const i=new Image();i.src=p;await i.decode();return i.naturalWidth===620&&i.naturalHeight===1024}))).every(Boolean)""",[x['path'] for x in new_medals.values()])
   checks.append(f'44/44 current medals decoded {"offline" if offline else "online"}')
   progress_click(page,'#atlasGlobalNav [data-value=map]')
   for width in (320,390,820,1440):
       page.set_viewport_size({'width':width,'height':900})
       page.locator('.atlas-route [data-value=identity-2]').click()
       dialog=page.locator('#atlasDetail')
       assert dialog.is_visible() and dialog.locator('a[download]').count()==0
       assert dialog.locator('[data-atlas=close-detail]').evaluate('e=>{const r=e.getBoundingClientRect();return Math.abs(r.width-44)<=1&&Math.abs(r.height-44)<=1}')
       assert dialog.evaluate('e=>{const r=e.getBoundingClientRect();return r.width<=innerWidth-23&&e.scrollWidth<=e.clientWidth+1}')
       dialog.locator('[data-atlas=close-detail]').click()
       assert dialog.count()==0
   page.set_viewport_size({'width':1440,'height':900})
   progress_click(page,'#atlasGlobalNav [data-value=studio]')
   page.locator('#atlasStudioEdition').select_option('current')
   for k,count in [('identities',18),('medals',44)]:
    page.locator('#atlasStudioFamily').select_option(k)
    while page.locator('#atlasPanel [data-atlas=studio-more]').count():page.locator('#atlasPanel [data-atlas=studio-more]').click()
    assert page.locator('#atlasPanel .atlas-art-grid img').count()==count
    assert page.locator('#atlasPanel .atlas-art-grid a[download]').count()==count
   page.locator('#atlasStudioEdition').select_option('v5')
   for k,count in [('identities',18),('medals',96),('specs',24),('specials',12)]:
    page.locator('#atlasStudioFamily').select_option(k)
    while page.locator('#atlasPanel [data-atlas=studio-more]').count():page.locator('#atlasPanel [data-atlas=studio-more]').click()
    assert page.locator('#atlasPanel .atlas-art-grid a[download]').count()==count
   page.locator('#atlasStudioEdition').select_option('rev07')
   # Exercise the new studio and both variants, including offline decoding.
   assert page.evaluate("""expected=>['medals','identities','specs','specials'].flatMap(k=>FocoAtlas.catalog()[k]).every(x=>expected.some(y=>y.id===x.id&&y.name===x.name&&y.key===x.key&&y.target===x.target))""",rev['artworks'])
   assert page.evaluate("""expected=>FocoAtlasCatalog.missions.length===expected.length&&FocoAtlasCatalog.missions.every(x=>expected.some(y=>y.id===x.id&&y.name===x.name&&y.key===x.key&&y.target===x.target))""",rev['missions'])
   for edition,suffix in [('rev07','principal'),('alternate','alternativa')]:
    page.locator('#atlasStudioEdition').select_option(edition)
    for k,count in [('medals',96),('identities',18),('specs',24),('specials',12)]:
     page.locator('#atlasStudioFamily').select_option(k)
     while page.locator('#atlasPanel [data-atlas=studio-more]').count():page.locator('#atlasPanel [data-atlas=studio-more]').click()
     imgs=page.locator('#atlasPanel .atlas-art-grid img')
     assert imgs.count()==count,(edition,k,imgs.count())
     assert imgs.evaluate_all("(images,suffix)=>images.every(i=>i.getAttribute('src').endsWith('/'+suffix+'.svg'))",suffix)
   paths=list(rev['sha256'])
   for j in range(0,len(paths),24):
    assert page.evaluate("""async paths=>{const loaded=await Promise.all(paths.map(async p=>{const i=new Image();i.src=p;await i.decode();return i.naturalWidth>0&&i.naturalHeight>0}));return loaded.every(Boolean)}""",paths[j:j+24])
   progress_click(page,'#atlasGlobalNav [data-value=missions]')
   assert page.locator('#atlasPanel .atlas-mission-tile img.atlas-mission-art').count()>0
   while page.locator('#atlasPanel [data-atlas=mission-more]').count():page.locator('#atlasPanel [data-atlas=mission-more]').click()
   tiles=page.locator('#atlasPanel .atlas-mission-tile img.atlas-mission-art')
   mission_art=json.loads((ROOT/'docs/ATLAS_MISSIONS_DRIVE_MANIFEST.json').read_text(encoding='utf-8'))['missions']
   expected={'assets/atlas-v5/mini/mission-'+x['id']+'.webp' for x in mission_art}
   assert tiles.count()==52
   assert set(tiles.evaluate_all("(imgs)=>imgs.map(i=>i.getAttribute('src'))"))==expected
   for start in range(0,52,12):
    assert page.evaluate("""async paths=>{const loaded=await Promise.all(paths.map(async p=>{const i=new Image();i.src=p;await i.decode();return i.naturalWidth===640&&i.naturalHeight===640}));return loaded.every(Boolean)}""",[x['path'] for x in mission_art[start:start+12]])
   for w in (320,390,820,1440):
    page.set_viewport_size({'width':w,'height':900})
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
    assert tiles.evaluate_all("(imgs)=>imgs.every(i=>{const r=i.getBoundingClientRect(),b=i.parentElement.getBoundingClientRect();return r.width>=60&&r.height>=60&&r.width<=b.width+1&&r.height<=b.height+1})")
   page.set_viewport_size({'width':1440,'height':900})
   checks.append(f'52/52 Drive mission artworks decoded {"offline" if offline else "online"}')

   progress_click(page,'#atlasGlobalNav [data-value=studio]')
   page.locator('#atlasStudioEdition').select_option('archive')
   checks.append(f'352/352 REV07 artwork decodes {"offline" if offline else "online"}')
   seen=set()
   for k,count in [('medals',72),('identities',12),('specs',18),('specials',12)]:
    page.locator('#atlasStudioFamily').select_option(k)
    while page.locator('#atlasPanel [data-atlas=studio-more]').count():page.locator('#atlasPanel [data-atlas=studio-more]').click()
    imgs=page.locator('#atlasPanel .atlas-art-grid img');assert imgs.count()==count,(k,imgs.count())
    # Images are lazy-loaded. Exercise the actual gallery as a user would,
    # rather than issuing decode() on dozens of not-yet-loaded elements at once.
    actual=[]
    for index in range(count):
     img=imgs.nth(index)
     src=img.get_attribute('src')
     assert src in {v['path'] for v in registry.values()}, (offline,k,index,src)
     img.scroll_into_view_if_needed(timeout=10000)
     page.wait_for_function("""({index,src})=>{
       const i=document.querySelectorAll('#atlasPanel .atlas-art-grid img')[index];
       return i&&i.getAttribute('src')===src&&i.complete&&i.naturalWidth>0;
     }""",arg={'index':index,'src':src},timeout=10000)
     try:
      decoded=img.evaluate("""async i=>{
        await i.decode();
        return {p:i.getAttribute('src'),w:i.naturalWidth,h:i.naturalHeight};
      }""")
     except Exception as exc:
      raise AssertionError(f'Image decode failed: offline={offline}, family={k}, index={index}, src={src}') from exc
     assert decoded=={'p':src,'w':620,'h':1024}, (offline,k,index,decoded)
     actual.append(decoded)
    assert len({x['p'] for x in actual})==count,(offline,k)
    seen.update(x['p'] for x in actual)
    print(f'{"offline" if offline else "online"} {k}: {len(actual)}/{count} gallery images decoded',flush=True)
    assert page.locator('#atlasPanel .atlas-art-grid a[download]').count()==count
   assert seen=={v['path'] for v in registry.values()}
   assert page.evaluate('JSON.stringify(db)')==original
   checks.append(f'{len(seen)}/114 art renders decoded {"offline" if offline else "online"}')
  assert not errors,errors
  ctx.set_offline(False);browser.close()
finally:srv.shutdown()
print('; '.join(checks))
