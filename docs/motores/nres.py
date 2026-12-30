"""Obras do mundo e do Brasil: mesmas formas, com caixilho nas janelas, luzes acesas, gente, verde e detalhe de rua."""
from kit2 import *
import obras_mundo as M_,obras_brasil as B_,obras_brasil2 as B2_
from n05 import flor
FN={x[0]:x[4] for m in(M_.L,B_.B,B2_.B) for x in m}
AG_=('hercilio','itaipu')
MATO=('oca','maloca','palafita','missoes','angkor','kukulcan','viaduto','convento','alcantara','stonehenge','moinho','araucaria','aleia')
PALM=('macapa','pelourinho','goias','corumba','sao-marcelo','reis-magos','olinda','amazonas','palafita','ver-o-peso','ico','oeiras','penedo','corrente','alencar','deodoro','boa-vista','maranhao','alcantara','marias','mamore','setembro','salvador','lacerda','kukulcan','lapa','paz')
VID=set([VI,(60,84,120),(40,60,92)])
def jo(o,x,y,w,h,arco):                                                  # caixilho, brilho e peitoril de cada janela
  if not(6<=w<=34 and 8<=h<=60):return
  o.l([(x+w/2,y+(w*.1 if arco else 1.4)),(x+w/2,y+h-1)],1.1,CR+(235,))
  if h>14:o.l([(x+1,y+h*.5),(x+w-1,y+h*.5)],1,CR+(235,))
def enf(n,f):
  def g(o,b,C,W):
    r=random.Random(n);y0=[0];R0,A0=O.r,O.arco;pend=[]
    def esc_(c):return 'lapa' not in n and (tuple(c)[:3]==VI or (max(c)<130 and c[2]>c[0]+22 and c[2]>c[1]))
    def r_(s,x,y,w,h,c,bv=2.6,lw=2.2):
      if esc_(c) and 6<=w<=34 and 8<=h<=60:
        R0(s,x,y,w,h,IN if r.random()<.34 else c,bv,lw);jo(s,x,y,w,h,0)
      else:R0(s,x,y,w,h,c,bv,lw)
    def a_(s,x,y,w,h,c=PT,bv=1.6,lw=1.8):
      if esc_(c) and 6<=w<=34 and 8<=h<=60:
        A0(s,x,y,w,h,IN if r.random()<.34 else c,bv,lw);jo(s,x,y,w,h,1)
      else:A0(s,x,y,w,h,c,bv,lw)
    H=o.H;o.H=b+15;o.W=W;O.r,O.arco=r_,a_
    try:f(o)
    finally:O.r,O.arco=R0,A0;o.H=H
    # onde o chão está livre: vai verde; na frente da obra: gente
    al=np.asarray(o.im)[...,3];d=getattr(o,'ox',0);faixa_=al[int((b-34)*S):int((b-4)*S)];cheio=lambda x:faixa_[:,max(0,int((x+d-5)*S)):int((x+d+5)*S)].mean()/255
    k=max(.85,min(1.25,TAM[n][1]/230));ag=any(a in n for a in AG_+('forte-','fortaleza-de','gasometro','amsterda'));oc=[x for x in range(8,int(W)-6,4) if cheio(x)>=.06] or [C];liv=[x for x in range(12,int(W)-10,4) if x<min(oc)-3 or x>max(oc)+3];usado=[]
    def longe(x,q):return all(abs(x-u)>q for u in usado)
    for lado in(-1,1):
      L=[x for x in liv if (x-C)*lado>0]
      if not L:continue
      larg=len(L)*4;x=(min(L)+max(L))/2 if larg<60 else (min(L)+14 if lado<0 else max(L)-14)
      if ag and 'gasometro' not in n and 'amsterda' not in n:o.bar(max(24,min(W-24,x)),b+3,.62,VM if lado<0 else AZ);usado.append(x);continue
      if any(a in n for a in PALM):palm(o,x,b,min(110,64+larg*.6)*k,1.15*k)
      elif any(a in n for a in MATO):o.pin(x,b,64*k,26*k) if 'araucaria' not in n else arv(o,x,b,1.1*k)
      elif larg>30:arv(o,x,b,1.25*k)
      else:o.cip(x,b,54*k,7*k)
      usado.append(x)
      if larg>46:
        x2=x+(-lado)*26*k;arb(o,x2,b,.95*k,VE,(RO,AM,RS)[int(x)%3]);usado.append(x2)
    cs=[VM,AZ,OC,TQ,LL,VD,RS];r.shuffle(cs);m=3 if W<240 else 4 if W<320 else 5;xs=[C+(i-(m-1)/2)*(W*.72/m)+r.randint(-7,7) for i in range(m)]
    if any(a in n for a in('hercilio','itaipu','viaduto','sao-marcelo','reis-magos','gasometro','lapa')):xs=[]
    for i,x in enumerate(xs):
      if abs(x-C)<13:x+=18
      if longe(x,11):
        c=(PL,) if 0 else None
        if 'oca' in n or 'maloca' in n:o.gen(x,b,(190,70,50),1.05*k,(176,116,80),(176,116,80),PR)
        else:o.gen(x,b,cs[i%7],1.02*k,(PL,(170,112,78),(120,80,58))[i%3])
        usado.append(x)
    if any(a in n for a in('teatro','theatro','palacio','paco','pinacoteca','da-luz','quintana','brandemburgo')) and longe(C-34,9):poste(o,C-34*k,b,46*k);poste(o,C+34*k,b,46*k)
    if any(a in n for a in('pelourinho','goias','natividade','azulejos','corumba','amsterda','olinda')):o.bic(C+W*.2,b,.8,VM);o.vas(C-W*.1,b,.8);o.vas(C+W*.06,b,.8,TE,AM)
    if 'malocas' in n or 'oca' in n:[o.e(C+W*.34+a,b-4-e,4,3.6,(214,164,106),1,1) for a,e in((-5,0),(5,0),(0,6))]
  return g
for n_,f_ in FN.items():F[n_]=(enf(n_,f_),'K0')
