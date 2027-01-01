"""Gera as 162 medalhas de conceito (96 do Concurso, 66 do Vida): objeto e cena no lugar da obra.
Uso: python docs/gerar_medalhas_conceito.py concurso|vida [números]
Objeto: docs/motores/medalhas/MODO-N.webp. Fundos e chãos: docs/motores/cenas_medalhas.py. Moldura, medalhão e placa: as mesmas peças dos geradores de obra.
Saída: PASTA/medal-N.webp, -r.webp e mini/, mais as camadas do movimento em assets/atlas-camadas/MODO/."""
import sys,io,json,re
from pathlib import Path
import numpy as np
from PIL import Image,ImageFilter
R=Path(__file__).resolve().parents[1];MODO=sys.argv[1];SO={int(x) for x in sys.argv[2:]};sys.argv=sys.argv[:1]
sys.path.insert(0,str(R/'docs/motores'));import cenas_medalhas as CM
from fosco_medalhas import linha
FAM=json.load(open(R/'docs/motores/medalhas.json'))[MODO]          # [[ids da família], ...]
OBJ=R/'docs/motores/medalhas';CAM=R/'assets/atlas-camadas'/MODO;CAM.mkdir(parents=True,exist_ok=True);PASTA=R/('assets/atlas-obra' if MODO=='concurso' else 'assets/atlas-vida')
W,H=930,1536;HEX='M310 81L522 230V795L310 943L98 795V230Z';CX,CY=.5,.73
CLARO=[(0,-2,1,(255,232,178),.85),(0,-3,5,(255,198,120),.35)];ESC=[(0,10,7,(5,4,12),.5),(0,20,15,(5,4,12),.55)]
def escala(im,z):
 w,h=im.size;a=im.resize((round(w*z),round(h*z)),Image.LANCZOS);x=round((a.width-w)*CX);y=round((a.height-h)*CY);return a.crop((x,y,x+w,y+h))
def recorte(o):                                                   # o recorte da obra: dois fios quentes e duas sombras, que acabam na linha do chão
 a=np.asarray(o)[...,3].astype(np.float32);a=np.where(a>185,255,0).astype(np.uint8);m=Image.fromarray(a);base=Image.new('RGBA',o.size);H_=o.height;ch=round(560*1.5)
 for L,lim in((ESC,1),(CLARO,1)):
  for dx,dy,s,c,op in L:
   t=Image.new('L',o.size);t.paste(m,(round(dx*1.5),round(dy*1.5)));t=np.asarray(t.filter(ImageFilter.GaussianBlur(s*1.5))).astype(np.float32)*op
   t[ch:]=0;k=Image.new('RGBA',o.size,c+(0,));k.putalpha(Image.fromarray(t.astype(np.uint8)));base.alpha_composite(k)
 base.alpha_composite(o);return base
