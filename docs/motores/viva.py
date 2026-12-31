"""Separa a gente viva da obra pintada. Uso: python docs/motores/viva.py PASTA [ids]
Desenha cada obra três vezes: A com a gente pintada, B sem ela, C com um bloco de marca no lugar de cada pessoa. O que aparece por cima da marca é a frente (guarda-corpo, toldo, coluna).
Sai PASTA/civ (a obra pintada), PASTA/vivo/ID.webp (tiras: fundo sem gente em cima, frente embaixo) e PASTA/vivas.json: [retângulos],[pessoas]."""
import sys,os,json,traceback,importlib;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit2,numpy as np,cv2
from multiprocessing import Pool
from PIL import Image
for m in 'n05 n15 n25a n25b n50 n90 nres nrev nreal npoa n05c n25c n50c n50d n90c n90d n90e nant n05r nfes'.split():importlib.import_module(m)
N=sys.modules['nant'];S=kit2.S;O=kit2.O;_g=O.gen_;_m=O.meia;_sv=kit2.salva;PL=kit2.PL;MARCA=(255,0,255);GENTE_={(170,112,78),(120,80,58),(176,116,80),(196,140,100)}   # peles de gente escritas à mão; outra cor é estátua ou relevo
LARGO=dict(noel=.12,passista=.35,pipoca=.65,danca=.12,sanfona=.12,bruxa=.05,cao=.32,crianca=.25,casal=.1,bebe=.35,rega=.2,basquete=.1)   # quem ocupa mais chão pede folha mais larga
G=dict(modo='A',log=[],clip=None,masc=None,T=None)
# cenas ensaiadas: [o que faz, x, y do pé, altura, lado, cor, semente] em partes da obra; a frente e o fundo delas estão em frente/
ENSAIO={"05-coreto":[["sax",0.293,0.772,0.168,1,"#8a3f52",4131],["canta",0.4,0.772,0.168,1,"#e6d3a8",901],["violino",0.505,0.772,0.168,-1,"#3f7f94",2310],["tambor",0.622,0.772,0.168,-1,"#d99a3e",5077]],
 "25-cafe":[["barista",0.4126,0.985,0.196,1,"#f3e6cc",612],["mesa",0.038,0.99,0.186,1,"#3f7f94",1307],["mesa",0.143,0.99,0.186,-1,"#c8533f",2214],["mesa",0.857,0.99,0.186,1,"#5f8a54",3099],["mesa",0.962,0.99,0.186,-1,"#d99a3e",4478]],
 "50-casa-mario-quintana":[["apoia",0.462,0.472,0.1,1,"#c8533f",811],["conversa",0.503,0.472,0.1,1,"#d99a3e",1533],["cafe",0.543,0.472,0.1,-1,"#3f7f94",2040],["conversa",0.43,0.993,0.105,1,"#4a628a",4119],["cafe",0.475,0.993,0.105,-1,"#c96f86",2981],["rolo",0.21,0.993,0.105,1,"#5f8a54",653],["mochila",0.75,0.993,0.105,-1,"#d99a3e",3571]],
 "90-farol-monumental":[["luneta",0.388,0.2757,0.06,-1,"#4a628a",4400],["conversa",0.215,0.914,0.082,1,"#c8533f",1290],["acena",0.3,0.914,0.08,-1,"#d99a3e",250]]}
def gen_(o,x,b,c=kit2.AZ,s=1,pele=PL,calca=kit2.PR,cab=(66,44,36)):
  real=o.im.width>8*S
  if not real or G['modo']=='A' or not(pele==PL or tuple(pele) in GENTE_) or s<.2:
    return _g(o,x,b,c,s,pele,calca,cab)
  if G['modo']=='B':G['log'].append((x,b,s,c,G['clip'],getattr(o,'ato',None)));return
  X=x+getattr(o,'ox',0);w,h=11*s,31*s;q=[int(v*S) for v in(X-w,b-h,X+w,b+1)];o.im.paste(MARCA+(255,),(max(0,q[0]),max(0,q[1]),max(1,q[2]),max(1,q[3])));G['M'].append(q)
def meia(o,x,pe,c,n,*a,**k):
  G['clip']=pe
  try:return _m(o,x,pe,c,n,*a,**k)
  finally:G['clip']=None
