"""V5: telas de quatro áreas, hoje abertas como Ferramentas do Animum ou com foco.interface=v5. A interface anterior é coberta pelos testes herdados."""
import datetime
from pathlib import Path
import functools,os,threading
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'v5-captures';OUT.mkdir(exist_ok=True)
class Q(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(ROOT)));threading.Thread(target=srv.serve_forever,daemon=True).start()
URL=f'http://127.0.0.1:{srv.server_port}/';checks=[]
def ck(n,v,d=''):
 assert v,(n,d)
 checks.append(n)
SEED="""()=>{db=fresh();db.courses=[{id:'c1',name:'Prefeitura A — Arquiteto',board:'X',role:'Arquiteto',exam:plusDays(today(),60)},{id:'c2',name:'Estado B — Arquiteto',board:'Y',role:'Arquiteto',exam:''}];
db.topics=['a','b','c','d','e','f','g'].map((x,i)=>({id:'t'+x,course:i%2?'c2':'c1',name:'Assunto '+x,subject:'Matéria',material:'',weight:3,difficulty:3,status:'new',reviewCreated:false}));
const T=(id,d,o={})=>({id,title:'Tarefa '+id,date:plusDays(today(),d),time:'',course:'c1',topic:'ta',type:'study',minutes:25,priority:2,done:false,...o});
db.tasks=[T('h1',0,{priority:3}),T('h2',0,{topic:'tb',course:'c2'}),T('h3',0),T('h4',0),T('h5',0,{priority:1}),T('v1',-4),T('v2',-6),T('v3',-9),T('v4',-9)];save();go('home')}"""
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--autoplay-policy=no-user-gesture-required'])
 c=b.new_context(viewport={'width':390,'height':844},service_workers='block',locale='pt-BR',timezone_id='America/Sao_Paulo')
 c.add_init_script("try{const m=localStorage.getItem('foco.interface');if(!m||m==='nova')localStorage.setItem('foco.interface','v5')}catch{}")
 q=c.new_page();errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
 q.clock.install(time=datetime.datetime(2026,12,16,13,0));q.goto(URL);q.wait_for_function('window.FocoV5');ck('interface V5 disponível',q.evaluate("FocoV5.on&&document.body.classList.contains('v5')"))
 q.evaluate(SEED)
 # Hoje curta, uma sugestão, quatro áreas
 ck('no máximo três tarefas à vista',q.locator('.v5-queue>div>.v5-task:visible').count()==3)
 ck('o resto fica recolhido','Ver o resto · 2' in q.locator('.v5-queue').inner_text())
 ck('próxima ação é a primeira da fila',q.evaluate("document.querySelector('.daily-action h2').textContent==='Tarefa h1'&&FocoAdaptive.recommendation().id==='h1'&&FocoV5.next().id==='h1'"))
 ck('nenhuma segunda sugestão concorrente',q.locator('.home-approved-suggestion').count()==0)
 ck('meta mínima aparece primeiro','Mínimo do dia: 15 min' in q.locator('.ed-hero-metric').inner_text())
 ck('quatro áreas no menu',q.locator('#mobileNav button').all_inner_texts()==['Hoje','Foco','Plano','Edital'],q.locator('#mobileNav button').all_inner_texts())
 ck('etiqueta curta do concurso',q.locator('.v5-tag').first.inner_text()=='Prefeitura A')
 for area,pages in (('calendar',['calendar','cycle','reviews','routine']),('courses',['courses','errors','stats'])):
  q.locator(f'#mobileNav [data-v5-area={area}]').click()
  for x in pages:
   q.locator(f'.v5-tabs [data-nav={x}]').click();ck('aba '+x,q.evaluate('page')==x and q.locator('.v5-tabs [aria-current=page]').count()==1)
 q.evaluate("go('home')")
 # pendências: guardar, desfazer, distribuir
 q.locator('[data-v5=shelve-all]').click();ck('guardadas saem da fila',q.evaluate("pending().length===5&&db.tasks.filter(t=>t.guardada).length===4"))
 q.locator('.v5-undo').click();ck('desfazer devolve',q.evaluate("pending().length===9&&!db.tasks.some(t=>t.guardada)"))
 q.locator('[data-v5=spread]').click();ck('distribuição em 7 dias sem atraso',q.evaluate("['v1','v2','v3','v4'].every(k=>{const t=db.tasks.find(x=>x.id===k);return t.date>=today()&&t.date<=plusDays(today(),6)})&&validateBackup(db)"))
 q.evaluate(SEED)
 q.locator('.v5-queue .v5-menu summary').first.click();ck('menu da tarefa',q.locator('.v5-menu[open] button:visible').count()==4);q.screenshot(path=str(OUT/'menu.png'))
 q.keyboard.press('Escape');ck('Esc fecha o menu',q.locator('.v5-menu[open]').count()==0)
 q.locator('.v5-queue .v5-menu summary').first.click();q.locator('.v5-menu[open] [data-v5=tomorrow]').click();ck('passar para amanhã',q.evaluate("db.tasks.find(t=>t.id==='h1').date===plusDays(today(),1)"));q.locator('.v5-undo').click()
 # sessão até o fim, com aviso e fechamento
 q.evaluate("()=>{window.__chimes=0;const o=AudioContext.prototype.createOscillator;AudioContext.prototype.createOscillator=function(){window.__chimes++;return o.call(this)};const o2=AudioContext.prototype.createBufferSource;AudioContext.prototype.createBufferSource=function(){window.__chimes+=2;return o2.call(this)};window.__vib=0;navigator.vibrate=()=>{window.__vib++;return true}}")
 q.locator('[data-daily=quick]').click();q.wait_for_function('db.timer?.running');q.wait_for_timeout(150);q.screenshot(path=str(OUT/'sessao.png'))
 ck('relógio cabe no anel',q.evaluate("(()=>{const a=document.querySelector('#clock').getBoundingClientRect(),b=document.querySelector('.ringinner').getBoundingClientRect();return a.width<b.width&&b.width>200})()"))
 q.clock.fast_forward(301000);q.wait_for_selector('#focoV5Dialog[open]')
 ck('sessão registrada com a tarefa',q.evaluate("db.sessions.length===1&&db.sessions[0].seconds===300&&db.sessions[0].tarefa==='h1'&&db.timer===null"))
 ck('som e vibração no fim',q.evaluate('__chimes>=2&&__vib===1'),q.evaluate('[__chimes,__vib]'))
 q.screenshot(path=str(OUT/'fim.png'));q.fill('#v5Stop','página 12');q.locator('[data-v5=more]').click();q.wait_for_function('db.timer?.running')
 ck('mais 5 minutos na mesma tarefa',q.evaluate("db.timer.task==='h1'&&db.timer.target===300&&db.tasks.find(t=>t.id==='h1').parou==='página 12'"))
 q.clock.fast_forward(301000);q.wait_for_selector('#focoV5Dialog[open]');ck('onde parou é lembrado',q.input_value('#v5Stop')=='página 12')
 q.locator('[data-v5=later]').click();q.evaluate("go('home')");ck('Hoje mostra onde parou','página 12' in q.locator('.daily-action').inner_text())
 ck('mínimo feito vira bônus','Mínimo do dia' in q.locator('.ed-hero-metric').inner_text())
 q.locator('[data-daily=quick]').click();q.wait_for_function('db.timer?.running');q.clock.fast_forward(301000);q.wait_for_selector('#focoV5Dialog[open]');q.locator('[data-v5=done]').click()
 ck('tarefa concluída',q.evaluate("db.tasks.find(t=>t.id==='h1').done&&!('parou' in db.tasks.find(t=>t.id==='h1'))&&page==='home'"));ck('bônus depois do mínimo','bônus' in q.locator('.ed-hero-metric').inner_text())
 # pausa e volta
 q.locator('[data-daily=quick]').click();q.wait_for_function('db.timer?.running');q.clock.fast_forward(301000);q.wait_for_selector('#focoV5Dialog[open]');q.locator('[data-v5=rest]').click();q.wait_for_function("db.timer?.kind==='break'")
 q.clock.fast_forward(1000*60*6);q.wait_for_selector('#focoV5Dialog[open]');ck('volta da pausa com próximo passo','Próximo passo' in q.locator('#focoV5Dialog').inner_text());q.screenshot(path=str(OUT/'volta.png'));q.locator('#focoV5Dialog [data-v5=close]').last.click()
 # travei e captura
 q.evaluate("go('home')");q.locator('.home-approved-actions [data-v5=stuck]').click();ck('travei oferece saídas',q.locator('#focoV5Dialog .v5-stack button').count()==4);q.screenshot(path=str(OUT/'travei.png'));q.locator('[data-v5=tiny]').click();q.wait_for_function('db.timer?.running');ck('passo de 2 minutos',q.evaluate('db.timer.target===120'))
 q.locator('[data-v5=stuck]:visible').first.click();q.locator('#focoV5Dialog [data-v5=capture]').click();q.fill('#v5Thought','Comprar caneta <b>azul</b>');q.locator('#v5Capture button').click();ck('captura não para o cronômetro',q.evaluate("db.timer.running&&db.notes.at(-1).text.includes('<b>')"))
 q.evaluate("afWithTimerLock(()=>cancelTimerForTest?.()).catch?.(()=>{})") if False else q.evaluate("()=>{db.timer=null;save();go('home')}")
 q.locator('[data-v5-fold=notes] summary').first.click();ck('pensamento escapado com segurança',q.locator('[data-v5-fold=notes] b').count()==0);q.locator('[data-v5=note-task]').first.click();ck('pensamento vira tarefa',q.evaluate("db.tasks.at(-1).title.startsWith('Comprar')&&db.notes.length===0"))
 # revisões: uma por vez, com teto e memória
 q.evaluate(SEED);q.evaluate("()=>{setTopicStatus(topic('ta'),'studied');save()}");ck('uma única revisão criada',q.evaluate("db.tasks.filter(t=>t.type==='review').length===1&&db.tasks.at(-1).date===plusDays(today(),1)"))
 q.evaluate("()=>{db.foco5={revisoesDia:2};for(const k of ['tb','tc','td'])setTopicStatus(topic(k),'studied')}")
 ck('teto diário empurra o excedente',q.evaluate("db.tasks.filter(t=>t.type==='review'&&t.date===plusDays(today(),1)).length===2&&db.tasks.filter(t=>t.type==='review'&&t.date===plusDays(today(),2)).length===2"))
 q.evaluate("()=>{const r=db.tasks.find(t=>t.type==='review'&&t.topic==='ta');r.date=today();save();render()}");q.locator('[data-daily=quick]').click();q.wait_for_function('db.timer?.running')
 ck('revisão de hoje vem antes do estudo novo',q.evaluate("db.tasks.find(t=>t.id===db.timer.task).type==='review'"))
 q.clock.fast_forward(301000);q.wait_for_selector('#focoV5Dialog[open]');q.locator('.v5-grade label').nth(2).click();q.screenshot(path=str(OUT/'revisao.png'));q.locator('[data-v5=done]').click()
 ck('esqueci volta em até 2 dias',q.evaluate("(()=>{const n=db.tasks.filter(t=>t.type==='review'&&t.topic==='ta'&&!t.done);return n.length===1&&n[0].date<=plusDays(today(),3)&&n[0].date>today()})()"),q.evaluate("db.tasks.filter(t=>t.topic==='ta'&&t.type==='review').map(t=>[t.date,t.done])"))
 q.evaluate("()=>{db.tasks=db.tasks.filter(t=>t.type!=='review');db.foco5={revisoesDia:5};db.tasks.push({id:'r1',title:'Revisão · a',date:today(),time:'',course:'c1',topic:'ta',type:'review',minutes:15,priority:2,done:false});save();go('reviews')}")
 q.locator('[data-toggle=r1]').first.click();ck('concluir na lista marca a próxima em 7 dias',q.evaluate("db.tasks.filter(t=>t.anterior==='r1'&&t.date===plusDays(today(),7)).length===1"))
 q.evaluate("()=>{const e=document.createElement('input');e.type='checkbox';e.dataset.toggle='r1';e.checked=true;document.querySelector('#content').append(e);e.click()}");ck('desmarcar retira a próxima',q.evaluate("!db.tasks.some(t=>t.anterior==='r1')"))
 # dados e telas
 ck('backup válido',q.evaluate('validateBackup(JSON.parse(localStorage.getItem(KEY)))'));
 for w,h in((320,700),(390,844),(768,1024),(1366,768)):
  q.set_viewport_size({'width':w,'height':h})
  for x in ['home','focus','calendar','week','cycle','reviews','routine','courses','errors','stats','settings','more']:
   q.evaluate('x=>go(x)',x);r=q.evaluate("""()=>({o:document.documentElement.scrollWidth-innerWidth,s:[...document.querySelectorAll('#content button,#content summary,#nav button,#mobileNav button,.topbar button')].filter(e=>e.checkVisibility()&&e.getClientRects().length&&!e.closest('.heat-scroll')&&!e.matches('.day')).map(e=>[e.textContent.trim().slice(0,24)||e.getAttribute('aria-label'),Math.round(e.getBoundingClientRect().width),Math.round(e.getBoundingClientRect().height)]).filter(a=>a[2]<40||a[1]<36),n:[...document.querySelectorAll('button')].filter(e=>e.checkVisibility()&&!e.textContent.trim()&&!e.getAttribute('aria-label')).length})""")
   ck(f'sem rolagem lateral {x} {w}',r['o']<=0,r);ck(f'alvos de toque {x} {w}',not r['s'],r['s'][:6]);ck(f'botões com nome {x} {w}',r['n']==0)
 # Atlas ligado e app sem registros: a ação principal precisa continuar na tela Hoje
 keep=q.evaluate("localStorage.getItem(KEY)");q.set_viewport_size({'width':1366,'height':768})
 for seed,nome in (("db.tasks=[];db.courses=[];db.sessions=[];db.notes=[]",'vazio'),("",'com dados')):
  q.evaluate("()=>{"+seed+";db.rewards23={enabled:true,feedback:false,visual:true,home:true};save();render()}")
  q.evaluate("go('settings')");q.evaluate("document.querySelector('[data-final=setting-tab][data-value=motivation]')?.click()");q.evaluate("document.querySelector('[data-atlas=enable]')?.click()");q.evaluate("go('home')")
  ck('Atlas ligado '+nome,q.evaluate("document.querySelectorAll('.atlas-today-identity').length===1"))
  ck('Hoje mostra a ação principal '+nome,q.locator('.home-approved [data-daily=quick]').is_visible() and q.locator('.v5-queue').is_visible() and q.locator('.ed-hero-metric').is_visible())
  q.screenshot(path=str(OUT/('atlas_'+nome.replace(' ','_')+'.png')));
  q.evaluate("k=>{localStorage.setItem(KEY,k)}",keep);q.reload();q.wait_for_function('window.FocoV5?.on')
 q.set_viewport_size({'width':390,'height':844})
 # voltar à interface anterior preserva os registros
 q.set_viewport_size({'width':390,'height':844});before=q.evaluate("localStorage.getItem(KEY)");q.evaluate("go('settings')");q.locator('[data-final=setting-tab][data-value=interface]').click();q.locator('[data-v5=switch-ui]').click();q.wait_for_function("window.FocoV5&&!FocoV5.on")
 ck('interface anterior com os mesmos dados',q.evaluate("JSON.parse(localStorage.getItem(KEY)).tasks.length")==len(__import__('json').loads(before)['tasks']) and q.locator('.v5-tabs').count()==0)
 q.evaluate("go('settings')");q.locator('[data-final=setting-tab][data-value=interface]').click();q.locator('[data-v5=switch-ui]').click();q.wait_for_function("window.FocoV5&&FocoV5.on");ck('retorno à interface nova',True)
 ck('sem erros no console',not errs,errs[:4]);b.close()
srv.shutdown();print(f'FOCO V5: {len(checks)}/{len(checks)} checks passed')
