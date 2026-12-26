"""Fundos do app: topografia, prancheta, planta da cidade e horizonte em traço, em 3840x2400 e, em pé, 1650x3000.
Todos na mesma língua: preto, linha fina de latão, nada em volume.
Uso: python docs/gerar_fundos.py [nome]   (requer playwright, Pillow, numpy, contourpy e Chrome)"""
import random,math,io,os,sys,threading,functools
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];D=R/'assets/animum/fundo';D.mkdir(exist_ok=True)
class Q(SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/'
def topografia(w,h):
 # levantamento topográfico: curvas de nível em linha, mestras com a cota, malha em cruz, marcos e a linha do corte
 import numpy as np
 from contourpy import contour_generator
 r=np.random.default_rng(12);q=10;X,Y=np.meshgrid(np.arange(-40,w+60,q),np.arange(-40,h+60,q));Z=np.zeros(X.shape)
 for _ in range(int(w*h/210000)):x,y,a,b,t,k=r.uniform(0,w),r.uniform(0,h),r.uniform(200,480),r.uniform(160,340),r.uniform(0,3.14),r.uniform(-.6,1);u=(X-x)*np.cos(t)+(Y-y)*np.sin(t);v=(Y-y)*np.cos(t)-(X-x)*np.sin(t);Z+=k*np.exp(-(u/a)**2-(v/b)**2)
 Z=(Z-Z.min())/(Z.max()-Z.min())*30;G=contour_generator(x=X,y=Y,z=Z);o='';L='';TX=[]
 for n in range(1,30):
  m=n%5==0;d=''
  for c in G.lines(n+.001):
   if len(c)<14:continue
   c=c[::2] if len(c)>30 else c;d+='M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in c)
   if m and len(c)>34:
    i=len(c)//2;a=math.degrees(math.atan2(c[i+1][1]-c[i-1][1],c[i+1][0]-c[i-1][0]));a=a-180 if a>90 else a+180 if a<-90 else a;x,y=c[i]
    if 60<x<w-60 and 60<y<h-60 and all(math.hypot(x-e,y-f)>260 for e,f in TX):TX.append((x,y));L+=f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})"><rect x="-26" y="-10" width="52" height="20" fill="#0a0a09"/><text y="5" text-anchor="middle" font-size="15" fill="#d6b274" fill-opacity=".34">{700+n*5}</text></g>'
  o+=f'<path d="{d}" stroke-opacity="{.25 if m else .115}" stroke-width="{1.4 if m else 1}"/>'
 cr=''.join(f'M{x-7} {y}h14M{x} {y-7}v14' for x in range(150,w,300) for y in range(100,h,300))
 mk=''.join(f'<path d="M{x} {y-9}l9 15h-18z"/><circle cx="{x}" cy="{y}" r="1.4"/><text x="{x+15}" y="{y+5}" stroke="none" fill="#d6b274" font-size="14">RN {i+1}</text>' for i,(x,y) in enumerate(((int(w*.3),int(h*.34)),(int(w*.72),int(h*.66)))))
 y1,y2=h*.78,h*.6;ct=f'<path d="M0 {y1}L{w} {y2}" stroke-dasharray="34 8 5 8" stroke-opacity=".14"/>'
 return f'<radialGradient id="l" cx=".8" cy=".1" r=".9"><stop stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><rect width="{w}" height="{h}" fill="#0a0a09"/><rect width="{w}" height="{h}" fill="url(#l)"/><g fill="none" stroke="#d6b274" stroke-linejoin="round" font-family="monospace">{o}<path d="{cr}" stroke-opacity=".13"/>{ct}<g opacity=".3">{mk}</g></g><g font-family="monospace">{L}</g>'
def linhas(w,h):
 # prancheta: malha fina, eixos com bolhas, cotas e um arco de compasso
 u=30;o=[f'<rect width="{w}" height="{h}" fill="#0a0a09"/><radialGradient id="l" cx=".8" cy=".1" r=".9"><stop stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><rect width="{w}" height="{h}" fill="url(#l)"/>']
 o.append('<path stroke="#d6b274" stroke-opacity=".045" d="'+''.join(f'M{x} 0V{h}' for x in range(0,w,u))+''.join(f'M0 {y}H{w}' for y in range(0,h,u))+'"/>')
 o.append('<path stroke="#d6b274" stroke-opacity=".1" d="'+''.join(f'M{x} 0V{h}' for x in range(0,w,u*5))+''.join(f'M0 {y}H{w}' for y in range(0,h,u*5))+'"/>')
 E='';
 for i,x in enumerate(range(u*15,w,u*20)):E+=f'<path d="M{x} 0V{h}" stroke-dasharray="26 7 4 7"/><circle cx="{x}" cy="{h-46}" r="17" fill="#0a0a09"/><text x="{x}" y="{h-40}" stroke="none" fill="#d6b274" text-anchor="middle" font-size="16">{i+1}</text>'
 for i,y in enumerate(range(u*10,h,u*15)):E+=f'<path d="M0 {y}H{w}" stroke-dasharray="26 7 4 7"/><circle cx="{w-40}" cy="{y}" r="17" fill="#0a0a09"/><text x="{w-40}" y="{y+6}" stroke="none" fill="#d6b274" text-anchor="middle" font-size="16">{"ABCDEF"[i]}</text>'
 X,Y=w*.74,h*.62
 for r in(150,300,302,450):E+=f'<circle cx="{X}" cy="{Y}" r="{r}"/>'
 E+=f'<path d="M{X-480} {Y}h960M{X} {Y-480}v960M{X-340} {Y-340}l680 680M{X+340} {Y-340}l-680 680"/>'
 return''.join(o)+f'<g fill="none" stroke="#d6b274" stroke-width="1.2" opacity=".17" font-family="monospace">{E}</g>'
