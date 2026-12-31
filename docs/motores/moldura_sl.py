"""A moldura do tempo "Sem limite": ouro rosé, pedra rubi e o friso do infinito. Usa as peças de docs/gerar_medalhas_vida.py.
Uso: python docs/motores/moldura_sl.py  -> assets/animum/moldura-sl.webp"""
import re,math,io,os
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[2];s=(R/'docs/gerar_medalhas_vida.py').read_text()
G={'__name__':'pecas','__file__':str(R/'docs/gerar_medalhas_vida.py')};exec(compile(s[:s.index('with sync_playwright() as p:')],'pecas','exec'),G)
G['SAT']=1;h=340;G['MET'].append(('#5e2a33','#dd9a92','#ffe0d6','#a35a5c'));t=3;b,c,d=G['MET'][3][1:]
dup,gema,hs,cravo=G['dup'],G['gema'],G['hs'],G['cravo']
# o oito deitado, laço por laço, com um rubi no cruzamento
oito=lambda r,w:dup(f'M0 0C{r*.5} {-r*.72} {r*1.5} {-r*.72} {r*1.5} 0S{r*.5} {r*.72} 0 0S{-r*1.5} {-r*.72} {-r*1.5} 0S{-r*.5} {r*.72} 0 0Z',w,'url(#mv)')
def friso(i,n):return '<g transform="translate(27 0)">'+oito(14,5)+f'<circle r="4.4" fill="{hs(h,72,52)}" stroke="#120c06" stroke-width="1.8"/></g><path d="M54 -9L59 0L54 9L49 0Z" fill="{c}" stroke="#120c06" stroke-width="1.8"/>'
pil=''
for x,y in G['CANT']:
 pil+=f'<g filter="url(#so)"><path d="M{x} {y-27}L{x+19} {y-19}L{x+27} {y}L{x+19} {y+19}L{x} {y+27}L{x-19} {y+19}L{x-27} {y}L{x-19} {y-19}Z" fill="url(#mv)" stroke="#120c06" stroke-width="3" stroke-linejoin="round"/><circle cx="{x}" cy="{y}" r="15" fill="{hs(h,60,20)}" stroke="#120c06" stroke-width="2"/></g>'+''.join(f'<path transform="translate({x} {y}) rotate({q*45})" d="M0 -4L2.6 -13L0 -14.500L-2.6 -13Z" fill="{c}"/>' for q in range(8))+f'<circle cx="{x}" cy="{y}" r="4.6" fill="{hs(h,74,56)}" stroke="#120c06" stroke-width="1.4"/>'
lad=''.join(G['gema'](310+q*248,512,29,56,h,9)+''.join(cravo(310+q*238,512+z*88,h,7) for z in(-1,1)) for q in(-1,1))
top=''.join(f'<g filter="url(#so)"><path d="M{310-78} {y}C{310-78} {y-46} {310-26} {y-46} 310 {y-24}C{310+26} {y-46} {310+78} {y-46} {310+78} {y}S{310+26} {y+46} 310 {y+24}C{310-26} {y+46} {310-78} {y+46} {310-78} {y}Z" fill="url(#mv)" stroke="#120c06" stroke-width="3.2"/><path d="M{310-66} {y}C{310-66} {y-31} {310-26} {y-31} 310 {y-12}C{310+26} {y-31} {310+66} {y-31} {310+66} {y}S{310+26} {y+31} 310 {y+12}C{310-26} {y+31} {310-66} {y+31} {310-66} {y}Z" fill="{hs(h,58,18)}" stroke="#120c06" stroke-width="2"/><g transform="translate(310 {y})">{oito(33,8)}</g></g>'+gema(310,y,10,13,h,4) for y in(60,964))
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 1024" width="620" height="1024" style="display:block"><defs>{G["DEF"]}{G["met"](3)}</defs>'+G['aro'](h,1)+G['tiles'](62,friso,46)+G['rims'](1)+pil+lad+top+'</svg>'
with sync_playwright() as p:
 br=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or '/usr/bin/google-chrome',args=['--no-sandbox']);q=br.new_page(viewport={'width':700,'height':1100},device_scale_factor=1.5);q.set_content('<style>body{margin:0;background:transparent}</style>'+svg)
 Image.open(io.BytesIO(q.locator('svg').screenshot(omit_background=True))).convert('RGBA').save(R/'assets/animum/moldura-sl.webp',quality=84,method=5);br.close()
