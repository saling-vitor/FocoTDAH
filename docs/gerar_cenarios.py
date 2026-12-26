"""Cenários atrás das obras: cidade, parque, campo, patrimônio e água, cada um nos cinco tons das faixas.
Uso: python docs/gerar_cenarios.py   (requer numpy, opencv-python e Pillow). As silhuetas saem das próprias obras do Civitas."""
import cv2,numpy as np
from pathlib import Path
from PIL import Image
R=str(Path(__file__).resolve().parents[1])+'/';W,H=1584,260;yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
CE={5:('3d190a','834221'),15:('1e280e','4b5d29'),25:('0d303b','235e6a'),50:('251340','553484'),90:('331b0c','7c4a1a')}
LUZ={5:'c97a45',15:'8fa857',25:'5fa5ae',50:'9271cc',90:'c98a41'}
hx=lambda s:np.array([int(s[i:i+2],16) for i in(4,2,0)],np.float32)
def obra(n,t,alt,k):
 o=cv2.imread(f'{R}assets/animum/civ/{n}.webp',-1);z=alt/o.shape[0];o=cv2.resize(o,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC)
 g=cv2.cvtColor(o[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)[...,None]/255;e=hx(CE[t][0])*.55;l=hx(LUZ[t])
 g=np.clip((g-.08)*1.15,0,1);return np.dstack([(e*(1-g)+l*g)*k,o[...,3].astype(np.float32)/255])
def cola(b,o,x,ch,op=1):
 h,w=o.shape[:2];y=ch-h;s=max(0,-y);xs=np.arange(x,x+w)%W;a=o[s:,:,3:]*op;r=b[y+s:ch][:,xs];b[y+s:ch,xs]=r*(1-a)+o[s:,:,:3]*a
def fila(b,t,L,ch,alt,k,rnd,op=1,ap=.93,var=(.75,1.1),larg=W):
 x=0;n=0
 P=[]
 while x<larg:
  o=obra(L[n%len(L)],t,alt*float(rnd.uniform(*var)),k);P.append((x,o));x+=int(o.shape[1]*ap);n+=1
 f=larg/x
 for x,o in P:cola(b,o,int(x*f),ch,op)
def chao(b,t,cor=1,agua=False,y0=192,rnd=None):
 # estrada clara com leve curva, igual à das ruas, e o terreno riscado embaixo
 c=y0+4-5*np.cos(xx/W*2*np.pi);m=np.clip(yy-c,0,1)[...,None];e=hx(CE[t][1]);l=hx(LUZ[t])
 base=(e*.62+l*.22)*(1.02-.28*np.clip((yy-c)/70,0,1))[...,None]
 if agua:
  w=np.zeros((H,W),np.float32)
  for j,y in enumerate(range(y0-6,H+30,15)):
   for x in range(-44,W+44,44):cv2.ellipse(w,(x+(j%2)*22,y+18),(22,13),0,180,360,1,2,cv2.LINE_AA)
  base=base*(1-w[...,None]*.42)+l*.0;br=np.roll(w,2,0)*(1-w);base=base+(l-base)*(br[...,None]*.45)
 else:
  h=((xx*.9+yy*1.6+5*np.sin(xx/31))%13<2.2).astype(np.float32);h=cv2.GaussianBlur(h,(0,0),.7)*np.clip((yy-c-8)/14,0,1);base=base*(1-.34*h[...,None])
 b[:]=b*(1-m)+base*m
 s=np.exp(-((yy-c)/2.1)**2)[...,None];sb=np.exp(-((yy-c-4)/2.2)**2)[...,None]*.8;b[:]=b*(1-sb)+hx(CE[t][0])*.4*sb;b[:]=b*(1-s)+hx('e6c98c')*s
def fundo(t):
 a,z=hx(CE[t][0]),hx(CE[t][1]);k=.5+.5*np.clip(yy/200,0,1);b=a*(1-k[...,None])+z*k[...,None];return b
def nevoa(b,t,y,f):
 s=(np.exp(-((yy-y)/26)**2)*f)[...,None];b[:]=b*(1-s)+(hx(CE[t][1])*.8+hx(LUZ[t])*.2)*s
def morro(b,t,am,y,fr,fa,k,ris=True):
 l=y-sum(am*q*np.sin(xx[0]/W*2*np.pi*n+p) for n,p,q in zip(fr,fa,(.6,.3,.2)));m=np.clip(yy-l,0,1);c=(hx(CE[t][1])*.55+hx(LUZ[t])*.45)*k
 lin=((yy-l)%17<2).astype(np.float32)*.28 if ris else 0*yy;cc=c*(1-lin[...,None]);b[:]=b*(1-m[...,None])+cc*m[...,None];o=np.exp(-((yy-l)/1.6)**2)[...,None];b[:]=b*(1-o)+hx(CE[t][0])*.5*o
PR='50-predio-de-escritorios 25-edificio-misto 50-edificio-de-esquina 50-hotel 25-cafe 50-torre-residencial 25-livraria 50-edificio-de-tijolos 25-hotel-pequeno 50-torre-escalonada 15-sobrado 50-edificio-art-deco 25-padaria 50-edificio-sustentavel 25-loja-de-esquina 50-centro-cultural'.split()
AR='05-bosque-de-pinheiros 05-jardim-urbano 05-alameda 05-coreto 05-canteiro-com-palmeiras 05-bosque-de-pinheiros 05-parque-infantil 05-portal-de-parque 05-jardim-urbano 05-gazebo'.split()
HS='90-aqueduto 90-partenon 25-torre-de-pisa 90-ponte-em-arcos 90-catedral-romanica 90-arco-monumental 25-arcos-da-lapa 90-castelo 90-mosteiro'.split()
def cena(n,t):
 rnd=np.random.default_rng(t*3+len(n));b=fundo(t);r=lambda L,q:L[q%len(L):]+L[:q%len(L)]
 if n=='cidade':fila(b,t,r(PR,t//5)[::-1],192,176,.46,rnd,.8,.8);nevoa(b,t,180,.5);fila(b,t,r(PR,t//7),194,120,.7,rnd,1,.96)
 if n=='parque':fila(b,t,['05-bosque-de-pinheiros'],190,140,.42,rnd,.7,.6,(.7,1.15));nevoa(b,t,180,.5);fila(b,t,r(AR,t//5),195,104,.78,rnd,1,.97,(.85,1.1))
 if n=='campo':
  morro(b,t,46,120,(2,3,5),(t,1,2),.42);nevoa(b,t,150,.35);morro(b,t,30,160,(3,4,7),(1,t,0),.56)
  for x,o,a in((180,'05-bosque-de-pinheiros',74),(470,'15-casa-de-campo',56),(560,'05-bosque-de-pinheiros',60),(860,'05-moinho-de-vento',96),(1080,'05-bosque-de-pinheiros',80),(1330,'15-sede-de-fazenda',52),(1450,'05-bosque-de-pinheiros',64)):cola(b,obra(o,t,a,.74),x,196)
 if n=='patrimonio':
  fila(b,t,['90-aqueduto'],188,118,.42,rnd,.8,.985,(1,1));nevoa(b,t,178,.45);fila(b,t,r(HS[1:],t//5),195,112,.72,rnd,1,1.25,(.85,1.1))
 if n=='agua':
  morro(b,t,20,158,(2,5,3),(t,0,1),.42,False);nevoa(b,t,165,.4)
  for x,o,a,k in((60,'90-farol-monumental',132,.62),(330,'90-ponte-estaiada',126,.6),(760,'05-cais-com-barco',62,.8),(1010,'90-ponte-em-arcos',74,.6),(1370,'15-casa-de-pescador',64,.7)):cola(b,obra(o,t,a,k),x,194)
 chao(b,t,agua=n=='agua');tx=np.random.default_rng(1).normal(0,1,(H,W)).astype(np.float32);b+=cv2.GaussianBlur(tx,(0,0),1.2)[...,None]*3.4;return b
if __name__=='__main__':
 for n in('cidade','parque','campo','patrimonio','agua'):
  for t in(5,15,25,50,90):Image.fromarray(np.clip(cena(n,t),0,255).astype(np.uint8)[...,::-1]).save(f'{R}assets/animum/obra/chao-{n}-{t}.webp',quality=80,method=6)
