"""Gera as capas com a obra em destaque: 33 órgãos, 18 identidades e 4 telas, nos três tamanhos, a maior com 3840 px.
Uso: python docs/gerar_capas.py   (requer playwright, Pillow e Chrome). Fontes: animum-fachada.js (ORG) e animum-pecas.js"""
import io,os,re,json,threading,functools
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from PIL import Image
R=Path(__file__).resolve().parents[1];D=R/'assets/animum'
class Q(SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/'
org=dict(x.split(':') for x in re.search(r"'(arquitetura:[^']+)'",(R/'assets/js/animum-fachada.js').read_text(encoding='utf-8')).group(1).split(' '))
pec=dict(re.findall(r'"(identity-\d+)":\["([\w-]+)"',(R/'assets/js/animum-pecas.js').read_text(encoding='utf-8')))
# faixa do cenário e matiz de cada órgão
CEN=dict(arquitetura=(5,170),engenharia=(90,0),contas=(25,-40),bombeiros=(5,0),saude=(25,-30),plenario=(50,30),instituto=(15,50),universidade=(25,30),correio=(90,0),saneamento=(25,0),energia=(50,-30),petroleo=(25,10),banco=(15,0),justica=(5,-25),porto=(25,10),aviacao=(25,25),seguranca=(25,30),militar=(15,0),habitacao=(15,15),trem=(5,-20),estrada=(25,25),patrimonio=(90,0),ambiente=(15,45),agro=(90,10),tecnologia=(50,-25),territorio=(90,0),cultura=(50,0),educacao=(25,30),industria=(25,15),conselho=(25,25),prefeitura=(5,0),estado=(90,0),federal=(90,-8))
# paisagem atrás de cada capa: nenhuma família repete a mesma
PAI=dict(zip('arquitetura engenharia contas bombeiros saude plenario instituto universidade correio saneamento energia petroleo banco justica porto aviacao seguranca militar habitacao trem estrada patrimonio ambiente agro tecnologia territorio cultura educacao industria conselho prefeitura estado federal'.split(),'parque agua cidade cidade parque patrimonio cidade patrimonio cidade agua campo agua cidade patrimonio agua serra cidade agua parque cidade agua patrimonio parque campo cidade serra patrimonio parque cidade patrimonio parque patrimonio parque'.split()))
PAI2=['campo','parque','cidade','campo','parque','campo','cidade','agua','cidade','patrimonio','parque','cidade','patrimonio','cidade','patrimonio','agua','serra','patrimonio']
def chao(n,t):
 c=PAI[n[6:]] if n[:5]=='orgao' else PAI2[int(n[5:])-1] if n[:4]=='capa' else {'tela-conq':'patrimonio','tela-edital':'cidade','tela-mis':'parque','tela-rev':'cidade'}[n]
 return f'chao-{c}-{t}'
VIZ={5:('05-coreto','05-bosque-de-pinheiros'),15:('15-chale','15-casa-colonial'),25:('25-padaria','25-livraria'),50:('25-cafe','15-sobrado'),90:('05-alameda','25-teatro-de-bairro')}
L=[(f'orgao-{k}',o,*CEN[k]) for k,o in org.items()]
L+=[(f'capa-{i}',pec[f'identity-{i}'],(25,90,50)[(i-1)//6],(0,18,-18)[(i-1)%3]) for i in range(1,19)]
L+=[('tela-conq','90-arco-monumental',90,0),('tela-edital','50-arquivo-publico',5,0),('tela-mis','05-barraca-de-feira',50,25),('tela-rev','25-livraria',25,-25)]
CEU={5:('#2a1107','#743b1f'),15:('#161e0b','#435427'),25:('#0a262f','#215663'),50:('#1b0f30','#4c2e78'),90:('#26140a','#6d4118')};LUZ=['#ffe6b044','#fff0c03d','#ffb87a55','#b9d2ff2e']
so=set(__import__('sys').argv[1:])
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None),args=['--no-sandbox']);g=b.new_page(viewport={'width':2000,'height':550},device_scale_factor=1.92);g.goto(U+'manifest.webmanifest')
 for i,(n,o,t,h) in enumerate(L):
  if so and n not in so:continue
  c0,c1=CEU[t];T=D/f'civ/{o}.webp';w,a=Image.open(T).size
  for suf,W,cx,alt in(('',2000,.79,.8),('-m',1550,.76,.8),('-s',1050,.62,.78)):
   if n[:5]=='orgao':cx-=.09 if W>1200 else .05  # espaço para o selo do concurso
   z=min(alt*550/a,(640 if W>1200 else 560)/w,1.75);v=''
   for j,(vo,dx) in enumerate(zip(VIZ[t][:1 if n[:5]=='orgao' else 2],(-1,1))):
    vw,va=Image.open(D/f'civ/{vo}.webp').size;zv=min(210/va,230/vw)*(1 if W>1200 else .8);v+=f'<img src="{U}assets/animum/civ/{vo}@2.webp" style="left:{W*cx+dx*(w*z/2+vw*zv/2+26)-vw*zv/2:.0f}px;width:{vw*zv:.0f}px;filter:brightness(.62) saturate(.8)">'
   g.set_viewport_size({'width':W,'height':550})
   g.set_content(f'<style>body{{margin:0;height:550px;overflow:hidden;position:relative}}.f{{position:absolute;inset:0;background:linear-gradient({c0},{c1});filter:hue-rotate({h}deg) saturate(.85)}}.c{{position:absolute;inset:auto 0 0;height:300px;background:url({U}assets/animum/obra/{chao(n,t)}.webp) 50% 100%/auto 100% repeat-x;-webkit-mask-image:linear-gradient(#0000,#000 42%)}}.l{{position:absolute;inset:0;background:radial-gradient(circle at {cx*100:.0f}% 34%,{LUZ[i%4]},#0000 40%)}}img{{position:absolute;bottom:34px;filter:drop-shadow(0 8px 8px #0008)}}</style><div class=f><div class=c></div></div><div class=l></div>{v}<img src="{U}assets/animum/civ/{o}@2.webp" style="left:{W*cx-w*z/2:.0f}px;width:{w*z:.0f}px">',wait_until='load')
   Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(D/f'{n}{suf}.webp',quality=84,method=6)
 b.close();print(len(L),'capas')
