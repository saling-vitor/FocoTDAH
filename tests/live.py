"""Post-deploy verification of the actual GitHub Pages origin; ephemeral browser profile."""
from pathlib import Path
import hashlib, os, time
from urllib.request import Request, urlopen
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
URL=os.environ.get('FOCO_LIVE_URL','https://saling-vitor.github.io/FocoTDAH/').rstrip('/')+'/'
paths=['index.html','manifest.webmanifest','sw.js','assets/js/app.js','assets/js/interface.js','assets/js/pwa.js','assets/js/daily.js','assets/js/environment.js','assets/js/rewards.js','assets/js/adaptive.js','assets/js/exchange.js','assets/css/exchange.css','assets/css/visual.css','assets/js/spotify.js','assets/css/spotify.css','assets/js/journey.js','assets/css/journey.css','assets/css/usability.css','assets/js/usability.js','assets/js/editorial.js','assets/css/editorial.css','assets/js/rfc.js','assets/css/rfc.css','assets/js/final-editorial.js','assets/css/final-editorial.css','assets/js/consolidation.js','assets/css/consolidation.css','assets/css/design-system/nanquim-tokens.css','assets/css/design-system/nanquim-typography.css','assets/css/design-system/nanquim-materials.css','assets/css/adaptive.css','assets/css/rewards.css','assets/css/update.css','assets/css/environment.css','assets/css/daily.css','assets/css/app.css','assets/css/interface.css','assets/css/pwa.css','assets/brand/logo.svg','assets/brand/pwa-icon-192.png','assets/brand/pwa-icon-512.png','assets/brand/pwa-maskable-512.png','assets/brand/apple-touch-icon.png','assets/fonts/archivo-latin-wght-normal.woff2','assets/fonts/ibm-plex-mono-latin-400-normal.woff2','assets/ui/topographic-lines-v15-48-1.svg']
def sha(data): return hashlib.sha256(data).hexdigest()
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
print(f'Public HTTPS assets: {len(paths)}/{len(paths)} exact SHA-256 matches')
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    ctx=browser.new_context(viewport={'width':390,'height':844})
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
    assert page.evaluate("FocoRewards.progress().xp===0")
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
    assert not errors,errors
    ctx.set_offline(False)
    ctx.close()
    browser.close()
print('Public HTTPS application: mobile render, native storage, automatic copies and offline reload OK')
