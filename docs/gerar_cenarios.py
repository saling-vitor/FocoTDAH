"""Cenários atrás das obras: serra, cidade, parque, campo, patrimônio e água, cada um nos cinco tons das faixas, com 3840 px de largura.
Uso: python docs/gerar_cenarios.py   (requer numpy, opencv-python e Pillow). As silhuetas saem das próprias obras do Civitas."""
import cv2,numpy as np
from pathlib import Path
from PIL import Image
R=str(Path(__file__).resolve().parents[1])+'/';# as medidas do desenho ficam em 1584x260; K leva para o tamanho final
K=3840/1584;W,H=3840,630;LG=1584;yy,xx=np.mgrid[0:H,0:W].astype(np.float32)/K;Bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s*K)
CE={5:('3d190a','834221'),15:('1e280e','4b5d29'),25:('0d303b','235e6a'),50:('251340','553484'),90:('331b0c','7c4a1a')}
LUZ={5:'c97a45',15:'8fa857',25:'5fa5ae',50:'9271cc',90:'c98a41'}
hx=lambda s:np.array([int(s[i:i+2],16) for i in(4,2,0)],np.float32)
def obra(n,t,alt,k):
 o=cv2.imread(f'{R}assets/animum/civ/{n}@2.webp',-1);z=alt*K/o.shape[0];o=cv2.resize(o,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC)
 g=cv2.cvtColor(o[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)[...,None]/255;e=hx(CE[t][0])*.55;l=hx(LUZ[t])
 g=np.clip((g-.08)*1.15,0,1);return np.dstack([(e*(1-g)+l*g)*k,o[...,3].astype(np.float32)/255])
def cola(b,o,x,ch,op=1):
 x,ch=int(x*K),int(ch*K);h,w=o.shape[:2];y=ch-h;s=max(0,-y);xs=np.arange(x,x+w)%W;a=o[s:,:,3:]*op;r=b[y+s:ch][:,xs];b[y+s:ch,xs]=r*(1-a)+o[s:,:,:3]*a
def fila(b,t,L,ch,alt,k,rnd,op=1,ap=.93,var=(.75,1.1),larg=LG):
 x=0;n=0
 P=[]
 while x<larg:
  o=obra(L[n%len(L)],t,alt*float(rnd.uniform(*var)),k);P.append((x,o));x+=o.shape[1]/K*ap;n+=1
 f=larg/x
 for x,o in P:cola(b,o,x*f,ch,op)
def chao(b,t,cor=1,agua=False,y0=192,rnd=None):
 # estrada clara com leve curva, igual à das ruas, e o terreno riscado embaixo
 c=y0+4-5*np.cos(xx/LG*2*np.pi);m=np.clip(yy-c,0,1)[...,None];e=hx(CE[t][1]);l=hx(LUZ[t])
 base=(e*.62+l*.22)*(1.02-.28*np.clip((yy-c)/70,0,1))[...,None]
 if agua:
  w=np.zeros((H,W),np.float32)
  for j,y in enumerate(range(y0-6,290,15)):
   for x in range(-44,LG+44,44):cv2.ellipse(w,(int((x+(j%2)*22)*K),int((y+18)*K)),(int(22*K),int(13*K)),0,180,360,1,4,cv2.LINE_AA)
  base=base*(1-w[...,None]*.42)+l*.0;br=np.roll(w,4,0)*(1-w);base=base+(l-base)*(br[...,None]*.45)
 else:
  h=((xx*.9+yy*1.6+5*np.sin(xx/31))%13<2.2).astype(np.float32);h=Bl(h,.45)*np.clip((yy-c-8)/14,0,1);base=base*(1-.34*h[...,None])
 b[:]=b*(1-m)+base*m
 s=np.clip((2.0-np.abs(yy-c))*K,0,1)[...,None];sb=np.exp(-((yy-c-4)/2.2)**2)[...,None]*.8;b[:]=b*(1-sb)+hx(CE[t][0])*.4*sb;b[:]=b*(1-s)+hx('e6c98c')*s
def fundo(t):
 a,z=hx(CE[t][0]),hx(CE[t][1]);k=.5+.5*np.clip(yy/200,0,1);b=a*(1-k[...,None])+z*k[...,None];return b
def nevoa(b,t,y,f):
 s=(np.exp(-((yy-y)/26)**2)*f)[...,None];b[:]=b*(1-s)+(hx(CE[t][1])*.8+hx(LUZ[t])*.2)*s
def morro(b,t,am,y,fr,fa,k,ris=True):
 l=y-sum(am*q*np.sin(xx[0]/LG*2*np.pi*n+p) for n,p,q in zip(fr,fa,(.6,.3,.2)));m=np.clip(yy-l,0,1);c=(hx(CE[t][1])*.55+hx(LUZ[t])*.45)*k
 lin=((yy-l)%17<2).astype(np.float32)*.28 if ris else 0*yy;cc=c*(1-lin[...,None]);b[:]=b*(1-m[...,None])+cc*m[...,None];o=np.exp(-((yy-l)/1.6)**2)[...,None];b[:]=b*(1-o)+hx(CE[t][0])*.5*o
def serra(b,t,rnd):
 # duas fileiras de montanhas: face clara com grão, face de sombra riscada e contorno escuro
 g=cv2.GaussianBlur(np.random.default_rng(9).normal(0,1,(H,W)).astype(np.float32),(0,0),2.2);g/=g.std();e,l=hx(CE[t][0]),hx(LUZ[t]);ris=(((xx*1.1+yy*1.5)%8)<2.1).astype(np.float32);ris=Bl(ris,.35)
 def m(x,y0,larg,alt,k):
  j=lambda a:rnd.uniform(-a,a);P=[(x-larg*.62,y0),(x-larg*.3+j(6),y0-alt*.52),(x-larg*.14,y0-alt*.74+j(4)),(x,y0-alt),(x+larg*.13,y0-alt*.8),(x+larg*.33+j(6),y0-alt*.47),(x+larg*.62,y0)]
  S=[(x,y0-alt),(x-larg*.03,y0-alt*.72),(x+larg*.07,y0-alt*.55),(x-larg*.08,y0-alt*.36),(x+larg*.05,y0-alt*.2),(x-larg*.02,y0),(x+larg*.62,y0),(x+larg*.33,y0-alt*.47),(x+larg*.13,y0-alt*.8)]
  for d in(-LG,0,LG):
   if x+d<-larg or x+d>LG+larg:continue
   f=lambda Q:[np.array([[int((a+d)*K*16),int(c*K*16)] for a,c in Q],np.int32)];M=np.zeros((H,W),np.uint8);cv2.fillPoly(M,f(P),255,cv2.LINE_AA,4);N=np.zeros((H,W),np.uint8);cv2.fillPoly(N,f(S),255,cv2.LINE_AA,4);O=np.zeros((H,W),np.uint8);cv2.polylines(O,f(P),False,255,int(2.2*K),cv2.LINE_AA,4);cv2.polylines(O,f(S[:6]),False,255,int(1.3*K),cv2.LINE_AA,4)
   M,N,O=[(q/255.)[...,None].astype(np.float32) for q in(M,N,O)];cl=(l*.86*k+e*.2)*(1+g[...,None]*.04);so=cl*.5*(1-.42*ris[...,None]);c=cl*(1-N)+so*N;b[:]=b*(1-M)+c*M;b[:]=b*(1-O)+e*.42*O
 for i in range(11):m(i*144+rnd.uniform(-20,20),196,rnd.uniform(150,200),rnd.uniform(92,128),.5)
 nevoa(b,t,186,.4)
 for i in range(9):m(i*176+70+rnd.uniform(-26,26),197,rnd.uniform(130,190),rnd.uniform(58,112),.86)
PR='50-predio-de-escritorios 25-edificio-misto 50-edificio-de-esquina 50-hotel 25-cafe 50-torre-residencial 25-livraria 50-edificio-de-tijolos 25-hotel-pequeno 50-torre-escalonada 15-sobrado 50-edificio-art-deco 25-padaria 50-edificio-sustentavel 25-loja-de-esquina 50-centro-cultural'.split()
AR='05-bosque-de-pinheiros 05-jardim-urbano 05-alameda 05-coreto 05-canteiro-com-palmeiras 05-bosque-de-pinheiros 05-parque-infantil 05-portal-de-parque 05-jardim-urbano 05-gazebo'.split()
HS='90-aqueduto 90-partenon 25-torre-de-pisa 90-ponte-em-arcos 90-catedral-romanica 90-arco-monumental 25-arcos-da-lapa 90-castelo 90-mosteiro'.split()
import json,re
HU=json.loads(re.search(r'HU18=(\{.*?\})',open(R+'assets/animum/paginas.js').read())[1])                # altura de cada obra, em metros
TR='50-predio-de-escritorios 50-hotel 50-torre-residencial 50-edificio-de-tijolos 50-torre-escalonada 50-edificio-art-deco 50-edificio-sustentavel 50-torre-corporativa-escalonada 50-edificio-circular 50-torre-comercial 50-complexo-misto'.split()
LJ_='25-edificio-misto 25-livraria 15-sobrado 50-edificio-de-esquina 25-padaria 25-hotel-pequeno 25-loja-de-esquina 25-farmacia 25-papelaria 25-cinema-de-bairro 25-barbearia 25-relojoaria'.split()
def filam(b,t,L,ch,m,lim,k,rnd,op=1,ap=.95):                                                              # fila na régua humana: m pixels por metro
 x=0;n=0;P=[]
 while x<LG:
  q=L[n%len(L)];o=obra(q,t,float(np.clip(HU.get(q,12)*m,*lim)*rnd.uniform(.95,1.05)),k);P.append((x,o));x+=o.shape[1]/K*ap;n+=1
 f=LG/x
 for x,o in P:cola(b,o,x*f,ch,op)
def cena(n,t):
 rnd=np.random.default_rng(t*3+len(n));b=fundo(t);r=lambda L,q:L[q%len(L):]+L[:q%len(L)]
 if n=='cidade':filam(b,t,r(TR,t//5),192,5,(96,172),.46,rnd,.8,.86);nevoa(b,t,180,.5);filam(b,t,r(LJ_,t//7),194,7.6,(62,112),.7,rnd)
 if n=='parque':fila(b,t,['05-bosque-de-pinheiros'],190,140,.42,rnd,.7,.6,(.7,1.15));nevoa(b,t,180,.5);fila(b,t,r(AR,t//5),195,104,.78,rnd,1,.97,(.85,1.1))
 if n=='campo':
  morro(b,t,46,120,(2,3,5),(t,1,2),.42);nevoa(b,t,150,.35);morro(b,t,30,160,(3,4,7),(1,t,0),.56)
  for x,o,a in((180,'05-bosque-de-pinheiros',74),(470,'15-casa-de-campo',56),(560,'05-bosque-de-pinheiros',60),(860,'05-moinho-de-vento',96),(1080,'05-bosque-de-pinheiros',80),(1330,'15-sede-de-fazenda',52),(1450,'05-bosque-de-pinheiros',64)):cola(b,obra(o,t,a,.74),x,196)
 if n=='patrimonio':
  fila(b,t,['90-aqueduto'],188,118,.42,rnd,.8,.985,(1,1));nevoa(b,t,178,.45);fila(b,t,r(HS[1:],t//5),195,112,.72,rnd,1,1.25,(.85,1.1))
 if n=='agua':
  morro(b,t,20,158,(2,5,3),(t,0,1),.42,False);nevoa(b,t,165,.4)
  for x,o,a,k in((60,'90-farol-monumental',132,.62),(330,'90-ponte-estaiada',126,.6),(760,'05-cais-com-barco',62,.8),(1010,'90-ponte-em-arcos',74,.6),(1370,'15-casa-de-pescador',64,.7)):cola(b,obra(o,t,a,k),x,194)
 if n=='serra':serra(b,t,rnd)
 chao(b,t,agua=n=='agua');tx=np.random.default_rng(1).normal(0,1,(H,W)).astype(np.float32);b+=cv2.GaussianBlur(tx,(0,0),1.6)[...,None]*4.6;return b
if __name__=='__main__':
 for n in('serra','cidade','parque','campo','patrimonio','agua'):
  for t in(5,15,25,50,90):Image.fromarray(np.clip(cena(n,t),0,255).astype(np.uint8)[...,::-1]).save(f'{R}assets/animum/obra/chao-{n}-{t}.webp',quality=82,method=5)
