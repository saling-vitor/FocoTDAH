"""Concurso e Vida: uma conta, dois bancos. Nada do que se grava em um aparece no outro."""
import functools,json,os,threading
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1];KEY='meus-mapas-foco-standalone-v14';AUTH='meus-mapas-foco.cloud.auth.v1';n=0
class Q(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(ROOT)));threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/'
D=(ROOT/'tests/animum_dados.js').read_text(encoding='utf-8')
def ck(t,v,d=''):
 global n
 assert v,(t,d)
 n+=1
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'));c=b.new_context(viewport={'width':1366,'height':900},service_workers='block',locale='pt-BR',timezone_id='America/Sao_Paulo');g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)))
 pega=lambda k:g.evaluate('k=>Object.getOwnPropertyDescriptor(localStorage,k)?.value??null',k)
 def troca(m):
  g.locator(f'#side [data-modo={m}]').click();g.wait_for_function(f"document.documentElement.dataset.modo==='{m}'&&window.Animum&&!document.querySelector('#abre')")
 g.goto(U);g.wait_for_function('window.Animum');ck('abre no Concurso',g.evaluate('__MODO')=='concurso');g.evaluate(D);g.evaluate('save()');A=pega(KEY);ck('chave de sempre',bool(A) and 'vida' not in json.loads(A).get('animum',{}).get('modo',''))
 g.evaluate("k=>localStorage.setItem(k,JSON.stringify({user:{id:'u'}}))",AUTH)
 troca('vida');ck('Vida começa vazio',g.evaluate('[db.tasks.length,db.sessions.length,db.topics.length,__VD17().rap.length].join()')=='0,0,0,0');ck('a conta é a mesma',g.evaluate("k=>JSON.parse(localStorage.getItem(k)).user.id",AUTH)=='u')
 g.evaluate("db.tasks.push({id:'v1',title:'Só do Vida',date:today(),time:'',course:'v',topic:'',type:'study',minutes:25,priority:2,done:false});db.animum.vd.rap.push(['Regar',0,'Casa']);save()") if g.evaluate('!!db.animum.vd') else g.evaluate("db.tasks.push({id:'v1',title:'Só do Vida',date:today(),time:'',course:'v',topic:'',type:'study',minutes:25,priority:2,done:false});save()")
 ck('grava com prefixo','Só do Vida' in (pega('vida:'+KEY) or ''));ck('Concurso intacto',pega(KEY)==A);ck('cópia do Concurso não abre no Vida',g.evaluate('s=>validateBackup(JSON.parse(s))',A) is False)
 V=pega('vida:'+KEY);troca('concurso');ck('Concurso igual depois da volta',pega(KEY)==A);ck('nada do Vida aqui','Só do Vida' not in g.evaluate('JSON.stringify(db)'));ck('cópia do Vida não abre no Concurso',g.evaluate('s=>validateBackup(JSON.parse(s))',V) is False)
 g.evaluate("db.tasks[0].title='Mudou no Concurso';save()");ck('Vida intacto',pega('vida:'+KEY)==V)
 troca('vida');g.goto(U);g.wait_for_function("window.__MODO==='vida'&&window.Animum");ck('reabre no último modo',g.url.split('#')[0].endswith('vida.html'))
 ck('sem erros',not E,E)
print(n,'checagens dos dois modos: tudo certo')
