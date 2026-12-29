import sys,glob,importlib,traceback;from multiprocessing import Pool
import kit2;from PIL import Image,ImageDraw
def um(n):
  try:n,a=kit2.faz(n);return n,(f'alto {a}' if a>1.12 or a<.86 else None)
  except Exception:return n,traceback.format_exc()[-600:]
for m in sys.argv[1].split(','):importlib.import_module(m)
S=set(sys.argv[2].split(',')) if len(sys.argv)>2 and sys.argv[2] else None
L=[n for n in kit2.F if (not S and (n[:2]==sys.argv[1][1:3] or (sys.argv[1]=="nres" and n in __import__("nres").FN))) or (S and (n in S or n[3:] in S))]
if __name__=='__main__':
  with Pool() as p:
    for n,e in p.imap_unordered(um,L):
      if e:print(n,e)
  X=5;cw,ch=400,330
  for p in range(0,len(L),20):
    Q=L[p:p+20];c=Image.new('RGB',(cw*X,ch*((len(Q)+X-1)//X)),(62,68,90));d=ImageDraw.Draw(c)
    for i,n in enumerate(Q):
      try:im=Image.open(f'novas/{n}@2.webp').convert('RGBA')
      except Exception:continue
      im.thumbnail((cw-14,ch-26));c.paste(im,(i%X*cw+(cw-im.width)//2,i//X*ch+ch-22-im.height),im);d.text((i%X*cw+8,i//X*ch+ch-16),n,fill=(255,240,200))
    c.save(f'/tmp/ob{p//20}.jpg',quality=90)
  print(len(L),'obras')
