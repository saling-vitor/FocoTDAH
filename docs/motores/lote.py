"""Redesenha as obras em paralelo. Uso: python docs/motores/lote.py PASTA [ids]"""
import sys,os,importlib,traceback;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit2;from multiprocessing import Pool
for m in 'n05 n15 n25a n25b n50 n90 nres nrev nreal npoa n05c n25c n50c n50d n90c n90d n90e nant n05r nfes'.split():
  try:importlib.import_module(m)
  except ModuleNotFoundError as e:
    if e.name!=m:raise
def um(a):
  try:return (sys.modules['nant'].faz(*a) if a[0] in sys.modules['nant'].ANT and a[0] not in kit2.F else kit2.faz(*a)),None
  except Exception:return a[0],traceback.format_exc()[-500:]
if __name__=='__main__':
  P=sys.argv[1];os.makedirs(P,exist_ok=True);L=sys.argv[2].split(',') if len(sys.argv)>2 else list(dict.fromkeys(list(kit2.F)+list(sys.modules['nant'].ANT)))
  with Pool() as p:
    for n,e in p.imap_unordered(um,[(n,P) for n in L]):
      if e:print(n,e)
  print(len(L),'obras')
