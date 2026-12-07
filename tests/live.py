"""Post-deploy verification of the actual GitHub Pages origin; ephemeral browser profile."""
from pathlib import Path
import hashlib, os, time, json, re
from urllib.request import Request, urlopen
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
URL=os.environ.get('FOCO_LIVE_URL','https://saling-vitor.github.io/FocoTDAH/').rstrip('/')+'/'
LOCAL_REHEARSAL=URL.startswith('http://127.0.0.1:')
paths=["assets/atlas-medals/01.svg","assets/atlas-medals/02.svg","assets/atlas-medals/03.svg","assets/atlas-medals/04.svg","assets/atlas-medals/05.svg","assets/atlas-medals/06.svg","assets/atlas-medals/07.svg","assets/atlas-medals/08.svg","assets/atlas-medals/09.svg","assets/atlas-medals/10.svg","assets/atlas-medals/11.svg","assets/atlas-medals/12.svg","assets/atlas-medals/13.svg","assets/atlas-medals/14.svg","assets/atlas-medals/15.svg","assets/atlas-medals/16.svg","assets/atlas-medals/17.svg","assets/atlas-medals/18.svg","assets/atlas-medals/19.svg","assets/atlas-medals/20.svg","assets/atlas-medals/21.svg","assets/atlas-medals/22.svg","assets/atlas-medals/23.svg","assets/atlas-medals/24.svg"]+['assets/js/atlas-catalog.js','assets/js/atlas-engine.js','assets/js/atlas-ui.js','assets/css/atlas.css','index.html','manifest.webmanifest','sw.js','assets/js/app.js','assets/js/interface.js','assets/js/pwa.js','assets/js/daily.js','assets/js/environment.js','assets/js/rewards.js','assets/js/adaptive.js','assets/js/exchange.js','assets/css/exchange.css','assets/css/visual.css','assets/js/spotify.js','assets/css/spotify.css','assets/js/journey.js','assets/css/journey.css','assets/css/usability.css','assets/js/usability.js','assets/js/editorial.js','assets/css/editorial.css','assets/js/rfc.js','assets/css/rfc.css','assets/js/final-editorial.js','assets/css/final-editorial.css','assets/js/consolidation.js','assets/css/consolidation.css','assets/css/design-system/nanquim-tokens.css','assets/css/design-system/nanquim-typography.css','assets/css/design-system/nanquim-materials.css','assets/css/adaptive.css','assets/css/rewards.css','assets/css/update.css','assets/css/environment.css','assets/css/daily.css','assets/css/app.css','assets/css/interface.css','assets/css/pwa.css','assets/brand/logo.svg','assets/brand/pwa-icon-192.png','assets/brand/pwa-icon-512.png','assets/brand/pwa-maskable-512.png','assets/brand/apple-touch-icon.png','assets/fonts/archivo-latin-wght-normal.woff2','assets/fonts/ibm-plex-mono-latin-400-normal.woff2','assets/ui/topographic-lines-v15-48-1.svg','assets/medals/tempo.png','assets/medals/sessoes.png','assets/medals/dias.png','assets/medals/assuntos.png','assets/medals/revisoes.png','assets/fonts/anton-latin-400-normal.woff2','assets/fonts/ibm-plex-mono-latin-500-normal.woff2','assets/js/cloud.js','assets/css/cloud.css']
def sha(data): return hashlib.sha256(data).hexdigest()
assert len(paths)==83 and len(set(paths))==83
paths.extend(["assets/identidades/origem.webp","assets/identidades/explorador.webp","assets/identidades/cartografo.webp","assets/identidades/navegador.webp","assets/identidades/estrategista.webp","assets/identidades/horizonte.webp"])
assert len(paths)==89 and len(set(paths))==89
paths.extend(["assets/especializacoes/constancia.webp","assets/especializacoes/memoria-ativa.webp","assets/especializacoes/multidisciplinar.webp","assets/especializacoes/recomeco.webp","assets/especializacoes/foco-profundo.webp","assets/especializacoes/equilibrio.webp"])
assert len(paths)==95 and len(set(paths))==95
registry=json.loads(re.search(r'const FINAL_ART=Object.freeze\((\{.*?\})\);', (ROOT/'assets/js/atlas-ui.js').read_text(encoding='utf-8')).group(1))
paths.extend(v['path'] for v in registry.values())
assert len(paths)==95+len(registry) and len(set(paths))==len(paths)
for v in registry.values():
    assert sha((ROOT/v['path']).read_bytes())==v['sha256'], ('Approved art mismatch',v['path'])
original_art={"assets/medals/tempo.png":"35e0433c0539f90f7e9819f745aa60d136d15b486ad2d21aa9160a3aad9f8b29","assets/medals/sessoes.png":"4641e23e327f7967f8c2a8cc3d663ec86332279d2142bff55c3ee372e95791bc","assets/medals/dias.png":"2e4f32f7104066ea35a2f0ee5e27264d54bf319724a8183459e48595918a8407","assets/medals/assuntos.png":"00ebaf1e2c07da16d500d19f4dd4aab146345ed2fc7f41913b2a8d15809cf235","assets/medals/revisoes.png":"a513fcfcc9330e788889ff7a9e793905c8cc98b38c805761be024730ebd82e14"}
for path,expected in original_art.items():
    assert sha((ROOT/path).read_bytes())==expected, ('Original art mismatch',path)