FORA={('vida',k):2 for k in(9,12,46,48)}                                  # relógio de sol, relógio de flores, lanternas e rede moram no quintal, não na sala
def GERA(G):
 h_=G['h'];cat={c[0]:c for c in G['cat']};rar=G['rar'];faz={}
 def foto(s):
  h_.evaluate("async t=>{z.innerHTML=t;await document.fonts.load('750 40px Archivo');await document.fonts.ready}",f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 1024" width="620" height="1024" style="display:block">{s}</svg>')
  return Image.open(io.BytesIO(h_.locator('#z>*').screenshot(omit_background=True))).convert('RGBA')
 def grava(im,n,t=None,q=86):
  (im.resize(t,Image.LANCZOS) if t else im).save(CAM/f'{n}.webp',quality=q,method=2)
 def planos(h,lo,pe,ch):
  hs=CM.hs
  veu=f'<linearGradient id="v" x2="0" y2="1"><stop offset=".1" stop-color="{hs(h,34,6)}"/><stop offset=".52" stop-color="{hs(h,34,9)}" stop-opacity="0"/></linearGradient><radialGradient id="n" cx=".5" cy=".62" r=".4"><stop stop-color="{hs(h+10,40,62)}" stop-opacity=".3"/><stop offset="1" stop-color="{hs(h+10,40,60)}" stop-opacity="0"/></radialGradient>'
  f=foto(f'<defs>{veu}<filter id="d"><feGaussianBlur stdDeviation="1.1"/></filter></defs><g filter="url(#d)" opacity=".9">{lo}</g><rect width="620" height="702" fill="url(#v)"/><rect width="620" height="702" fill="url(#n)"/>')
  l=foto(f'<defs><linearGradient id="v" gradientUnits="userSpaceOnUse" x1="0" y1="150" x2="0" y2="480"><stop stop-color="{hs(h,34,6)}" stop-opacity=".9"/><stop offset="1" stop-color="{hs(h,34,9)}" stop-opacity="0"/></linearGradient><radialGradient id="p" gradientUnits="userSpaceOnUse" cx="310" cy="760" r="330" gradientTransform="translate(0 380) scale(1 .5)"><stop offset=".35" stop-color="#140a10" stop-opacity="0"/><stop offset="1" stop-color="#140a10" stop-opacity=".62"/></radialGradient><mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="620" height="1024"><g style="filter:brightness(0) invert(1)">{pe}</g></mask></defs>{pe}<rect width="620" height="701" fill="url(#v)" mask="url(#m)"/><rect width="620" height="701" fill="{hs(h,40,10)}" opacity=".24" mask="url(#m)"/>{ch}<rect y="700" width="620" height="324" fill="url(#p)"/><path d="M40 701H580" stroke="{CM.K}" stroke-width="3" opacity=".7"/>')
  return f,l
 def quintal(F2,h,c):
  _h,lo,pe,ch=CM.cena(MODO,F2);f,l=planos(_h,lo,pe,ch);q=escala(c,1.06);q.alpha_composite(escala(f,1.045));q.alpha_composite(escala(l,1.03));return q
 msk=foto(f'<path d="{HEX}" fill="#fff"/>').getchannel('A')
 for F,ids in enumerate(FAM):
  ids=[i for i in ids if not SO or i in SO]
  if not ids:continue
  h,lo,pe,ch=CM.cena(MODO,F);hs=CM.hs
  est='' if MODO=='vida' and F in(1,4,5,6,7,9,10) or MODO=='concurso' and F in(0,3,4,5,6,7,8,9,11) else ''.join(f'<circle cx="{x}" cy="{y}" r="{1.6+i%3*.8}" fill="#ffeec4" opacity=".7"/>' for i,(x,y) in enumerate(G['EST'][:26]))
  c=foto(f'<defs><linearGradient id="c" x2="0" y2="1"><stop stop-color="#08080c"/><stop offset=".42" stop-color="{hs(h,40,13)}"/><stop offset=".72" stop-color="{hs(h,44,32)}"/></linearGradient><radialGradient id="g" cx=".5" cy=".62" r=".42"><stop stop-color="#ffd98a" stop-opacity=".3"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient></defs><rect width="620" height="1024" fill="url(#c)"/><rect width="620" height="1024" fill="url(#g)"/>{est}')
  f,l=planos(h,lo,pe,ch)
  grava(c.convert('RGB'),f'c{F}',(300,495),80);grava(f,f'f{F}',(620,1024),80);grava(l,f'l{F}',(620,1024),82)
  fundo=escala(c,1.06);fundo.alpha_composite(escala(f,1.045));fundo.alpha_composite(escala(l,1.03))
  salva=fundo
  for i in ids:
   fundo=salva
   if (MODO,i) in FORA:fundo=quintal(FORA[MODO,i],h,c)
   id=f'medal-{i}';_,alvo,k,ca=cat[id][:4];T=['comum','rara','lend'].index(rar.get(id,'lend'));_h,sat,ic,fr=G['TEMA'][ca];G['SAT']=sat;rom=fr=='r';D=f'<defs>{G["DEF"]}{G["met"](T)}</defs>'
   if (T,) not in faz.get(F,{}):
    b=foto(D+G['moldura'](h,T,rom));m=foto(G['MEDALHAO'](ic,h,T,fr,False,sat));mr=foto(G['MEDALHAO'](ic,h,T,fr,True,sat));faz.setdefault(F,{})[(T,)]=(b,m,mr);grava(b,f'b{F}-{T}',(620,1024),84);grava(m,f'k{F}-{T}',(620,1024),84)
   b,m,mr=faz[F][(T,)];p=foto(D+G['placa'](G['selo'](k,alvo)));grava(p,f'p-{i}',(560,925),82)
   o0=Image.open(OBJ/f'{MODO}-{i}.webp').convert('RGBA');o=recorte(o0);grava(o,f'o-{i}',(530,725),86)
   for s in('','-r'):
    q=fundo.copy();q.alpha_composite(linha(o0) if s else o,(147,282))
    if s:
     q=fundo.copy();a=np.asarray(q).astype(np.float32);g=a[...,:3]@np.array([.3,.59,.11],np.float32);a[...,:3]=(a[...,:3]*.3+g[...,None]*.7)*.5;q=Image.fromarray(a.clip(0,255).astype(np.uint8));q.alpha_composite(linha(o0),(147,282))
    x=Image.new('RGBA',(W,H));x.paste(q,(0,0),msk);B=b
    if s:
     a=np.asarray(b).astype(np.float32);g=a[...,:3]@np.array([.3,.59,.11],np.float32);a[...,:3]=(a[...,:3]*.4+g[...,None]*.6)*.78;B=Image.fromarray(a.clip(0,255).astype(np.uint8))
    x.alpha_composite(B);x.alpha_composite(mr if s else m)
    if s:a=np.asarray(p).astype(np.float32);g=a[...,:3]@np.array([.3,.59,.11],np.float32);a[...,:3]=(a[...,:3]*.4+g[...,None]*.6)*.85;x.alpha_composite(Image.fromarray(a.clip(0,255).astype(np.uint8)))
    else:x.alpha_composite(p)
    x.save(PASTA/f'{id}{s}.webp',quality=84,method=2);x.resize((384,634),Image.LANCZOS).save(PASTA/f'mini/{id}{s}.webp',quality=84,method=2)
  print(MODO,F,len(ids),flush=True)
orig=(R/('docs/gerar_medalhas.py' if MODO=='concurso' else 'docs/gerar_medalhas_vida.py'));s=orig.read_text(encoding='utf-8')
s=s[:s.index(' n=0;mis=[')]+' GERA(globals());b.close()\n'
exec(compile(s,str(orig),'exec'),{'__name__':'pecas','__file__':str(orig),'GERA':GERA})
