"""Gera os arquivos da marca (assets/brand) a partir de assets/js/animum-marca.js.
Uso: CHROMIUM_PATH=/caminho/do/chrome python docs/gerar_marca.py   (requer Playwright e Pillow)"""
import base64,io,os
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];B=R/'assets/brand';F=lambda n:'data:font/woff2;base64,'+base64.b64encode((R/'assets/fonts'/n).read_bytes()).decode()
CSS="@font-face{font-family:Archivo;src:url(%s);font-weight:200 800}@font-face{font-family:Plex;src:url(%s);font-weight:200 700}*{box-sizing:border-box}body{margin:0;background:transparent;color:#fff6e4}.q{width:100vw;height:100vh;display:grid;place-items:center;overflow:hidden}.mrc{display:block;overflow:visible}"%(F('archivo-latin-wght-normal.woff2'),F('ibm-plex-sans-latin-wght-normal.woff2'))
FUNDO='background:radial-gradient(90% 80% at 50% 34%,#2a221a,#0e0c0a 78%)'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 def foto(w,h,html,k=1):
  g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=k);g.set_content(f'<style>{CSS}</style>{html}');g.add_script_tag(path=str(R/'assets/js/animum-marca.js'));g.evaluate("()=>{for(const e of document.querySelectorAll('[data-m]:not(svg)'))e.innerHTML=Function('M','return '+e.dataset.m)(AnimumMarca)}");g.evaluate("document.fonts.ready");g.wait_for_timeout(250)
  i=Image.open(io.BytesIO(g.screenshot(omit_background=True)));g.close();return i
 def icone(n,larg,modo='desenho'):return foto(512,512,f'<div class="q" style="{FUNDO}"><div style="width:{larg}px" data-m="M.{modo}(\'i\')"></div></div>',2).resize((n,n),Image.LANCZOS).convert('RGB')
 for n in(512,192,180):icone(n,300).save(B/f'intentio-app-{n}.png',optimize=True)
 icone(512,232).save(B/'intentio-app-maskable.png',optimize=True);icone(128,392,'sinal').quantize(128).save(B/'intentio-aviso.png',optimize=True)
 peq=foto(256,256,'<div class="q" style="background:#0e0c0a;border-radius:44px"><div style="width:236px" data-m="M.sinal(\'i\')"></div></div>',2)
 # janela, barra de tarefas e aba do navegador: só a chama
 for n in(32,48,64):peq.resize((n,n),Image.LANCZOS).save(B/f'intentio-app-{n}.png',optimize=True)
 peq.resize((48,48),Image.LANCZOS).save(B/'animum.ico',sizes=[(16,16),(32,32),(48,48)])
 selo=foto(256,256,'<div class="q"><div style="width:250px" data-m="M.sinal(\'i\',\'brasa\',\'#fff\')"></div></div>');selo.resize((96,96),Image.LANCZOS).save(B/'intentio-selo.png',optimize=True)
 foto(1200,630,f'<div class="q" style="grid-template-columns:1fr 400px;padding:0 90px;background:radial-gradient(80% 120% at 82% 34%,#4a3327,#15110d 76%)"><div><div style="font:600 84px/1.04 Archivo;letter-spacing:-.015em;max-width:9ch">Uma obra por vez.</div><div style="font:600 40px/1 Archivo;margin-top:46px">Intentio</div><div style="font:400 21px/1 Plex;letter-spacing:.17em;color:#d4ad70;margin-top:14px">Focu</div></div><div style="width:330px;justify-self:end" data-m="M.desenho(\'i\')"></div></div>').convert('RGB').quantize(255,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.FLOYDSTEINBERG).save(B/'intentio-compartilhar.png',optimize=True)
 g=b.new_page();g.add_script_tag(path=str(R/'assets/js/animum-marca.js'))
 for n,c in(('intentio','M.desenho("i",0)'),('intentio-traco','M.traco()'),('intentio-uma-cor','M.umaCor("#161f26","#ffffff")'),('intentio-chama','M.sinal("i")')):
  s=g.evaluate(f"()=>{{const M=AnimumMarca;return {c}}}").replace('<svg class="mrc s" viewBox="4 21 56 56" aria-hidden="true"','<svg xmlns="http://www.w3.org/2000/svg" viewBox="4 21 56 56" role="img" aria-label="Intentio"').replace('<svg class="mrc" viewBox="0 0 64 96" aria-hidden="true"','<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -1 68 98" role="img" aria-label="Intentio"');(B/f'{n}.svg').write_text(s+'\n',encoding='utf-8')
 b.close()
print({f.name:f.stat().st_size for f in sorted(B.glob('*')) if f.name.startswith(('animum','intentio'))})
