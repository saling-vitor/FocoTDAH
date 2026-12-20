"""Mineral design contract across Animum, V5 and Clássica at phone, tablet and desktop widths."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import os

ROOT=Path(__file__).resolve().parents[1]
URL=None
WIDTHS=(375,430,768,1024,1280,1440)
ANIMUM_PAGES=('hoje','foco','placar','agenda','semana','ciclo','revisoes','rotina','concursos','comum','caminho','provas','erros','medalhas','missoes','mapa','numeros','perfil','ajustes')
CLASSIC_PAGES=('home','focus','stats','calendar','week','reviews','routine','courses','cycle','errors','settings','more')
MODES=(('Animum','nova',True),('V5','v5',False),('Clássica','classica',False))
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(QuietHandler,directory=str(ROOT)))
Thread(target=srv.serve_forever,daemon=True).start()
URL=f'http://127.0.0.1:{srv.server_port}/'
checks=[]
def check(name,ok):
    assert ok,name
    checks.append(name)
try:
  with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    for label,mode,is_animum in MODES:
      ctx=browser.new_context(viewport={'width':1440,'height':900},service_workers='block',locale='pt-BR',reduced_motion='reduce')
      ctx.add_init_script(f"localStorage.setItem('foco.interface',{mode!r})")
      page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
      page.goto(URL);page.wait_for_function('window.Animum || window.FocoV5')
      if is_animum: page.wait_for_function("document.documentElement.classList.contains('an')&&!!document.querySelector('#animum')")
      else: page.wait_for_function("!document.documentElement.classList.contains('an')&&!!document.querySelector('#content')")
      check(f'{label}: Mineral stylesheet loads last',page.evaluate("()=>{const links=[...document.querySelectorAll('link[rel=stylesheet]')],m=links.findIndex(x=>x.href.includes('design-system/mineral.css'));return m>=0&&!!links[m].sheet&&m===links.length-1}"))
      check(f'{label}: exact palette tokens',page.evaluate("()=>{const s=getComputedStyle(document.documentElement);return ['--mineral-bg','#101110','--mineral-surface','#191b19','--mineral-paper','#e1ded5','--mineral-brass','#b09b75','--mineral-slate','#829da8','--mineral-sage','#8c9c85','--mineral-clay','#ad8977','--mineral-lavender','#968a9e'].every((_,i,a)=>i%2||s.getPropertyValue(a[i]).trim().toLowerCase()===a[i+1])}"))
      destinations=ANIMUM_PAGES if is_animum else CLASSIC_PAGES
      for width in WIDTHS:
        page.set_viewport_size({'width':width,'height':900 if width>800 else 844})
        for destination in destinations:
          if is_animum: page.evaluate('(name)=>Animum.ir(name)',destination)
          else: page.evaluate('(name)=>go(name)',destination)
          result=page.evaluate("()=>({overflow:document.documentElement.scrollWidth>innerWidth,ready:!!document.querySelector('#animum, #content'),bg:getComputedStyle(document.documentElement).backgroundColor})")
          check(f'{label} {width}px {destination}: no horizontal overflow',not result['overflow'] and result['ready'])
      # Shared bars and cards must stay neutral, with only a low-opacity, 12px glass effect.
      if is_animum: page.evaluate("Animum.ir('hoje')")
      else: page.evaluate("go('home')")
      surfaces=page.evaluate("""()=>{
        const q='#side,#top,#bot,#tabs,#mini,.sidebar.glass,.topbar.glass,.mobile-nav.glass';
        return [...document.querySelectorAll(q)].filter(e=>e.getClientRects().length&&getComputedStyle(e).display!=='none').map(e=>({id:e.id||e.className,blur:getComputedStyle(e).backdropFilter,bg:getComputedStyle(e).backgroundColor}));
      }""")
      check(f'{label}: visible navigation uses discreet glass',bool(surfaces) and all(('blur(12px)' in s['blur'] or s['blur']=='none') for s in surfaces))
      check(f'{label}: no saturated accent on shell surfaces',all('rgb(176, 155, 117)' not in s['bg'] and 'rgb(130, 157, 168)' not in s['bg'] and 'rgb(140, 156, 133)' not in s['bg'] for s in surfaces))
      # OS high-contrast preference must remove transparency and keep a solid Mineral surface.
      page.emulate_media(contrast='more')
      fallback=page.evaluate("""()=>{
        const nodes=[...document.querySelectorAll('#side,#top,#bot,#tabs,#mini,.sidebar.glass,.topbar.glass,.mobile-nav.glass')].filter(e=>e.getClientRects().length&&getComputedStyle(e).display!=='none');
        return nodes.length>0&&nodes.every(e=>getComputedStyle(e).backdropFilter==='none'&&getComputedStyle(e).backgroundColor==='rgb(25, 27, 25)');
      }""")
      check(f'{label}: opaque fallback for increased contrast',fallback)
      page.emulate_media(contrast='no-preference')
      if is_animum:
        # Keep the sampled album color confined to progress/selection; preserve artwork and brass controls.
        page.set_viewport_size({'width':375,'height':844})
        page.locator('#animum [data-a="somd"]:visible').first.click()
        page.locator('#dlg[open]').wait_for(state='visible',timeout=5000)
        music=page.evaluate("""()=>{
          const dlg=document.querySelector('#dlg'),play=dlg.querySelector('.som-g .b.p'),art=[...dlg.querySelectorAll('img')];
          return {blur:getComputedStyle(dlg).backdropFilter,play:play?getComputedStyle(play).backgroundColor:null,
            art:art.map(e=>({src:e.currentSrc||e.src,filter:getComputedStyle(e).filter})),
            dynamic:[...dlg.querySelectorAll('.som-g .prog i')].map(e=>getComputedStyle(e).backgroundColor)};
        }""")
        check('Animum music: discreet glass and stable brass CTA','blur(12px)' in music['blur'] and music['play']=='rgb(176, 155, 117)')
        check('Animum music: artwork remains unfiltered',all(x['src'] and x['filter']=='none' for x in music['art']))
        check('Animum music: album color limited to progress indicator',not music['dynamic'] or all(x not in ('rgb(176, 155, 117)','rgb(130, 157, 168)','rgb(140, 156, 133)') for x in music['dynamic']))
      check(f'{label}: no JavaScript runtime errors ({errors[:3]})',not errors)
      ctx.close()
    browser.close()
finally:
  srv.shutdown()
print(f'Mineral cross-device: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
