"""V3.1 rendered UI inventory: real browser, synthetic records, no production data."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
from progress_navigation import progress_click
import json, os
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'v31-visual-audit';OUT.mkdir(exist_ok=True)
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=srv.serve_forever,daemon=True).start()
pages=['home','focus','stats','calendar','week','reviews','routine','courses','cycle','errors','settings','more']
areas=['map','missions','gallery','history','campaigns','expeditions','compass','specials','studio','audit']
settings=['study','interface','rhythm','motivation','data','app']
sizes=[(320,640),(390,844),(820,1180),(1024,768),(1194,834),(1440,900),(1920,1080)]
records=[];failures=[];runtime=[]
def gate(label,ok):
    if not ok:failures.append(label)
def capture(page,fixture,width,screen,mode='normal'):
    result=page.evaluate("""()=>{
        const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&!e.closest('[hidden]')&&getComputedStyle(e).visibility==='visible'};
        const selector='#content button,#content summary,#content input,#content select,#content textarea,#content h1,#content h2,#content h3,#content label,#content p,#content small,#content .tiny,#content .muted,#content .card,#nav button,#mobileNav button,#settingsButton,.app-update,.app-update-mobile';
        const elements=[...document.querySelectorAll(selector)].filter(vis).map(e=>{
            const s=getComputedStyle(e),r=e.getBoundingClientRect(),label=(e.getAttribute('aria-label')||e.innerText||e.textContent||'').trim().replace(/\s+/g,' ').slice(0,100);
            const type=e.tagName.toLowerCase(),control=['button','summary','select','textarea','input'].includes(type),nativeSmall=type==='input'&&['checkbox','radio','range','file'].includes(e.type);
            return {type,id:e.id||null,classes:typeof e.className==='string'?e.className:'',label,control,nativeSmall,disabled:!!e.disabled,nav:!!e.closest('#mobileNav'),calendar:e.matches('.day'),art:e.matches('.atlas-art-button'),width:Math.round(r.width*100)/100,height:Math.round(r.height*100)/100,font:parseFloat(s.fontSize),lineHeight:s.lineHeight,padding:[s.paddingTop,s.paddingRight,s.paddingBottom,s.paddingLeft],margin:[s.marginTop,s.marginRight,s.marginBottom,s.marginLeft],gap:s.gap,radius:s.borderRadius,color:s.color,background:s.backgroundColor,outline:s.outlineStyle,overflow:e.scrollWidth>e.clientWidth+2&&s.overflowX==='hidden'};
        });
        const contrast=(fg,bg)=>{const rgb=s=>s.match(/[\d.]+/g).slice(0,3).map(Number);const l=c=>rgb(c).map(v=>v/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((a,v,i)=>a+v*[.2126,.7152,.0722][i],0);const a=l(fg),b=l(bg);return (Math.max(a,b)+.05)/(Math.min(a,b)+.05)};
        const body=getComputedStyle(document.body),tokens=['--mm-touch','--mm-primary','--mm-nav-height','--mm-mobile-nav-height','--mm-icon','--fs-body','--fs-label','--fs-caption','--fs-eyebrow'];
        return {scroll:document.documentElement.scrollWidth,viewport:innerWidth,tokens:Object.fromEntries(tokens.map(k=>[k,body.getPropertyValue(k).trim()])),bodyFont:parseFloat(body.fontSize),contrast:{body:contrast(body.color,body.backgroundColor)},elements};
    }""")
    key=f'{fixture} {width} {screen} {mode}'
    gate(key+' horizontal overflow',result['scroll']<=result['viewport']+1)
    gate(key+' readable body',result['bodyFont']>=(18 if mode=='large' else 16))
    gate(key+' body contrast',result['contrast']['body']>=4.5)
    # Native checkbox/radio/range, narrow calendar days and artwork have
    # individual geometry. Existing interaction/Atlas tests certify them.
    bad=[e for e in result['elements'] if e['type'] in ('button','summary') and not e['disabled'] and not e['calendar'] and e['height']<43.9]
    gate(key+' control heights '+str([(e['label'],e['height']) for e in bad]),not bad)
    # Keep all detected compact/clipped labels in the evidence for review.
    result['warnings']=[e for e in result['elements'] if (e['control'] and e['label'] and e['font']<14 and not e['nav'] and not e['calendar'] and not e['art'] and not e['nativeSmall']) or e['overflow']]
    records.append(dict(fixture=fixture,width=width,screen=screen,mode=mode,**result))
try:
 with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    ctx=browser.new_context(viewport={'width':1440,'height':900},timezone_id='America/Sao_Paulo',reduced_motion='reduce')
    ctx.route('https://**/*',lambda route:route.abort())
    page=ctx.new_page();page.on('pageerror',lambda e:runtime.append(str(e)))
    page.goto(f'http://127.0.0.1:{srv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller')
    page.evaluate('document.fonts.ready')
    for fixture in ('empty','populated'):
      page.evaluate("db=fresh();FocoFinal.reset();RFC.resetView();save();go('home')")
      if fixture=='populated':page.evaluate('demo()')
      page.evaluate("db.rewards23={enabled:true,feedback:false,visual:true,home:true};db.atlasV3={...FocoAtlasEngine.defaults(),enabled:true};save();go('home')")
      for w,h in sizes:
        page.set_viewport_size({'width':w,'height':h})
        for name in pages:
          page.evaluate('(n)=>go(n)',name);capture(page,fixture,w,name)
        page.evaluate("go('stats')")
        for tab in areas:
          progress_click(page,'#atlasGlobalNav [data-value='+tab+']')
          capture(page,fixture,w,'atlas_'+tab)
        page.evaluate("go('settings')")
        for tab in settings:
          page.locator('[data-final=setting-tab][data-value='+tab+']').click()
          capture(page,fixture,w,'settings_'+tab)
        page.evaluate("go('calendar')")
        page.locator('[data-act=newTask]').first.click()
        gate(f'{fixture} {w} dialog fits',page.locator('#dialog').evaluate('e=>{const r=e.getBoundingClientRect();return r.left>=-1&&r.right<=innerWidth+1&&r.top>=-1&&r.bottom<=innerHeight+1}'))
        gate(f'{fixture} {w} modal input 16px',page.locator('#f-title').evaluate('e=>parseFloat(getComputedStyle(e).fontSize)>=16'))
        page.keyboard.press('Escape')
        page.evaluate("go('home')")
        if w in (320,820,1440):page.screenshot(path=str(OUT/f'{fixture}_{w}_home.png'),full_page=True,animations='disabled')
    for w in (320,390,820,1440):
      page.set_viewport_size({'width':w,'height':900})
      page.evaluate("db.ui={simple:true,pins:['stats','calendar'],quiet:true,large:true,contrast:true};go('home')")
      for name in ('home','focus','stats','settings'):
        page.evaluate('(n)=>go(n)',name);capture(page,'populated',w,name,'large')
    gate('runtime errors: '+str(runtime),not runtime)
    ctx.close();browser.close()
finally:
 srv.shutdown()
 (OUT/'inventory.json').write_text(json.dumps({'screens':records,'failures':failures,'runtime':runtime},ensure_ascii=False,indent=2),encoding='utf-8')
print(f'V3.1 visual: {len(records)} screen states; {sum(len(x["elements"]) for x in records)} measured elements; {sum(len(x["warnings"]) for x in records)} review observations; {len(failures)} blocking failures')
assert not failures,'\n'.join(failures)
