"""Esboço e traço das obras em dobro de definição (ID-esb@2.webp e ID-risco@2.webp) e os mesmos em tamanho simples.
A linha sai do contorno do próprio desenho em dobro de definição, então não sobra serrilhado.
Uso: python docs/gerar_esbocos.py [ids]   (requer numpy, opencv-python e Pillow). Lê assets/animum/civ/ID@2.webp"""
import cv2,numpy as np
from pathlib import Path
from PIL import Image
C=Path(__file__).resolve().parents[1]/'assets/animum/civ';n=0;LINHA=np.array([224,190,128],np.float32)
def linhas(d):
 # o contorno escuro do próprio desenho vira a linha: separa o que é traço fino do que é vão escuro
 a=d[...,3:].astype(np.float32)/255;g=cv2.cvtColor((d[...,:3]*a+205*(1-a)).astype(np.uint8),cv2.COLOR_BGR2GRAY)
 g=cv2.copyMakeBorder(g,16,16,16,16,cv2.BORDER_CONSTANT,value=205);e=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
 f=cv2.morphologyEx(g,cv2.MORPH_CLOSE,e(11));t=(f.astype(np.float32)-g)/np.maximum(f,60)
 # borda dos vãos escuros (janelas, portas), que o fechamento não pega
 m=(cv2.GaussianBlur(g,(0,0),1)<78).astype(np.uint8);v=cv2.morphologyEx(m,cv2.MORPH_OPEN,e(9));b=cv2.GaussianBlur((cv2.dilate(v,e(3))-cv2.erode(v,e(3))).astype(np.float32),(0,0),.9)
 q=cv2.GaussianBlur(g,(0,0),1.6).astype(np.float32);q=cv2.dilate(np.hypot(cv2.Sobel(q,cv2.CV_32F,1,0),cv2.Sobel(q,cv2.CV_32F,0,1)),e(5));b*=np.clip((q-70)/50,0,1)  # sombra suave não é borda
 l=np.clip((t-.34)/.26,0,1);l=np.maximum(l*l*(3-2*l),np.clip(b*1.1,0,1));return cv2.GaussianBlur(l,(0,0),.55)[16:-16,16:-16]
def grava(c,a,arq,q):Image.fromarray(np.dstack([c,a*255]).clip(0,255).astype(np.uint8)).save(arq,quality=q,method=5,alpha_quality=88)
import sys;so=set(sys.argv[1:])
for r in sorted(C.glob('*-risco.webp')):
 i=r.name[:-11]
 if so and i not in so:continue
 d=cv2.imread(str(C/f'{i}@2.webp'),-1);l=linhas(d);H,W=l.shape
 cor=np.broadcast_to(LINHA,(H,W,3));grava(cor,l,C/f'{i}-risco@2.webp',70)
 g=cv2.cvtColor(d[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)/255;a=d[...,3].astype(np.float32)/255*.78
 corpo=np.stack([g*.45+.1,g*.37+.07,g*.24+.04],2)*255;A=l+a*(1-l);o=(cor*l[...,None]+corpo*(a*(1-l))[...,None])/np.maximum(A,1e-3)[...,None]
 o=np.where(A[...,None]<.004,corpo,o);grava(o,A,C/f'{i}-esb@2.webp',74)
 z=lambda x:cv2.resize(x,(W//2,H//2),interpolation=cv2.INTER_AREA);grava(z(o*A[...,None])/np.maximum(z(A),1e-3)[...,None],z(A),C/f'{i}-esb.webp',76);grava(z(np.array(cor)),z(l),C/f'{i}-risco.webp',70);n+=1
print(n,'esboços')
