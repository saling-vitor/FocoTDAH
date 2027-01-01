"""Post-deploy verification of the actual GitHub Pages origin; ephemeral browser profile."""
from pathlib import Path
import hashlib, os, time, json
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request, urlopen
from playwright.sync_api import sync_playwright
from progress_navigation import progress_click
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
paths.extend(['assets/atlas-final/medal-25.webp', 'assets/atlas-final/medal-26.webp', 'assets/atlas-final/medal-27.webp', 'assets/atlas-final/medal-28.webp', 'assets/atlas-final/medal-29.webp', 'assets/atlas-final/medal-30.webp', 'assets/atlas-final/medal-31.webp', 'assets/atlas-final/medal-32.webp', 'assets/atlas-final/medal-33.webp', 'assets/atlas-final/medal-34.webp', 'assets/atlas-final/medal-35.webp', 'assets/atlas-final/medal-36.webp', 'assets/atlas-final/medal-37.webp', 'assets/atlas-final/medal-38.webp', 'assets/atlas-final/medal-39.webp', 'assets/atlas-final/medal-40.webp', 'assets/atlas-final/medal-41.webp', 'assets/atlas-final/medal-42.webp', 'assets/atlas-final/medal-43.webp', 'assets/atlas-final/medal-44.webp', 'assets/atlas-final/medal-45.webp', 'assets/atlas-final/medal-46.webp', 'assets/atlas-final/medal-47.webp', 'assets/atlas-final/medal-48.webp', 'assets/atlas-final/medal-49.webp', 'assets/atlas-final/medal-50.webp', 'assets/atlas-final/medal-51.webp', 'assets/atlas-final/medal-52.webp', 'assets/atlas-final/medal-53.webp', 'assets/atlas-final/medal-54.webp', 'assets/atlas-final/medal-55.webp', 'assets/atlas-final/medal-56.webp', 'assets/atlas-final/medal-57.webp', 'assets/atlas-final/medal-58.webp', 'assets/atlas-final/medal-59.webp', 'assets/atlas-final/medal-60.webp', 'assets/atlas-final/medal-61.webp', 'assets/atlas-final/medal-62.webp', 'assets/atlas-final/medal-63.webp', 'assets/atlas-final/medal-64.webp', 'assets/atlas-final/medal-65.webp', 'assets/atlas-final/medal-66.webp', 'assets/atlas-final/medal-67.webp', 'assets/atlas-final/medal-68.webp', 'assets/atlas-final/medal-69.webp', 'assets/atlas-final/medal-70.webp', 'assets/atlas-final/medal-71.webp', 'assets/atlas-final/medal-72.webp', 'assets/atlas-final/medal-73.webp', 'assets/atlas-final/medal-74.webp', 'assets/atlas-final/medal-75.webp', 'assets/atlas-final/medal-76.webp', 'assets/atlas-final/medal-77.webp', 'assets/atlas-final/medal-78.webp', 'assets/atlas-final/medal-79.webp', 'assets/atlas-final/medal-80.webp', 'assets/atlas-final/medal-81.webp', 'assets/atlas-final/medal-82.webp', 'assets/atlas-final/medal-83.webp', 'assets/atlas-final/medal-84.webp', 'assets/atlas-final/medal-85.webp', 'assets/atlas-final/medal-86.webp', 'assets/atlas-final/medal-87.webp', 'assets/atlas-final/medal-88.webp', 'assets/atlas-final/medal-89.webp', 'assets/atlas-final/medal-90.webp', 'assets/atlas-final/medal-91.webp', 'assets/atlas-final/medal-92.webp', 'assets/atlas-final/medal-93.webp', 'assets/atlas-final/medal-94.webp', 'assets/atlas-final/medal-95.webp', 'assets/atlas-final/medal-96.webp', 'assets/atlas-final/identity-7.webp', 'assets/atlas-final/identity-8.webp', 'assets/atlas-final/identity-9.webp', 'assets/atlas-final/identity-10.webp', 'assets/atlas-final/identity-11.webp', 'assets/atlas-final/identity-12.webp', 'assets/atlas-final/identity-13.webp', 'assets/atlas-final/identity-14.webp', 'assets/atlas-final/identity-15.webp', 'assets/atlas-final/identity-16.webp', 'assets/atlas-final/identity-17.webp', 'assets/atlas-final/identity-18.webp', 'assets/atlas-final/spec-7.webp', 'assets/atlas-final/spec-8.webp', 'assets/atlas-final/spec-9.webp', 'assets/atlas-final/spec-10.webp', 'assets/atlas-final/spec-11.webp', 'assets/atlas-final/spec-12.webp', 'assets/atlas-final/spec-13.webp', 'assets/atlas-final/spec-14.webp', 'assets/atlas-final/spec-15.webp', 'assets/atlas-final/spec-16.webp', 'assets/atlas-final/spec-17.webp', 'assets/atlas-final/spec-18.webp', 'assets/atlas-final/spec-19.webp', 'assets/atlas-final/spec-20.webp', 'assets/atlas-final/spec-21.webp', 'assets/atlas-final/spec-22.webp', 'assets/atlas-final/spec-23.webp', 'assets/atlas-final/spec-24.webp', 'assets/atlas-final/special-1.webp', 'assets/atlas-final/special-2.webp', 'assets/atlas-final/special-3.webp', 'assets/atlas-final/special-4.webp', 'assets/atlas-final/special-5.webp', 'assets/atlas-final/special-6.webp', 'assets/atlas-final/special-7.webp', 'assets/atlas-final/special-8.webp', 'assets/atlas-final/special-9.webp', 'assets/atlas-final/special-10.webp', 'assets/atlas-final/special-11.webp', 'assets/atlas-final/special-12.webp'])
assert len(paths)==209 and len(set(paths))==209
paths.extend(json.loads((ROOT/'docs/ATLAS_REV07_ART_MANIFEST.json').read_text(encoding='utf-8'))['sha256'])
assert len(paths)==561 and len(set(paths))==561
paths.extend(["assets/css/lab.css","assets/css/refinamento-r2.css","assets/js/preparation-state.js","assets/js/preparation-engine.js","assets/js/preparation-ui.js"])
assert len(paths)==566 and len(set(paths))==566
paths.extend(x["path"] for x in json.loads((ROOT/"docs/ATLAS_MISSIONS_DRIVE_MANIFEST.json").read_text(encoding="utf-8"))["missions"])
assert len(paths)==618 and len(set(paths))==618
paths.extend(["assets/css/experience-r05.css","assets/css/progress-organized.css","assets/css/evolucao-profissional.css","assets/js/intelligence-r05.js","assets/js/experience-r05.js","assets/js/progress-organized.js"])
assert len(paths)==624 and len(set(paths))==624
new_identity=json.loads((ROOT/'docs/ATLAS_INTEGRATED_MANIFEST.json').read_text(encoding='utf-8'))['identity_art']
paths.extend(x['path'] for x in new_identity.values())
assert len(paths)==642 and len(set(paths))==642
new_medals=json.loads((ROOT/'docs/ATLAS_INTEGRATED_MANIFEST.json').read_text(encoding='utf-8'))['medal_art']
paths.extend(x['path'] for x in new_medals.values())
assert len(new_medals)==44 and len(paths)==686 and len(set(paths))==686
paths.append('assets/css/design-system/foco-contextual.css')
assert len(paths)==687 and len(set(paths))==687
v5=json.loads((ROOT/'docs/ATLAS_INTEGRATED_MANIFEST.json').read_text(encoding='utf-8'))['v5_art']
paths.extend(['assets/css/foco-v5.css','assets/js/foco-v5.js',*(p for x in v5.values() for p in (x['path'],x['mini']))])
assert len(v5)==202 and len(paths)==1093 and len(set(paths))==1093
paths.extend(['assets/css/animum.css','assets/css/animum-base.css','assets/js/animum.js','assets/js/intentio-temas.js','assets/js/animum-ponte.js','assets/js/animum-frases.js','assets/js/animum-som.js','assets/js/animum-marca.js','assets/animum/medalhao.js','assets/animum/paginas.js','assets/animum/perfil.js','assets/animum/retrato-mais.js','assets/animum/capas-brasil.js','assets/brand/intentio.svg','assets/brand/intentio-chama.svg','assets/brand/intentio-aviso.png','assets/brand/intentio-traco.svg','assets/brand/intentio-uma-cor.svg','assets/brand/intentio-selo.png','assets/brand/intentio-compartilhar.png','assets/js/animum-retrato.js','assets/js/animum-janelas.js','assets/js/animum-vida.js','assets/js/animum-player.js','assets/js/animum-orgaos.js','assets/js/animum-rumo.js','assets/js/animum-jornada.js','assets/js/animum-avisos.js','assets/js/animum-canteiro.js','assets/js/animum-pecas.js','assets/js/animum-fachada.js','assets/js/animum-gente.js','assets/js/animum-capas.js','assets/js/animum-cenas.js',*(f.relative_to(ROOT).as_posix() for f in sorted((ROOT/'assets/animum/cena').glob('*.webp'))),'assets/ui/topografia.webp','assets/ui/topografia-m.webp',*(f.relative_to(ROOT).as_posix() for f in (ROOT/'assets/atlas-obra').rglob('*.webp')),*(f.relative_to(ROOT).as_posix() for f in (ROOT/'assets/atlas-camadas').rglob('*.webp')),'assets/js/animum-cidade.js','assets/js/animum-civitas.js','assets/js/intentio-modo.js',*(f.relative_to(ROOT).as_posix() for f in (ROOT/'assets/vida').glob('*')),*(f.relative_to(ROOT).as_posix() for f in (ROOT/'assets/atlas-vida').rglob('*.webp')),*(f.relative_to(ROOT).as_posix() for f in (ROOT/'assets/animum/civ').glob('*.webp')),*(f.relative_to(ROOT).as_posix() for f in (ROOT/'assets/animum/obra').glob('*.webp')),*(f.relative_to(ROOT).as_posix() for f in (ROOT/'assets/animum/fundo').glob('*.webp')),'assets/som/aviso.mp3','assets/brand/animum.ico',*('assets/brand/intentio-app-%s.png'%k for k in ('32','48','64','180','192','512','maskable')),'assets/fonts/ibm-plex-sans-latin-wght-normal.woff2','assets/fonts/ibm-plex-sans-latin-wght-italic.woff2',*(f.relative_to(ROOT).as_posix() for f in (ROOT/'assets/animum').glob('*.webp'))])
paths.extend(f'assets/animum/capa/{k}.webp' for k in 'amazonas barco bonde catedral cidade cristal elevador farol fogueira gasometro itaipu lanterna lua mac masp missoes observatorio olinda ouropreto pampulha planalto planeta ponte quintana serra sol torre trem veropeso xingu'.split())
paths.extend(sorted(f.relative_to(ROOT).as_posix() for f in (ROOT/'assets/animum/vivo').glob('*.webp'))+['assets/animum/vivas.js'])
assert len(paths)==8570 and len(set(paths))==8570
# Independently enumerated paths must exactly match the sealed release manifest.
sealed=json.loads((ROOT/'docs/ATLAS_INTEGRATED_MANIFEST.json').read_text(encoding='utf-8'))['distribution_sha256']
assert set(paths)==set(sealed), ('Missing',sorted(set(sealed)-set(paths)),'Unexpected',sorted(set(paths)-set(sealed)))
assert all(sha((ROOT/path).read_bytes())==sealed[path] for path in paths), 'Local release differs from sealed manifest'
original_art={"assets/medals/tempo.png":"35e0433c0539f90f7e9819f745aa60d136d15b486ad2d21aa9160a3aad9f8b29","assets/medals/sessoes.png":"4641e23e327f7967f8c2a8cc3d663ec86332279d2142bff55c3ee372e95791bc","assets/medals/dias.png":"2e4f32f7104066ea35a2f0ee5e27264d54bf319724a8183459e48595918a8407","assets/medals/assuntos.png":"00ebaf1e2c07da16d500d19f4dd4aab146345ed2fc7f41913b2a8d15809cf235","assets/medals/revisoes.png":"a513fcfcc9330e788889ff7a9e793905c8cc98b38c805761be024730ebd82e14"}
for path,expected in original_art.items():
    assert sha((ROOT/path).read_bytes())==expected, ('Original art mismatch',path)
