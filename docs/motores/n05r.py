"""A régua nas peças pequenas: pessoa 1,70 m. Cada obra diz quantas unidades do desenho valem um metro (m) e a gente entra nesse tamanho.
t troca quem estava pintado: {ordem: (x, pé, o que faz, lado, mais)}; None tira. fora apaga acessórios que pertenciam à figura antiga."""
import kit2
from kit2 import *
from kit2 import F,PL,_it
import n05,n05c,n50,n90d
from n05 import flor,arb
K='K'
def pes(o,x,b,h,c=AZ,ato='',d=1,pe=None,**k):                            # gente com tamanho certo, sentada quando o que faz pede; pe = altura do balcão que esconde as pernas
  if pe is None and ato in('','conversa','celular','cafe','livro','camera','senta'):
    for bx,by,bw in o.__dict__.get('bcs',[]):
      if bw>12 and bx-3<=x<=bx+bw+3 and -26<=b-by<=6:
        x=kit2.lugar_(o,bx,by,bw,x,h/27);b=by;ato='senta'
        if x is None:return
        break
  o.ato=(ato,d);o.sit=ato in('senta','le','mesa','joga');o.__dict__.setdefault('folga',[]).append((x-h*(.36 if ato!='mochila' else .46),b-h*(.98 if o.sit else 1.14),x+h*.36))
  try:
    if pe is None:O.gen_(o,x,b,c,h/27,**k)
    else:o.atras(x,b,c,h/27,pe)
  finally:o.ato=None;o.sit=0
O.pes=pes
def atras(o,x,b,c,n,pe):
  y=int(round(pe*S));bx=o.im.crop((0,y,o.im.width,o.im.height));o.fr=1;O.gen_(o,x,b,c,n);o.fr=0;o.im.paste(bx,(0,y))
O.atras=atras
def com(n,m=None,t={},mais=None,fora=None,bic=None,car=None,antes={},cri=(),semcor=(),h=None,semban=0):
  n='05-'+n if n[0] not in'0123456789' else n;f,piso=F[n]
  def g(o,b,C,W):
    P=(h or 1.7*(m or 0));i=[0];ib=[0];ic=[0];p0,l0=o.p,o.l;R=fora(b,C,W) if fora else []
    dentro=lambda pts:any(all(x0<=x<=x1 and y0<=y<=y1 for x,y in pts) for x0,y0,x1,y1 in R)
    def p(pts,cor,*a,**k):
      if dentro(pts) or tuple(cor)[:3] in semcor and max(y for _,y in pts)>b-9:return
      p0(pts,cor,*a,**k)
    def l(pts,*a,**k):
      if not dentro(pts):l0(pts,*a,**k)
    T=t(b,C,W) if callable(t) else t;A=antes(b,C,W) if callable(antes) else antes
    def ge(x,y,c=AZ,s=1,*a,**k):
      q=i[0];i[0]+=1
      if a and a[0]!=PL or k.get('pele',PL)!=PL:return O.gen_(o,x,y,c,s,*a,**k)
      if q in A:A[q](o)
      v=T.get(q,0)
      if v is None:return
      if v==K:return O.gen_(o,x,y,c,s,*a,**k)
      if v:
        x,y,ato,d=v[:4];e=v[4] if len(v)>4 else {};o.pes(x,y,e.get('h',P*(.68 if q in cri else 1)),e.get('c',c),ato,d,e.get('pe'))
      elif P:o.pes(x,y,P*(.68 if q in cri or s<.8 else 1),c)
      else:O.gen(o,x,y,c,s,*a,**k)
    def bi(x,y,s=1,c=VM):
      q=ib[0];ib[0]+=1;v=(bic or {}).get(q,0)
      if v is None:return
      if v:x,s=v
      O.bic(o,x,y,s,c)
    def ca(x,y,s=1,c=VM):
      q=ic[0];ic[0]+=1;v=(car or {}).get(q,0)
      if v is None:return
      if v:x,s=v
      O.car(o,x,y,s,c)
    o.p=p;o.l=l;o.gen=ge;o.gen_=ge;o.bic=bi;o.car=ca
    if semban:o.ban_=lambda *a:None
    try:f(o,b,C,W)
    finally:
      if semban:del o.ban_
      o.p=p0;o.l=l0;del o.gen,o.gen_,o.bic,o.car
    if mais:mais(o,b,C,W)
  F[n]=(g,piso)
