"""Obras que já estavam no traço certo (obras_refeitas.py): mesma pintura, sem a laje de chão e com a gente do kit novo."""
import kit2,numpy as np,obras_refeitas as R
from kit2 import S,O,Image,TAM,salva
_g=lambda o,x,b,c=kit2.AZ,s=1:o.gen_(x,b,c,s*.92)
R.gente=_g
ANT={k:f for k,f in R.TODAS.items() if k not in kit2.F}
FUNDO=('50-arena','50-silo-industrial','90-catedral-moderna','90-sinagoga','50-armazem-portuario','90-farol-monumental','90-forum-romano','50-torre-de-agua')
def faz(n,pasta):                                    # o que estava apoiado na laje passa a encostar na borda de baixo da imagem
  W,H=TAM[n];o=O(W,H);o.ox=0;ch=O.chao;O.chao=lambda s,m=3:None
  try:ANT[n](o)
  finally:O.chao=ch
  L=16 if n in FUNDO else 12;im=Image.new('RGBA',o.im.size);im.paste(o.im.crop((0,0,W*S,(H-L)*S)),(0,L*S));o.im=im;salva(o,n,W,H,pasta);return n,1
