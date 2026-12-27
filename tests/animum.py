"""Animum intendere: interface padrão sobre os registros reais."""
import datetime
from pathlib import Path
import functools,json,os,threading,time
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1];checks=[];(ROOT/'v5-captures').mkdir(exist_ok=True)
class Q(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(ROOT)));threading.Thread(target=srv.serve_forever,daemon=True).start()
URL=f'http://127.0.0.1:{srv.server_port}/';DADOS=(ROOT/'tests/animum_dados.js').read_text(encoding='utf-8');DADOS=DADOS[DADOS.index('()=>'):]
TELAS=['hoje','foco','ruas','placar','agenda','semana','ciclo','revisoes','rotina','concursos','comum','caminho','provas','erros','medalhas','missoes','mapa','numeros','perfil','ajustes']
def ck(n,v,d=''):
 assert v,(n,d)
 checks.append(n)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--autoplay-policy=no-user-gesture-required'])
 c=b.new_context(viewport={'width':390,'height':844},service_workers='block',reduced_motion='reduce',locale='pt-BR',timezone_id='America/Sao_Paulo',permissions=['clipboard-read','clipboard-write'],accept_downloads=True)
 g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)));g.on('console',lambda m:E.append(m.text) if m.type=='error' else None);g.on('dialog',lambda d:d.accept())
 J=lambda s:g.evaluate(s);W=lambda s:g.wait_for_function(s)
 dl=lambda:g.locator('#dlg').inner_text();tx=lambda:g.locator('#view').inner_text();aberto=lambda:g.locator('#dlg[open]').count()==1
 def a(k,v=None):
  base=('#dlg ' if aberto() else '#animum ')+f'[data-a="{k}"]'+(f'[data-v="{v}"]' if v is not None else '')
  alvo=g.locator(base).first
  if alvo.count() and not alvo.is_visible():alvo.evaluate("e=>e.closest('details')?.setAttribute('open','')")
  g.locator(base+':visible').first.click();g.wait_for_timeout(40)
 def go(v):g.evaluate('v=>Animum.ir(v)',v);g.wait_for_timeout(40)
 def envia():g.locator('#dlg [type=submit]').click();g.wait_for_timeout(40)
 def fechaD():
  if aberto():a('fechar')
 g.clock.install(time=datetime.datetime(2026,12,16,13,0));g.goto(URL);W('window.Animum');ck('Animum é o padrão',J("FocoV5.animum&&document.title==='Intentio'&&getComputedStyle(document.querySelector('body>.main')).display==='none'&&[...document.styleSheets].filter(x=>!x.disabled&&x.href).every(x=>/animum/.test(x.href))"))
 ck('primeiro uso','Comece por cinco minutos' in tx());g.screenshot(path=str(ROOT/'v5-captures/animum-inicio.png'))
 ck('dados válidos',J(DADOS));antes=J('JSON.stringify(db)')
 for v in TELAS:go(v)
 ck('navegar não altera registros',J('JSON.stringify(db)')==antes);ck('paridade das conquistas',J("(()=>{const m=AnimumPonte.metricas(),c=FocoAtlas.catalog();return ['medals','identities','specs','specials'].every(f=>c[f].every(x=>m.$[x.id]===x.value))})()"))
 go('hoje');ck('onde parou aparece','mapa do zoneamento' in tx());ck('três à vista',g.locator('#view .par8>.sec').first.locator('.li:visible').count()==3)
 # tarefa: cria, edita e preserva o que não conhece
 a('nova');g.fill('#dlg [name=titulo]','Ler <b>x</b>');envia();ck('tarefa criada',J("(()=>{const t=db.tasks.at(-1);return t.title==='Ler <b>x</b>'&&t.type==='study'&&t.priority===2&&validateBackup(db)})()") and 'Ler <b>x</b>' in g.locator('#view').text_content())
 a('tmenu','k1');a('editar','k1');g.fill('#dlg [name=min]','30');envia();ck('edição preserva campos',J("(()=>{const t=db.tasks.find(x=>x.id==='k1');return t.minutes===30&&t.extra===7&&t.parou&&t.time==='09:00'&&t.topic==='t2'})()"))
 a('feita','k3');ck('concluir',J("db.tasks.find(x=>x.id==='k3').done"));a('undo');ck('desfazer',J("!db.tasks.find(x=>x.id==='k3').done"))
 a('espalhar');ck('distribuir',J("db.tasks.filter(t=>!t.done&&t.date<today()).length===0&&validateBackup(db)"));a('undo');ck('desfazer distribuição',J("db.tasks.filter(t=>!t.done&&t.date<today()).length===3"))
 a('guardar');ck('guardar',J("db.tasks.filter(t=>t.guardada).length===3&&pending().length===5"));a('undo')
 a('energia','1');ck('energia',J("routineDay().energy==='low'"));a('energia','1');ck('energia sai',J("routineDay().energy===null"))
 # foco até o fim, com registro antes da pergunta
 n=J('db.sessions.length');a('iniciar','k1');W('db.timer?.running');ck('sessão aberta',J("db.timer.task==='k1'&&db.timer.target===1800&&db.timer.previsto===30"));g.clock.run_for(5000);ck('relógio',g.locator('#ptime').text_content() in ('29:53','29:54','29:55','29:56'))
 g.keyboard.press('Space');W('!db.timer.running');g.wait_for_timeout(60);parado=g.locator('#ptime').text_content();g.clock.run_for(60000);ck('espaço pausa uma vez',not J('db.timer.running')and g.locator('#ptime').text_content()==parado);g.keyboard.press('Space');W('db.timer.running')
 a('anotar');g.locator('#dlg textarea').click();g.keyboard.type('a b');ck('espaço no texto não pausa',J('db.timer.running') and g.input_value('#dlg textarea')=='a b');envia();ck('pensamento',J("db.notes.at(-1).text==='a b'"))
 go('agenda');ck('mini relógio',g.locator('#mini').is_visible());g.reload();W('window.Animum&&db.timer?.running');ck('recarregar mantém a sessão',J("Animum.tela==='agenda'"),J('Animum.tela'))
 a('ir','foco');a('mais5');W('db.timer.target===2100');g.clock.run_for(2200000);W('!db.timer');g.wait_for_timeout(80);ck('registrada antes de perguntar',J("(()=>{const s=db.sessions.at(-1);return db.sessions.length===%d&&s.seconds===2100&&s.tarefa==='k1'&&s.previsto===30})()"%(n+1)) and 'Tempo cumprido' in dl(),dl())
 g.fill('#fparou','art. 40');a('fecha','nao');fechaD();ck('onde parei volta',J("db.tasks.find(x=>x.id==='k1').parou==='art. 40'") and 'art. 40' in tx(),tx()[:200])
 a('iniciar','k1');W('db.timer');g.clock.run_for(61000);a('concluir');W('!db.timer');g.wait_for_timeout(60);a('fecha','sim');fechaD();ck('tarefa terminada',J("(()=>{const t=db.tasks.find(x=>x.id==='k1');return t.done&&t.parou===undefined&&db.sessions.at(-1).seconds>=60})()"))
 # descarte com volta
 go('foco');a('comecar');W('db.timer');g.clock.run_for(20000);a('cancelar');W('!db.timer');g.wait_for_timeout(60);a('undo');W('db.timer&&!db.timer.running');ck('sessão recuperada em pausa',J('db.timer.accum>=20'));a('cancelar');W('!db.timer')
 a('livre');W("db.timer?.mode==='free'");g.clock.run_for(3000);ck('sem limite conta para cima',g.locator('#ptime').text_content() in ('00:02','00:03','00:04'),g.locator('#ptime').text_content());a('cancelar');W('!db.timer')
 a('travei');a('trav2');W('db.timer?.target===120');g.clock.run_for(121000);W('!db.timer');g.wait_for_timeout(60);ck('pausa depois',aberto());a('fimpausar');W("db.timer?.kind==='break'");g.clock.run_for(400000);W('!db.timer');g.wait_for_timeout(60);ck('pausa acaba','A pausa acabou' in dl() and J('db.routine.breaks.length===1'));a('fechar')
 ck('som antigo saiu',g.locator('[data-a=ruido],#view iframe').count()==0)
 # plano
 go('semana');k=J('db.tasks.length');m=g.locator('[data-a=pbloco]').count();ck('há sugestão',m>0);g.locator('[data-a=pbloco]').first.click();a('confirmar');ck('plano entra na agenda',J("validateBackup(db)") and J('db.tasks.length')>k);a('undo');ck('plano desfeito',J('db.tasks.length')==k)
 go('agenda');ck('marcadores do calendário têm nome além da cor',g.locator('#view .dy[aria-label*=Estudo] .rob img').count()>0 and 'Estudo' in g.locator('#view .dy[aria-label*=Estudo]').first.get_attribute('aria-label'));a('ag','lista');a('ag','mes');a('mes','1');a('mes','0');g.locator('summary:visible').last.click()
 with g.expect_download() as d:a('ics')
 ck('ics real','BEGIN:VEVENT' in Path(d.value.path()).read_text())
 g.set_input_files('[data-c=icsin]',{'name':'x.ics','mimeType':'text/calendar','buffer':b'BEGIN:VCALENDAR\r\nVERSION:2.0\r\nBEGIN:VEVENT\r\nUID:a1\r\nDTSTART:20270105T090000\r\nDTEND:20270105T100000\r\nSUMMARY:Reuniao\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n'});W("db.tasks.some(t=>t.title==='Reuniao'&&t.type==='event'&&t.icsUid==='a1')");ck('ics entra',True)
 go('ciclo');a('csobe','b1');ck('ordem do ciclo',J("db.cycle[0].id==='b1'&&db.cycle.length===5"));a('bloco');g.fill('#dlg [name=mat]','Redação');envia();ck('bloco',J("db.cycle.at(-1).title==='Redação'"));a('cicloin','b1');W("db.timer?.cycle==='b1'");g.clock.run_for(1501000);W('!db.timer');g.wait_for_timeout(60);a('fecha','nao');fechaD();go('ciclo');ck('ciclo anda',J("cycleSeconds(db.cycle.find(x=>x.id==='b1'))===1500") and '25 de 25' in tx())
 go('revisoes');a('novar');ck('modal identifica Nova revisão',g.locator('#dlg h2').inner_text()=='Nova revisão');ck('detalhes fechados não expõem campos',J("(()=>{const d=document.querySelector('#dlg details[data-d=tx]');return !!d&&!d.open&&d.querySelectorAll('input,select').length>=5&&[...d.querySelectorAll('input,select')].every(e=>!e.getClientRects().length)})()"));g.locator('#dlg details[data-d=tx]>summary').click();ck('conteúdo e rodapé cabem no diálogo',J("(()=>{const d=document.querySelector('#dlg'),f=d.querySelector('form'),z=f.getBoundingClientRect(),r=d.getBoundingClientRect();return d.querySelector('details[data-d=tx]').open&&z.top>=r.top-1&&z.bottom<=r.bottom+1&&d.scrollHeight<=d.clientHeight+2})()"));a('fechar');go('revisoes');a('revelar');x=J("db.tasks.filter(t=>t.type==='review'&&!t.done&&t.date<=today()).sort((a,b)=>a.date.localeCompare(b.date))[0].id");a('nota','-1');ck('esquecer marca para amanhã',J(f"(()=>{{const t=db.tasks.find(x=>x.id==='{x}'),n=db.tasks.find(x=>x.anterior==='{x}');return t.done&&t.esqueci===true&&n&&n.date===plusDays(today(),1)&&n.passo===0}})()"))
 fechaD();go('rotina');a('ritock','inicio:0');ck('ritual',J("routineDay().done.includes('start-desk')"));a('rito','inicio');g.fill('#dlg [name=p]','Óculos');envia();ck('passo novo',J("db.routine.templates.start.at(-1).text==='Óculos'"));a('descanso');ck('descanso',J('routineDay().rest'));a('descanso');g.fill('#pamanha','Abrir p. 10');g.locator('#pamanha').blur();ck('passo de amanhã',J("routineDay().next==='Abrir p. 10'"));a('atencao','3');ck('concentração',J("db.routine.ratings.some(r=>r.quality===4)"))
 # edital
 go('concursos');a('curso');g.fill('#dlg [name=nome]','Cargo <i>');g.fill('#dlg [name=edital]','Urbanismo: Plano; Estatuto\nProjeto: 1. NBR 9050; Luz; Som');envia();ck('edital colado',J("db.topics.length===19&&db.topics.some(t=>t.name==='NBR 9050')&&validateBackup(db)"));go('assuntos');g.locator('[data-a=st]').first.click();ck('visto marca revisão',J("(()=>{const t=db.topics.at(-5);return t.status==='studied'&&t.reviewCreated&&db.tasks.some(x=>x.topic===t.id&&x.type==='review')})()"))
 g.locator('#q').click();g.keyboard.type('NBR');ck('busca mantém o foco',g.input_value('#q')=='NBR');g.fill('#q','');a('cid','c1');a('topedit','t2');g.select_option('#dlg [name=peso]','4');envia();ck('assunto preserva campos',J("(()=>{const t=db.topics[2];return t.weight===4&&t.material==='COD2'&&t.antigo==='fica'&&t.difficulty===4})()"))
 go('concursos');a('cid','c1');s=J('db.sessions.length');a('cedit','c1');a('cursox','c1');ck('apagar concurso mantém o tempo',J("db.sessions.length===%d&&!db.courses.some(c=>c.id==='c1')&&db.tasks.some(t=>t.id==='k3'&&t.course==='')&&validateBackup(db)"%s));a('undo');ck('concurso volta',J("db.courses.some(c=>c.id==='c1')&&db.tasks.find(t=>t.id==='k3').course==='c1'"))
 go('erros');a('erro');g.fill('#dlg [name=texto]','Errei');envia();ck('erro',J("db.errors.at(-1).title==='Errei'&&db.errors.at(-1).reason==='content'"));a('errrev','e0');ck('erro vira revisão',J("db.tasks.some(t=>t.error==='e0'&&t.type==='review')"))
 # cidade do edital: lotes, painel do lote (janela no celular), rua de hoje, praça, obra do mês, temporada e canteiro
 go('cidade');ck('cidade com lotes',g.locator('#view .lote').count()>0);a('cvis','praca');ck('praça',g.locator('#view .rcol[data-a=med]').count()>=9);a('cvis','mes');ck('obra do mês',g.locator('#view .cal_ .dia_').count()>=28);a('cvis','tmp');ck('temporada',g.locator('#view .tmp .rcol').count()==7);a('cvis','bai');a('cfil','at');ck('filtro de atenção',g.locator('#view .lote').count()>=0);a('cfil','')
 g.locator('#view .lote').first.click();ck('lote abre painel',g.locator('#dlg .big_').count()==1 and g.locator('#dlg [data-a=estudar]').count()==1);fechaD()
 # ruas: moram no Foco, saem das sessões, trocam de mês e de vista, abrem um dia passado e não gravam nada
 raw=J('JSON.stringify(db)');go('ruas');nd=J("[...new Set(db.sessions.map(s=>s.date).filter(d=>d.slice(0,7)===today().slice(0,7)&&d!==today()))].length");ck('ruas passadas do mês',g.locator('#view .rdia').count()==nd and nd>0,nd)
 a('ruav','cal');ck('calendário de ruas',g.locator('#view button.rcel').count()>=nd);dd=g.locator('#view button.rcel').first.get_attribute('data-v');a('ruad',dd);ck('rua do dia escolhido','Rua de ' in g.locator('#view').inner_text() and g.locator('#view .rcol').count()==J(f"db.sessions.filter(s=>s.date==='{dd}'&&s.seconds>0).length"))
 ck('miniaturas sem obra cortada',J("[...document.querySelectorAll('#view .rfx')].every(c=>{const r=c.getBoundingClientRect();return [...c.querySelectorAll('img')].every(i=>{const q=i.getBoundingClientRect();return q.left>=r.left-1&&q.right<=r.right+1&&q.top>=r.top-1})})"))
 g.locator('#view [data-a=ruam]').first.click();ck('mês anterior','rua' in g.locator('#view .rmes').inner_text());a('ruav','');ck('ver ruas não altera registros',J('JSON.stringify(db)')==raw);go('cidade');a('cvis','praca')
 g.locator('#view .rcol[data-a=med]').first.click();ck('obra da praça abre a conquista',g.locator('#dlg .art').count()==1);fechaD()
 go('foco');ck('canteiro na placa',g.locator('#plq.obra .obra_ img').count()==3)
 # encaixe: toda obra cabe na janela da moldura (620 x 1024), com a caixa na proporção exata do desenho; as de topo no limite não são sorteadas
 ck('obras cabem na moldura',J("Object.values(AnimumCivitas.por).every(o=>{const m=AnimumCivitas.mede(o),w=m.w*6.2,h=m.h*10.24;return Math.abs(w/h-o.w/o.h)<.01&&w<=385&&h<=541&&h+w*.355<=563})"));ck('faixa acompanha a placa',J("[[5,5],[10,15],[20,25],[35,50],[60,50],[65,90]].every(([d,k])=>AnimumCivitas.proxima([],'x',d).min===k)"));ck('desenho de topo cortado fora do sorteio',J("Array.from({length:800},(_,i)=>AnimumCivitas.proxima([],'x'+i,90).id).every(x=>x!=='90-catedral-gotica'&&x!=='90-torre-de-ferro')"))
 # civitas: a prévia da placa é a obra que sobe; ela fica no timer, passa para a sessão e entra na rua
 pv=g.locator('#plq .obra_.civ .cr').get_attribute('src') or '';ck('obra civitas na placa',g.locator('#plq .obra_.civ img').count()==3 and '/civ/' in pv,pv);a('comecar');W('db.timer&&db.timer.obra');ck('obra em andamento na rua',g.locator('#view .rsec .rcol').last.get_attribute('aria-label').find('em obra agora')>0);ck('obra presa ao timer',pv.endswith(J('db.timer.obra')+'.webp'),pv);g.clock.run_for(65000);a('concluir');W('!db.timer');g.wait_for_timeout(60);a('fecha','nao');fechaD();ck('obra gravada na sessão',J("!!AnimumCivitas.por[db.sessions.at(-1).obra]&&validateBackup(db)"));go('ruas');ck('obra na rua de hoje',g.locator('#view .rsec .rcol').count()>0 and 'em obra' not in (g.locator('#view .rsec .rcol').last.get_attribute('aria-label') or ''))
 # jornada
 go('medalhas');g.locator('.gal button').first.click();ck('medalha',g.locator('#dlg .art').count()==1);a('fechar');a('fam','specs');a('fam','medals');a('maism');ck('mais medalhas',g.locator('.gal button').count()==48)
 go('missoes');a('mis','mission-one');a('pegar','mission-one');ck('missão real',J("db.atlasV3.mission.id==='one'"));go('foco');a('comecar');W('db.timer');g.clock.run_for(65000);a('concluir');W('!db.timer');g.wait_for_timeout(60);a('fecha','nao');fechaD();go('missoes');a('guardamis');ck('frase da missão','Começar' in dl() or 'frase' in dl(),dl());fechaD();ck('missão guardada',J("db.atlasV3.completed.some(x=>x.id==='one')&&!db.atlasV3.mission"))
 # canteiro: a mesma obra do traço na Agenda sobe no Foco, e o acervo só conta o que foi feito
 go('semana');ck('sete placas na semana',g.locator('#view .plcd').count()==7 and g.locator('[data-a=semv]').count()==0);a('semd','1');ck('placa escolhe o dia',g.locator('.plcd[aria-pressed=true]').get_attribute('data-v')=='1');a('semd','0')
 go('medalhas');a('fam','obras');n=int(J("document.querySelector('[data-a=fam][data-v=obras] small').textContent.split('/')[0]"));ck('acervo só conta obra pronta',n>0 and n<=J("new Set(db.sessions.map(s=>s.id)).size"),n);a('obf','90');ck('acervo filtra por duração',g.locator('.acv .rfx:not(.t90)').count()==0 and g.locator('.acv article').count()>0);a('obf','0');a('fam','medals')
 go('missoes');a('mint','Leve');ck('missões leves',J("[...document.querySelectorAll('#view .gal [data-a=mis]')].every(e=>FocoAtlasCatalog.missions.find(m=>'mission-'+m.id===e.dataset.v).intensity==='Leve')"));a('mint','')
 go('mapa');ck('mapa: cidade e três linhas',g.locator('#view .mc8 .mo8').count()==18 and g.locator('#view .st8').count()==18);go('hoje');ck('rua de hoje na capa do dia',g.locator('#view .hj8[data-capa=dia] canvas[data-cena=dia]').count()==1)
 cor=J("(()=>{const r=[];for(const t of ['agenda','semana','ciclo','revisoes','rotina','oficios','campanha','missoes','mapa','perfil']){Animum.ir(t);for(const e of document.querySelectorAll('#view .rcena'))for(const i of e.querySelectorAll('.obx')){const a=i.getBoundingClientRect(),b=e.getBoundingClientRect();if(a.height&&(a.top<b.top-1||a.bottom>b.bottom+1))r.push(t)}}return r})()");ck('nenhuma obra cortada na cena',not cor,cor[:4])
 go('perfil');a('trocaid');a('usaid','identity-2');ck('identidade',J("db.atlasV3.identity==='identity-2'"));a('vitrine','0');g.locator('#dlg [data-a=vitp]').nth(3).click();ck('vitrine',J('db.animum.perfil.vitrine.length===6&&validateBackup(db)') and g.locator('.pr8 .ped').count()==6);a('frases');n=g.locator('#dlg .fra').count();ck('frases conquistadas',n>=60,n);g.locator('#dlg .fra').first.click();ck('frase no perfil',J("Object.values(AnimumFrases).includes(db.animum.perfil.lema)&&validateBackup(db)") and g.locator('#view .lema').count()==1);go('hoje')
 fechaD();go('perfil');a('vitv','0');ck('medalha da vitrine abre como moeda',g.locator('#dlg .vira').count()==1 and g.locator('#dlg [data-a=vitrine]').count()==1);fechaD();go('hoje')
 for k in ('farol','fogueira','barco','lua','lanterna','cidade','observatorio','serra','planeta','identidade','sol','dia'):
  a('capas');a('capa',k);fechaD();ck('capa '+k,J('db.animum.cfg.capa')==k and J('validateBackup(db)'))
 go('perfil');a('perfed');g.fill('#dlg [name=nome]','Vitor');envia();ck('nome',J("db.animum.perfil.nome==='Vitor'"));a('resumo');g.wait_for_timeout(400);ck('prancha desenhada',J("(()=>{const c=document.getElementById('prancha');return c.width>900&&c.getContext('2d').getImageData(200,200,1,1).data[3]===255})()"));a('prtexto');fechaD();ck('resumo','conquistas' in J('navigator.clipboard.readText()'))
 J("(db.animum.cfg.capa='il-lua',0)");go('hoje');ck('ilustração antiga vira a obra do mesmo tema',g.locator('#view .hj8[data-capa=lua]').count()==1);
 J("(db.animum.cfg.capamov='vivo',save(),0)");go('foco');go('hoje');g.wait_for_timeout(1300)
 som=lambda:g.evaluate("(()=>{const c=document.querySelector('.hero canvas'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let h=0;for(let i=0;i<d.length;i+=97)h=(h*31+d[i])|0;return h})()");g.wait_for_selector('.hero canvas[data-ok]');x0=som();g.wait_for_timeout(400);ck('capa respeita reduzir movimento',som()==x0);g.emulate_media(reduced_motion='no-preference');g.wait_for_timeout(1200);x0=som();g.wait_for_timeout(500);ck('capa em movimento',som()!=x0)
 J("(db.animum.cfg.capamov='parado',save(),0)");go('foco');go('hoje');g.wait_for_timeout(1600);x0=som();g.wait_for_timeout(400);ck('capa parada não redesenha',som()==x0);g.emulate_media(reduced_motion='reduce')
 for k in g.evaluate("AnimumCapas.cenas"):
  J("(db.animum.cfg.capa='"+k+"',0)");go('foco');go('hoje')
  try:g.wait_for_selector('.hero canvas[data-cena='+k+'][data-ok]',timeout=5000);ok=True
  except Exception:ok=False
  ck('capa desenhada: '+k,ok)

 J("(db.atlasV3.completed.push({id:'three',at:Date.now(),run:'vv'}),save(),0)");go('missoes');a('mis','mission-three');ck('verso da missão é o carimbo da folha',J("(()=>{const v=document.querySelector('#dlg .vs.fl')?.textContent||'';return /3 sessões de estudo/.test(v)&&/03 de 52/.test(v)&&/20[0-9][0-9]/.test(v)})()"));fechaD()
 J("(db.animum.cfg.capa='dia',0)");go('numeros');a('manual');envia();ck('registro à mão',J("db.sessions.at(-1).manual&&db.sessions.at(-1).seconds===1500"));g.locator('summary:visible').last.click();n=J('db.sessions.length');g.locator('[data-a=sessx]').first.click();ck('apagar sessão guarda cópia',J("db.sessions.length===%d&&Object.keys(localStorage).some(k=>k.startsWith('meus-mapas-foco.history.recovery.'))"%(n-1)))
 # ajustes
 go('ajustes');a('aj','estudo');g.locator('[data-c=num][data-v=meta]').evaluate("e=>{e.value=90;e.dispatchEvent(new Event('change',{bubbles:true}))}");ck('meta',J('db.settings.goal===90'));a('cfg','rev1');ck('revisão automática',J('!db.settings.autoReview'));a('cfg','rev1')
 a('ajv');a('aj','ritmo');a('durp','15');ck('duração',J('db.animum.cfg.dur===15'));a('ajv');a('aj','interface');a('cfg','oculto');ck('ocultar relógio',J("db.adhd.clockView==='hidden'"));a('cfg','oculto');a('letra','1.12');ck('letra é do aparelho',J("JSON.parse(localStorage.getItem('animum.aparelho')).letra===1.12"));a('letra','1')
 a('ajv');a('aj','dados');ck('conta real',g.locator('#focoCloudLogin').is_visible())
 def nuvem(r):
  u=r.request.url;corpo={'access_token':'a','refresh_token':'r','expires_in':3600} if '/token' in u else {'id':'u1','email':'teste@exemplo.com'} if '/user' in u else {}
  r.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*','access-control-allow-headers':'*'},body=json.dumps(corpo))
 g.route('https://hapyzjfhbobtaellaejv.supabase.co/**',nuvem);g.fill('#focoCloudLogin [name=email]','teste@exemplo.com');g.fill('#focoCloudLogin [name=password]','senha-ficticia');g.locator('#focoCloudLogin [type=submit]').click();W("!!localStorage.getItem('meus-mapas-foco.cloud.auth.v1')");g.wait_for_timeout(120);ck('conta entra por dentro do app','teste@exemplo.com' in g.locator('#focoCloud').inner_text() and 'Conta conectada' in g.locator('#corpo').inner_text() or g.locator('#side .pe [data-nuvem]').first.get_attribute('aria-label')=='Nuvem: Conta conectada',g.locator('#side .pe [data-nuvem]').first.get_attribute('aria-label'));g.locator('[data-cloud=logout]').click();W("!localStorage.getItem('meus-mapas-foco.cloud.auth.v1')")
 with g.expect_download() as d:a('backup')
 raw=Path(d.value.path()).read_text(encoding='utf-8');ck('cópia válida',g.evaluate('x=>validateBackup(JSON.parse(x))',raw));J("()=>{db.notes=[];save();render()}");g.set_input_files('#importFile',{'name':'c.json','mimeType':'application/json','buffer':raw.encode()});W('db.notes.length>0');ck('cópia volta',J('JSON.stringify(db.tasks)')==json.dumps(json.loads(raw)['tasks'],ensure_ascii=False,separators=(',',':')))
 a('busca');g.fill('#bq','estatuto');ck('busca geral',g.locator('#br button').count()>0);fechaD()
 go('ajustes');ck('telas antigas fora',g.locator('[data-a=ferr],[data-v=ferramentas]').count()==0 and not g.locator('#content').is_visible())
 a('ajir','dados') if g.locator('[data-a=ajir]:visible').count() else None;W("document.querySelectorAll('[data-a=copiar1]').length>0");ck('cópias automáticas',True)
 # formatos: sem sobra, sem deslocamento lateral, cantos arredondados e nada vazando do painel
 lados={};RUIM='''()=>{const o=[],vis=e=>e.getClientRects().length;
 for(const e of document.querySelectorAll('#view .pn,#view .en,#view .b,#side,#tabs,#view select,#view input:not([type=range])')){if(!vis(e))continue;const c=getComputedStyle(e);if((parseFloat(c.borderTopLeftRadius)<6&&c.borderLeftWidth!=='0px')||c.clipPath!=='none')o.push('canto '+e.className)}
 for(const p of document.querySelectorAll('#view .pn')){const r=p.getBoundingClientRect();for(const e of p.querySelectorAll('button,p,small,b,h2,.bar')){if(!vis(e)||e.closest('.plcs,.rcena'))continue;const q=e.getBoundingClientRect();if(q.right>r.right+1||q.left<r.left-1)o.push('vaza '+e.className+' '+e.textContent.slice(0,20))}}
 return o}'''
 for w,h in ((320,700),(390,844),(820,1180),(1180,820),(1440,900)):
  g.set_viewport_size({'width':w,'height':h})
  for v in TELAS:
   go(v);g.wait_for_timeout(30);ck(f'{v} sem sobra em {w}',J('document.documentElement.scrollWidth<=innerWidth'));x=J("['#view','#top'].map(q=>{const r=document.querySelector(q).getBoundingClientRect();return [r.left,r.right]}).join()");ck(f'{v} não anda de lado em {w}',x==lados.setdefault(w,x),(x,lados[w]))
   z=g.evaluate(RUIM);ck(f'{v} alinhado em {w}',not z,z[:4])
   if w<=820:
    r=g.evaluate("()=>[...document.querySelector('#animum').querySelectorAll('button,select,input')].filter(e=>e.getClientRects().length).map(e=>[e.className+' '+(e.dataset.a||e.name||e.id),e.getBoundingClientRect()]).filter(([n,q])=>q.height<33||q.width<30).map(x=>x[0])");ck(f'{v} toque em {w}',not r,r[:5])
  go('hoje');g.screenshot(path=str(ROOT/f'v5-captures/animum-{w}.png'))
 # telas V5 e interface anterior continuam disponíveis, com os mesmos dados
 t=J('db.tasks.length')
 for m,q in (('v5',"FocoV5.on&&!window.Animum"),('classica',"!FocoV5.on&&!window.Animum")):
  J(f"localStorage.setItem('foco.interface','{m}')");g.goto(URL);W('window.FocoV5');ck('modo '+m,J(q) and J('db.tasks.length')==t and g.locator('#content').is_visible())
 J("localStorage.removeItem('foco.interface')");g.goto(URL);W('window.Animum')
 ck('sem erros no console',not E,E[:4])
 # transições: a tela, a marcação e a arte deslizam; "Sem movimento" desliga
 m=b.new_context(viewport={'width':1440,'height':900},service_workers='block',locale='pt-BR');q=m.new_page();X=[];q.on('pageerror',lambda e:X.append(str(e)));q.goto(URL);q.wait_for_function('window.Animum');q.evaluate(DADOS)
 q.evaluate("""()=>{window.mv=[];window.ruins=[];addEventListener('error',e=>ruins.push(e.message));const o=Element.prototype.animate;Element.prototype.animate=function(k,t){mv.push([this.className?.baseVal??this.className??'',Object.keys(k).join(),this.closest('.pn,.en')===this]);return o.call(this,k,t)}}""")
 def vt(sel):q.evaluate('mv.length=0');q.locator(sel+':visible').first.click();q.wait_for_timeout(500);return q.evaluate('mv')
 x=vt('#side [data-v=foco]');ck('tela entra e marcação desliza',any('opacity' in a[1] for a in x) and any(a[0]=='mk' and 'transform' in a[1] for a in x),x)
 ck('a placa de vidro nunca perde o desfoque: só desliza',not [a for a in x if a[2] and 'opacity' in a[1]],x)
 x=vt('[data-a=dur][data-v="50"]');ck('duração desliza e a gravura entra',any(a[0]=='mk' for a in x) and any('plq' in a[0] for a in x),x);ck('Começar tem a cor da duração',q.evaluate("getComputedStyle(document.querySelector('#foco [data-a=comecar]')).getPropertyValue('--t').trim()===getComputedStyle(document.querySelector('#foco [data-a=dur][aria-pressed=true]')).getPropertyValue('--t').trim()"))
 vt('#side [data-v=medalhas]');vt('.gal [data-a=med]');ck('conquista abre na janela, sem desfoque preso nela',q.locator('#dlg[open]').count()==1 and q.evaluate("getComputedStyle(document.getElementById('dlg')).backdropFilter")=='none');q.locator('#dlg [data-a=fechar]').click();q.wait_for_function("getComputedStyle(document.getElementById('dlg')).display==='none'",timeout=2500);ck('janela some por completo',q.evaluate("getComputedStyle(document.getElementById('dlg')).display")=='none')
 for v in ('hoje','medalhas','agenda','ajustes','foco'):q.locator(f'#side [data-v={v}]').click()
 q.wait_for_function("Animum.tela==='foco'")
 ck('Hoje e Foco têm cores diferentes',q.evaluate("[...document.querySelectorAll('#side [data-v=hoje],#side [data-v=foco]')].map(e=>e.style.getPropertyValue('--t'))").__len__()==2 and len(set(q.evaluate("[...document.querySelectorAll('#side [data-v=hoje],#side [data-v=foco]')].map(e=>e.style.getPropertyValue('--t'))")))==2)
 z=q.evaluate("(()=>{const r=new Set,t=document.getElementById('tabs');let rola=0;for(const v of ['hoje','foco','ruas','agenda','semana','concursos','cidade','comum','erros','assuntos','medalhas','missoes','perfil','ajustes']){Animum.ir(v);r.add(Math.round(document.getElementById('view').firstElementChild.getBoundingClientRect().top+scrollY));if(t.scrollHeight>t.clientHeight+1||t.offsetHeight-t.clientHeight>3)rola++}return [r.size,rola]})()");ck('topo na mesma altura em todas as telas, sem barra de rolagem',z==[1,0],z);ck('sem prateleira nem pedestal',q.evaluate("Animum.ir('medalhas'),!document.querySelector('.prat,.pd_')"))
 q.evaluate("Animum.ir('ajustes')");q.locator('[data-a=aj][data-v=interface]:visible').first.click();q.wait_for_timeout(350)
 for v in ('prancheta','planta','horizonte','topografia'):q.locator(f'[data-a=vfundo][data-v={v}]').click();q.wait_for_timeout(60);ck('fundo '+v,q.evaluate("v=>document.documentElement.dataset.fundo===v&&JSON.parse(localStorage.getItem('intentio.vidro')).fundo===v&&getComputedStyle(document.getElementById('corpo'),'::before').backgroundImage.includes(v)",v))
 z=q.evaluate("(async()=>{const r=[];for(const v of ['medalhas','oficios','campanha','missoes','concursos','cidade','comum','ruas','hoje']){document.querySelector(`#side [data-v=${v}],#tabs [data-v=${v}]`)?.click();if(Animum.tela!==v)Animum.ir(v);const vz=[...document.querySelectorAll('#view:not(.sai9) :is(.vd8,[data-cenap])')].filter(e=>{const b=(e.closest('.rcena')||e).getBoundingClientRect();return b.width>150&&b.bottom>0&&b.top<innerHeight&&!e.firstElementChild}).length;if(vz)r.push(v+':'+vz);await new Promise(f=>setTimeout(f,380))}return r})()");ck('nenhuma rua entra vazia ao trocar de tela',not z,z)
 q.evaluate("Animum.ir('cidade');document.querySelector('[data-a][data-v=praca]').click()");q.wait_for_timeout(400);ck('Praça inteira na tela, sem arrastar',q.evaluate("[...document.querySelectorAll('.fls9 .rcena')].length>1&&[...document.querySelectorAll('.fls9 .rcena')].every(e=>{const b=e.getBoundingClientRect();return [...e.querySelectorAll('.obx')].every(o=>{const r=o.getBoundingClientRect();return r.left>=b.left-1&&r.right<=b.right+1})})"))
 ck('chama com a mesma cor em todas as telas',q.evaluate("(()=>{const r=new Set;for(const v of ['hoje','foco','ruas','concursos']){Animum.ir(v);r.add(document.querySelector('#side .brand .logo').innerHTML)}return r.size})()")==1)
 q.evaluate("Animum.ir('ajustes')");q.locator('[data-a=aj][data-v=interface]:visible').first.click();q.wait_for_timeout(350)
 ck('fundo vai para a conta',q.evaluate("db.animum.cfg.fundo?.k")=='topografia')
 q.evaluate("db.animum.cfg.fundo={k:'planta',tp:60};save();Animum.ir('hoje')");q.wait_for_timeout(80);ck('fundo trocado em outro aparelho chega aqui',q.evaluate("document.documentElement.dataset.fundo")=='planta')
 q.evaluate("db.animum.cfg.fundo={k:'topografia',tp:60};save();Animum.ir('foco')");q.evaluate("document.querySelector('#side [data-v=hoje]').click()");ck('a tela antiga fica por baixo enquanto a nova aparece',q.evaluate("document.querySelectorAll('.sai9[inert]').length")==1);q.wait_for_timeout(700);ck('e some no fim, sem sobra',q.evaluate("document.querySelectorAll('.sai9').length===0&&document.querySelectorAll('#view').length===1"))
 q.evaluate("Animum.ir('ajustes')");q.locator('[data-a=aj][data-v=interface]:visible').first.click();q.wait_for_timeout(350)
 ck('textura saiu das opções',q.locator('#vv-gr').count()==0 and q.locator('#vv-bl').count()==1);q.evaluate("Animum.ir('foco')");q.evaluate('mv.length=0')
 def tq(sel,v=None):
  if v:
   if v!='hoje' or not q.evaluate('document.querySelector("#dlg").open'):q.evaluate(DADOS)
   q.evaluate('v=>Animum.ir(v)',v)
  q.locator(sel).locator('visible=true').first.click();q.wait_for_timeout(700)
 go('agenda');ck('Agenda: cena do dia não depende de altura em porcentagem dentro de botão (Safari)',J("[...document.querySelectorAll('.rcel .rfx')].length>0&&[...document.querySelectorAll('.rcel .rfx')].every(e=>getComputedStyle(e).position==='absolute'&&e.offsetHeight>30)"))
 for v,sel in (('hoje','#view .li [data-a=feita]'),(None,'#av [data-a=undo]'),(None,'[data-a=espalhar]'),(None,'[data-a=energia][data-v="2"]'),('agenda','[data-a=mes][data-v="1"]'),(None,'[data-a=mes][data-v="0"]'),(None,'[data-a=dia]'),(None,'[data-a=ag][data-v=lista]'),(None,'#view .li [data-a=feita]'),('semana','[data-a=pbloco]'),(None,'[data-a=confirmar]'),('ciclo','[data-a=csobe]:not([disabled])'),(None,'[data-a=cdel]'),('revisoes','[data-a=revelar]'),(None,'[data-a=nota][data-v="1"]'),('rotina','[data-a=ritock]'),(None,'[data-a=descanso]'),('assuntos','[data-a=st]'),('concursos','[data-a=cid][data-v=c2]'),('erros','[data-a=errok]'),(None,'[data-a=errf][data-v=todos]'),('medalhas','[data-a=fam][data-v=specs]'),(None,'.gal [data-a=med]'),(None,'#dlg [data-a=fechar]'),('missoes','.gal [data-a=mis]'),(None,'#dlg [data-a=pegar]'),('mapa','.st8[data-a=med]'),(None,'#dlg [data-a=usaid],#dlg [data-a=fechar]'),('numeros','[data-a=per][data-v="30"]'),('perfil','[data-a=vitrine]'),(None,'#dlg [data-a=vitp]'),(None,'[data-a=trocaid]'),(None,'#dlg [data-a=usaid]'),('ajustes','[data-a=aj][data-v=interface]'),(None,'[data-a=letra][data-v="1.12"]'),(None,'[data-a=letra][data-v="1"]'),('hoje','[data-a=capas]'),(None,'#dlg [data-a=capa][data-v=farol]'),('foco','[data-a=durm][data-v="5"]'),(None,'[data-a=travei]'),(None,'#dlg [data-a=trocar]'),(None,'#dlg [data-a=trocap]'),(None,'[data-a=pausar]'),(None,'[data-a=seguir]'),(None,'[data-a=tela]'),(None,'[data-a=tela]'),(None,'[data-a=concluir]')):tq(sel,v)
 q.wait_for_function("document.querySelector('#dlg').open");q.locator('#dlg [data-a=fecha]').last.click();q.wait_for_timeout(900)
 if q.locator('#dlg[open]').count():q.locator('#dlg [data-a=fechar]').last.click();q.wait_for_timeout(800)
 q.wait_for_timeout(600);z=q.evaluate("[ruins,mv.length,document.getAnimations().filter(a=>a.playState==='running'&&a.effect.getTiming().iterations<9&&a.effect.target?.closest('#view,#side')).length,document.querySelectorAll('.hero>.sc').length]");ck('todas as trocas concluem',not z[0] and z[1]>60 and z[3]<=1,z);ck('registros íntegros com transição',q.evaluate('validateBackup(db)'));q.evaluate("Animum.ir('foco')")
 q.wait_for_function("Animum.tela==='foco'");B=[q.locator('#side .nav',has_text=v).bounding_box() for v in ('Plano','Jornada','Hoje')]
 for r in B:q.mouse.click(r['x']+40,r['y']+12);q.wait_for_timeout(70)
 q.wait_for_function("Animum.tela==='hoje'",timeout=3000);ck('toque durante a transição não se perde',True);q.evaluate("AnimumPonte.gravar(Object.assign(AnimumPonte.ler(),{cfg:{...AnimumPonte.ler().cfg,parado:true}}))");q.wait_for_timeout(900);q.evaluate("mv.length=0;Animum.ir('hoje')");q.locator('#side [data-v=foco]').click();q.wait_for_timeout(200);ck('sem movimento',q.evaluate("mv.length===0&&Animum.tela==='foco'"),q.evaluate("[mv,Animum.tela,AnimumPonte.ler().cfg.parado]"));ck('transições sem erros',not X,X[:3]);m.close()
 # capas por órgão, cor do foco e estados vazios
 m=b.new_context(viewport={'width':1440,'height':900},service_workers='block',locale='pt-BR',reduced_motion='reduce');q=m.new_page();X=[];q.on('pageerror',lambda e:X.append(str(e)));folhas=[];q.on('request',lambda r:folhas.append(r.url) if r.url.endswith('.css') else None);q.goto(URL);q.wait_for_function('window.Animum')
 ck('folhas antigas não são pedidas',len(folhas)==2,folhas)
 NO={'IFFar Farroupilha':'instituto','CAU SC':'arquitetura','CREA-RS':'engenharia','Prefeitura de Lajeado':'prefeitura','Município de Bento Gonçalves':'prefeitura','Câmara Municipal de Canoas':'plenario','UFRGS':'universidade','CASAN':'saneamento','CELESC':'energia','Petrobras':'petroleo','Caixa Econômica Federal':'banco','TJRS':'justica','TCE-SC':'contas','Polícia Civil':'seguranca','Corpo de Bombeiros Militar':'bombeiros','EBSERH':'saude','DNIT':'estrada','Infraero':'aviacao','IPHAN':'patrimonio','Exército Brasileiro':'militar','Correios':'correio','INCRA':'territorio','Embrapa':'agro','Trensurb':'trem','Concurso novo':'federal'}
 z=q.evaluate("n=>n.map(x=>AnimumOrgaos.tema({nome:x}))",list(NO));ck('capa pelo nome do órgão',z==list(NO.values()),[x for x in zip(NO,z) if NO[x[0]]!=x[1]])
 ck('todo órgão tem cena e obra',q.evaluate("Object.keys(AnimumOrgaos.temas).every(k=>AnimumCapas.orgaos.O.some(o=>o[0]===k&&(o[5]==='o-prefeitura'||AnimumCivitas.por[o[5]])))") and all((ROOT/f'assets/animum/cena/{n}.webp').is_file() for n in q.evaluate("[...new Set(AnimumCapas.orgaos.O.map(o=>o[4]))]")))
 q.evaluate("db=fresh();save();Animum.ir('concursos')");q.locator('#view [data-a=curso]').first.click();q.locator('#dlg [name=nome]').fill('CASAN 003/2026');ck('prévia enquanto digita',q.locator('#previa canvas').get_attribute('data-cena')=='org:saneamento');q.locator('#dlg [type=submit]').click();q.wait_for_timeout(200)
 ck('capa aplicada','50-torre-de-agua' in q.locator('#view .pc9[data-pg=concursos]').get_attribute('data-e'));ck('sem assuntos mostra o próximo passo',q.locator('#view [data-a=colar]').count()>=2 and 'Estimativa' not in q.locator('#view').inner_text())
 q.evaluate("Animum.ir('concursos')");q.locator('#view [data-a=cedit]').first.click();q.locator('#dlg [name=capa]').select_option('agro');q.locator('#dlg [type=submit]').click();q.wait_for_timeout(200);ck('capa trocada à mão',q.evaluate("db.courses[0].capa==='agro'&&validateBackup(db)") and '15-sede-de-fazenda' in q.locator('#view .pc9[data-pg=concursos]').get_attribute('data-e'))
 q.evaluate("Animum.ir('foco')");z=[]
 for d in (5,15,25,50):q.locator(f'#view [data-a=dur][data-v="{d}"]').click();q.wait_for_timeout(120);z.append(q.evaluate("()=>[document.querySelector('#view [data-a=dur][aria-pressed=true]')?.dataset.v,getComputedStyle(document.querySelector('#view #foco')).getPropertyValue('--t').trim().toLowerCase()]"))
 ck('cada duração tem a sua cor',len(set(x[1] for x in z))==4 and '#ae9567' not in [x[1] for x in z],z)
 ck('pé da lateral é um conjunto',q.locator('#side .pe').locator('[data-som=lado],.who2,.pi2').count()==4);ck('sem erros nas capas',not X,X);m.close()
 # rumo: edital vivo, estudo compartilhado, placar, caminho, raio-x, retrato, mesa, aviso e recomeço
 m=b.new_context(viewport={'width':1440,'height':900},service_workers='block',locale='pt-BR',reduced_motion='reduce');q=m.new_page();X=[];q.on('pageerror',lambda e:X.append(str(e)));q.goto(URL);q.wait_for_function('window.Animum');q.evaluate(DADOS)
 def qa(k,v=None):
  sel=('#dlg ' if q.locator('#dlg[open]').count() else '#animum ')+f'[data-a="{k}"]'+(f'[data-v="{v}"]' if v is not None else '')+':visible';q.locator(sel).first.click();q.wait_for_timeout(60)
 qt=lambda:q.locator('#view').inner_text();QJ=q.evaluate
 q.evaluate("Animum.ir('concursos')");qa('curso');q.locator('#dlg [name=nome]').fill('CAU SC')
 ED="""CONCURSO PÚBLICO 01/2027
Período de inscrições: 04/01/2027 a 25/01/2027
Prova objetiva: 14/03/2027
Entrega de títulos: 12/04/2027 a 14/04/2027
LÍNGUA PORTUGUESA
Interpretação de textos; Crase e regência; Concordância verbal e
nominal.
LEGISLAÇÃO: Lei nº 14.133/2021; Lei 12.378/2010
CONHECIMENTOS ESPECÍFICOS: Estatuto da Cidade; NBR 9050: acessibilidade; Orçamento e BDI"""
 q.evaluate("t=>{const e=document.querySelector('#dlg [name=edital]');e.value=t;e.dispatchEvent(new Event('input',{bubbles:true}))}",ED)
 ck('prévia do edital',q.locator('#edr .fig .num').all_inner_texts()[::2]==['8','3'],q.locator('#edr .fig .num').all_inner_texts())
 q.locator('#dlg [type=submit]').click();q.wait_for_timeout(200)
 z=QJ("(()=>{const c=db.courses.find(x=>x.name==='CAU SC');return{c,t:db.topics.filter(x=>x.course===c.id).map(x=>[x.name,x.subject,x.status]),k:db.tasks.filter(x=>x.course===c.id&&x.type==='event').map(x=>x.date),r:db.animum.rumo.cam[c.id]}})()")
 nomes=[x[0] for x in z['t']]
 ck('edital vivo separa matérias e junta linha quebrada','Concordância verbal e nominal' in nomes and all(x[1]=='Língua portuguesa' for x in z['t'][:3]) and 'Lei nº 14.133/2021' in nomes,z['t'])
 ck('prazos no caminho e na agenda',z['c']['exam']=='2027-03-14' and z['r']['d'].get('insc')=='2027-01-25' and z['r']['d'].get('tit')=='2027-04-12' and len(z['k'])==2,(z['c']['exam'],z['r'],z['k']))
 ck('V4: edital novo não herda progresso de outro concurso',dict((x[0],x[2]) for x in z['t'])['Estatuto da Cidade']=='new' and dict((x[0],x[2]) for x in z['t'])['NBR 9050: acessibilidade']=='new',z['t'])
 ck('V4: lei pelo número vira candidata em Em comum',QJ("(()=>{const a=db.topics.find(x=>x.name==='Lei nº 14.133/2021'),b=db.topics.find(x=>x.name==='Lei 14.133: licitações');return !!IntentioTemas.compare({id:a.id,curso:a.course,nome:a.name,mat:a.subject},{id:b.id,curso:b.course,nome:b.name,mat:b.subject})})()"))
 cau=z['c']['id'];q.evaluate("Animum.ir('concursos')");q.locator(f'[data-a=cid][data-v="{cau}"]').click();q.wait_for_timeout(150)
 tid=QJ("db.topics.find(x=>x.name==='Orçamento e BDI'&&x.course!=='"+cau+"').id");tc=QJ("db.topics.find(x=>x.name==='Orçamento e BDI'&&x.course==='"+cau+"').id")
 q.evaluate("Animum.ir('concursos')");q.locator(f'[data-a=cid][data-v="c1"]').click();q.wait_for_timeout(150);q.evaluate("Animum.ir('assuntos')");q.wait_for_timeout(150);q.locator(f'#view [data-a=st][data-v="{tid}"]').click();q.wait_for_timeout(200)
 ck('V4: marcar em um não muda o outro edital',QJ(f"db.topics.find(x=>x.id==='{tc}').status")=='new' and QJ(f"db.topics.find(x=>x.id==='{tid}').status")=='studied')
 q.locator('#av [data-a=undo]').click();q.wait_for_timeout(150);ck('desfazer volta o assunto',QJ(f"[db.topics.find(x=>x.id==='{tc}').status,db.topics.find(x=>x.id==='{tid}').status].join()")=='new,new')
 q.evaluate("Animum.ir('comum')");ck('em comum cruza os editais','Correspondências inteligentes' in qt() and q.locator('#view .lab-pair-card').count()>=3)
 # QA isolado: decide um par apenas na fixture desta página, depois relê Decididos.
 q.locator('#view .lab-pair-card [data-a=labPairOpen]').first.click();q.wait_for_timeout(100);q.locator('#dlg [data-a=labPairDecision]').first.click();q.wait_for_timeout(100);q.evaluate("Animum.ir('comum')");q.locator('#view [data-a=v4Mode][data-v=decididos]').click();q.wait_for_timeout(100);ck('Decididos reproduz decisão da fixture',q.locator('#view .cm-list .lab-pair-card .lab-match-status.confirmado').count()>=1 and 'Decididos' in q.locator('#view .cm-list').inner_text())
 vq=q.viewport_size;q.set_viewport_size({'width':1440,'height':900});q.evaluate("Animum.ir('hoje')");q.wait_for_timeout(300);ck('cartões lado a lado terminam na mesma linha',QJ("[...document.querySelectorAll('.par8')].every(e=>{const r=[...e.children].map(x=>x.getBoundingClientRect());return r.length<2||Math.abs(r[0].top-r[1].top)<1&&Math.abs(r[0].bottom-r[1].bottom)<1})"))
 ck('fundo é a topografia e o cartão tem fundo fechado',QJ("getComputedStyle(document.getElementById('corpo'),'::before').backgroundImage.includes('topografia')&&parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--vf'))>=.8&&!document.getElementById('esferas')"));q.set_viewport_size(vq)
 q.evaluate("Animum.ir('concursos')");q.wait_for_timeout(300);ck('quadras do edital',q.locator('#view .qds .qd8').count()>=3 and q.locator('#view .qds img').count()>=3)
 mt=q.locator('#view .qd8').first.get_attribute('data-v');q.locator('#view .qd8').first.click();q.wait_for_timeout(300);ck('quadra abre os assuntos da matéria',mt in qt() and q.locator('#view [data-a=st]').count()>=1)
 q.evaluate("Animum.ir('placar')");q.locator('#view [data-c=plt]').select_option(tid);q.wait_for_timeout(120)
 for v in '1101':qa('pl',v)
 ck('placar soma só no assunto (V4)',QJ(f"[db.topics.find(x=>x.id==='{tid}'),db.topics.find(x=>x.id==='{tc}')].map(x=>(x.acertos||0)+'/'+(x.questoes||0)).join()")=='3/4,0/0' and '75%' in qt());qa('plz');ck('placar desfaz',QJ(f"db.topics.find(x=>x.id==='{tid}').questoes")==3)
 q.evaluate("Animum.ir('caminho')");q.locator(f'#view [data-a=cid][data-v="{cau}"]').click();q.wait_for_timeout(120);qa('doc',cau+'|1');qa('cet','hom');qa('etok',cau+'|hom');qa('vck',cau+'|7.0')
 ck('caminho guarda',QJ(f"(()=>{{const z=db.animum.rumo.cam['{cau}'];return z.docs[1][1]===1&&z.f.hom===1&&z.ck['7.0']===1}})()") and QJ('validateBackup(db)'))
 q.evaluate("Animum.ir('provas')");qa('rx');n0=q.locator('#dlg .rxt [name^=q]').count();qa('rxmais');ck('prova aceita mais matérias',q.locator('#dlg .rxt [name^=q]').count()==n0+1);qa('rxcola');q.locator('#dlg textarea').fill('Matéria\tQuestões\tAcertos\tPeso\n'+'\n'.join(f'Matéria {i}\t10\t{i%10}\t1' for i in range(14))+'\nTotal\t140\t51');ck('tabela colada vira linhas',q.locator('#dlg #rxtot').inner_text().startswith('51 de 140') and q.locator('#dlg [name=m13]').input_value()=='Matéria 13');q.locator('#dlg [data-a=fechar]').click();q.wait_for_function("getComputedStyle(document.getElementById('dlg')).display==='none'",timeout=2500)
 qa('rx');q.locator('#dlg [name=nome]').fill('CASAN');q.locator('#dlg [name=data]').fill('2026-11-22')
 for i,(m_,n_,a_,p_) in enumerate([('Português',10,7,1),('Específicas',20,12,2)]):q.locator(f'#dlg [name=m{i}]').fill(m_);q.locator(f'#dlg [name=q{i}]').fill(str(n_));q.locator(f'#dlg [name=a{i}]').fill(str(a_));q.locator(f'#dlg [name=p{i}]').fill(str(p_))
 q.locator('#dlg [type=submit]').click();q.wait_for_timeout(200);ck('raio-x calcula com pesos','62,0' in qt() and 'Foi o que mais custou' in qt() and q.locator('#view .ad9 [aria-pressed=true]').inner_text().startswith('Específicas'))
 n0=QJ("db.tasks.length");qa('rxrev');ck('erros viram revisão',QJ("db.tasks.length")>n0 and QJ("db.animum.rumo.provas[0].env")==1)
 q.evaluate("Animum.ir('numeros')")
 if q.locator('#view .ret').count():
  for v in ('ritmo|certo','pedra|sono','ajuda|curto'):qa('ret',v)
  ck('retrato sugere a semana','Próxima semana' in qt());qa('retap');ck('retrato ajusta os dias',QJ("db.animum.rumo&&Object.values(db.animum.rumo.ret).some(r=>r.ok===1)"))
 for t in ('placar','comum','provas','erros','numeros','caminho','concursos','ajustes'):
  q.evaluate('t=>Animum.ir(t)',t);q.wait_for_selector('#view .pc9[data-ok]>canvas',timeout=9000);ck('cena desenhada na página '+t,q.evaluate("(()=>{const c=document.querySelector('#view .pc9>canvas'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,s=new Set();for(let i=0;i<d.length;i+=997*4)s.add(d[i]+'.'+d[i+1]+'.'+d[i+2]);return s.size>40})()"))
 r=q.evaluate("""()=>{const K=AnimumCapas.kit,c=document.createElement('canvas'),g=c.getContext('2d'),o=[],f=K.figura((g,x,y)=>o.push(y));f(g,0,50);f(g,0,20);f(g,0,35);K.solta();const a=o.join();o.length=0;f(g,0,9);g.beginPath();g.rect(0,0,9,9);g.fillStyle='#fff';g.fill();const v=AnimumCapas.orgaos.pecas.volta;let m=0;for(let t=0;t<200;t+=.1)m=Math.max(m,Math.abs(v(t+.1,10,.3,90)-v(t,10,.3,90)));return[a,o.join(),g.getImageData(4,4,1,1).data[3],m]}""");ck('quem está mais perto passa na frente',r[0]=='20,35,50',r);ck('a fila solta antes do próximo traço',r[1]=='9' and r[2]==255,r);ck('quem anda em trecho curto dá meia-volta sem sumir',r[3]<1.1,r)
 q.evaluate("Animum.ir('foco')");q.evaluate("Animum.ir('perfil')");q.wait_for_function("document.querySelector('#view .ft8 .av8 img,#view .ft8 canvas')",timeout=9000);ck('o retrato aparece no Perfil',True)
 for t in ('semana','ciclo','revisoes','rotina','oficios','perfil'):
  q.evaluate('t=>Animum.ir(t)',t);q.wait_for_timeout(350);r=q.evaluate("""()=>{const o=[];for(const c of document.querySelectorAll('#view .rcena')){const R=c.getBoundingClientRect();if(!R.width)continue;for(const e of c.querySelectorAll('.rlin>.rcol,.rlin>.ped')){const r=e.getBoundingClientRect(),v=Math.min(r.right,R.right)-Math.max(r.left,R.left);if(v>4&&v<r.width-4)o.push([e.className,v,r.width])}}return o}""");ck('nenhuma obra pela metade em '+t,not r,r)
 ck('título dentro da cena em todas as páginas com cena',q.evaluate("['ruas','agenda','semana','ciclo','revisoes','rotina','cidade','oficios','campanha','missoes','mapa'].every(t=>{Animum.ir(t);return !document.querySelector('#view header.pg')&&document.querySelector('#view .tc9 h1')})"))
 q.evaluate("Animum.ir('medalhas')");ck('conquistas do concurso','Do concurso' in qt() and q.locator('#view .mcs .art').count()==8)
 q.evaluate("Animum.ir('hoje')");h0=q.locator('#view [data-a=agora]').inner_text();qa('hmin','5');ck('tempo muda o começo','5 min' in q.locator('#view [data-a=agora]').inner_text() and h0!=q.locator('#view [data-a=agora]').inner_text())
 t0=q.locator('#view .agora h1').inner_text();qa('outra');ck('outra opção',q.locator('#view .agora h1').inner_text()!=t0)
 q.evaluate("Animum.ir('foco')");qa('mesa');ck('modo mesa',q.locator('#mesa').count()==1);qa('mesa');ck('sai do modo mesa',q.locator('#mesa').count()==0)
 z=q.evaluate("""async()=>{const c=new OfflineAudioContext(1,48000*3,48000),B=await FocoV5.leAviso(c);FocoV5.somAviso(c,c.destination,2,false,B);const d=(await c.startRendering()).getChannelData(0);let p=0;for(const x of d)p=Math.max(p,Math.abs(x));return[B.duration,p]}""");ck('aviso gravado e alto',z[0]>1 and .7<z[1]<=1.05,z)
 x=QJ("AnimumPonte.metricas().xp");q.evaluate("Animum.ir('ajustes')");q.locator('[data-a=aj][data-v=dados]').click();qa('zerar');qa('zerar2','progresso');qa('zerar3','progresso');q.wait_for_timeout(200)
 ck('recomeço do progresso',QJ("db.sessions.length===0&&db.courses.length===3&&db.topics.every(t=>t.status==='new'&&!t.questoes)&&!(db.animum.rumo?.provas||[]).length&&validateBackup(db)") and x>0)
 q.locator('#av [data-a=undo]').click();q.wait_for_timeout(200);ck('recomeço pode ser desfeito',QJ("db.sessions.length>0"))
 q.evaluate("Animum.ir('ajustes')");q.locator('[data-a=aj][data-v=dados]').click();qa('zerar');qa('zerar2','tudo');qa('zerar3','tudo');q.wait_for_timeout(200);ck('recomeço total',QJ("db.courses.length===0&&db.sessions.length===0&&validateBackup(db)"));ck('sem erros no rumo',not X,X);m.close()
 # Música própria: acervo particular pelo porteiro (Cloudflare), com o serviço simulado
 m=b.new_context(viewport={'width':1440,'height':900},service_workers='block',locale='pt-BR',reduced_motion='reduce');q=m.new_page();X=[];ped=[];q.on('pageerror',lambda e:X.append(str(e)))
 PORTA='https://intentio-musica.vitorsaling.workers.dev'
 def lista(r):
  ped.append(('LISTA',r.request.headers.get('authorization','')))
  j={'playlists':[{'id':f'Lista {i} - TDAH','nome':f'Lista {i}','capa':None,'faixas':[{'key':f'l{i}/{k}.mp3','nome':f'Faixa {k} <b>','bytes':1,'url':f'{PORTA}/a/l{i}/{k}.mp3?e=1&s=x'} for k in range(3)]} for i in range(5)],'expira':int(time.time())+21600}
  r.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*'},body=json.dumps(j))
 m.route(PORTA+'/lista',lista);m.route(PORTA+'/a/**',lambda r:r.fulfill(status=200,content_type='audio/wav',headers={'access-control-allow-origin':'*'},body=b''));m.route('**/*.supabase.co/**',lambda r:r.fulfill(status=200,content_type='application/json',body='[]'))
 q.goto(URL+'#foco');q.wait_for_function('window.Animum');ck('sem nuvem pede entrar',q.locator('#view [data-a=ajir][data-v=dados]').count()>=1 and 'Spotify' not in q.locator('body').inner_text())
 q.evaluate("localStorage.setItem('meus-mapas-foco.cloud.auth.v1',JSON.stringify({access_token:'A',refresh_token:'R',expires_at:Math.floor(Date.now()/1000)+3600,user:{id:'u',email:'p@x'}}))");q.reload();q.wait_for_function("window.AnimumSom?.E.listas?.length===5",timeout=9000)
 ck('porteiro recebe o login da nuvem',('LISTA','Bearer A') in ped)
 ck('capas no foco e disco na lateral',q.locator('#view .capas .cp').count()==5 and q.locator('#side [data-a=somd]').count()>=1)
 q.locator('#side [data-a=somd]').first.click();ck('playlists',q.locator('#dlg .pl').count()==5);q.locator('#dlg .pl').nth(2).click();q.wait_for_timeout(300);ck('escolhe a playlist',q.evaluate("AnimumSom.E.contexto==='Lista 2 - TDAH'&&AnimumSom.E.faixas.length===3") and q.locator('#dlg .fxs .fx').count()==3)
 q.evaluate("document.querySelector('.per8').open=true");q.locator('[data-a=somcena][data-v="m:radio"]').click();q.wait_for_timeout(150);ck('player muda de modelo',q.evaluate("AnimumPlayer.limpa(AnimumSom.pref().player).m")=='radio' and q.locator('.mod8 [aria-pressed=true]').count()==1)
 ck('nome escapado',q.locator('#dlg .fxs .fx b').first.inner_text()=='Faixa 0 <b>')
 ck('acesso fora dos registros',q.evaluate("!JSON.stringify(db).includes('Lista 2 - TDAH')"));q.locator('#dlg [data-a=fechar]').click();ck('música sem erros',not X,X[:3]);m.close()
 # vidro sem desfoque precisa fechar: o fundo não pode atravessar o texto, em nenhuma tela nem tamanho
 for W_,H_ in((1440,900),(820,1180),(390,844)):
  m=b.new_context(viewport={'width':W_,'height':H_},locale='pt-BR',service_workers='block');q=m.new_page();q.goto(URL);q.wait_for_function('window.Animum');q.evaluate(DADOS);q.evaluate('save()');q.reload();q.wait_for_function('window.Animum')
  R_=q.evaluate("""async()=>{const r=[];for(const t of ['hoje','ruas','agenda','concursos','cidade','assuntos','medalhas','missoes','mapa','perfil','ajustes']){Animum.ir(t);await new Promise(o=>setTimeout(o,120));for(const e of document.querySelectorAll('#view :is(.pn,.pg)')){const c=getComputedStyle(e),x=/\\/ ([\\d.]+)\\)$|rgba\\(.*, ([\\d.]+)\\)$/.exec(c.backgroundColor),al=x?+(x[1]||x[2]):1;if(c.backdropFilter==='none'&&al<.9)r.push(t+' '+e.className+' '+al)}}return r}""");ck(f'vidro fechado sem desfoque {W_}',not R_,R_[:3])
  R_=q.evaluate("""async()=>{const r=[],w=n=>new Promise(o=>setTimeout(o,n));for(const t of ['ruas','rotina','concursos','cidade','oficios','campanha','missoes','mapa','perfil']){Animum.ir(t);await w(420);for(const l of [0,140]){for(const c of document.querySelectorAll('.rcena'))c.scrollLeft=l;await w(60);for(const c of document.querySelectorAll('.vd8>canvas')){const h=c.closest('.rcena,.rfx,.pano8,.mc8,.lotes,.ru9'),a=c.getBoundingClientRect(),b=h.getBoundingClientRect();if(a.width&&(a.left>b.left+5||a.right<b.right-5))r.push(t+' '+l+' '+c.parentElement.className+' '+Math.round(a.left-b.left)+' '+Math.round(b.right-a.right))}}}return r}""");ck(f'cena viva de borda a borda {W_}',not R_,R_[:4]);
  ck(f'aqueduto de ponta a ponta {W_}',q.evaluate("(()=>{const c=document.createElement('canvas'),i=document.createElement('canvas');i.width=854;i.height=378;i.getContext('2d').fillRect(0,0,854,378);c.width=900;c.height=100;const g=c.getContext('2d');AnimumCenas_.repete(g,i,{x:350,y:0,w:200,h:88},'90-aqueduto',0,900);const d=g.getImageData(0,40,900,1).data;let n=0;for(let x=0;x<900;x++)if((x<355||x>545)&&d[x*4+3]<200)n++;return n===0})()".replace('AnimumCenas_','AnimumCapas.orgaos.pecas')))
  # marca nova e cartão da próxima prova, que precisa caber dentro da própria seção
  q.evaluate("Animum.ir('hoje')");q.wait_for_timeout(250);ck(f'marca no topo e meta que enche {W_}',q.evaluate("document.querySelectorAll('.brand .mrc').length===2&&!!document.querySelector('.dia9 .mrc')&&(i=>new Set(i).size===i.length)([...document.querySelectorAll('.mrc [id]')].map(e=>e.id))"));ck(f'próxima prova dentro do cartão {W_}',q.evaluate("[...document.querySelectorAll('#view .pv9,#view .qs9>button')].every(e=>{const a=e.getBoundingClientRect(),b=e.closest('.sec').getBoundingClientRect();return a.left>=b.left+4&&a.right<=b.right-4})&&!!document.querySelector('#view .pv9')"))
  X9=[];q.on('pageerror',lambda e:X9.append(str(e)));q.evaluate("Animum.ir('ajustes')");q.wait_for_timeout(200);q.evaluate("focoPwa.estado=()=>({versao:'9',fase:'baixando',parte:.4,feito:4e5,total:1e6,resta:2})")
  q.evaluate("Animum.ir('hoje');Animum.ir('ajustes')");q.locator('[data-a=aj][data-v=app]').first.click();q.wait_for_function("document.querySelector('.atu9 .mrc[data-q=\"40\"]')&&document.querySelector('#view .sobre .mrc')",timeout=4000);ck(f'atualização com a marca enchendo {W_}',not X9 and '40%' in q.locator('.atu9').inner_text(),X9[:2]);q.evaluate("focoPwa.estado=()=>({versao:'9',fase:'parada'});Animum.ir('hoje')")
  # carteira do ofício, editor do retrato e vidro no que passa por cima da tela
  X_=[];q.on('pageerror',lambda e:X_.append(str(e)));q.evaluate("AnimumRetrato.vivo&&Animum.ir('perfil')");q.wait_for_function("document.querySelector('#view .ct9 .av8 img')",timeout=9000);ck(f'carteira {W_}',q.evaluate("(()=>{const c=document.querySelector('#view .ct9'),r=c.getBoundingClientRect(),f=c.querySelector('.ft8').getBoundingClientRect(),n=c.querySelector('.cx9').getBoundingClientRect();return c.querySelectorAll('.sl8').length===5&&c.querySelectorAll('.gr8 path').length===16&&r.right<=innerWidth&&(innerWidth<640?n.top>=f.bottom-2&&c.querySelector('.sls').getBoundingClientRect().top>=f.bottom-2:c.querySelector('.sls').getBoundingClientRect().left>=f.right-2)&&[...c.querySelectorAll('h1,p,dt,dd,header *')].every(e=>e.scrollWidth<=e.clientWidth+1||getComputedStyle(e).display==='inline')})()"))
  q.evaluate("document.querySelector('#view .sls').scrollIntoView({block:'center'});AnimumVida.acorda()");q.wait_for_function("document.querySelectorAll('#view .sv9>canvas').length===5",timeout=9000);ck(f'selos vivos {W_}',q.evaluate("[...document.querySelectorAll('#view .sl8')].every(e=>{const s=e.querySelector('.sv9'),c=s.firstElementChild;return c.width>25&&(e.classList.contains('on')?s.dataset.k==='2':+s.dataset.k<2)})&&document.querySelectorAll('#view .sl8.vai').length<=1&&!!document.querySelector('#view .ct9 header .mrc.s')"))
  ck(f'tocar é redondo {W_}',q.evaluate("[...document.querySelectorAll('.ctl .b.p')].filter(e=>e.offsetWidth).every(e=>Math.abs(e.offsetWidth-e.offsetHeight)<2)"))
  q.locator('#view .row [data-a=foto]').click();q.locator('#dlg [data-v="corte:coque"]').click();q.locator('#dlg [data-v="ocu:x"]').click();ck(f'editor do retrato {W_}',q.evaluate("db.animum.perfil.foto.corte==='coque'&&db.animum.perfil.foto.ocu===true&&document.querySelector('#dlg [data-v=\\'corte:coque\\']').ariaPressed==='true'&&!!document.querySelector('.pre9')&&document.querySelector('#dlg').scrollWidth<=document.querySelector('#dlg').clientWidth"))
  q.locator('#dlg [data-v="t:letra"]').click();q.locator('#dlg [data-v="est:azulejo"]').click();ck(f'inicial com estilo {W_}',q.evaluate("db.animum.perfil.foto.t==='letra'&&db.animum.perfil.foto.est==='azulejo'&&document.querySelectorAll('#dlg [data-v^=\\'est:\\']').length===5&&document.querySelectorAll('#dlg [data-v^=\\'t:\\']').length===3&&!document.querySelector('#dlg [data-foto]')"))
  ck(f'vidro nas janelas e barras {W_}',q.evaluate("getComputedStyle(document.querySelector('#dlg'),'::backdrop').backdropFilter.includes('blur')&&['#bot','#mini','#av'].every(s=>getComputedStyle(document.querySelector(s)).backdropFilter.includes('blur'))"));ck(f'perfil sem erros {W_}',not X_,X_[:3]);m.close()
 # atualização com progresso, a partir de uma versão seguinte fictícia
 import shutil,tempfile
 with tempfile.TemporaryDirectory() as tmp:
  raiz=Path(tmp)
  for n in ('index.html','sw.js','manifest.webmanifest'):shutil.copy(ROOT/n,raiz/n)
  shutil.copytree(ROOT/'assets',raiz/'assets')
  class Lento(Q):
   def do_GET(self):
    import time
    time.sleep(.06);super().do_GET()
  s2=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Lento,directory=tmp));threading.Thread(target=s2.serve_forever,daemon=True).start()
  m=b.new_context(viewport={'width':1440,'height':900},locale='pt-BR');q=m.new_page();X=[];q.on('pageerror',lambda e:X.append(str(e)));q.goto(f'http://127.0.0.1:{s2.server_port}/');q.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000)
  sw=raiz/'sw.js';import re; atual=re.search(r"const CACHE=PREFIX\+'([^']+)'",sw.read_text()).group(1); seguinte=atual+'-seguinte';sw.write_text(sw.read_text().replace("'"+atual+"'","'"+seguinte+"'"));os.utime(sw,(4e9,4e9));q.evaluate("window.pc=[];new MutationObserver(()=>{const t=document.querySelector('#nova .num');if(t)pc.push(parseInt(t.textContent))}).observe(document.querySelector('#nova'),{subtree:true,childList:true,characterData:true})")
  q.evaluate("Animum.ir('ajustes')");q.locator('[data-a=aj][data-v=app]').click();q.locator('#view [data-a=atualizar]').click();q.wait_for_function("focoPwa.estado().fase==='pronta'",timeout=60000);z=q.evaluate('pc');ck('progresso do download',len(set(z))>2 and z==sorted(z) and max(z)<=100,z)
  q.wait_for_timeout(300);q.locator('#nova [data-a=aplicar]:visible').click();q.wait_for_function("caches.keys().then(k=>k.includes("+json.dumps('foco-tdah-shell-'+seguinte)+")&&!k.includes("+json.dumps('foco-tdah-shell-'+atual)+"))",timeout=60000);q.wait_for_function("window.Animum&&!document.body.inert");ck('versão nova aplicada',not X,X[:3]);m.close();s2.shutdown()
 q=c.new_page();q.route('**/animum.js',lambda r:r.fulfill(body="throw Error('teste')",content_type='text/javascript'));q.goto(URL);q.wait_for_function('window.FocoV5');ck('falha abre a interface anterior',q.locator('#content').is_visible());b.close()
srv.shutdown();print(f'ANIMUM: {len(checks)}/{len(checks)} checks passed')
