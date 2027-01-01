"""Traço da medalha a conquistar: o mesmo desenho do objeto, só com as linhas."""
import cv2,numpy as np
from PIL import Image
def linha(o):
 a=np.asarray(o.convert('RGBA'));al=a[...,3].astype(np.float32)/255;r=cv2.bilateralFilter(a[...,:3].copy(),7,24,5);L=cv2.cvtColor(r,cv2.COLOR_RGB2LAB).astype(np.float32);L*=np.clip(al,0,1)[...,None]
 g=sum(np.hypot(cv2.Sobel(L[...,i],cv2.CV_32F,1,0,ksize=3),cv2.Sobel(L[...,i],cv2.CV_32F,0,1,ksize=3))*w for i,w in((0,.7),(1,1),(2,1)))
 t=np.clip((g-70)/130,0,1);s=np.clip((al-.72)/.12,0,1);sil=cv2.morphologyEx((s*255).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)).astype(np.float32)/255
 t=cv2.GaussianBlur(np.maximum(t*.62*np.maximum(s,al>.3),sil*.9),(0,0),.6)
 lum=L[...,0]/255;f=np.stack([30+lum*34,26+lum*29,24+lum*22],-1);c=np.array([222,198,150],np.float32)
 out=f*(1-t[...,None])+c*t[...,None];A=np.maximum(s*.86,t*.95);A=np.maximum(A,(al<.72)*al*.35)
 return Image.fromarray(np.dstack([out,A*255]).clip(0,255).astype(np.uint8))