com('parada-de-onibus',51,lambda b,C,W:{0:(58,b-2,'senta',1),1:(102,b-2,'celular',-1),2:(10,b-2,'mochila',1)})
com('pergolado',51,lambda b,C,W:{0:(C-66,b-4,'conversa',1),1:(C+66,b-4,'cafe',-1)})
com('poste-de-iluminacao',52,lambda b,C,W:{0:(C-62,b,'celular',1)})
com('relogio-de-sol',61,lambda b,C,W:{0:(C-104,b,'conversa',1),1:(C+106,b,'camera',-1)})
com('totem-informativo',82,lambda b,C,W:{0:(C-74,b,'mochila',1),1:(C+78,b,'celular',-1)},fora=lambda b,C,W:[(C-70,b-30,C-54,b-5),(C+44,b-33,C+61,b-18)])
com('marco-quilometrico',44,lambda b,C,W:{0:(C-76,b,'mochila',1)},fora=lambda b,C,W:[(C-69,b-33,C-54,b-11),(C-52,b-32,C-37,b-20)])
com('mesa-de-xadrez',67,lambda b,C,W:{0:(36,b-3,'joga',1),1:(188,b-3,'joga',-1),2:(W-14,b-3,'conversa',-1)},fora=lambda b,C,W:[(W-90,b-130,W+30,b-2.5)])
com('floreira',70,lambda b,C,W:{0:(126,b-2,'rega',1)},fora=lambda b,C,W:[(C+5,b-33,C+23,b-17),(C-3,b-36,C+11,b-22)])
com('bebedouro',88,lambda b,C,W:{0:(C+72,b,'conversa',-1)},fora=lambda b,C,W:[(C-80,b-36,C-37,b+1)],mais=lambda o,b,C,W:o.pes(C-60,b,98,AM,'acena',1))
com('cabine-telefonica',68,lambda b,C,W:{0:(C-3,b-14,'celular',1,{'h':112}),1:(C-68,b,'le_pe',1)})
com('carrinho-de-pipoca',77,lambda b,C,W:{0:(C+82,b-2,'conversa',-1),1:(C-74,b-2,'sacola',1)},fora=lambda b,C,W:[(C-62,b-36,C-47,b-18)])
com('coluna-de-anuncios',58,lambda b,C,W:{0:K,1:(C-62,b,'camera',1),2:(C+62,b,'celular',-1)})
com('comedouro-de-passaros',68,lambda b,C,W:{0:(C-46,b,'acena',1)})
com('relogio-urbano',58,lambda b,C,W:{0:(C-58,b,'pasta',1)})
com('quiosque',47,lambda b,C,W:{0:(C-18,b-2,'barista',1,{'pe':b-45}),1:(C+22,b-2,'conversa',-1,{'pe':b-45}),2:(4,b,'sacola',1)})
com('banca-de-frutas',53,lambda b,C,W:{0:(C-16,b-2,'conversa',1,{'pe':b-51}),1:(C+36,b-2,'barista',-1,{'pe':b-51}),2:(6,b,'sacola',1)},fora=lambda b,C,W:[(16,b-21,30,b-5)])
com('barraca-de-feira',52,lambda b,C,W:{0:(C-10,b-2,'conversa',-1,{'pe':b-43}),1:(C+34,b-2,'barista',1,{'pe':b-43}),2:(2,b,'sacola',1),3:(W-2,b,'celular',-1)})
com('chafariz',56,lambda b,C,W:{0:(W-8,b,'camera',-1)})
com('busto-em-pedestal',62,lambda b,C,W:{0:(C-82,b,'le_pe',1),1:(C+82,b,'camera',-1)})
com('fonte-circular',42,lambda b,C,W:{0:(8,b+2,'conversa',1),1:(W-10,b+2,'celular',-1)})
com('banco-publico',100,lambda b,C,W:{0:(C-30,b-3,'le',1)},fora=lambda b,C,W:[(C-49,b-59,C-19,b-39),(W-46,b-160,W+8,b-1)])
com('bicicletario',48,lambda b,C,W:{0:(W-4,b,'celular',-1)},bic={1:(84,2.4),2:None,3:(176,2.4),4:None})
com('estacao-de-bicicletas',45,lambda b,C,W:{0:(W-80,b-7,'celular',1)},bic={0:(58,2.25),1:None,2:(142,2.25),3:None})
com('paraciclo',42,lambda b,C,W:{0:(0,b-2,'celular',1)},bic={0:(52,2.1),1:(132,2.1)})
def carga(o,b,C,W):
  X=66;o.r(X-13,b-66,26,63,VD,3,2.1);o.r(X-9,b-60,18,14,NO,1.2,1.3);o.l([(X-6,b-52),(X-2,b-56),(X+1,b-53),(X+6,b-57)],1.5,(140,230,170));o.p([(X+2,b-41),(X-5,b-29),(X-1,b-29),(X-2,b-18),(X+6,b-32),(X+1,b-32)],AM,1.2,1.3);o.ll([(X+13,b-42),(X+24,b-34),(X+30,b-20),(X+42,b-20)],2.2,PR,.8)