O.gen_=gen_;kit2.gen_=gen_;O.meia=meia
_a=O.atras
def atras(o,x,b,c,n,pe):
  G['clip']=pe
  try:return _a(o,x,b,c,n,pe)
  finally:G['clip']=None
O.atras=atras
_f=kit2.fecha_;_fz=kit2._faz
def faz_(*a,**k):G['log']=[];G['M']=[];return _fz(*a,**k)
kit2._faz=faz_
def fecha_(o):
  if G['modo']=='C':
    a=np.asarray(o.im).astype(int);m=np.zeros(a.shape[:2],bool)
    for x0,y0,x1,y1 in G['M']:m[max(0,y0):y1,max(0,x0):x1]=1
    G['masc']=(m&((np.abs(a[...,:3]-MARCA).sum(-1)>150)&(a[...,3]>120))).astype(np.float32)
  return _f(o)
kit2.fecha_=fecha_
def salva(o,n,W,H,p):
  if G['modo']=='A':_sv(o,n,W,H,p)
  if G['modo']=='B':                                                     # a mesma conta de salva(), sem gravar
    q=np.asarray(o.im).astype(np.float32);a=q[...,3:]/255;r=cv2.resize(np.dstack([q[...,:3]*a,q[...,3:]]),(W*2,H*2),interpolation=cv2.INTER_AREA);al=np.maximum(r[...,3:]/255,1e-3);im=np.dstack([np.clip(r[...,:3]/al,0,255),r[...,3:]]).astype('uint8');b=cv2.GaussianBlur(im[...,:3],(0,0),1);G['B']=np.dstack([cv2.addWeighted(im[...,:3],1.35,b,-.35,0),im[...,3]])
