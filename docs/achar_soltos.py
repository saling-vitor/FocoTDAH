"""Acha pedaços de uma obra que não encostam em nada (objeto voando). uso: python3 docs/achar_soltos.py [pasta]"""
import sys,glob,os,numpy as np
from PIL import Image
from scipy import ndimage as N
for f in sorted(glob.glob((sys.argv[1] if len(sys.argv)>1 else 'assets/animum/civ')+'/*.*')):
    if '-risco' in f or '-esb' in f or '-grav' in f or '@2' in f:continue
    a=np.array(Image.open(f).convert('RGBA'))[...,3];H,W=a.shape
    if H<100 or (a>70).sum()<9:continue
    m=N.binary_dilation(a>70,iterations=max(1,H//420));l,n=N.label(m,np.ones((3,3)));base=np.where(a>70)[0].max()
    for i,s in enumerate(N.find_objects(l),1):
        ar=int(((l[s]==i)&(a[s]>70)).sum());gap=base-s[0].stop
        if ar>H*W*.00012 and gap>H*.045:print(os.path.basename(f),'area',ar,'x',s[1].start,'-',s[1].stop,'y',s[0].start,'-',s[0].stop,'de',W,H,'vao',gap)
