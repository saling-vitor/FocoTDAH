"""Mede a lajinha de chão que cada obra traz embaixo, para as cenas com rua assentarem a obra direto no chão delas.
Uso: python docs/achar_bases.py   → grava a lista no fim de assets/js/animum-janelas.js (rode depois de achar_janelas.py) (requer opencv-python, numpy).
O número é a parte da altura do desenho, em milésimos, que é só laje. Obra sem laje fica fora da lista."""
import cv2,json,numpy as np
from pathlib import Path
R=Path(__file__).resolve().parents[1];C=R/'assets/animum/civ';S={}
def base(d):
    H,W=d.shape[:2];a=d[...,3]>140;c=d[...,:3].astype(np.float32)@np.array([.114,.587,.299],np.float32)
    ys=np.where(a.any(1))[0];y1=ys[-1];lim=int(H*.2)+16
    # faixa de baixo: linhas cheias de ponta a ponta, com a mesma largura
    larg=lambda y:(lambda x:(x[0],x[-1],len(x)) if len(x) else (0,0,0))(np.where(a[y])[0])
    q=[larg(y) for y in range(y1,max(0,y1-lim),-1)]
    W0=max(z[1]-z[0] for z in q[:max(4,int(.03*H))]);
    if W0<W*.5:return 0,'estreita'
    ult=0
    for i,(e,f,n) in enumerate(q):
        if f-e>=W0*.965 and n>=(f-e)*.965:ult=i
        elif i>6:break
    # linha escura do contorno de cima da laje, a mais alta e contínua dentro da faixa
    e,f,_=max(q[:max(6,ult)],key=lambda z:z[1]-z[0]);esc=[]
    for i in range(6,min(ult+7,len(q))):
        y=y1-i;l=c[y,e+4:f-3];m=a[y,e+4:f-3];esc.append(((l<95)&m).mean())
    best=max(range(len(esc)),key=lambda k:esc[k]) if esc else 0
    if esc and esc[best]>.5:
        k=best
        while k+1<len(esc) and esc[k+1]>.35:k+=1   # sobe até o alto do contorno
        return (y1-(y1-(k+6))+ (H-1-y1)),'linha %.2f'%esc[best]
    return ult+(H-1-y1),'largura'
if __name__=='__main__':
    T={}
    for f in sorted(C.glob('*@2.webp')):
        i=f.stem[:-2]
        if i.endswith(('-esb','-risco')) or not i[0].isdigit():continue
        d=cv2.imread(str(f),-1)
        if d is None or d.shape[2]<4:continue
        n,m=base(d);k=n/d.shape[0];T[i]=(round(k*1000),m)
        if .008<k<.2:S[i]=round(k*1000)
    J=R/'assets/js/animum-janelas.js';t=J.read_text(encoding='utf-8').split('/* laje de chão')[0]
    J.write_text(t+"/* laje de chão de cada obra, em milésimos da altura: as cenas com rua não a desenham. Gerado por docs/achar_bases.py */\nwindow.AnimumBases="+json.dumps(S,separators=(',',':'))+';\n',encoding='utf-8')
    json.dump(T,open('/tmp/bases.json','w'));print(len(T),'obras,',len(S),'com laje')