identity_art={"assets/identidades/origem.webp":"a6551c7fe32368018be653f9b5b25c530f85a944325fa8c2c5e30335fc42dfb7","assets/identidades/explorador.webp":"4e9dfd975fb740cc71e6fbb95dd3e3074939be7c998f4699e0b76206879fab3c","assets/identidades/cartografo.webp":"89ba6a4fb5e9fa75afc10430a8ee7f56d189befae54c19b9856c9d1ffe112125","assets/identidades/navegador.webp":"85fe7e7782e113012ed4a6e035a981cfca640553878d154cd324113b2a3b8452","assets/identidades/estrategista.webp":"4d3984d9ee2d0273067189418de16334e02d033f0f00191ea89e713fe51613c6","assets/identidades/horizonte.webp":"a7cb40208f50e5f5c3a7e2bb46cf8801fafd32f997c8ac2ea203a3a9c3ec0559"}
for path,expected in identity_art.items():
    assert sha((ROOT/path).read_bytes())==expected, ('Original identity art mismatch',path)
specialization_art={"assets/especializacoes/constancia.webp":"bcb685ab7e8b938d477a18a4dc6adefc301561db6a31a7d8395331f490e872f0","assets/especializacoes/memoria-ativa.webp":"0dfbdf10e5e9d86b2b57a690b18134dd87fa86870be108eb6391a8287d235ffa","assets/especializacoes/multidisciplinar.webp":"238221c30380a414ea6c798efcfd847cd9ba4023d2fd468d5e6a3e2b10fd191a","assets/especializacoes/recomeco.webp":"8472fa0a74004a079291aa15890707ae1100619a653fec1e5169977e30a616eb","assets/especializacoes/foco-profundo.webp":"6a65abbdd021753d230bf08d3eea129d283346dac137bf8c56986180b752deb9","assets/especializacoes/equilibrio.webp":"e1a7fcde32cec7e51ecda11bafd0fecd3b8db28ca37fdbb0dcd89ad6e5eb292e"}
for path,expected in specialization_art.items():
    assert sha((ROOT/path).read_bytes())==expected, ('Original specialization art mismatch',path)