identity_art={"assets/identidades/origem.webp":"a6551c7fe32368018be653f9b5b25c530f85a944325fa8c2c5e30335fc42dfb7","assets/identidades/explorador.webp":"4e9dfd975fb740cc71e6fbb95dd3e3074939be7c998f4699e0b76206879fab3c","assets/identidades/cartografo.webp":"89ba6a4fb5e9fa75afc10430a8ee7f56d189befae54c19b9856c9d1ffe112125","assets/identidades/navegador.webp":"85fe7e7782e113012ed4a6e035a981cfca640553878d154cd324113b2a3b8452","assets/identidades/estrategista.webp":"4d3984d9ee2d0273067189418de16334e02d033f0f00191ea89e713fe51613c6","assets/identidades/horizonte.webp":"a7cb40208f50e5f5c3a7e2bb46cf8801fafd32f997c8ac2ea203a3a9c3ec0559"}
for path,expected in identity_art.items():
    assert sha((ROOT/path).read_bytes())==expected, ('Original identity art mismatch',path)
specialization_art={"assets/especializacoes/constancia.webp":"bcb685ab7e8b938d477a18a4dc6adefc301561db6a31a7d8395331f490e872f0","assets/especializacoes/memoria-ativa.webp":"0dfbdf10e5e9d86b2b57a690b18134dd87fa86870be108eb6391a8287d235ffa","assets/especializacoes/multidisciplinar.webp":"238221c30380a414ea6c798efcfd847cd9ba4023d2fd468d5e6a3e2b10fd191a","assets/especializacoes/recomeco.webp":"8472fa0a74004a079291aa15890707ae1100619a653fec1e5169977e30a616eb","assets/especializacoes/foco-profundo.webp":"6a65abbdd021753d230bf08d3eea129d283346dac137bf8c56986180b752deb9","assets/especializacoes/equilibrio.webp":"e1a7fcde32cec7e51ecda11bafd0fecd3b8db28ca37fdbb0dcd89ad6e5eb292e"}
for path,expected in specialization_art.items():
    assert sha((ROOT/path).read_bytes())==expected, ('Original specialization art mismatch',path)
last=None
for attempt in range(12):
    try:
        for path in paths:
            req=Request(URL+path+'?verify='+os.environ.get('GITHUB_SHA','local'),headers={'Cache-Control':'no-cache','User-Agent':'FocoTDAH-Release-Check'})
            with urlopen(req,timeout=15) as r:
                assert r.status==200, (path,r.status)
                assert sha(r.read())==sha((ROOT/path).read_bytes()), ('Hash divergence',path)
        break
    except Exception as e:
        last=e
        if attempt==11: raise
        time.sleep(5)
