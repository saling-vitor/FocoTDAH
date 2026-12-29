"""Gente na janela aparece da cintura para cima: a regra passa por cima dos motores n05 a nres.
Uso: python docs/motores/meio_corpo.py novo PASTA [ids que ficam de fora] [só estes ids]"""
import sys,os,json,importlib,traceback
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent));os.chdir(str(__import__('pathlib').Path(__file__).resolve().parent))
import kit2;from motor_obras import *;from multiprocessing import Pool
import numpy as np
for m in 'n05 n15 n25a n25b n50 n90 nres'.split():importlib.import_module(m)
MODO=sys.argv[1];OUTD=sys.argv[2];os.makedirs(OUTD,exist_ok=True)
JAN={tuple(kit2.IN),tuple(kit2.VZ),tuple(VI),(232,166,60)};SEM=set(sys.argv[3].split(',')) if len(sys.argv)>3 else set()
E0=O.p;R0=O.gen;RI=O.r
print('IN',kit2.IN,'VZ',kit2.VZ,file=sys.stderr)
def vidro(c):
  c=tuple(c)[:3];return c in JAN or (min(c)>150 and c[2]>=c[0] and max(c)-min(c)<90) or (c[0]>235 and c[1]>215 and c[2]<205)
def p(s,pts,cor,bev=3,lw=2.4):
  E0(s,pts,cor,bev,lw)
  if MODO=='novo' and (len(pts)<8 or len(pts)==49) and vidro(cor):
    X=[a for a,_ in pts];Y=[b for _,b in pts];w,h=max(X)-min(X),max(Y)-min(Y)
    if w>9 and 14<h<48:s.__dict__.setdefault('jw',[]).append((min(X),min(Y),w,h))
def gen(o,x,b,c=kit2.AZ,s=1,*a,**k):
  if MODO!='novo':return R0(o,x,b,c,s,*a,**k)
  L=[q for q in o.__dict__.get('jw',[]) if q[0]-1<=x<=q[0]+q[2]+1 and q[1]<b-14*s and -2.5<=q[1]+q[3]-b<=9]
  chao=o.H-15
  if not L or chao-(L[-1][1]+L[-1][3])<9 or s<.35:return R0(o,x,b,c,s,*a,**k)
  q=min(L,key=lambda q:q[2]*q[3])
  if q[3]>35 and not o.__dict__.get('vt'):
    if s>1:o.__dict__['meios']=o.__dict__.get('meios',0)+1
    return R0(o,x,b,c,min(s,1.0),*a,**k)
  pe=q[1]+q[3]-.6;n=min(1.0,q[3]*.88/19.6);n=max(n,s*.9 if s<=1 else .9)
  if 19.6*n>q[3]-1:n=(q[3]-1)/19.6
  o.__dict__['meios']=o.__dict__.get('meios',0)+1
  y=int(round(pe*S));baixo=o.im.crop((0,y,o.im.width,o.im.height));R0(o,x,pe+8.2*n,c,n,*a,**k);o.im.paste(baixo,(0,y))
O.p=p;O.gen=gen
V0=O.vit
def vit(o,*a,**k):
  o.vt=1;V0(o,*a,**k);o.vt=0
O.vit=vit
CONT={}
S0=kit2.salva
def sv(o,n,W,H,D):CONT[n]=o.__dict__.get('meios',0);return S0(o,n,W,H,D)
kit2.salva=sv
def um(n):
  try:kit2.faz(n,OUTD);return n,CONT.get(n,0),None
  except Exception:return n,0,traceback.format_exc()[-300:]
if __name__=='__main__':
  L=[n for n in kit2.F if n not in SEM]
  if len(sys.argv)>4:L=sys.argv[4].split(',')
  R={}
  with Pool() as P:
    for n,c,e in P.imap_unordered(um,L):
      R[n]=c
      if e:print(n,e)
  json.dump(R,open(OUTD+'/meios.json','w'));print(len(R),sum(v>0 for v in R.values()))
