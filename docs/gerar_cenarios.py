"""Cenários atrás das obras: serra, cidade, parque, campo, patrimônio e água, cada um nos cinco tons das faixas, com 3840 px de largura.
Refeitos na V15.8: uma fila só, tudo apoiado no chão e na mesma régua humana (5 pixels por metro no desenho de 1584x260). Cada paisagem tem os planos que pede (PL): os que vão para o fundo, em cinza e sem céu (assets/animum/cena/planos-NOME.webp, empilhados do mais longe ao mais perto), e a faixa de perto, com o chão. O app dá a cada plano a sua cor, o seu foco, a sua névoa e o seu andar.
Uso: python docs/gerar_cenarios.py [nomes]   (requer numpy, opencv-python e Pillow). As silhuetas saem das obras do Civitas e do kit das obras."""
import cv2,json,re,sys,math,numpy as np
from pathlib import Path
from PIL import Image
R=str(Path(__file__).resolve().parents[1])+'/';sys.path.insert(0,R+'docs/motores')
import kit2
from kit2 import arv,palm,arb,poste,O,S,VE,VD2,MD
K=3840/1584;W,H=3840,630;LG=1584;Y0=192;yy,xx=np.mgrid[0:H,0:W].astype(np.float32)/K;Bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s*K)
CE={5:('3d190a','834221'),15:('1e280e','4b5d29'),25:('0d303b','235e6a'),50:('251340','553484'),90:('331b0c','7c4a1a'),0:('1c1c26','62626e')}
LUZ={5:'c97a45',15:'8fa857',25:'5fa5ae',50:'9271cc',90:'c98a41',0:'d6d6de'}
HU=json.loads(re.search(r'HU18=(\{.*?\})',open(R+'assets/animum/paginas.js').read())[1])                # altura de cada obra, em metros
PM=5
hx=lambda s:np.array([int(s[i:i+2],16) for i in(4,2,0)],np.float32)
def tom(o,t,k):                                                          # o desenho vira a silhueta pintada do tom da faixa
 g=cv2.cvtColor(o[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)[...,None]/255;e=hx(CE[t][0])*.62;l=hx(LUZ[t]);g=np.clip((g-.06)*1.05,0,1)
 return np.dstack([(e*(1-g)+l*g)*k,o[...,3].astype(np.float32)/255])
_c={}
def obra(n,t,k,m=PM):
 if n not in _c:_c[n]=cv2.imread(f'{R}assets/animum/civ/{n}@2.webp',-1)
 o=_c[n];a=np.where(o[...,3].any(1))[0];o=o[a[0]:a[-1]+1];z=HU.get(n,10)*m*K/o.shape[0];return tom(cv2.resize(o,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC),t,k)
def peca(n,w,h,f):                                                       # peça miúda desenhada no kit
 if n not in _c:
  o=O(w,h);f(o,h-3,w/2);a=np.array(o.im);y=np.where(a[...,3].any(1))[0];x=np.where(a[...,3].any(0))[0];_c[n]=(a[y[0]:y[-1]+1,x[0]:x[-1]+1][...,[2,1,0,3]],(y[-1]-y[0]+1)/S)
 return _c[n]
P_={'arv':(70,100,lambda o,b,C:arv(o,C,b,1.7)),'arv2':(80,110,lambda o,b,C:arv(o,C,b,1.9,(96,150,90),(120,170,100))),'pin':(50,100,lambda o,b,C:o.pin(C,b,90,40)),'cip':(30,100,lambda o,b,C:o.cip(C,b,92,15)),'palm':(90,120,lambda o,b,C:palm(o,C,b,96,1.3)),'arb':(60,40,lambda o,b,C:arb(o,C,b,1.4)),'poste':(24,80,lambda o,b,C:poste(o,C,b,66)),'cerca':(120,24,lambda o,b,C:o.cer(4,116,b,16)),'feno':(50,40,lambda o,b,C:[o.e(q,b-9,9,9,(230,196,120),2,1.6) or o.e(q,b-9,4,4,(200,160,90),1,1) for q in(C-10,C+10)])}
def pc(n,t,m,k):o,h=peca(n,*P_[n]);z=m*PM*K/o.shape[0];return tom(cv2.resize(o,None,fx=z,fy=z,interpolation=cv2.INTER_AREA),t,k)
def cola(b,o,x,ch):
 x,ch=int(x*K),int(ch*K);h,w=o.shape[:2];y=ch-h;s=max(0,-y);xs=np.arange(x,x+w)%W;a=o[s:,:,3:];r=b[y+s:ch][:,xs];b[y+s:ch,xs]=r*(1-a)+o[s:,:,:3]*a
def lin(x,L):                                                            # altura do chão: reto, para nada ficar solto
 return Y0+3
def fila(b,t,L,k,rnd,vao=(4,12),verde=('arv','arv2'),larg=LG,m=PM,luz=1):               # prédios lado a lado, com arvoredo nos vãos
 P=[];x=0;n=0
 while x<larg-30:
  o=obra(L[n%len(L)],t,k*float(rnd.uniform(.94,1.04)),m);w=o.shape[1]/K
  if x+w>larg+20:break
  P.append([x,o,w]);x+=w+float(rnd.uniform(*vao));n+=1
 so=max(0,larg-x)/len(P);d=0
 for p in P:p[0]+=d;d+=so
 for i,(x,o,w) in enumerate(P):                                            # primeiro as árvores, atrás e entre as obras
  for q in(-1,1):
   if rnd.random()<.8:v=pc(verde[int(rnd.integers(len(verde)))],t,float(rnd.uniform(6,8.6))*m/PM,k*.8);cola(b,v,x+w+so/2+q*float(rnd.uniform(3,13))-v.shape[1]/K/2,Y0+1)
 for x,o,w in P:cola(b,o,x,Y0+3)
 for x,o,w in P:
  if luz and rnd.random()<.6:v=pc('poste',t,4.6,k*.9);cola(b,v,x+w+so/2,Y0+4)
def sob(l,x,d=3):return min(Y0+2,float(l[int(x*K)%W])+d)                       # o pé de quem está na encosta: na superfície do morro, nunca no ar
def bosque(b,t,k,rnd,n,m,L,y=Y0+2,desce=26):                                  # cortina de árvores; com a superfície de um morro no lugar da altura, cada uma nasce na encosta
 for i in range(n):v=pc(L[int(rnd.integers(len(L)))],t,float(rnd.uniform(*m)),k*float(rnd.uniform(.9,1.06)));x=(i+float(rnd.uniform(.1,.9)))*LG/n;cola(b,v,x-v.shape[1]/K/2,y if np.isscalar(y) else sob(y,x,float(rnd.uniform(3,desce))))
def nevoa(b,t,y,f,s=26):q=(np.exp(-((yy-y)/s)**2)*f)[...,None];b[:]=b*(1-q)+(hx(CE[t][1])*.8+hx(LUZ[t])*.2)*q
def morro(b,t,am,y,F,k):                                                  # colina lisa, com luz no alto
 l=y-sum(am*q*np.sin(xx[0]/LG*2*np.pi*n+p) for n,p,q in F);m=np.clip((yy-l)*K,0,1)[...,None];c=(hx(CE[t][1])*.5+hx(LUZ[t])*.5)*k*(1.12-.5*np.clip((yy-l)/90,0,1))[...,None];b[:]=b*(1-m)+c*m;o=(np.exp(-((yy-l-.8)/1.1)**2)*.55)[...,None];b[:]=b*(1-o)+hx(LUZ[t])*k*1.15*o;return l
def serra(b,t,rnd,n,larg,alt,k,neve=1,des=0):                               # uma serra: um plano só, cada pico com face de luz, face de sombra e neve
 e,l=hx(CE[t][0]),hx(LUZ[t]);g=cv2.GaussianBlur(np.random.default_rng(9).normal(0,1,(H,W)).astype(np.float32),(0,0),2.2);g/=g.std();y0=Y0+4
 for i in range(n):
  x=i*LG/n+des+rnd.uniform(-.14,.14)*LG/n;L=rnd.uniform(*larg);A=rnd.uniform(*alt);j=lambda a:rnd.uniform(-a,a)
  P=[(x-L*.62,y0),(x-L*.42+j(5),y0-A*.3),(x-L*.3+j(6),y0-A*.52),(x-L*.14,y0-A*.74+j(4)),(x-L*.05,y0-A*.93),(x,y0-A),(x+L*.06,y0-A*.9),(x+L*.13,y0-A*.8),(x+L*.24+j(4),y0-A*.62),(x+L*.33+j(6),y0-A*.47),(x+L*.48+j(5),y0-A*.22),(x+L*.62,y0)]
  T=[(x,y0-A),(x-L*.03,y0-A*.72),(x+L*.07,y0-A*.55),(x-L*.08,y0-A*.36),(x+L*.05,y0-A*.2),(x-L*.02,y0)]+P[:5:-1];N_=[(x,y0-A),(x-L*.05,y0-A*.93),(x-L*.14,y0-A*.74),(x-L*.09,y0-A*.7),(x-L*.05,y0-A*.77),(x,y0-A*.67),(x+L*.05,y0-A*.78),(x+L*.09,y0-A*.71),(x+L*.13,y0-A*.8),(x+L*.06,y0-A*.9)]
  for d in(-LG,0,LG):
   if x+d<-L or x+d>LG+L:continue
   f=lambda Q:[np.array([[int((a+d)*K*16),int(c*K*16)] for a,c in Q],np.int32)];Z=[]
   for Q in(P,T,N_):M=np.zeros((H,W),np.uint8);cv2.fillPoly(M,f(Q),255,cv2.LINE_AA,4);Z.append(M/255.)
   O_=np.zeros((H,W),np.uint8);cv2.polylines(O_,f(P),False,255,int(1.4*K),cv2.LINE_AA,4);M,N,V=[z[...,None].astype(np.float32) for z in Z];cl=(l*.78*k+e*.2)*(1+g[...,None]*.03);c=cl*(1-N)+cl*.6*N
   if neve:c=c*(1-V*.62)+(l*.6+110)*V*.62*k
   b[:]=b*(1-M)+c*M;q=(O_/255.)[...,None]*.6;b[:]=b*(1-q)+e*.5*q
def piso(b,t,n,rnd):                                                     # chão de cada lugar, reto e com perspectiva: as fileiras crescem para perto
 e,m,l=hx(CE[t][0]),hx(CE[t][1]),hx(LUZ[t]);y=yy-(Y0+3);f=(y>=0).astype(np.float32)[...,None];c=(m*.72+l*.2)*(1.02-.34*np.clip(y/66,0,1))[...,None]
 if n in('cidade','patrimonio'):
  j=0;a=0;h=2.6
  while a<72:                                                              # placas largas e rasas: chão, não parede
   L=LG/round(LG/(h*7.5));q=np.exp(-((y-a)/(.3+h*.03))**2)*.13;c=c*(1-q[...,None])+e*.6*q[...,None];r=((y>a)&(y<a+h)).astype(np.float32);sk=(y-a)/h
   for i in range(-1,2):                                                    # juntas inclinadas, abrindo para os lados como quem olha do meio de cada trecho
    u=((xx+(j%3)*L/3)%L);v=np.exp(-((u-L/2)/.55)**2)*r*.045;c=c*(1-v[...,None])+e*.6*v[...,None]
   al=((np.floor((xx+(j%3)*L/3+L/2)/L)*7+j*3)%5<1.5)*r*.03;c=c*(1+al[...,None]);a+=h;h*=1.3;j+=1
 elif n=='agua':
  for i in range(300):
   d=float(rnd.uniform(0,1))**1.5;yc=5+d*60;lw=6+d*26;xc=float(rnd.uniform(0,LG));u=np.abs((xx-xc+LG/2)%LG-LG/2);v=np.exp(-((y-yc)/(.5+d*.7))**2)*np.clip(1-u/lw,0,1)*.5
   Y_=slice(max(0,int((Y0+yc-6)*K)),int((Y0+yc+12)*K));c[Y_]=c[Y_]*(1-v[Y_][...,None])+l*1.1*v[Y_][...,None]
 else:
  G=cv2.GaussianBlur(np.random.default_rng(4).normal(0,1,(H,W)).astype(np.float32),(0,0),9);G/=G.std();c=c*(1+G[...,None]*.035)
  M=np.zeros((H,W),np.uint8)
  for i in range(520):
   d=float(rnd.uniform(0,1));yc=(Y0+6+d*58)*K;xc=float(rnd.uniform(0,W));h=(2+d*5)*K
   for q in(-.5,0,.5):cv2.line(M,(int(xc),int(yc)),(int(xc+q*h),int(yc-h)),255,max(1,int((.5+d*.6)*K)),cv2.LINE_AA)
  M=(M/255.)[...,None];c=c*(1-M*.34)+(l*.9)*M*.34
 b[:]=b*(1-f)+c*f;s=(np.exp(-((y-1.2)/1.3)**2)*.6)[...,None];b[:]=b*(1-s)+(l*.7+60)*s;s=(np.exp(-((y-4.4)/2)**2)*.4*(y>1.6))[...,None];b[:]=b*(1-s)+e*.4*s
LISO=BASE=None
def fundo(t):
 if LISO is not None:return np.full((H,W,3),LISO,np.float32)
 a,z=hx(CE[t][0]),hx(CE[t][1]);k=.5+.5*np.clip(yy/200,0,1);return a*(1-k[...,None])+z*k[...,None]
CID='50-predio-de-escritorios 15-sobrado 50-torre-residencial 25-livraria 50-hotel 25-edificio-misto 50-torre-comercial 25-padaria 50-edificio-art-deco 25-farmacia 50-edificio-de-esquina 25-cinema-de-bairro 50-torre-escalonada 15-casa-geminada 50-edificio-circular 25-hotel-pequeno 50-edificio-de-tijolos 25-papelaria 50-torre-corporativa-escalonada 25-barbearia'.split()
HIS='15-casaroes-do-pelourinho 25-capela 15-casarao-de-azulejos 25-torre-malakoff 15-sobrado 50-paco-da-liberdade 15-casario-de-goias 25-matriz-de-oeiras 15-casa-colonial 25-villa-rotonda 15-casa-de-esquina 90-catedral-romanica 25-nossa-senhora-da-corrente 15-casa-de-azulejos 90-torre-campanario'.split()
TOR='50-torre-comercial 50-torre-residencial 50-torre-contemporanea 50-edificio-art-deco 50-torre-corporativa-escalonada 50-predio-de-escritorios 50-edificio-diagrid 50-torres-gemeas 50-edificio-circular 50-hotel 50-edificio-torcido 50-torre-escalonada'.split()
MED='50-edificio-de-tijolos 50-hotel 25-edificio-misto 50-predio-de-escritorios 25-hotel-pequeno 50-edificio-circular 50-edificio-de-esquina 50-edificio-modernista 50-torre-residencial 50-edificio-colmeia 50-edificio-patio 50-torre-escalonada'.split()
PER='15-sobrado 25-livraria 25-edificio-misto 25-padaria 25-farmacia 50-edificio-de-esquina 25-cinema-de-bairro 15-casa-geminada 25-hotel-pequeno 25-papelaria 25-barbearia 25-correios 15-casa-de-tijolos 25-relojoaria 25-escola'.split()
IGR='90-catedral-romanica 25-torre-malakoff 50-paco-da-liberdade 90-torre-campanario 25-nossa-senhora-da-corrente 90-basilica 25-villa-rotonda 25-matriz-de-oeiras 90-paco-municipal 25-sao-francisco-de-ouro-preto'.split()
CAS='15-casaroes-do-pelourinho 15-casarao-de-azulejos 15-sobrado 15-casario-de-goias 15-casa-colonial 15-casa-de-esquina 15-casa-de-azulejos 15-casa-ecletica 15-casa-geminada'.split()
def solto(b,t,L,k,m=PM,y=Y0+3):
 for x,o in L:cola(b,obra(o,t,k,m),x,y)
PL=dict(cidade=4,serra=5,campo=6,parque=5,patrimonio=5,agua=5)                 # quantos planos cada paisagem pede
def longe(b,t,n,i,rnd):                                                     # os planos do fundo, do mais longe (0) ao mais perto
 M=lambda am,y,F,k:morro(b,t,am,y,F,k)
 if n=='cidade':
  if i==0:fila(b,t,TOR,.7,rnd,(10,34),m=3.4,luz=0)
  if i==1:fila(b,t,TOR[5:]+TOR[:5],.78,rnd,(6,22),m=4,luz=0)
  if i==2:fila(b,t,MED,.84,rnd,(5,16),m=4.3,luz=0)
  if i==3:bosque(b,t,.8,rnd,52,(5,9),['arv','arv2','arv','pin'],Y0+2)
 if n=='serra':
  if i==0:serra(b,t,rnd,5,(450,560),(150,184),.92)
  if i==1:serra(b,t,rnd,7,(320,410),(112,146),.9,1,70)
  if i==2:serra(b,t,rnd,8,(250,330),(80,108),.9,1,10)
  if i==3:l=M(16,150,((2,.4,1),(3,1.7,.6),(5,.6,.3)),.7);bosque(b,t,.66,rnd,76,(4,6.4),['pin'],l,20)
  if i==4:l=M(8,172,((1,2.4,.7),(3,.9,.7)),.84);bosque(b,t,.76,rnd,58,(7,11),['pin'],l,14)
 if n=='campo':
  if i==0:serra(b,t,rnd,8,(250,330),(96,136),.86,0)
  if i==1:serra(b,t,rnd,9,(210,290),(66,92),.84,0,80)
  if i==2:l=M(24,126,((1,.4,1),(2,1.2,.5)),.74);bosque(b,t,.6,rnd,18,(4,6),['arv','pin'],l,30)
  if i==3:l=M(17,148,((1,2.6,.7),(3,.9,.5)),.84);bosque(b,t,.7,rnd,22,(5,8),['arv','pin'],l,16);solto(b,t,((980,'15-casa-de-campo'),),.76,3,sob(l,990,7))
  if i==4:l=M(10,166,((2,1.4,1),(3,.4,.5)),.9);bosque(b,t,.76,rnd,16,(6,9),['arv','arv2'],l,10);solto(b,t,((300,'15-moinho-holandes'),),.82,3.6,sob(l,325,5))
  if i==5:l=M(6,Y0-13,((2,.4,1),(3,1.4,.6)),.96);bosque(b,t,.8,rnd,13,(8,11),['arv','arv2','pin'],l,8)
 if n=='parque':
  if i==0:M(30,96,((1,.4,1),(2,2.1,.5)),.64)
  if i==1:l=M(22,122,((1,2.4,1),(3,1,.4)),.7);bosque(b,t,.6,rnd,46,(5,8),['pin','arv','arv'],l,26)
  if i==2:l=M(12,150,((2,.9,1),(3,2,.5)),.78);bosque(b,t,.68,rnd,54,(7,10),['arv','arv2','pin'],l,14)
  if i==3:l=M(7,172,((1,1.4,1),(3,.2,.5)),.86);bosque(b,t,.76,rnd,38,(9,12),['arv','arv2','arv2','pin'],l,8)
  if i==4:bosque(b,t,.84,rnd,22,(10,13),['arv','arv2'])
 if n=='patrimonio':
  if i==0:l=M(34,104,((1,.6,1),(2,1.6,.5)),.66);solto(b,t,((330,'90-castelo'),),.7,2.6,sob(l,362,9));bosque(b,t,.56,rnd,34,(4,7),['cip','arv'],l,40)
  if i==1:l=M(18,140,((1,2.2,1),(3,.6,.5)),.74);bosque(b,t,.64,rnd,40,(5,8),['cip','arv'],l,20)
  if i==2:fila(b,t,IGR,.76,rnd,(14,46),('cip','arv'),m=3.6,luz=0)
  if i==3:fila(b,t,CAS,.82,rnd,(4,14),('cip','arv','palm'),m=4.2,luz=0)
  if i==4:bosque(b,t,.8,rnd,34,(5,9),['cip','arv','palm','arv2'])
 if n=='agua':
  if i==0:serra(b,t,rnd,5,(360,480),(96,142),.8,0,60)
  if i==1:serra(b,t,rnd,6,(300,400),(58,88),.8,0,170)
  if i==2:l=M(20,140,((1,.9,1),(3,2.2,.4)),.76);bosque(b,t,.6,rnd,34,(4,6),['arv','palm'],l,30)
  if i==3:l=M(9,168,((2,.6,1),(3,2.2,.5)),.86);bosque(b,t,.72,rnd,40,(5,8),['arv','palm','arv2'],l,12)
  if i==4:solto(b,t,((60,'15-casa-de-pescador'),(170,'15-casa-acoriana'),(250,'25-capela'),(320,'15-casa-colonial'),(640,'15-casa-de-praia'),(740,'15-sobrado'),(800,'25-hotel-pequeno'),(1130,'15-casa-tropical'),(1230,'15-casa-terrea'),(1330,'25-capela')),.86,3.8,Y0+2);bosque(b,t,.8,rnd,26,(5,7),['palm','arv'],Y0+2)
def cena(n,t):                                                            # a faixa de perto, com o chão
 rnd=np.random.default_rng(t*3+len(n));b=BASE.copy() if BASE is not None else fundo(t);r=lambda L,q:L[q%len(L):]+L[:q%len(L)]
 if n=='cidade':fila(b,t,r(PER,t//5),.8,rnd,(5,30))
 if n=='parque':
  bosque(b,t,.74,rnd,13,(9,12),['arv','arv2']);solto(b,t,((120,'05-gazebo'),(520,'05-fonte-circular'),(880,'05-coreto'),(1230,'05-estufa-de-vidro')),.84,PM*1.05);bosque(b,t,.8,rnd,26,(1.6,2.4),['arb'],Y0+4);[cola(b,pc('poste',t,4.4,.86),60+i*226,Y0+4) for i in range(7)]
 if n=='campo':
  solto(b,t,((150,'15-sede-de-fazenda'),(700,'15-casa-rancho'),(1330,'25-armazem')),.84)
  for x,q,m in((60,'arv',9),(300,'arv2',10),(330,'arv',8),(620,'pin',10),(860,'arv',8),(1110,'arv2',10),(1150,'arv',8.4),(1470,'pin',12),(1500,'pin',10),(1530,'arv',8)):cola(b,pc(q,t,m,.8),x,Y0+3)
  for x in(380,428,476,524,900,948,996,1190,1238,1286):cola(b,pc('cerca',t,1.9,.86),x,Y0+4)
  for x in(560,690,1420):cola(b,pc('feno',t,2,.9),x,Y0+4)
 if n=='patrimonio':fila(b,t,r(HIS,t//5),.8,rnd,(8,46),('cip','arv','palm'))
 if n=='agua':solto(b,t,((70,'90-farol-monumental'),(1420,'05-cais-com-barco'),(800,'05-pier-de-pesca')),.88,PM,Y0+5)
 if n=='mata':bosque(b,t,.78,rnd,30,(6,12),['arv','arv2']);bosque(b,t,.82,rnd,34,(1.4,2.4),['arb'],Y0+4)                    # só vegetação: para lugares que não pedem casa nem coreto atrás
 if n=='serra':bosque(b,t,.72,rnd,22,(9,14),['pin'],Y0+3);solto(b,t,((260,'15-casa-alpina'),(1010,'15-chale')),.86)
 piso(b,t,n,rnd);tx=np.random.default_rng(1).normal(0,1,(H,W)).astype(np.float32);b+=cv2.GaussianBlur(tx,(0,0),1.6)[...,None]*3.4;return b
def cheia(n,t):                                                           # tudo junto, para os quadros de imagem parada: os planos já com o ar entre eles
 b=fundo(t)
 for i in range(PL[n]):u=i/(PL[n]-1);c=fundo(t);longe(b,t,n,i,np.random.default_rng(31*i+len(n)));nevoa(b,t,Y0-14+u*12,.62-.38*u,46-u*24);k=.5-.42*u;q=(yy<Y0+4)[...,None]*k;b[:]=b*(1-q)+c*q
 return b
# paisagens que o motor das capas usa sem o céu
SEMCEU='parque-90 agua-25 agua-5 serra-25 serra-50 cidade-90 cidade-5 cidade-15 cidade-50 patrimonio-25 patrimonio-50 campo-25 cidade-25 campo-90 parque-15 patrimonio-90 campo-15 parque-25 mata-15 mata-25 mata-90'.split()
def semceu(f):                                                            # pinta sobre preto e sobre branco: a diferença é a transparência exata
 global LISO
 LISO=0;p=f();LISO=255;b=f();LISO=None;a=np.clip(1-(b-p).mean(2)/255,0,1);c=np.clip(p/np.maximum(a,.02)[...,None],0,255);return Image.fromarray(np.dstack([c[...,::-1],a*255]).clip(0,255).astype(np.uint8))
def plano(n,i):
 def f():b=fundo(0);longe(b,0,n,i,np.random.default_rng(31*i+len(n)));return b
 q=semceu(f).crop((0,0,W,int((Y0+3)*K)));return q.resize((2400,296),Image.LANCZOS)
if __name__=='__main__':
 for t in(15,25,90) if not sys.argv[1:] or 'mata' in sys.argv else():semceu(lambda:cena('mata',t)).resize((round(W*572/H),572),Image.LANCZOS).save(f'{R}assets/animum/cena/mata-{t}.webp',quality=80,method=5)
 for n in [a for a in sys.argv[1:] if a!='mata'] or () if sys.argv[1:] else('serra','cidade','parque','campo','patrimonio','agua'):
  P=Image.new('RGBA',(2400,296*PL[n]))
  for i in range(PL[n]):P.paste(plano(n,i),(0,296*i))
  P.save(f'{R}assets/animum/cena/planos-{n}.webp',quality=78,method=5)
  for t in(5,15,25,50,90):
   BASE=cheia(n,t);Image.fromarray(np.clip(cena(n,t),0,255).astype(np.uint8)[...,::-1]).save(f'{R}assets/animum/obra/chao-{n}-{t}.webp',quality=82,method=5);BASE=None
   if f'{n}-{t}' in SEMCEU:semceu(lambda:cena(n,t)).resize((round(W*572/H),572),Image.LANCZOS).save(f'{R}assets/animum/cena/{n}-{t}.webp',quality=80,method=5)