print(f"{'Local HTTP rehearsal' if LOCAL_REHEARSAL else 'Public HTTPS'} assets: {len(paths)}/{len(paths)} exact SHA-256 matches")
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    ctx=browser.new_context(viewport={'width':390,'height':844})
    if LOCAL_REHEARSAL:
        ctx.route('https://**/*',lambda route:route.abort())
    page=ctx.new_page()
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    r=page.goto(URL,wait_until='domcontentloaded')
    assert r and r.ok
    page.wait_for_function("!!navigator.serviceWorker.controller",timeout=45000)
    page.evaluate("db.settings.goal=143;save();go('settings')")
    page.wait_for_function("document.querySelector('#pwaCopies')?.options.length>=3")
    assert page.evaluate("JSON.parse(localStorage.getItem(KEY)).settings.goal===143")
    ctx.set_offline(True)
    page.reload(wait_until='domcontentloaded')
    page.wait_for_function("typeof go==='function' && db.settings.goal===143")
    page.evaluate("db.rewards23={enabled:true,feedback:false,visual:true,home:true};save();go('stats')")
    page.locator('[data-final=stats-tab][data-value=journey]').click()
    assert page.locator('#rewardProgress').is_visible()
    page.locator('[data-journey-tab=medals]').click()
    page.locator('#journeyFilter').select_option('all')
    assert page.locator('[data-medal] img.journey-art').count()==24
    page.wait_for_function("Array.from(document.querySelectorAll('img.journey-art')).every(i=>i.complete&&i.naturalWidth===1254&&i.naturalHeight===1254)")
    assert page.evaluate("new Set(Array.from(document.querySelectorAll('img.journey-art'),i=>i.getAttribute('src'))).size===5")
    assert page.evaluate("FocoRewards.progress().xp===0")
    page.locator('[data-journey-tab=emblems]').click()
    assert page.locator('[data-emblem] img.journey-identity-art').count()==6
    page.evaluate("Promise.all([...document.querySelectorAll('.journey-identity-art')].map(i=>i.decode()))")
    assert page.evaluate("""()=>FocoJourney.identities.every(x=>{const img=document.querySelector('[data-emblem="'+x[0]+'"] img.journey-identity-art');return img?.getAttribute('src')==='assets/identidades/'+x[0]+'.webp'&&img.naturalWidth===1254&&img.naturalHeight===1254})""")
    page.locator('[data-journey-tab=specializations]').click()
    assert page.locator('[data-specialization] img.journey-specialization-art').count()==6
    page.evaluate("Promise.all([...document.querySelectorAll('.journey-specialization-art')].map(i=>i.decode()))")
    assert page.evaluate("""()=>FocoJourney.specializations.every(x=>{const img=document.querySelector('[data-specialization="'+x[0]+'"] img.journey-specialization-art');return img?.getAttribute('src')==='assets/especializacoes/'+x[0]+'.webp'&&img.naturalWidth===1254&&img.naturalHeight===1254})""")
    page.evaluate("go('home')")
    assert page.locator("#adaptivePanel").is_visible()
    assert page.locator(".audit-time-value").is_visible()
    assert page.locator(".audit-time-goal").is_visible()
    assert page.locator(".home-approved-left .daily-action [data-daily=quick]").is_visible()
    assert page.locator(".home-approved .ed-hero-metric").is_visible()
    assert page.locator(".home-energy-grid").is_visible()
    assert page.locator('#storageStatus').is_hidden()
    assert page.evaluate("getComputedStyle(document.body,'::before').backgroundImage.includes('topographic-lines-v15-48-1.svg')")
    assert page.evaluate("getComputedStyle(document.body,'::before').position==='fixed'")
    assert page.evaluate("getComputedStyle(document.querySelector('.hero'),'::after').display==='none'")
    assert page.locator('#sidebarStorageText').text_content()=='Dados locais'
    assert page.evaluate("getComputedStyle(document.querySelector('.card:not(.hero)')).backgroundColor==='rgb(10, 10, 9)'")
    assert page.evaluate("getComputedStyle(document.querySelector('.topbar')).backdropFilter.includes('blur(22px)')")
    assert page.evaluate("FocoAdaptive.recommendation().minutes===5")
    page.evaluate("go('calendar')")
    assert page.locator("#exchangeCalendar").is_visible()
    page.evaluate("go('settings')")
    page.locator('[data-final=setting-tab][data-value=data]').click()
    assert page.locator("#exchangeTransfer").is_visible()
    assert page.evaluate("!!crypto.subtle && !!FocoExchange.seal")
    page.evaluate("go('focus')")
    assert page.locator('#clock').is_visible()
    assert page.locator('.rfc-timer').is_visible()
    page.evaluate("go('routine')")
    assert page.locator('.rfc-grid').is_visible()
    page.set_viewport_size({'width':820,'height':1180})
    page.locator('.rfc-energy [data-energy=normal]').click()
    clear=page.locator('.rfc-energy button[data-energy=none]')
    assert clear.evaluate('e=>{const r=e.getBoundingClientRect();return r.height>=44&&r.width>=44}')
    clear.click()
    assert page.evaluate('routineDay().energy===null')
    page.set_viewport_size({'width':390,'height':844})
    page.evaluate("go('courses')")
    assert page.locator('.rfc-courses-empty').is_visible()
    page.evaluate("go('focus')")
    for name,selector in [('cycle','.final-cycle'),('reviews','.final-summary-grid'),('errors','.final-errors'),('stats','.final-stat-tabs'),('settings','.final-setting-nav'),('more','.final-tools-grid')]:
        page.evaluate('(n)=>go(n)',name)
        assert page.locator(selector).is_visible(),name
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),name
    page.evaluate("go('focus')")
    assert page.locator('#miniTimer').is_hidden()
    assert page.locator('#spotifyPanel').is_visible()
    assert page.locator('#spotifyLoad').is_disabled()
    assert page.locator('#spotifyHost iframe').count()==0
    assert page.locator('.app-update-mobile').is_visible()
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    # The legacy journey checks above remain unchanged; verify the opt-in Atlas offline.
    page.evaluate("go('stats')")
    page.locator('[data-final=stats-tab][data-value=journey]').click()
    page.locator('[data-atlas=enable]').click()
    assert page.evaluate("db.atlasV3.enabled&&validateBackup(db)&&Object.values(FocoAtlas.checks()).every(Boolean)")
    assert page.locator('#focoAtlas .atlas-tabs button').count()==9
    page.reload(wait_until='domcontentloaded')
    page.wait_for_function("!!window.FocoAtlas&&db.atlasV3.enabled")
    assert page.evaluate("db.settings.goal===143&&FocoAtlas.catalog().xp===0")
    assert page.locator('#rewardHome .atlas-home-next').is_visible()
    assert not errors,errors
    ctx.set_offline(False)
    ctx.close()
    browser.close()
print(('Local HTTP rehearsal' if LOCAL_REHEARSAL else 'Public HTTPS')+' application: mobile render, native storage, automatic copies, offline reload and Atlas opt-in OK')