kit2.salva=salva;N.salva=salva
def um(a):
  n,P=a
  try:
    if n in N.ANT and n not in kit2.F:F=N.faz
    else:F=kit2.faz
    os.makedirs(f'{P}/civ',exist_ok=True)
    kit2.ATUAL[0]=n;kit2.FRENTE.pop(n,None);kit2.FORCA=None;G.update(modo='A',log=[],M=[],masc=None);F(n,f'{P}/civ');W,H=kit2.TAM[n];kit2.FORCA=getattr(kit2,'BB_',None) if F is kit2.faz else None
    G.update(modo='B',log=[])
    # a segunda volta (chaminé) repete o desenho: vale só o último registro
    F(n,'');L=G['log']
    if not L:return n,None,''
    G.update(modo='C',M=[],masc=None);F(n,'');D,e,Y,ti,KL=kit2.TR_ if F is kit2.faz else (0,1,H,16 if n in N.FUNDO else 12,0)
    fx=lambda x:(x-W/2)*e+W/2;fy=lambda y:Y+(y+ti-Y)*e-KL
    if G['masc'] is not None:
      M=np.float32([[2*e/S,0,2*(-(W/2+D)*e+W/2)],[0,2*e/S,2*(Y+(ti-Y)*e-KL)]]);msk=cv2.warpAffine(cv2.GaussianBlur(G['masc'],(0,0),1),M,(W*2,H*2),flags=cv2.INTER_AREA)
    else:msk=np.zeros((H*2,W*2),np.float32)
    # atrás de um balcão, de uma barraca ou de uma vitrine: a metade de baixo coberta diz que a pessoa atende, e então ela fica de frente
    CO=set()
    if n not in ENSAIO:
      for i,(x,b,s,c,cl,at) in enumerate(L):
        x1,y1,h=fx(x)*2,fy(b)*2,27*s*e*2;q=msk[int(max(0,y1-h*.5)):int(max(1,y1-2)),int(max(0,x1-h*.15)):int(max(1,x1+h*.15))]
        if h>=13 and cl is None and not(at and at[0]) and q.size and q.mean()>.6:L[i]=(x,b,s,c,cl,('balcao',1));CO.add((round(x),round(b)))
    if CO:kit2.FRENTE[n]=CO;fo=kit2.FORCA;G.update(modo='A',log=[],M=[],masc=None);F(n,f'{P}/civ')
    B=G['B'];A=np.asarray(Image.open(f'{P}/civ/{n}@2.webp').convert('RGBA'))
    PS=[];R=[]
    if n in ENSAIO:
      for a_,x,y,h,d,c,q in ENSAIO[n]:x1,y1,h=x*W*2,y*H*2,h*H*2*.94;PS.append([round(x1,1),round(y1,1),round(h,1),c,None,a_,d,q]);R.append([int(max(0,x1-h*.72)),int(max(0,y1-h*1.2)),int(min(W*2,x1+h*.72)),int(min(H*2,y1+3))])
      # quem estava pintado também sai
      R+=[[int(max(0,fx(x)*2-40*s*e)),int(max(0,fy(b)*2-66*s*e)),int(min(W*2,fx(x)*2+40*s*e)),int(min(H*2,fy(b)*2+3))] for x,b,s,c,cl,_ in L];msk=np.asarray(Image.open(kit2.__file__.replace('kit2.py',f'frente/{n}.webp')).convert('RGBA').resize((W*2,H*2),Image.LANCZOS))[...,3]/255;L=[];B=np.asarray(Image.open(kit2.__file__.replace('kit2.py',f'frente/fundo-{n}.webp')).convert('RGBA').resize((W*2,H*2),Image.LANCZOS))
    for x,b,s,c,cl,at in L:
      x1,y1,h=fx(x)*2,fy(b)*2,27*s*e*2
      if h<13:continue
      r=[int(max(0,x1-h*.72)),int(max(0,y1-h*1.2)),int(min(W*2,x1+h*.72)),int(min(H*2,y1+3))]
      if r[2]-r[0]<6 or r[3]-r[1]<6:continue
      PS.append([round(x1,1),round(y1,1),round(h,1),c,None if cl is None else round(fy(cl)*2,1)]+([at[0],at[1],(int(x*7)*7919+int(b))&65535] if at and at[0] else []));L_=at and LARGO.get(at[0]);R.append([int(max(0,r[0]-(L_*h if L_ else 0))),r[1],int(min(W*2,r[2]+(L_*h if L_ else 0))),r[3]])
    if not PS:return n,None,'miúda'
    k=1
    while k:                                                             # junta os retângulos que se tocam
      k=0
      for i in range(len(R)):
        for j in range(i+1,len(R)):
          a_,b_=R[i],R[j]
          if a_[0]<=b_[2] and b_[0]<=a_[2] and a_[1]<=b_[3] and b_[1]<=a_[3]:R[i]=[min(a_[0],b_[0]),min(a_[1],b_[1]),max(a_[2],b_[2]),max(a_[3],b_[3])];R.pop(j);k=1;break
        if k:break
    w=max(r[2]-r[0] for r in R);h=sum(r[3]-r[1] for r in R);T=np.zeros((h*2,w,4),np.uint8);y=0
    for r in R:
      q=B[r[1]:r[3],r[0]:r[2]];T[y:y+q.shape[0],:q.shape[1]]=q;f=q.copy();f[...,3]=(f[...,3]*np.clip(msk[r[1]:r[3],r[0]:r[2]]*1.15,0,1)).astype(np.uint8);T[h+y:h+y+q.shape[0],:q.shape[1]]=f;y+=q.shape[0]
    os.makedirs(f'{P}/vivo',exist_ok=True);Image.fromarray(T).save(f'{P}/vivo/{n}.webp',quality=84,method=6)
    # fora dos retângulos A e B têm de ser iguais
    d=np.abs(A.astype(int)-B).sum(-1)
    for r in R:d[r[1]:r[3],r[0]:r[2]]=0
    return n,[W*2,[[r[0],r[1],r[2]-r[0],r[3]-r[1]] for r in R],PS,sorted(CO)],int((d>120).sum())
  except Exception:return n,None,traceback.format_exc()[-600:]
if __name__=='__main__':
  P=sys.argv[1];L=sys.argv[2].split(',') if len(sys.argv)>2 else list(dict.fromkeys(list(kit2.F)+list(N.ANT)));D={};CB={}
  with Pool() as p:
    for n,d,e in p.imap_unordered(um,[(n,P) for n in L]):
      if d:
        co=d.pop();D[n]=d
        if co:CB[n]=co
      if e:print(n,e,flush=True)
  json.dump(CB,open(f'{P}/frente.json','w'),separators=(',',':'))
  json.dump(D,open(f'{P}/vivas.json','w'),separators=(',',':'));print(len(L),'obras',len(D),'com gente viva')
