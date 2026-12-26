"""Gera assets/atlas-obra: a arte de cada conquista e missão, montada com as obras do Civitas.
Uso: python docs/gerar_medalhas.py   (requer playwright e Pillow). Fonte: assets/js/animum-pecas.js
Conquista: ID.webp (cor) e ID-r.webp (traço). Missão: ID.webp (entregue), ID-r.webp (projeto) e ID-c.webp (projeto em cor)."""
import json,io,re,threading,functools,os,sys
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from PIL import Image
R=Path(__file__).resolve().parents[1];S=R/'assets/atlas-obra';(S/'mini').mkdir(parents=True,exist_ok=True);so=set(sys.argv[1:])
class Q(SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/'
# cenário e matiz de cada tema; símbolo do céu tirado dos ícones do app
TEMA={'Sessões':(15,0,'o25'),'Tempo':(90,0,'relogio'),'Dias distintos':(25,22,'mes'),'Assuntos':(50,0,'livro'),'Revisões':(5,-28,'revisao'),'Foco':(50,42,'foco'),'Concursos e edital':(25,34,'edital'),'Meus erros':(5,0,'boia'),'Planejamento':(25,0,'lapis'),'Rotina e retomada':(15,48,'volta'),'Equilíbrio':(25,-32,'balanca'),'Missões':(50,-28,'missao'),'Expedição inicial':(25,0,'perfil'),'Territórios avançados':(90,0,'perfil'),'Horizontes do atlas':(50,0,'perfil'),'Coleção original':(15,30,'motiva'),'Memória':(5,-28,'revisao'),'Edital':(25,34,'edital'),'Aprendizagem ativa':(5,0,'boia'),'Organização':(25,0,'lapis'),'Autonomia':(15,48,'volta'),'Campanhas':(25,28,'bandeira'),'Expedições':(25,-15,'mapa'),'Lendárias':(90,8,'trofeu')}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None),args=['--no-sandbox']);g=b.new_page(viewport={'width':1000,'height':1100});g.goto(U);g.wait_for_function('window.Animum')
 cat=g.evaluate("(()=>{const c=FocoAtlas.catalog(),o=[];for(const k of ['medals','identities','specs','specials'])for(const x of c[k])o.push([x.id,x.target,x.key,x.category]);for(const x of FocoAtlasCatalog.missions)o.push(['mission-'+x.id,x.target,x.key,x.category,x.intensity]);return o})()")
 rar=g.evaluate("AnimumRaridade");pec=g.evaluate("AnimumPecas");civ=g.evaluate("AnimumCivitas.por")
 js=(R/'assets/js/animum.js').read_text(encoding='utf-8');ic=dict(re.findall(r"(\w+):'(<(?:path|circle|g)[^']*)'",js[js.index('const IC='):js.index('const H=')]))
 def selo(k,a):
  if not a:return'início'
  if k in('xp','courseMin','reviewMin','foco'):
   if k=='foco':a//=60
   return f'{a} min' if a<60 else (f'{a//60}h{a%60}' if a%60 else f'{a//60:,} h'.replace(',','.'))
  return f'{a:,}'.replace(',','.')
 CSS="""*{box-sizing:border-box}html,body{margin:0;background:transparent!important}@font-face{font-family:A;src:url(/assets/fonts/archivo-latin-wght-normal.woff2);font-weight:100 900}@font-face{font-family:M;src:url(/assets/fonts/ibm-plex-mono-latin-500-normal.woff2)}
 #x{position:relative;width:620px;height:1024px}#x>*{position:absolute}#x img.t{inset:0;width:100%;height:100%}
 .ceu{left:210px;width:200px;height:200px;border-radius:50%;background:radial-gradient(circle at 38% 32%,#fff3cf38,#ffe3a01c 55%,#ffe3a008);box-shadow:0 0 70px #ffe3a033,inset 0 0 0 3px #f0d49a88,inset 0 0 0 9px #0000,inset 0 0 0 10px #f0d49a44;display:grid;place-items:center}.ceu svg{width:112px;height:112px;fill:none;stroke:#f6dfaa;stroke-width:1.35;stroke-linejoin:round;stroke-linecap:round;filter:drop-shadow(0 2px 1px #0008)}.ceu .k{fill:#f0cf8a}.ceu .f{fill:#f6dfaa}
 .ob{left:50%;translate:-50% 0;filter:drop-shadow(0 6px 5px #0008)}.n{inset:auto 0 178px;text-align:center;font:62px/1 M;color:#f8eed6;letter-spacing:-3px;text-shadow:0 2px 3px #000a}
 .r1 .mo{filter:grayscale(1) brightness(1.28) contrast(1.05)}.r2 .mo{filter:sepia(.75) saturate(1.7) hue-rotate(-6deg) brightness(1.18)}.r .hu{filter:var(--hu) saturate(.35) brightness(.5)}.r .mo{filter:grayscale(.75) brightness(.55)}.r .ceu{opacity:.42}.r .n{opacity:.8}.r .ob{filter:none}
 #y{position:relative;width:640px;height:640px}.fo{position:absolute;inset:14px;border-radius:16px;overflow:hidden;background:linear-gradient(#ffffff12 2px,#0000 2px) 0 0/44px 44px,linear-gradient(90deg,#ffffff12 2px,#0000 2px) 0 0/44px 44px,radial-gradient(circle at 35% 25%,#235373,#143347);box-shadow:inset 0 0 0 4px #7ba4bb,inset 0 0 0 12px #143347,inset 0 0 0 14px #7ba4bb66}.fe .fo{background:radial-gradient(circle at 50% 38%,#3a3020,#15120d);box-shadow:inset 0 0 0 5px #d9bd8a,inset 0 0 0 13px #15120d,inset 0 0 0 15px #d9bd8a77}
 #y .ch{position:absolute;left:60px;right:60px;top:452px;border-top:4px solid #e3c58a}#y .ob{position:absolute;bottom:186px}#y .car{position:absolute;left:52px;right:52px;bottom:50px;height:104px;display:grid;grid-template-columns:1fr auto;align-items:center;border-top:2px dashed #ffffff3a;color:#f3ead2;font:34px/1 M;letter-spacing:-1px}.et{display:flex;gap:20px;padding-left:8px}.et i{width:27px;height:27px;rotate:45deg;border:4px solid #e3c58a}.et .on{background:#e3c58a}
 .cb{position:absolute;right:38px;top:38px;width:150px;height:150px;border-radius:50%;display:grid;place-items:center;rotate:12deg;border:6px double #e3c58a;color:#f3dca4;font:800 23px/1 A;background:#15120dcc}"""
 h=b.new_page();h.set_viewport_size({'width':700,'height':1100});h.goto(U+'manifest.webmanifest');h.set_content('<style>'+CSS+'</style><div id=z></div>')
 def tira(html,arq,mini):
  h.evaluate("async t=>{z.innerHTML=t;await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{throw Error(i.src)})))}",html)
  im=Image.open(io.BytesIO(h.locator('#z>div').screenshot(omit_background=True))).convert('RGBA');im.save(S/f'{arq}.webp',quality=80,method=5)
  if mini:im.resize((256,423) if im.height>700 else (256,256),Image.LANCZOS).save(S/f'mini/{arq}.webp',quality=82,method=6)
 n=0;mis=[c for c in cat if c[0].startswith('mission-')]
 for i,c in enumerate(cat):
  id,alvo,k,ca=c[:4]
  if so and id not in so:continue
  o=civ[pec[id][0]];img=lambda s:f'{U}assets/animum/civ/{o["id"]}{s}.webp'
  if not id.startswith('mission-'):
   t,hu,sy=TEMA[ca];z=min(384/o['w'],318/o['h'],2.0);w,a=o['w']*z,o['h']*z;y=max(178,min(236,657-a-190));y=min(y,300)
   for s in('','-r'):
    tira(f'<div id=x class="r{["comum","rara","lend"].index(rar[id])} {"r" if s else ""}" style="--hu:hue-rotate({hu}deg)"><img class="t hu" style="{"" if s else f"filter:hue-rotate({hu}deg)"}" src="{U}assets/animum/obra/placa-{t}.webp"><span class=ceu style="top:{y:.0f}px"><svg viewBox="0 0 24 24">{ic[sy]}</svg></span><img class=ob style="bottom:367px;width:{w:.0f}px;height:{a:.0f}px" src="{img("-risco" if s else "")}"><img class="t mo" src="{U}assets/animum/moldura-{t}.webp"><span class=n>{selo(k,alvo)}</span></div>',id+s,1)
  else:
   z=min(470/o['w'],330/o['h'],2.1);w,a=o['w']*z,o['h']*z;e={'Leve':1,'Regular':2,'Intenso':3}[c[4]];f=mis.index(c)+1
   for s in('','-r','-c'):
    tira(f'<div id=y class="{"" if s else "fe"}"><div class=fo></div><i class=ch></i><img class=ob style="width:{w:.0f}px;height:{a:.0f}px" src="{img("-risco" if s=="-r" else "")}"><div class=car><span class=et>{"".join(f"<i class={chr(34)}{"on" if j<e else ""}{chr(34)}></i>" for j in range(3))}</span><span>{f:02d}/52</span></div>{"" if s else "<span class=cb>ENTREGUE</span>"}</div>',id+s,1)
  n+=1
 b.close();print(n,'peças')