com('estacao-de-recarga',31,lambda b,C,W:{0:(40,b-2,'celular',1)},car={0:(162,2.16)},antes=lambda b,C,W:{0:lambda o:None},mais=lambda o,b,C,W:carga(o,b,C,W),fora=lambda b,C,W:[(48,b-90,120,b-2)])
com('food-truck',41,lambda b,C,W:{0:(76,b-5,'barista',1,{'pe':b-53}),1:(126,b-5,'conversa',-1,{'pe':b-53}),2:(6,b-1,'sacola',1)})
com('ponto-de-taxi',33,lambda b,C,W:{0:(42,b-1,'senta',1),1:(74,b-1,'celular',-1),2:(108,b,'conversa',1)})
com('abrigo-de-bonde',37,lambda b,C,W:{**{i:(W-118+i*24,b-7-57+36,'',1,{'pe':b-7-57,'h':58}) for i in range(4)},4:(50,b-9,'senta',1,{'h':60}),5:(88,b-9,'senta',-1,{'h':60}),6:(8,b-7,'celular',1)})
com('estufa-de-vidro',30);com('gazebo',32);com('pavilhao-de-flores',36);com('portal-de-praca',32);com('portal-de-parque',32,cri=(1,),semcor=(BC,));com('vaso-monumental',52)
com('parque-infantil',38,lambda b,C,W:{0:(40,b-15,'senta',1,{'h':42}),1:(66,b-15,'senta',1,{'h':42}),2:(148,b-62,'acena',1,{'h':42}),3:(196,b-30,'senta',1,{'h':38}),4:(108,b,'conversa',1)})
com('carrossel',44,lambda b,C,W:{i:(x,b-y+4,'senta',1,{'h':46}) for i,(x,y) in enumerate(((C-80,46),(C+32,44),(C+82,62)))})
com('jardim-urbano',32,lambda b,C,W:{0:(C-46,b-3,'rega',1)},fora=lambda b,C,W:[(C-33,b-27,C-11,b-12),(C-26,b-22,C+42,b-5)],semcor=(BC,))
com('caramanchao',60,lambda b,C,W:{0:(C-20,b-4,'senta',1),1:(C+22,b-4,'senta',-1)},semban=1,semcor=(BC,),antes=lambda b,C,W:{0:lambda o:[o.r(C-44,b-e,88,5,MD,1.2,1.5) for e in(60,50)]+[o.r(q,b-62,5,58,FE,1,1.4) for q in(C-40,C+35)]+[o.r(C-46,b-33,92,6,MD,1.4,1.6)]})
com('cerca-viva-com-portao',31,semcor=(BC,));com('estatua-equestre',35,cri=(1,));com('portico-urbano',29,cri=(2,));com('espelho-de-agua',27,cri=(2,))
com('academia-ao-ar-livre',38,lambda b,C,W:{0:(90,b-17,'barra',1,{'h':60}),1:(138,b,'conversa',1),2:(202,b,'senta',1,{'h':60}),3:(260,b-6,'senta',-1,{'h':60}),4:(36,b,'corre',1)},fora=lambda b,C,W:[(74,b-73.5,106,b-47),(76,b-48,104,b+1)])
com('passarela',23,car={0:(84,1.75)},fora=lambda b,C,W:[(160,b-46,232,b)],mais=lambda o,b,C,W:O.car(o,186,b-1,1.75,TQ))
com('pavilhao-aberto',24,lambda b,C,W:{4:(C-2,b-9,'violao',1)},fora=lambda b,C,W:[(C-3,b-30,C+13,b-8)])
com('labirinto-de-sebes',20) if 0 else None
# ---------- piso em perspectiva vira vista de frente: tudo pisa na mesma linha ----------
def ref(n,piso=None):
  def d(f):F[n]=(f,F[n][1] if piso is None else piso);return f
  return d
