"""Acha as janelas de cada obra para o motor de vida acender à noite (assets/js/animum-vida.js).
Janela = mancha azul de vidro, ou vão escuro, cercada pelo prédio, com forma de retângulo. Até dezesseis por obra. Telhado e cúpula azuis ficam de fora: encostam no vazio, e janela tem parede em volta.
Uso: python docs/achar_janelas.py   → escreve assets/js/animum-janelas.js (requer opencv-python, numpy)."""
import cv2,json,numpy as np
from pathlib import Path
R=Path(__file__).resolve().parents[1];C=R/'assets/animum/civ';S={}
def cheio(a,x,y,w,b):k=max(4,int(.3*min(w,b)));return (a[max(0,y-k):y+b+k,max(0,x-k):x+w+k]<120).mean()<.01
for f in sorted(C.glob('*.webp')):
    i=f.stem
    if any(i.endswith(x) for x in('-esb','-risco','-grav')) or '@' in i:continue
    g2=C/f'{i}@2.webp';d=cv2.imread(str(g2 if g2.exists() else f),-1)
    if d is None or d.ndim<3 or d.shape[2]<4:continue
    H,W=d.shape[:2];a=d[...,3]>200;h=cv2.cvtColor(d[...,:3],cv2.COLOR_BGR2HSV);v=h[...,2];azul=(h[...,0]>92)&(h[...,0]<126)&(h[...,1]>70)&(v>78)&a;esc=(v<62)&a
    dentro=cv2.erode(a.astype(np.uint8),np.ones((9,9)))>0;q=[]
    for m,tipo in((azul,0),(esc,1)):
        m=cv2.morphologyEx((m&dentro).astype(np.uint8),cv2.MORPH_OPEN,np.ones((6,6)));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((13,13)));n,_,st,_=cv2.connectedComponentsWithStats(m,connectivity=4)
        for x,y,w,b,ar in st[1:]:
            t=ar/(W*H);r=w/b
            if min(w,b)>=.017*max(W,H) and .0007<t<.03 and .3<r<2.6 and ar/(w*b)>.64 and w>4 and b>4 and y+b<H*.93 and y>H*.06 and cheio(d[...,3],x,y,w,b):q.append((ar,x,y,w,b))
    q=[z for z in q if any(z is not o and abs(z[3]-o[3])<=.2*o[3] and abs(z[4]-o[4])<=.2*o[4] for o in q)];q.sort(reverse=True);e=[]
    for ar,x,y,w,b in q:
        if all(abs(x+w/2-(X+Z/2))>(w+Z)*.5 or abs(y+b/2-(Y+B/2))>(b+B)*.5 for X,Y,Z,B in e):e.append((x,y,w,b))
        if len(e)==16:break
    if e:S[i]=''.join('%02d%02d%02d%02d'%(min(99,round(x/W*100)),min(99,round(y/H*100)),max(1,min(99,round(w/W*100))),max(1,min(99,round(b/H*100)))) for x,y,w,b in e)
(R/'assets/js/animum-janelas.js').write_text("/* Intentio — onde ficam as janelas de cada obra: x, y, largura e altura em centésimos, dois algarismos cada. Gerado por docs/achar_janelas.py */\nwindow.AnimumJanelas="+json.dumps(S,separators=(',',':'))+';\n',encoding='utf-8')
print(len(S),'obras com janelas',(R/'assets/js/animum-janelas.js').stat().st_size)
