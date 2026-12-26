"""Gera o fundo do app: maquete topográfica preta em camadas, com curvas de nível em latão.
Uso: python docs/gerar_topografia.py   (requer numpy, scipy e Pillow)"""
import numpy as np
from pathlib import Path
from PIL import Image
from scipy.ndimage import gaussian_filter as G, shift
D=Path(__file__).resolve().parents[1]/'assets/ui'
def faz(W,H,sem,nome,esc):
 S=2;w,h=W*S,H*S;r=np.random.default_rng(sem);p=int(esc*S*.6);k=lambda s:G(r.standard_normal((h//8+80,w//8+80)),s/8)[40:40+h//8,40:40+w//8]
 a=sum(m*(q-q.mean())/q.std() for m,q in((1,k(esc*S)),(.42,k(esc*S*.45)),(.13,k(esc*S*.2))))
 z=np.asarray(Image.fromarray(a.astype('float32')).resize((w,h),Image.BICUBIC));z=(z-z.min())/(z.max()-z.min());N=17
 q=np.floor(z*N);f=z*N-q
 gy,gx=np.gradient(z*N);g=np.hypot(gx,gy)+1e-6;d=np.minimum(f,1-f)/g  # distância em px até a curva
 mestra=(np.round(z*N)%5==0)
 lin=np.clip(1.15*S*.62-d+.5,0,1)*np.where(mestra,1,.5);lin=np.where(mestra,np.clip(1.9*S*.6-d+.5,0,1),lin)
 # sombra que cada camada joga na de baixo, com a luz vindo do alto à esquerda
 som=np.zeros((h,w))
 for dd,b,m in((7,6,.55),(20,18,.35)):som+=m*np.clip(G(shift(q,(dd*S*.7,dd*S*.5),order=0,mode='nearest'),b*S*.5)-q,0,1.6)
 luz=np.clip(G(q,1.2*S)-G(shift(q,(-3*S*.6,-3*S*.4),order=0,mode='nearest'),1.2*S),-1,1)
 yy,xx=np.mgrid[0:h,0:w];foco=np.exp(-(((xx/w-.78)/.5)**2+((yy/h-.22)/.6)**2));foco2=np.exp(-(((xx/w-.12)/.4)**2+((yy/h-.86)/.5)**2))
 base=5+17*(q/N)**1.25+16*foco*(q/N)+7*foco2*(q/N);base=base*(1-.62*np.clip(som,0,1))+np.clip(luz,0,1)*5
 cor=np.stack([base*1.05,base*.98,base*.9],-1)
 br=(lin*.55*(.17+.33*foco+.14*foco2+.10*(q/N)))[...,None];cor=cor*(1-br)+np.array([214,178,116])*br
 cor+=r.normal(0,.7,(h,w,1))
 Image.fromarray(np.clip(cor,0,255).astype('uint8')).resize((W,H),Image.LANCZOS).save(D/nome,quality=58,method=6)
 print(nome,(D/nome).stat().st_size//1024,'KB')
faz(2560,1600,31,'topografia.webp',210)
faz(1100,2000,12,'topografia-m.webp',170)