def cidade(w,h):
 # planta leve: só o contorno das quadras, uma avenida, uma praça redonda e o rio
 r=random.Random(21);L=int(math.hypot(w,h))+300;B=[]
 def div(x,y,a,b,n):
  if (a<330 and b<330) or (n>3 and max(a,b)<430 and r.random()<.4):B.append((x,y,a,b));return
  g=44 if n<2 else 26;t=r.uniform(.38,.62)
  if a>b:c=a*t;div(x,y,c-g/2,b,n+1);div(x+c+g/2,y,a-c-g/2,b,n+1)
  else:c=b*t;div(x,y,a,c-g/2,n+1);div(x,y+c+g/2,a,b-c-g/2,n+1)
 div(-L/2,-L/2,L,L,0);o=''
 for x,y,a,b in B:
  s=r.choice((12,13,14,15));o+=f'<rect x="{x:.0f}" y="{y:.0f}" width="{a:.0f}" height="{b:.0f}" rx="10" fill="rgb({s},{s-1},{s-2})" stroke="#d6b274" stroke-opacity=".085"/>'
 X,Y=L*.13,-L*.06;pr=f'<circle cx="{X}" cy="{Y}" r="176" fill="#090908"/>'+''.join(f'<circle cx="{X}" cy="{Y}" r="{q}" fill="none" stroke="#d6b274" stroke-opacity="{k}"/>' for q,k in((150,.16),(96,.1),(34,.16)))+''.join(f'<path d="M{X+34*math.cos(i*math.pi/4):.0f} {Y+34*math.sin(i*math.pi/4):.0f}L{X+150*math.cos(i*math.pi/4):.0f} {Y+150*math.sin(i*math.pi/4):.0f}" stroke="#d6b274" stroke-opacity=".08"/>' for i in range(8))
 rio=f'M{w*.02} {-60}C{w*.2} {h*.3} {w*.02} {h*.6} {w*.34} {h*.74}S{w*.6} {h*.92} {w*.56} {h+80}'
 return f'<radialGradient id="l" cx=".8" cy=".12" r=".9"><stop stop-color="#fff" stop-opacity=".045"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><rect width="{w}" height="{h}" fill="#090908"/><g transform="translate({w/2} {h/2}) rotate(-17)">{o}<path d="M{-L} {Y}H{L}" stroke="#090908" stroke-width="58"/><path d="M{-L} {Y}H{L}" stroke="#d6b274" stroke-opacity=".12" stroke-dasharray="22 16"/>{pr}</g><path d="{rio}" fill="none" stroke="#090908" stroke-width="190"/><path d="{rio}" fill="none" stroke="#d6b274" stroke-opacity=".17" stroke-width="142"/><path d="{rio}" fill="none" stroke="#0b0d0d" stroke-width="139.6"/><path d="{rio}" fill="none" stroke="#d6b274" stroke-opacity=".05" stroke-width="80"/><path d="{rio}" fill="none" stroke="#0b0d0d" stroke-width="78"/><rect width="{w}" height="{h}" fill="url(#l)"/>'
def horizonte(w,h):
 r=random.Random(3);C=R/'assets/animum/civ';N=[p.name[:-11] for p in C.glob('*-risco.webp') if int(p.name[:2])>=25];N.sort();r.shuffle(N);o=f'<linearGradient id="c" x2="0" y2="1"><stop stop-color="#070707"/><stop offset=".62" stop-color="#0b0a09"/><stop offset="1" stop-color="#1a1610"/></linearGradient><rect width="{w}" height="{h}" fill="url(#c)"/>'
 for y,z,op in((h-150,.55,.10),(h-74,.8,.16),(h+6,1.15,.24)):
  x=-60
  while x<w+60 and N:
   n=N.pop();iw,ih=Image.open(C/f'{n}-risco.webp').size;k=z*(150/max(ih,150)+.35);o+=f'<image href="URL/assets/animum/civ/{n}-risco@2.webp" x="{x:.0f}" y="{y-ih*k:.0f}" width="{iw*k:.0f}" height="{ih*k:.0f}" opacity="{op}"/>';x+=iw*k+16*z
  o+=f'<path d="M0 {y}H{w}" stroke="#d6b274" stroke-opacity="{op}"/>'
 return o
def svg(w,h,c):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{c}</svg>'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None),args=['--no-sandbox'])
 for n,f in(('topografia',topografia),('prancheta',linhas),('planta',cidade),('horizonte',horizonte)):
  if len(sys.argv)>1 and n not in sys.argv[1:]:continue
  for s,(w,h) in(('',(2560,1600)),('-m',(1100,2000))):
   g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1.5);g.goto(U+'manifest.webmanifest');g.set_content('<style>body{margin:0}</style>'+svg(w,h,f(w,h)).replace('URL/',U),wait_until='load');g.wait_for_timeout(400);Image.open(io.BytesIO(g.screenshot())).convert('RGB').save((R/'assets/ui' if n=='topografia' else D)/f'{n}{s}.webp',quality=88,method=6);g.close()
 b.close()
