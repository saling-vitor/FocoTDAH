"""Completa o alto das obras que saíram cortadas na altura máxima da prancha.
Pontas seguem as arestas do próprio telhado até se encontrarem; topos retos e copas ganham o fecho que faltava.
A textura vem do pedaço que já existe, refletido e estreitado, então o material continua o mesmo.
Uso: python docs/completar_topos.py   (requer opencv-python, numpy, Pillow). Atualiza cor, gravura, esboço, traço e as medidas."""
import cv2,re,subprocess,sys,numpy as np
from pathlib import Path
R=Path(__file__).resolve().parents[1];C=R/'assets/animum/civ'
ALVO={'90-catedral-gotica':'ponta','90-torre-campanario':'ponta','90-torre-do-relogio':'ponta','90-paco-municipal':'ponta','50-torre-comercial':'reto','50-torre-contemporanea':'reto','50-torre-jardim':'copa','90-monumento-a-independencia':'copa','90-torre-de-ferro':'mastro'}
def corridas(a):
    p=np.flatnonzero(np.diff(np.r_[0,a.astype(int),0]));return[(p[i],p[i+1]-1) for i in range(0,len(p),2) if p[i+1]-p[i]>5]
def grava(d,f,q):cv2.imwrite(str(f),d,[cv2.IMWRITE_WEBP_QUALITY,q])
M={}
for n,modo in ALVO.items():
    d=cv2.imread(str(C/f'{n}@2.webp'),-1);H,W=d.shape[:2]
    if H!=822:print(n,'já completa');M[n]=(W//2,H//2);continue
    a=d[...,3]>140;top=corridas(a[2]);E=300;o=np.zeros((H+E,W,4),np.float32);o[E:]=d;L=[int(x) for x in np.median(d[a&(d[...,:3].max(2)<70)][:,:3],0)]+[255];alto=E
    def contorno(pts,g=8):cv2.polylines(o,[np.array(pts,np.int32)],False,L,g,cv2.LINE_AA)
    def faixa(y,l,r,ys):# linha y da prancha nova, de l a r, com a textura da linha ys
        c=corridas(a[ys]);c=min(c,key=lambda z:abs((z[0]+z[1])/2-(l+r)/2));m=max(2,int(round(r-l)));b=cv2.resize(d[ys:ys+1,c[0]:c[1]+1].astype(np.float32),(m,1),interpolation=cv2.INTER_AREA);x=int(round(l));e=min(W,x+m);o[y,x:e]=b[0,:e-x];o[y,x:e,3]=255
    if modo=='ponta':
        for l,r in top:
            if r-l<14:continue
            ys=46;c=min(corridas(a[ys]),key=lambda z:abs((z[0]+z[1])/2-(l+r)/2));ml=(c[0]-l)/(ys-2);mr=(c[1]-r)/(ys-2);h=min(E-24,int((r-l)/max(.12,mr-ml)));ap=(l-ml*h,E+2-h)
            for k in range(-2,h-4):faixa(E-k,l-ml*k,r-mr*k,min(ys,3+abs(k)%ys))
            contorno([(l+3,E+3),ap,(r-3,E+3)]);cv2.circle(o,(int(ap[0]),int(ap[1])-2),8,L,-1,cv2.LINE_AA);cv2.circle(o,(int(ap[0]),int(ap[1])-2),5,[96,186,236,255],-1,cv2.LINE_AA);alto=min(alto,int(ap[1])-14)
    elif modo=='reto':
        l,r=max(top,key=lambda z:z[1]-z[0]);h=20
        for k in range(-2,h):faixa(E-k,l,r,3+abs(k)%10)
        contorno([(l+3,E+4),(l+3,E-h),(r-3,E-h),(r-3,E+4)]);m=(l+r)//2;cv2.line(o,(m,E-h-4),(m,E-h-74),L,11,cv2.LINE_AA);cv2.line(o,(m,E-h-6),(m,E-h-72),[176,206,226,255],5,cv2.LINE_AA);cv2.circle(o,(m,E-h-78),9,L,-1,cv2.LINE_AA);cv2.circle(o,(m,E-h-78),5,[70,96,224,255],-1,cv2.LINE_AA);alto=E-h-92
    elif modo=='copa':
        l,r=max(top,key=lambda z:z[1]-z[0]);m=(l+r)/2;w=(r-l)/2;c=min(corridas(a[14]),key=lambda z:abs((z[0]+z[1])/2-m));mais=max(.0,((c[1]-c[0])-(r-l))/2/12);h=int(max(9,min(w,w*.5+6-mais*4)))
        for k in range(-2,h):q=np.sqrt(max(0,1-(max(k,0)/h)**2));faixa(E-k,m-w*q,m+w*q,3+abs(k)%10)
        t=np.linspace(np.pi,0,24);contorno([(m+(w-3)*np.cos(x),E+2-h*np.sin(x)) for x in t]);alto=E-h-8
    else:
        l,r=min(z[0] for z in top),max(z[1] for z in top);m=(l+r)//2
        def cx(x0,y0,x1,y1):cv2.rectangle(o,(x0,y0),(x1,y1),L,-1,cv2.LINE_AA);[cv2.line(o,(x0+4,y),(x1-4,y),[int(v) for v in np.array([190,140,86,255])*(1.12-.4*(y-y0)/(y1-y0+1))][:3]+[255],1) for y in range(y0+4,y1-3)]
        cx(l-16,E-12,r+16,E+9);cx(l-2,E-46,r+2,E-10);cx(l-10,E-58,r+10,E-44);cv2.line(o,(m,E-58),(m,E-150),L,12,cv2.LINE_AA);cv2.line(o,(m,E-60),(m,E-146),[196,150,96,255],5,cv2.LINE_AA);cv2.circle(o,(m,E-152),9,L,-1,cv2.LINE_AA);cv2.circle(o,(m,E-152),5,[96,186,236,255],-1,cv2.LINE_AA);alto=E-166
    alto-=(H+E-alto)%2;f=o[max(0,alto):].clip(0,255).astype(np.uint8);h,w=f.shape[:2]
    # gravura: a mesma relação claro-escuro da gravura que já existe
    g0=cv2.imread(str(C/f'{n}-grav.webp'),-1);p1=cv2.resize(d,(g0.shape[1],g0.shape[0]),interpolation=cv2.INTER_AREA);z=cv2.cvtColor(p1[...,:3],cv2.COLOR_BGR2GRAY);ok=(p1[...,3]>240)&(g0[...,3]>240);T=np.zeros((256,3));xs=np.arange(256)
    for k in range(3):cf=np.polyfit(z[ok].astype(float),g0[...,k][ok].astype(float),3);T[:,k]=np.polyval(cf,xs)
    s=cv2.resize(f,(w//2,h//2),interpolation=cv2.INTER_AREA);gz=cv2.cvtColor(s[...,:3],cv2.COLOR_BGR2GRAY);gv=np.dstack([T[gz],s[...,3]]).clip(0,255).astype(np.uint8);gv[-g0.shape[0]+8:]=g0[8:]
    grava(f,C/f'{n}@2.webp',88);grava(s,C/f'{n}.webp',86);grava(gv,C/f'{n}-grav.webp',84);M[n]=(w//2,h//2);print(n,W,H,'→',w,h)
subprocess.run([sys.executable,str(R/'docs/gerar_esbocos.py'),*ALVO],check=True)
F=R/'assets/js/animum-civitas.js';q=F.read_text(encoding='utf-8')
for n,(w,h) in M.items():q=re.sub(r'(\["'+n+r'","[^"]*",)\d+,\d+',lambda m:m.group(1)+f'{w},{h}',q)
F.write_text(q,encoding='utf-8')