@ref('05-alameda')
def _(o,b,C,W):
  for d,s,k in((-108,2.3,0),(-36,2.1,1),(36,2.1,0),(108,2.3,1)):arv(o,C+d,b-3,s,(VE,(120,160,80))[k],(VD2,(170,196,100))[k])
  o.r(4,b-4,W-8,5,(214,186,140),1.2,1.6)
  for q in(-72,0,72):poste(o,C+q,b-4,86)
  o.r(C-104,b-17,44,3.6,MD,1,1.3);[o.r(C-104,b-e,44,3.2,MD,.8,1.2) for e in(30,24)];[o.r(q,b-31,3,28,FE,.6,1.2) for q in(C-100,C-67)];o.pes(C-90,b-4,45,LL,'le',1);o.pes(C-26,b-4,48,VM,'cao',1);o.pes(C+34,b-4,48,AZ,'casal',-1);o.pes(C+96,b-4,48,OC,'celular',-1)
@ref('05-lago-de-carpas')
def _(o,b,C,W):                                                          # o tanque em corte, como num aquário de jardim
  o.r(24,b-30,W-48,30,CO,2.4,2.1);o.r(31,b-26,W-62,21,AG,1.8,1.5);o.r(31,b-26,W-62,4,cla(AG,.4),.4,.6)
  [n05.peixe(o,x,b-e,s,c) for x,e,s,c in((62,12,1.1,LJ),(104,16,.95,VM),(146,11,1.1,BR),(190,16,.95,LJ),(228,12,.9,AM)) if x<W-50];[o.e(x,b-26,9,2.6,VD2,.8,1.1) or flor(o,x,b-29,3.2,RS) for x in(84,168,W-66)]
  o.ll([(20,b-2),(16,b-40),(32,b-66)],6,MD2,1.8);[o.e(a,b-e,r,r*.74,c,2.6,1.6) for a,e,r,c in((2,72,19,RS),(30,84,24,(244,180,194)),(56,74,19,RS),(18,96,15,RS))];X=W-14;o.r(X-15,b-8,30,8,CO,1.4,1.6);o.r(X-4.6,b-34,9.2,27,CO,1.2,1.4);o.r(X-10,b-50,20,16,IN,1,1.4);o.p([(X-23,b-48),(X-8,b-62),(X+8,b-62),(X+23,b-48)],C2,1.8,1.7);o.e(X,b-64,3,3,C2,1,1.2)
  o.pes(C-24,b-30,52,(110,90,160),'conversa',1);o.pes(C+12,b-30,36,VM,'acena',-1)
