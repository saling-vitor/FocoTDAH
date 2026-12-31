"""Mede a altura da gente pintada em cada obra (em relação à obra). O resultado, em metros, fica em ALT/HU18 de assets/animum/paginas.js e assets/vida/paginas.js.
Uso: cd docs/motores && python medir_gente.py  (grava /tmp/med.json)"""
import sys,importlib,json,traceback
import kit2
from multiprocessing import Pool
for m in 'n05 n15 n25a n25b n50 n90 nres nrev nreal npoa n05c n25c n50c n50d n90c n90d n90e nant'.split():importlib.import_module(m)
N=sys.modules['nant'];LOG=[];BB=[]
_g=kit2.O.gen_
def g(o,x,b,c=kit2.AZ,s=1,*a,**k):
  if len(getattr(o,'im').size)==2 and o.im.width>8*kit2.S:LOG.append((round(s,2),round(b,1)))
  return _g(o,x,b,c,s,*a,**k)
kit2.O.gen_=g;kit2.gen_=g
sv=lambda o,n,W,H,p:BB.append((o.im.getbbox(),o.im.size))
kit2.salva=sv;N.salva=sv
def um(n):
  LOG.clear();BB.clear()
  try:
    r=N.faz(n,'') if n in N.ANT and n not in kit2.F else kit2.faz(n,'');return n,list(LOG),r[1],BB[-1],[q for q in kit2.TAM[n]]
  except Exception:return n,traceback.format_exc()[-300:],0,0,0
if __name__=='__main__':
  with Pool(2) as p:R=p.map(um,list(dict.fromkeys(list(kit2.F)+list(N.ANT))))
  json.dump(R,open('/tmp/med.json','w'));print(len(R),[r[:2] for r in R if isinstance(r[1],str)][:4])
