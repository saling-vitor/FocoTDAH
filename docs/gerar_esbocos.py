"""Esboço das obras: as linhas do traço com o corpo do desenho por baixo, em latão. O app gira o matiz para a cor do tema.
Uso: python docs/gerar_esbocos.py   (requer numpy, opencv-python e Pillow). Lê assets/animum/civ/ID.webp e ID-risco.webp, grava ID-esb.webp"""
import cv2,numpy as np
from pathlib import Path
from PIL import Image
C=Path(__file__).resolve().parents[1]/'assets/animum/civ';n=0
for r in sorted(C.glob('*-risco.webp')):
 i=r.name[:-11];c=cv2.imread(str(C/f'{i}.webp'),-1);t=cv2.imread(str(r),-1)
 g=cv2.cvtColor(c[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)/255;a=cv2.GaussianBlur(c[...,3],(0,0),.7).astype(np.float32)/255*.78
 corpo=np.stack([g*.24+.04,g*.37+.07,g*.45+.1],2)*255;l=t[...,3].astype(np.float32)/255;A=l+a*(1-l)
 o=(t[...,:3]*l[...,None]+corpo*(a*(1-l))[...,None])/np.maximum(A,1e-3)[...,None]
 Image.fromarray(np.dstack([o[...,::-1],A*255]).clip(0,255).astype(np.uint8)).save(C/f'{i}-esb.webp',quality=74,method=6,alpha_quality=82);n+=1
print(n,'esboços')
