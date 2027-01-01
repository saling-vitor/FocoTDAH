"""Nuvem dos dois modos com um Supabase simulado: cada modo na sua tabela, e o Vida chega inteiro em outro aparelho."""
import functools,json,os,threading,re
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1];UID='11111111-1111-1111-1111-111111111111';T={'foco_cloud_revisions':[],'foco_vida_revisions':[]};n=0
class Q(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(ROOT)));threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/'
def ck(t,v,d=''):
 global n
 assert v,(t,d)
 n+=1
def nuvem(r):
 q=r.request;u=q.url;m=re.search(r'rest/v1/(foco_\w+)',u)
 if 'auth/v1/user' in u:return r.fulfill(json={'id':UID,'email':'a@b.c'})
 if not m or m.group(1) not in T:return r.fulfill(status=404,json={})
 L=T[m.group(1)]
 if q.method=='POST':
  b=q.post_data_json;x={**b,'revision':len(L)+1,'created_at':'2026-12-29T04:00:00+00:00'};L.append(x);return r.fulfill(status=201,json=[x])
 e=re.search(r'revision=eq\.(\d+)',u);l=[x for x in L if not e or x['revision']==int(e.group(1))];r.fulfill(json=l[-1:])
CONTA="k=>localStorage.setItem(k,JSON.stringify({access_token:'x',refresh_token:'y',expires_at:Date.now()/1000+9e4,user:{id:'%s',email:'a@b.c'}}))"%UID
def liga(g):
 g.evaluate("()=>{const m='meus-mapas-foco.cloud.meta.v1';localStorage.setItem(m,JSON.stringify({owner:'%s',revision:null,hash:null,pending:true,last:null}))}"%UID);g.evaluate('FocoCloud.sincronizar()');g.wait_for_function("JSON.parse(localStorage.getItem('meus-mapas-foco.cloud.meta.v1')).revision",timeout=8000)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'))
 def aparelho(pag):
  c=b.new_context(timezone_id='America/Sao_Paulo',service_workers='block',viewport={'width':1366,'height':900});c.route('**supabase.co/**',nuvem);g=c.new_page();g.goto(U+pag);g.wait_for_function('window.Animum&&window.FocoCloud');g.evaluate(CONTA,'meus-mapas-foco.cloud.auth.v1');return g
 g=aparelho('vida.html');g.evaluate("()=>{db.topics.push({id:'p1',name:'Pintar o quarto',subject:'Casa',weight:3,difficulty:2,material:'',status:'new',course:'v',reviewCreated:false});const v=__VD17();v.rap.push(['Regar',0,'Casa']);v.hb.push({id:'h',n:'Beber água',a:'Saúde'});db.animum={...db.animum,modo:'vida',vd:v};save()}")
 liga(g);ck('Vida sobe na tabela dele',len(T['foco_vida_revisions'])==1 and not T['foco_cloud_revisions']);x=T['foco_vida_revisions'][-1]['payload'];ck('cópia marcada como Vida',x['animum']['modo']=='vida' and x['animum']['vd']['hb'][0]['n']=='Beber água' and x['timer'] is None)
 g2=aparelho('vida.html');liga(g2);g2.wait_for_function("db.topics.some(t=>t.name==='Pintar o quarto')",timeout=8000);g2.evaluate("Animum.ir('habitos')");g2.wait_for_timeout(500);ck('outro aparelho recebe tudo',g2.evaluate("__VD17().hb[0]?.n==='Beber água'&&__VD17().rap.length===1") and 'Beber água' in g2.locator('#view').inner_text())
 c=aparelho('index.html');c.evaluate("()=>{db.courses.push({id:'c',name:'Prefeitura',board:'',role:'',exam:''});save()}");liga(c);y=T['foco_cloud_revisions'][-1]['payload'];ck('Concurso segue na tabela de sempre',len(T['foco_vida_revisions'])==1 and 'Pintar' not in json.dumps(y) and y.get('animum',{}).get('modo')!='vida')
print(n,'checagens da nuvem dos dois modos: tudo certo')
