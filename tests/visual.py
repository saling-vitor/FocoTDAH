"""Computed visual contracts and cross-width regression of the real local PWA."""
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
def check(name,ok):
    assert ok,name
    checks.append(name)
try:
 with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    ctx=browser.new_context(viewport={'width':1440,'height':900})
    page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(f'http://127.0.0.1:{srv.server_port}/')
    page.wait_for_function('!!navigator.serviceWorker.controller')
    page.evaluate('document.fonts.ready')
    check('14 responsive typography tokens',page.evaluate("""['display','h1','h2','h3','title','body','body-sm','label','input','caption','eyebrow','tabbar','kpi','kpi-sm'].every(t=>getComputedStyle(document.documentElement).getPropertyValue('--fs-'+t).trim())"""))
    check('Archivo local loaded',page.evaluate("document.fonts.check('15px Archivo') && [...document.fonts].some(f=>f.family==='Archivo'&&f.status==='loaded')"))
    check('Nanquim palette',page.evaluate("getComputedStyle(document.body).backgroundColor==='rgb(0, 0, 0)' && getComputedStyle(document.body).color==='rgb(236, 230, 218)'"))
    check('opaque cards',page.evaluate("[...document.querySelectorAll('.card:not(.hero)')].every(e=>getComputedStyle(e).backgroundColor==='rgb(10, 10, 9)'&&getComputedStyle(e).backdropFilter==='none')"))
    check('bar optical material',page.evaluate("getComputedStyle(document.querySelector('.topbar')).backdropFilter==='blur(22px) saturate(1.4)'"))
    check('panel optical material',page.evaluate("getComputedStyle(document.querySelector('.sidebar')).backdropFilter==='blur(28px) saturate(1.3)'"))
    check('no nested blur',page.evaluate("[...document.querySelectorAll('.glass button')].every(e=>getComputedStyle(e).backdropFilter==='none')"))
    check('primary solid brass',page.evaluate("let s=getComputedStyle(document.querySelector('.daily-action .primary'));s.backgroundColor==='rgb(195, 170, 132)' && s.backgroundImage==='none' && s.color==='rgb(0, 0, 0)'"))
    check('Lucide geometry',page.evaluate("let s=getComputedStyle(document.querySelector('#nav .icon'));s.width==='20px' && s.height==='20px' && s.strokeWidth==='2px'"))
    check('sidebar subtitle removed',page.locator('#sidebar .brand-sub').count()==0)
    # Atlas is explicitly opt-in. Exercise the real enabled navigation using the
    # same synthetic settings as atlas_visual_fidelity.py, then restore the fixture.
    original_db=page.evaluate('JSON.stringify(db)')
    page.evaluate("db.rewards23={enabled:true,feedback:false,visual:true,home:true};db.atlasV3={...FocoAtlasEngine.defaults(),enabled:true};go('stats')")
    check('progress test Atlas fixture enabled',page.evaluate("db.rewards23.enabled&&db.atlasV3.enabled&&validateBackup(db)"))
    for width in (1440,1024,820,390,320):
        page.set_viewport_size({'width':width,'height':900})
        page.evaluate("go('stats')")
        page.locator('#content .atlas-unified-nav').wait_for(state='visible')
        result=page.evaluate("""()=>{
            const n=document.querySelector('#content .atlas-unified-nav');
            const r=n.getBoundingClientRect(),s=getComputedStyle(n);
            const tabs=[...n.querySelectorAll('button')].filter(b=>!b.hidden&&b.getClientRects().length);
            const group=n.querySelector('.final-tabs'),cols=getComputedStyle(group).gridTemplateColumns.split(' ').length;
            const expected=innerWidth>1199?6:innerWidth>700?4:innerWidth>520?3:2;
            const buttons=tabs.map(b=>{
                const c=getComputedStyle(b),q=b.getBoundingClientRect();
                const label=b.querySelector('span');
                return {label:b.textContent.trim(),fits:q.left>=r.left-1&&q.right<=r.right+1,height:q.height,wrap:c.overflowWrap,wordBreak:c.wordBreak,labelWrap:label?getComputedStyle(label).overflowWrap:'normal',labelFits:!label||label.scrollWidth<=label.clientWidth+1};
            });
            return {count:tabs.length,cols,expected,margin:parseFloat(s.marginBottom),buttons,scroll:document.documentElement.scrollWidth,width:innerWidth};
        }""")
        check(f'{width} progress navigation spacing and word-safe tabs: {result}',result['count']==12 and result['cols']==result['expected'] and result['margin']>=14 and result['scroll']<=result['width'] and all(b['fits'] and b['height']>=44 and b['wrap']=='normal' and b['wordBreak']=='normal' and b['labelWrap']=='normal' and b['labelFits'] for b in result['buttons']))
    # Audit real panel separation across every destination, with Atlas enabled.
    # Compare only independent surfaces sharing a structural layout, never list rows.
    spacing_failures=[]
    destinations=['home','focus','stats','calendar','week','reviews','routine','courses','cycle','errors','settings','more']
    for width in (1440,1024,820,390,320):
        page.set_viewport_size({'width':width,'height':900})
        for destination in destinations:
            page.evaluate('(name)=>go(name)',destination)
            result=page.evaluate("""()=>{
                const root=document.getElementById('content'),minimum=innerWidth<=760?12:14;
                const groups=[...root.querySelectorAll('.ed-home-grid,.ed-home-left,.ed-home-right,.ed-agenda,.ed-week-layout,.rfc-column,.rfc-grid,.rfc-courses-grid,.final-split,.final-settings,.final-tools-grid,.final-summary-grid,.final-stat-section'),...root.querySelectorAll(':scope > .stack,:scope > .grid,.final-stat-section > .grid')];
                const visible=e=>!e.closest('[hidden]')&&getComputedStyle(e).display!=='none';
                const surface=e=>e.matches('.card,.ui-disclosure,.home-approved-folds,.home-approved-left,.ed-hero-metric');
                const flat=e=>[...e.children].filter(visible).flatMap(c=>getComputedStyle(c).display==='contents'?flat(c):[c]);
                const findings=[];let measured=0;
                for(const g of groups.filter(visible)){
                    const s=getComputedStyle(g);
                    if(!['grid','flex','inline-grid','inline-flex'].includes(s.display))continue;
                    if(parseFloat(s.rowGap)<minimum-.5||parseFloat(s.columnGap)<minimum-.5)findings.push({group:g.className,reason:'structural gap',row:s.rowGap,col:s.columnGap});
                    const cards=flat(g).filter(surface).map(e=>({name:e.id||e.className,r:e.getBoundingClientRect()})).filter(e=>e.r.width>0&&e.r.height>0);
                    for(let i=0;i<cards.length;i++)for(let j=i+1;j<cards.length;j++){
                        const a=cards[i],b=cards[j],x=Math.min(a.r.right,b.r.right)-Math.max(a.r.left,b.r.left),y=Math.min(a.r.bottom,b.r.bottom)-Math.max(a.r.top,b.r.top);
                        if(x>=Math.min(a.r.width,b.r.width)*.5){
                            const gap=Math.max(a.r.top,b.r.top)-Math.min(a.r.bottom,b.r.bottom);measured++;
                            if(gap<minimum-.5)findings.push({group:g.className,a:a.name,b:b.name,axis:'vertical',gap});
                        }else if(y>=Math.min(a.r.height,b.r.height)*.5){
                            const gap=Math.max(a.r.left,b.r.left)-Math.min(a.r.right,b.r.right);measured++;
                            if(gap<minimum-.5)findings.push({group:g.className,a:a.name,b:b.name,axis:'horizontal',gap});
                        }
                    }
                }
                const adaptive=root.querySelector('.atlas-today-adaptive'),mission=root.querySelector('.atlas-today-mission');
                let home=null;
                if(adaptive&&mission){
                    const a=adaptive.getBoundingClientRect(),b=mission.getBoundingClientRect(),s=getComputedStyle(adaptive);
                    home={gap:a.top-b.bottom,margin:s.marginTop,border:s.borderTopWidth};
                    if(parseFloat(s.marginTop)!==0||parseFloat(s.borderTopWidth)<1||home.gap<minimum-.5)findings.push({reason:'home independent mission and adaptive',...home});
                }
                return {findings,measured,groups:groups.length,home,overflow:document.documentElement.scrollWidth>innerWidth};
            }""")
            name=f'global spacing {width} {destination}: {result}'
            if result['findings'] or result['overflow']:
                spacing_failures.append(name)
            else:
                checks.append(name)
    # Report every failing destination at once rather than stopping at the first one.
    assert not spacing_failures, '\n'.join(spacing_failures)
    # The original non-Atlas interface must also keep independent cards apart.
    page.evaluate("db.atlasV3.enabled=false;go('home')")
    for width in (1440,390,320):
        page.set_viewport_size({'width':width,'height':900})
        page.evaluate("go('home')")
        check(f'legacy home {width} no fused adaptive card',page.evaluate("""()=>{
            const e=document.querySelector('#content .ed-home-right #adaptivePanel');if(!e)return false;
            const s=getComputedStyle(e),p=e.previousElementSibling;
            return parseFloat(s.marginTop)===0&&parseFloat(s.borderTopWidth)>=1&&(!p||e.getBoundingClientRect().top-p.getBoundingClientRect().bottom>=11.5);
        }"""))
    page.set_viewport_size({'width':1440,'height':900})
    page.evaluate("(raw)=>{db=JSON.parse(raw);go('home')}",original_db)
    page.evaluate("go('calendar')")
    check('selected agenda pigment',page.evaluate("getComputedStyle(document.querySelector('#nav [data-nav=calendar]')).color==='rgb(143, 161, 179)'"))
    check('inactive navigation neutral',page.evaluate("getComputedStyle(document.querySelector('#nav [data-nav=home]')).color==='rgb(185, 178, 165)'"))
    # Verify all twelve approved pigments in the actual navigation CSS, with and without quiet mode.
    check('12 unique module pigments in desktop, mobile and tools, including quiet mode',page.evaluate("""expected=>{
        const hadQuiet=document.body.classList.contains('ui-quiet');
        const host=document.createElement('div');host.style.cssText='position:fixed;left:-10000px;top:0;pointer-events:none';document.body.append(host);
        try{
            for(const quiet of [false,true]){
                document.body.classList.toggle('ui-quiet',quiet);
                for(const scope of ['nav','mobile-nav','ui-tools','final-tool-group']){
                    const nav=document.createElement('nav');nav.className=scope;host.append(nav);
                    const colors=[];
                    for(const [key,want] of Object.entries(expected)){
                        const b=document.createElement('button');b.dataset.nav=key;b.textContent=key;b.className='active';nav.append(b);
                        const c=getComputedStyle(b);
                        if(scope==='final-tool-group'){
                            const swatch=document.createElement('span');swatch.style.color='var(--nav-pigment)';b.append(swatch);colors.push(getComputedStyle(swatch).color);
                        }else{
                            colors.push(c.color);
                            if(c.color!==want||c.borderTopColor==='rgba(0, 0, 0, 0)'||c.backgroundColor==='rgba(0, 0, 0, 0)')return false;
                            b.classList.remove('active');if(getComputedStyle(b).color!=='rgb(185, 178, 165)')return false;
                        }
                        if(colors[colors.length-1]!==want)return false;
                    }
                    if(new Set(colors).size!==12)return false;
                    nav.remove();
                }
            }
            return true;
        }finally{host.remove();document.body.classList.toggle('ui-quiet',hadQuiet)}
    }""",{"home":"rgb(195, 170, 132)","focus":"rgb(120, 183, 178)","stats":"rgb(162, 148, 180)","calendar":"rgb(143, 161, 179)","reviews":"rgb(163, 173, 138)","routine":"rgb(192, 138, 110)","more":"rgb(168, 162, 154)","week":"rgb(129, 150, 207)","courses":"rgb(200, 182, 108)","cycle":"rgb(130, 157, 118)","errors":"rgb(201, 137, 154)","settings":"rgb(181, 190, 194)"}))
    for quiet in (False,True):
        page.evaluate("(quiet)=>{db.ui={...db.ui,quiet};go('home')}",quiet)
        for name,color in [('home','rgb(195, 170, 132)'),('focus','rgb(120, 183, 178)')]:
            page.evaluate('(name)=>go(name)',name)
            check(f'actual {name} pigment quiet={quiet}',page.evaluate("([name,color])=>{const b=document.querySelector('#nav [data-nav='+name+']');return b&&b.classList.contains('active')&&b.getAttribute('aria-current')==='page'&&getComputedStyle(b).color===color}",[name,color]))
    page.evaluate("db.ui={...db.ui,quiet:false};go('calendar')")
    page.locator('[data-act=newTask]').first.click()
    check('dialog optical panel',page.evaluate("getComputedStyle(document.querySelector('dialog')).backdropFilter.includes('blur(28px)')"))
    page.evaluate("document.querySelector('dialog').close();go('home')")
    page.emulate_media(reduced_motion='reduce',contrast='more')
    check('OS contrast opaque',page.evaluate("getComputedStyle(document.querySelector('.topbar')).backdropFilter==='none' && getComputedStyle(document.querySelector('.topbar')).backgroundColor==='rgb(11, 10, 9)'"))
    check('OS reduced motion',page.evaluate("getComputedStyle(document.querySelector('.topbar')).animationName==='none'"))
    page.emulate_media(reduced_motion='no-preference',contrast='no-preference')
    for flag,expr in [('quiet',"db.ui={simple:true,pins:['calendar','routine'],quiet:true}"),('calm',"db.ui=undefined;db.settings.calm=true"),('daily',"db.settings.calm=false;db.daily21={quick:5,immersive:true,autoPlan:false,finish:'stop',soft:true,reward:false,cycle:false,days:[]}"),('environment',"db.daily21=undefined;db.env22={sound:'brown',volume:15,visual:'legacy',guard:false,calm:true}")]:
        page.evaluate(expr+';go("home")')
        check(flag+' disables glass',page.evaluate("getComputedStyle(document.querySelector('.topbar')).backdropFilter==='none'"))
        check(flag+' disables texture',page.evaluate("getComputedStyle(document.querySelector('.hero'),'::after').display==='none'"))
    page.evaluate("db.env22=undefined;db.ui=undefined;db.settings.calm=false;db.daily21=undefined;go('home');demo()")
    pages=['home','routine','calendar','week','focus','courses','cycle','reviews','errors','stats','settings','more']
    for w,h in [(1440,900),(1024,768),(820,1180),(390,844),(320,640)]:
        page.set_viewport_size({'width':w,'height':h})
        for name in pages:
            page.evaluate('(n)=>go(n)',name)
            check(f'{w} {name} no horizontal overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        page.evaluate("go('calendar')")
        page.locator('[data-act=newTask]').first.click()
        if w<=950:
            check(f'{w} touch input >=16px',page.evaluate("parseFloat(getComputedStyle(document.querySelector('#f-title')).fontSize)>=16"))
        check(f'{w} dialog fits',page.evaluate("document.querySelector('dialog').getBoundingClientRect().width<=innerWidth"))
        page.evaluate("document.querySelector('dialog').close();go('home')")
        if w<=950:
            check(f'{w} mobile labels >=12px',page.evaluate("[...document.querySelectorAll('#mobileNav button')].every(e=>parseFloat(getComputedStyle(e).fontSize)>=12)"))
            check(f'{w} mobile tap height >=44px',page.evaluate("[...document.querySelectorAll('#mobileNav button')].every(e=>e.getBoundingClientRect().height>=44)"))
            check(f'{w} update visible',page.locator('.app-update-mobile').is_visible())
        else:
            check(f'{w} desktop update visible',page.locator('.app-update').is_visible())
    page.set_viewport_size({'width':390,'height':844})
    page.evaluate("db.ui={simple:true,pins:['calendar','routine'],quiet:false,large:true,contrast:true};go('home')")
    check('large body text',page.evaluate("parseFloat(getComputedStyle(document.body).fontSize)>=18"))
    check('large text overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    check('contrast glass fallback',page.evaluate("getComputedStyle(document.querySelector('.topbar')).backdropFilter==='none'"))
    page.evaluate("go('focus');minimal=true;render()")
    check('immersive no chrome',not page.locator('#mobileNav').is_visible() and not page.locator('.topbar').is_visible())
    check('no runtime errors',not errors)
    ctx.close();browser.close()
finally:srv.shutdown()
print(f'V2.5.1 visual: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