@ref('05-semaforo-e-faixa')
def _(o,b,C,W):
  o.r(38,b-7,W-76,8,(74,70,80),1.4,1.7);[o.r(56+i*22,b-6,13,5.6,BR,.4,.6) for i in range(int((W-110)//22)+1)]
  def sm(x,y,l):o.r(x-10,y,20,50,PR,2.4,1.9);[o.e(x,y+10+k*15,5.6,5.6,((222,70,62),(246,196,70),(90,200,120))[k] if k==l else (74,66,62),1.2,1.2) or o.p([(x-7,y+5+k*15),(x,y+1+k*15),(x+7,y+5+k*15)],PR,.2,.5) for k in range(3)]
  o.r(23,b-168,8,167,FE,2,1.9);o.r(17,b-10,20,10,FE,1.6,1.6);o.ll([(27,b-164),(120,b-164)],5,FE,1.8);[o.r(x-2,b-164,4,8,FE,.5,1) for x in(70,114)];sm(70,b-158,0);sm(114,b-158,0);o.r(W-31,b-116,6,115,FE,1.6,1.8);o.r(W-37,b-10,18,10,FE,1.6,1.6);o.r(W-42,b-112,28,30,PR,2.2,1.9);o.e(W-28,b-103,3,3.2,(110,230,140),.4,.6);o.ll([(W-28,b-100),(W-28,b-92),(W-32,b-86)],2,(110,230,140),.6);o.ll([(W-28,b-92),(W-24,b-86)],2,(110,230,140),.6)
  o.r(W-60,b-140,34,16,AZ,1.6,1.7);o.l([(W-54,b-132),(W-32,b-132)],1.8,BR);o.r(W-30.4,b-140,4,30,FE,.6,1.2)
  o.pes(78,b-6,56,VM,'sacola',1);o.pes(C-6,b-6,56,AM,'crianca',1);o.pes(C+48,b-6,56,AZ,'mochila',-1);o.pes(4,b,56,LL,'celular',1);o.pes(W-2,b,56,OC,'bengala',-1)
@ref('05-quadra-de-basquete')
def _(o,b,C,W):
  o.r(6,b-7,W-12,8,(204,104,70),1.6,1.9);o.l([(12,b-4.6),(W-12,b-4.6)],1.4,CR)
  y=b-100;[o.r(30+i*(W-64)/6,y,4,94,FE,.8,1.4) for i in range(7)];o.ll([(30,y+2),(W-30,y+2)],2.6,FE,1.3);[o.l([(32+i*9,y+4),(32+i*9+min(86,W-64-i*9),y+4+min(86,W-64-i*9))],.7,(170,176,186,150)) for i in range(int((W-66)//9))];[o.l([(32+i*9,y+4),(32+i*9-min(86,i*9),y+4+min(86,i*9))],.7,(170,176,186,150)) for i in range(1,int((W-62)//9))]
  for s in(-1,1):
    X=lambda a:C+s*(W/2-a);o.r(X(18)-4,b-124,8,118,AZ,1.8,1.9);o.ll([(X(18),b-116),(X(40),b-128)],4.6,AZ,1.6);o.ll([(X(18),b-98),(X(38),b-114)],3,AZ,1.3);o.p([(X(38),b-150),(X(45),b-148),(X(45),b-106),(X(38),b-108)],BR,1.8,1.9);o.ll([(X(45),b-114),(X(62),b-114)],3,LJ,1.3);[o.l([(X(47+k*4.6),b-112),(X(50+k*3),b-99)],1,BR) for k in range(4)];[o.l([(X(48),b-108+k*4),(X(60-k*.8),b-108+k*4)],.9,BR) for k in range(3)]
  o.pes(C-24,b-7,62,VM,'basquete',1);o.pes(C+26,b-7,62,AZ,'acena',-1);o.pes(C+80,b-7,62,AZ,'corre',-1);o.pes(C-78,b-7,62,VM,'corre',1)
@ref('05-calcadao-de-ondas')
def _(o,b,C,W):                                                          # o mar no fundo, o calçadão de frente
  o.r(10,b-34,W-20,22,(84,170,206),1.8,1.9);[o.l([(24+i*46+(j%2)*18+q,b-29+j*6+math.sin(q/6)*1.2) for q in range(0,24,3)],1.4,BR+(220,)) for j in range(2) for i in range(int((W-50)//46))]
  palm(o,34,b-12,112,1.45);palm(o,W-30,b-12,118,1.5);palm(o,W-66,b-12,86,1.1);o.r(6,b-14,W-12,14,CR,1.6,1.9);o.p([(8+q,b-10+2.6*math.sin(q/7)) for q in range(0,int(W-16),2)]+[(8+q,b-5.4+2.6*math.sin(q/7)) for q in range(int(W-16),-1,-2)],(58,54,62),.2,.2)
  X=C-8;o.r(X-1.6,b-82,3.2,70,BR,.6,1.2);[o.p([(X-34+k*11.4,b-66),(X,b-90),(X-34+(k+1)*11.4,b-66)],(VM,BR)[k%2],1,1.1) for k in range(6)];q=X+8;o.p([(q,b-24),(q+30,b-24),(q+42,b-42),(q+46,b-40),(q+36,b-19),(q,b-19)],AM,1.4,1.5);[o.r(q+d,b-20,2.6,7,MD,.4,1) for d in(3,29)]
  X=C-76;o.r(X-17,b-40,34,20,VE,1.8,1.7);o.r(X-19,b-45,38,6,BR,1,1.3);[o.e(X-10+k*10,b-50,5.4,5.6,(140,190,90),1,1.1) for k in range(3)];[o.e(X+d,b-17,5,5,PR,.8,1.2) for d in(-10,10)]
  o.pes(C-48,b-13,48,BR,'conversa',-1);o.pes(C-22,b-13,48,PL,'celular',1,calca=AZ);o.pes(C+62,b-13,48,VM,'casal',-1)
@ref('50-centro-esportivo')
def _(o,b,C,W):                                                          # arquibancada e campo vistos de frente
  for q in(18,W-18):o.r(q-3,b-226,6,224,FE,1.6,1.8);o.r(q-18,b-244,36,22,FE,2,1.9);[o.e(q-11+i*11,b-238+k*10,4,4,(255,246,200),.9,1) for i in range(3) for k in(0,1)]
  x=36;w=W-72;o.r(x,b-150,w,146,CO,3.4,2.3);cs=(VM,AZ,OC,VD,BR,LL,TQ)
  for k in range(5):
    y=b-134+k*19;o.r(x+4,y+8,w-8,9,cla(CO,.25),1,1.3);n=int((w-26)//15)
    for i in range(n):
      if (i*5+k*3)%8 and abs(x+16+i*15-C)>9:o.gen_(x+16+i*15,y+17,cs[(i*3+k*2)%7],.66);o.r(x+16+i*15-5,y+9.6,10,7,cla(CO,.25),0,0)
  o.r(C-8,b-128,16,96,C2,1,1.4);[o.l([(C-7,b-122+k*6),(C+7,b-122+k*6)],1,esc(CO,.7)) for k in range(15)]
  [o.r(q,b-178,5,30,FE,1,1.5) for q in(x+8,C-2.5,x+w-13)];o.r(x-12,b-190,w+24,14,TQ,3,2.2);[o.l([(x-6+i*(w+12)/14,b-188),(x-6+i*(w+12)/14,b-178)],1.1,esc(TQ,.65)) for i in range(1,14)]
  o.r(x-2,b-40,w+4,6,BR,1.2,1.5);o.r(x,b-35,w,28,(66,120,170),1.6,1.7);[o.r(x+10+i*(w-14)/5,b-31,(w-14)/5-8,19,(VM,AM,BR,VD,LJ)[i],1.2,1.3) or o.l([(x+16+i*(w-14)/5,b-21.500),(x+(i+1)*(w-14)/5-4,b-21.500)],2,(BR,PR,PR,BR,BR)[i]) for i in range(5)]
  o.r(4,b-8,W-8,9,(92,170,96),1.6,2);o.l([(10,b-6),(W-10,b-6)],1.4,BR)
  for s in(-1,1):X=C+s*(W/2-24);o.ll([(X,b-8),(X,b-46),(X-s*18,b-46)],2.6,BR,1.2);[o.l([(X-s*k*4.4,b-45),(X-s*k*2,b-9)],.8,BR+(190,)) for k in range(1,4)]
  for q,c,a,d in((C-78,VM,'corre',1),(C-30,AZ,'corre',1),(C+22,VM,'chuta',1),(C+72,AZ,'acena',-1)):o.pes(q,b-7,34,c,a,d)
  o.e(C+38,b-11,4,4,BR,1,1.1)
@ref('90-aleia-das-palmeiras')
def _(o,b,C,W):                                                          # a aleia de lado: palmeiras imperiais em fila, todas no mesmo chão
  [o.e(x,b-10,r,h,c,3,1.8) for x,r,h,c in((30,44,34,VE),(96,50,46,VD),(W/2,60,40,VE),(W-96,50,46,VD),(W-30,44,34,VE))];n=8
  for i in range(n):
    x=20+i*(W-40)/(n-1)
    if abs(x-C)<34:continue
    H=226+(i*37)%14;o.p([(x-7,b-3),(x-5.4,b-40),(x-4.4,b-H*.8),(x+4.4,b-H*.8),(x+5.4,b-40),(x+7,b-3)],(222,212,190),2.6,1.9);[o.l([(x-5,b-22-k*H*.085),(x+5,b-22-k*H*.085)],.9,(150,138,112)) for k in range(9)];o.p([(x-4.6,b-H*.8),(x-5.6,b-H*.87),(x-2,b-H*.93),(x+2,b-H*.93),(x+5.6,b-H*.87),(x+4.6,b-H*.8)],VD2,1.6,1.6)
    y=b-H*.93
    for k,a in enumerate((-172,-8,-150,-30,-122,-58,-90)):               # folhas longas que sobem e caem
      r=math.radians(a);cx_,cy_=x+math.cos(r)*20,y+math.sin(r)*17-5;fx_,fy_=x+math.cos(r)*(33 if a!=-90 else 8),y+math.sin(r)*12+(16 if abs(a+90)>50 else 2);Q=[((1-u)**2*x+2*(1-u)*u*cx_+u*u*fx_,(1-u)**2*y+2*(1-u)*u*cy_+u*u*fy_) for u in[q/8 for q in range(9)]];g=lambda u:4.6*math.sin(math.pi*min(1,u*.92+.08))
      o.p([(p,q-g(n_/8)*.45) for n_,(p,q) in enumerate(Q)]+[(p,q+g(n_/8)) for n_,(p,q) in list(enumerate(Q))[::-1]],(VE,VD2)[k%2],1.6,1.5)
  o.r(4,b-5,W-8,6,(214,186,140),1.2,1.7);P=(206,196,178);o.r(C-46,b-16,92,13,P,2.4,2);o.r(C-41,b-17,82,4,AG,.8,1.1);o.p([(C-7,b-16),(C-4,b-44),(C+4,b-44),(C+7,b-16)],P,1.8,1.7);o.p([(C-28,b-52),(C-20,b-43),(C+20,b-43),(C+28,b-52)],P,2,1.8);o.r(C-24,b-54,48,3.6,AG,.6,1);o.p([(C-4,b-52),(C-3,b-72),(C+3,b-72),(C+4,b-52)],P,1.4,1.5);o.p([(C-14,b-79),(C-9,b-71),(C+9,b-71),(C+14,b-79)],P,1.4,1.6);o.p([(C-3,b-79),(C,b-92),(C+3,b-79)],P,1,1.4)
  for s in(-1,1):
    for x0,y0,x1,y1,h in((2,90,22,54,8),(20,52,38,18,8)):T=[(C+s*(x0+(x1-x0)*t/10),b-(y0+(y1-y0)*t/10)-h*4*(t/10)*(1-t/10)) for t in range(11)];o.l(T,2.4,(150,204,232,230));o.l(T,1,(240,250,255,240))
  o.ban_(C-108,b-4,34);o.pes(C-92,b-4,29,LL,'senta',1);o.pes(C-62,b-4,30,VM,'casal',1);o.pes(C+66,b-4,30,AZ,'camera',-1);o.pes(C+110,b-4,30,OC,'crianca',-1);o.pes(24,b-4,30,VD,'cao',1)
@ref('50-alto-da-se-de-olinda')
def _(o,b,C,W):                                                          # a Sé assentada no alto do morro, com muro de arrimo e escadaria
  f=(214,150,92);o.p([(4,b),(20,b-40),(58,b-66),(98,b-92),(W-98,b-92),(W-58,b-66),(W-20,b-40),(W-4,b)],VE,4,2.2);[o.e(x,b-y,9,7,VD2,2,1.3) for x,y in((48,62),(74,78),(W-74,78),(W-48,62),(30,46),(W-30,46))];o.par(C-66,b-96,132,14,PE,'pedra')
  palm(o,34,b-46,58,1.2);palm(o,W-32,b-46,58,1.2);palm(o,W-66,b-72,44,1);y=b-96
  for s in(-1,1):x=C+s*48-12;o.par(x,y-92,24,92,CR);o.arco(x+6,y-84,12,22,PR,1,1.4);o.r(x-3,y-97,30,6,LT,1.4,1.6);o.p([(x-1,y-97),(x+12,y-128),(x+25,y-97)],TE,3,2.1);o.l([(x+12,y-128),(x+12,y-140)],2.4,MD2);o.l([(x+7,y-136),(x+17,y-136)],2.2,MD2)
  o.par(C-36,y-70,72,70,CR);o.p([(C-38,y-68),(C,y-100),(C+38,y-68)],CR,2.8,2.2);o.r(C-38,y-71,76,5,LT,1.2,1.5);o.l([(C,y-100),(C,y-112)],2.4,MD2);o.l([(C-5,y-108),(C+5,y-108)],2.2,MD2);[o.jl(C+d-6,y-58,12,18,LT,arco=1,luz=d>0,sob=0) for d in(-18,18)];o.prt(C-9,y,18,30,VD,1,LT)
  n=6;q=(W-44)/n
  for i in range(n):
    x=10+i*q+(24 if i>=n/2 else 0);h=50+(i*17)%13;c=((92,130,200),(236,190,110),(226,140,120),(150,190,150),(240,220,180),(110,150,210))[i];o.par(x,b-h,q-1,h,c);o.tel(x+1,x+q-2,b-h,11,4,TE);[o.jl(x+4+k*(q-20),b-h+10,9,13,CR,arco=1,luz=(i+k)%2,sob=0) for k in(0,1)] if q>28 else 0;o.prt(x+q/2-6.5,b,13,25,(AZ,VD,MD2)[i%3],1,CR)
  [o.r(C-12,b-(k+1)*8.6,24,9,cla(PE,.2) if k%2 else PE,1,1.4) for k in range(10)]
  o.pes(C-1,b-26,20,VM,'mochila',1);o.pes(28,b,21,TQ,'conversa',1);o.pes(W-30,b,21,AZ,'camera',-1);o.pes(W-78,b,21,OC,'sacola',-1);o.pes(78,b,21,LL,'celular',1)
