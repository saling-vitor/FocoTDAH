"""Motor das obras: desenha prédios, praças e monumentos no traço do app (contorno escuro, relevo, luz de cima e textura de papel).

    from motor_obras import *
    def minha_obra(o):
        o.chao(); b=o.H-15; C=o.W/2          # chão e linha de base
        o.r(20,b-90,o.W-40,90,BC,4)          # retângulo: x, y, largura, altura, cor, relevo
        o.p([(10,b-90),(C,b-130),(o.W-10,b-90)],TE,4)   # polígono (telhado)
        o.arco(C-14,b-50,28,50,PT)           # vão em arco
        o.e(C,b-104,9,9,LT)                  # elipse (relógio, óculo)
        o.l([(C,b-130),(C,b-150)],2)         # linha
    grava('50-minha-obra',300,200,minha_obra)

As medidas são da obra pronta (até 384 de largura e 420 de altura); o motor desenha em 4x e grava simples e em dobro.
Depois: python docs/gerar_esbocos.py 50-minha-obra, e registre o nome em MUNDO e HIST (assets/js/animum-civitas.js).
O começo do nome (05, 15, 25, 50, 90) é a duração do foco que ergue a obra."""
from PIL import Image,ImageDraw,ImageFilter
from pathlib import Path
import numpy as np,math,cv2,sys,os
S=4;OUT=(38,22,12);AQUI=Path(__file__).resolve().parent
t0=np.asarray(Image.open(AQUI/'textura.png').convert('L')).astype(float);t0=t0/t0.mean(0,keepdims=True);t0=t0/t0.mean(1,keepdims=True);t0=1+(t0-1)*.8
BG=(233,200,146);BC=(240,222,186);MD=(170,108,56);AZ=(64,112,190);AC=(120,166,214);VM=(178,62,80);TE=(196,96,62);VD=(58,140,100);LT=(230,182,94);PD=(222,184,126);SB=(196,152,92);CZ=(150,140,126);PT=(70,52,42);RX=(132,92,170);GR=(112,140,72);VI=(52,74,104)
class O:
  def __init__(s,W,H):
    s.W,s.H=W,H;t=np.tile(np.block([[t0,t0[:,::-1]],[t0[::-1],t0[::-1,::-1]]]),(8,8))[:H,:W]
    s.tex=np.asarray(Image.fromarray(np.clip(t*128,0,255).astype('uint8')).resize((W*S,H*S),Image.BICUBIC)).astype(np.float32)/128;s.im=Image.new('RGBA',(W*S,H*S));s.yy,s.xx=np.mgrid[0:H*S,0:W*S].astype(np.float32)
  def p(s,pts,cor,bev=3,lw=2.4):
    P=[(x*S,y*S) for x,y in pts];mx=max(0,int(min(a for a,_ in P))-24),max(0,int(min(b for _,b in P))-24),min(s.W*S,int(max(a for a,_ in P))+24),min(s.H*S,int(max(b for _,b in P))+24);x0,y0,x1,y1=mx
    if x1-x0<3 or y1-y0<3:return   # fora da folha
    m=Image.new('L',(x1-x0,y1-y0));ImageDraw.Draw(m).polygon([(a-x0,b-y0) for a,b in P],fill=255);m=m.filter(ImageFilter.GaussianBlur(S*.6)).point(lambda v:255 if v>127 else 0)
    bl=np.asarray(m.filter(ImageFilter.GaussianBlur(bev*S*.6))).astype(np.float32)/255;gy,gx=np.gradient(bl);li=(gx*.7+gy)*bev*S*1.5
    X=(s.xx[y0:y1,x0:x1]-x0-24)/(x1-x0-47);Y=(s.yy[y0:y1,x0:x1]-y0-24)/(y1-y0-47)
    k=1.06+.5*np.clip(li,-.55,.55)-.2*np.clip(X,0,1)*np.clip(Y,0,1);k=k-(((s.xx[y0:y1,x0:x1]+s.yy[y0:y1,x0:x1])%(3*S)<S*.8)&(X+Y>1.35))*.1
    rgb=np.clip(np.array(cor,np.float32)*(k*(.55+.45*s.tex[y0:y1,x0:x1]))[...,None],0,255);im=np.dstack([rgb,np.asarray(m)]).astype('uint8')
    o=Image.new('RGBA',m.size,OUT+(0,));o.putalpha(m.filter(ImageFilter.MaxFilter(2*int(lw*S/2)+1)) if lw else Image.new('L',m.size));o=Image.alpha_composite(o,Image.fromarray(im,'RGBA'));s.im.alpha_composite(o,(x0,y0))
  def r(s,x,y,w,h,c,b=2.6,lw=2.2):s.p([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c,b,lw)
  def l(s,pts,w=1.4,c=OUT+(210,)):
    q=Image.new('RGBA',s.im.size);ImageDraw.Draw(q).line([(x*S,y*S) for x,y in pts],fill=c,width=int(w*S),joint='curve');s.im.alpha_composite(q)
  def e(s,cx,cy,rx,ry,c,b=3,lw=2.4,a0=0,a1=360):s.p([(cx+rx*math.cos(math.radians(a0+(a1-a0)*i/48)),cy+ry*math.sin(math.radians(a0+(a1-a0)*i/48))) for i in range(49)],c,b,lw)
  def arco(s,x,y,w,h,c=PT,b=1.6,lw=1.8):   # vão em arco, base em y+h
    s.p([(x,y+h)]+[(x+w/2-w/2*math.cos(math.pi*i/20),y+w/2-w/2*math.sin(math.pi*i/20)) for i in range(21)]+[(x+w,y+h)],c,b,lw)
  def ogiva(s,x,y,w,h,c=PT,lw=1.8):s.p([(x,y+h),(x,y+h*.42),(x+w*.12,y+h*.2),(x+w/2,y),(x+w*.88,y+h*.2),(x+w,y+h*.42),(x+w,y+h)],c,1.6,lw)
  def bulbo(s,cx,b,w,h,c,lw=2.4):          # cúpula em bulbo, base em y=b
    P=[(.36,0),(.44,.1),(.5,.24),(.49,.4),(.4,.56),(.26,.7),(.12,.82),(.04,.92),(0,1)];s.p([(cx-w*a,b-h*q) for a,q in P]+[(cx+w*a,b-h*q) for a,q in P[::-1]],c,4,lw)
  def chao(s,m=3):s.r(m,s.H-15,s.W-2*m,13,BG)
def salva(o,n,W,H,D):
  q=np.asarray(o.im).astype(np.float32);a=q[...,3:]/255;p=np.dstack([q[...,:3]*a,q[...,3:]])
  for s,k in(('',1),('@2',2)):
    r=cv2.resize(p,(W*k,H*k),interpolation=cv2.INTER_AREA);al=np.maximum(r[...,3:]/255,1e-3);im=np.dstack([np.clip(r[...,:3]/al,0,255),r[...,3:]]).astype('uint8')
    if k==2:b=cv2.GaussianBlur(im[...,:3],(0,0),1);im=np.dstack([cv2.addWeighted(im[...,:3],1.35,b,-.35,0),im[...,3]])
    Image.fromarray(im).save(f'{D}/{n}{s}.webp',quality=86 if k==2 else 88,method=4)
    if k==1:
      l=im[...,:3]@np.array([.299,.587,.114]);g=np.dstack([np.clip(l*x+c,0,255) for x,c in((.9,42.7),(.72,33.2),(.53,26))]+[im[...,3]]).astype('uint8');Image.fromarray(g).save(f'{D}/{n}-grav.webp',quality=88,method=4)
      Image.fromarray(np.zeros((H,W,4),'uint8')).save(f'{D}/{n}-risco.webp')
def grava(n,W,H,f,pasta=None):
  """desenha e grava ID.webp, ID@2.webp, ID-grav.webp e um ID-risco.webp vazio, que gerar_esbocos.py completa"""
  pasta=pasta or AQUI/'saida';os.makedirs(pasta,exist_ok=True);o=O(W,H);f(o);salva(o,n,W,H,pasta);return o
def folha(L,arq,larg=2100,alt=362):
  I=Image.new('RGB',(larg,alt*8),(28,40,52));x=y=0
  for n,W,H in L:
    m=Image.open(AQUI/f'saida/{n}.webp')
    if x+W>larg-10:x=0;y+=alt
    I.paste(m,(x,y+alt-6-H),m);x+=W+12
  I.crop((0,0,larg,y+alt)).save(arq)
