"""Recorta o céu das paisagens largas, para o motor das capas (animum-capas.js) pôr o seu próprio céu atrás.
Uso: python docs/gerar_cenas_capa.py   (requer numpy, Pillow e opencv). Entrada: assets/animum/obra/chao-*.webp"""
from pathlib import Path
import numpy as np
from PIL import Image
from cv2 import GaussianBlur
R=Path(__file__).resolve().parents[1]/'assets/animum';(R/'cena').mkdir(exist_ok=True)
for n in 'parque-90 agua-25 agua-5 serra-25 serra-50 cidade-90 cidade-5 cidade-15 cidade-50 patrimonio-25 patrimonio-50 campo-25 cidade-25 campo-90 parque-15 patrimonio-90 campo-15 parque-25'.split():
 x=Image.open(R/f'obra/chao-{n}.webp').convert('RGB');W=round(x.width*572/x.height);x=x.resize((W,572),1);a=np.asarray(x).astype('f4');y=np.arange(572);o=np.sort(a,1)
 if n.startswith(('agua','campo')):sky=np.median(o[:,int(W*.72):int(W*.97)],1)
 else:sky=np.stack([np.polyval(np.polyfit(np.arange(4,60),np.median(o[4:60,int(W*.8):,c],1),1),y) for c in range(3)],1)
 al=np.clip((GaussianBlur(np.abs(a-sky[:,None]).max(2),(0,0),1.6)-9)/16,0,1);al[405:]=1;al*=np.clip((y-2)/30,0,1)[:,None]
 Image.fromarray(np.dstack([a,al*255]).astype('u1')).save(R/f'cena/{n}.webp',quality=80,method=5);print(n,W)
