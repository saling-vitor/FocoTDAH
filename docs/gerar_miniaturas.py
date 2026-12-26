"""Grava as miniaturas da janela "Capa de Hoje" em assets/animum/capa/. Rode de novo quando uma cena mudar.
Uso: python docs/gerar_miniaturas.py   (requer playwright, Pillow e Chrome)"""
import base64,functools,io,os,threading
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];D=R/'assets/animum/capa';D.mkdir(exist_ok=True)
class Q(SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None),args=['--no-sandbox']);q=b.new_context(service_workers='block',device_scale_factor=2).new_page();q.goto(f'http://127.0.0.1:{s.server_port}/');q.wait_for_function('window.Animum')
 for k in q.evaluate("AnimumCapas.cenas.filter(k=>!['dia','identidade','concurso'].includes(k))"):
  u=q.evaluate("""async k=>{const c=document.createElement('canvas');c.dataset.mini='';c.style.cssText='position:fixed;left:0;top:0;width:280px;height:132px';document.body.append(c);let n=0;while(!AnimumCapas.pinta(c,k,40,.7,{p:.7})&&n++<200)await new Promise(f=>setTimeout(f,50));const u=c.toDataURL('image/png');c.remove();return n>199?'':u}""",k)
  assert u,k
  Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').save(D/f'{k}.webp',quality=84,method=6)
 b.close()
print(len(list(D.glob('*.webp'))),'miniaturas',sum(f.stat().st_size for f in D.glob('*.webp'))//1024,'KB')