last=None;conferidos=set()  # o que já bateu não é pedido de novo: o servidor limita rajadas (429)
for attempt in range(16):
    try:
        def verify_path(path):
            req=Request(URL+path+'?verify='+os.environ.get('GITHUB_SHA','local'),headers={'Cache-Control':'no-cache','User-Agent':'FocoTDAH-Release-Check'})
            with urlopen(req,timeout=15) as r:
                assert r.status==200, (path,r.status)
                assert sha(r.read())==sha((ROOT/path).read_bytes()), ('Hash divergence',path)
            conferidos.add(path)
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(verify_path,[x for x in paths if x not in conferidos]))
        break
    except Exception as e:
        last=e
        if attempt==15: raise
        time.sleep(min(60,15*(attempt+1)) if getattr(e,'code',0)==429 else 5)
assert conferidos==set(paths)
for pagina in ('index.html','vida.html','sw.js'):
    with urlopen(Request(URL+pagina+'?verify='+os.environ.get('GITHUB_SHA','local'),headers={'Cache-Control':'no-cache','User-Agent':'FocoTDAH-Release-Check'}),timeout=15) as r:
        assert r.status==200 and sha(r.read())==sha((ROOT/pagina).read_bytes()), ('Página fora do site',pagina)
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
    fresh=browser.new_context(viewport={'width':390,'height':844},service_workers='block')
    if LOCAL_REHEARSAL: fresh.route('https://**/*',lambda route:route.abort())
    v5page=fresh.new_page();v5page.on('pageerror',lambda e:errors.append(str(e)));v5page.goto(URL,wait_until='domcontentloaded')
    v5page.evaluate("localStorage.setItem('foco.interface','nova')");v5page.reload(wait_until='domcontentloaded');v5page.wait_for_function("window.Animum")
    assert v5page.title()=='Intentio' and v5page.locator('#bot button:visible').count()==5
    for tela in ['hoje','foco','agenda','semana','ciclo','revisoes','rotina','concursos','erros','medalhas','missoes','mapa','numeros','perfil','ajustes']:
        v5page.evaluate('n=>Animum.ir(n)',tela)
        assert v5page.evaluate('document.documentElement.scrollWidth<=innerWidth') and len(v5page.locator('#view').inner_text())>20,('animum',tela)
    v5page.evaluate("localStorage.setItem('foco.interface','v5')");v5page.reload(wait_until='domcontentloaded')
    v5page.wait_for_function("window.FocoV5?.on&&document.body.classList.contains('v5')")
    assert v5page.locator('#mobileNav button:visible').count()==4
    for route_name in ['home','focus','week','courses','stats','settings']:
        v5page.evaluate('n=>go(n)',route_name)
        assert v5page.evaluate('document.documentElement.scrollWidth<=innerWidth'),('v5',route_name)
    fresh.close()
    page.evaluate("db.settings.goal=143;save();go('settings')")
    page.wait_for_function("document.querySelector('#pwaCopies')?.options.length>=3")
    assert page.evaluate("JSON.parse(localStorage.getItem(KEY)).settings.goal===143")
    page.evaluate('FocoV5.warmArt(0)')
    ctx.set_offline(True)
    page.reload(wait_until='domcontentloaded')
    page.wait_for_function("typeof go==='function' && db.settings.goal===143")
    page.evaluate("db.rewards23={enabled:true,feedback:false,visual:true,home:true};save();go('stats')")
    progress_click(page,'[data-final=stats-tab][data-value=journey]')
    assert page.locator('#rewardProgress').is_visible()
    page.locator('[data-journey-tab=medals]').click()
    page.locator('#journeyFilter').select_option('all')
    assert page.locator('[data-medal] img.journey-art').count()==24
    page.wait_for_function("Array.from(document.querySelectorAll('img.journey-art')).every(i=>i.complete&&i.naturalWidth===256&&i.naturalHeight===423)")
    assert page.evaluate("new Set(Array.from(document.querySelectorAll('img.journey-art'),i=>i.getAttribute('src'))).size===24")
    assert page.evaluate("FocoRewards.progress().xp===0")
    page.locator('[data-journey-tab=emblems]').click()
    assert page.locator('[data-emblem] img.journey-identity-art').count()==6
    page.evaluate("Promise.all([...document.querySelectorAll('.journey-identity-art')].map(i=>i.decode()))")
    assert page.evaluate("""()=>FocoJourney.identities.every(x=>{const img=document.querySelector('[data-emblem="'+x[0]+'"] img.journey-identity-art');return img?.getAttribute('src')==='assets/atlas-v5/mini/identity-'+(FocoJourney.identities.indexOf(x)+1)+'.webp'&&img.naturalWidth===256&&img.naturalHeight===423})""")
    page.locator('[data-journey-tab=specializations]').click()
    assert page.locator('[data-specialization] img.journey-specialization-art').count()==6
    page.evaluate("Promise.all([...document.querySelectorAll('.journey-specialization-art')].map(i=>i.decode()))")
    assert page.evaluate("""()=>FocoJourney.specializations.every(x=>{const img=document.querySelector('[data-specialization="'+x[0]+'"] img.journey-specialization-art');return img?.getAttribute('src')==='assets/atlas-v5/mini/spec-'+(['constancia','memoria-ativa','multidisciplinar','recomeco','foco-profundo','equilibrio'].indexOf(x[0])+1)+'.webp'&&img.naturalWidth===256&&img.naturalHeight===423})""")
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
    progress_click(page,'[data-final=stats-tab][data-value=journey]')
    page.locator('[data-atlas=enable]').click()
    assert page.evaluate("db.atlasV3.enabled&&validateBackup(db)&&Object.values(FocoAtlas.checks()).every(Boolean)")
    assert page.locator('#atlasGlobalNav button').count()==10
    progress_click(page,'#atlasGlobalNav [data-value=map]')
    route=page.locator('.atlas-route-node img.atlas-art')
    assert route.count()==18 and route.evaluate_all("(imgs)=>imgs.map(i=>i.getAttribute('src'))")==[f'assets/atlas-v5/mini/identity-{i}.webp' for i in range(1,19)]
    assert page.evaluate("""async paths=>(await Promise.all(paths.map(async p=>{const i=new Image();i.src=p;await i.decode();return i.naturalWidth===256&&i.naturalHeight===423}))).every(Boolean)""",[x['mini'] for k,x in v5.items() if k.startswith('identity-')])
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
    assert page.evaluate("""async paths=>(await Promise.all(paths.map(async p=>{const i=new Image();i.src=p;await i.decode();return i.naturalWidth===256&&i.naturalHeight===423}))).every(Boolean)""",[x['mini'] for k,x in v5.items() if k.startswith('medal-')])
    print('96/96 current medals verified in public gallery')
    page.reload(wait_until='domcontentloaded')
    page.wait_for_function("!!window.FocoAtlas&&db.atlasV3.enabled")
    assert page.evaluate("db.settings.goal===143&&FocoAtlas.catalog().xp===0")
    assert page.locator('#rewardHome .atlas-home-next').is_visible()
    assert not errors,errors
    ctx.set_offline(False)
    ctx.close()
    browser.close()
print(('Local HTTP rehearsal' if LOCAL_REHEARSAL else 'Public HTTPS')+' application: mobile render, native storage, automatic copies, offline reload and Atlas opt-in OK')
