"""Obras das datas: só entram na cidade no mês da festa."""
import kit2
from kit2 import *
from kit2 import F,TAM
import n05r
from n05 import flor,arb
NV=(250,248,240);CH=(108,66,44)
def d(n,W,H,piso=None):TAM[n]=(W,H);return ob(n,piso) if piso else ob(n)
def varal(o,x0,y0,x1,y1,n,cs,flecha=14,h=8):
  P=lambda u:(x0+(x1-x0)*u,y0+(y1-y0)*u+flecha*4*u*(1-u));o.l([P(i/16) for i in range(17)],1.2,OUT)
  for i in range(n):
    a,b_=P((i+.12)/n),P((i+.88)/n);m=(a[0]+b_[0])/2;o.p([(a[0],a[1]),(b_[0],b_[1]),(b_[0],b_[1]+h),(m,a[1]+h*.62),(a[0],a[1]+h)],cs[i%len(cs)],.5,.9)
def lampadas(o,P,n,cs=((255,214,110),(222,80,64),(110,190,120),(110,160,220))):
  import bisect
  o.l(P,1,OUT)
  for i in range(n):
    u=i/(n-1)*(len(P)-1);k=min(int(u),len(P)-2);f=u-k;o.e(P[k][0]+(P[k+1][0]-P[k][0])*f,P[k][1]+(P[k+1][1]-P[k][1])*f+2.4,2.2,2.6,cs[i%len(cs)],.5,.8)
@d('f01-virada-na-praia',300,220)
def _(o,b,C,W):                                                          # Ano-Novo: palco na areia, mar atrás
  o.r(6,b-30,W-12,18,(84,150,190),1.6,1.8);o.r(4,b-14,W-8,15,(236,210,160),1.6,2);y=b-14
  o.r(C-74,y-24,148,24,(74,62,96),2.4,2.1);[o.r(C-70+i*24,y-20,20,16,(96,82,124),1,1.2) for i in range(6)]
  for s in(-1,1):x=C+s*70-5;o.r(x,y-124,10,100,CO,1.6,1.8);[o.l([(x+1,y-34-k*11),(x+9,y-44-k*11)],1.2,OUT) for k in range(8)]
  o.r(C-60,y-104,120,80,NO,2,1.8);o.p([(C-86,y-120)]+[(C-86+172*i/16,y-122-26*math.sin(i/16*math.pi)) for i in range(17)]+[(C+86,y-120)],BR,3,2.2);o.r(C-48,y-96,96,34,(30,34,66),1.4,1.4)
  o.e(C,y-78,22,22,AM,2.4,1.9);o.e(C,y-78,17.5,17.5,(250,246,232),1,1.2);[o.l([(C+14.5*math.cos(a),y-78+14.5*math.sin(a)),(C+16*math.cos(a),y-78+16*math.sin(a))],1.4,PR) for a in[k*math.pi/6 for k in range(12)]];o.l([(C,y-78),(C,y-90)],2.6,PR);o.l([(C,y-78),(C-1.2,y-93)],1.6,PR);[o.p([(C+q+6*math.cos(k*math.pi/5-1.57)*(1 if k%2==0 else .45),y-80+6*math.sin(k*math.pi/5-1.57)*(1 if k%2==0 else .45)) for k in range(10)],AM,.8,.9) for q in(-36,36)]
  [o.p([(C+q-5,y-108),(C+q+5,y-108),(C+q+12,y-62),(C+q-12,y-62)],(250,236,170),0,0) for q in()]
  o.pes(C-30,y-24,32,VM,'canta',1);o.pes(C+6,y-24,32,AM,'violao',-1);o.pes(C+36,y-24,32,TQ,'tambor',-1);palm(o,26,y+4,104,1.3);palm(o,W-24,y+4,112,1.35)
  o.pes(52,y+10,32,BR,'casal',1);o.pes(86,y+12,32,BR,'acena',1);o.pes(W-88,y+12,32,BR,'acena',-1);o.pes(W-56,y+10,32,BR,'cafe',-1)
@d('f02-carro-de-carnaval',300,230)
def _(o,b,C,W):                                                          # Carnaval: carro alegórico
  o.r(18,b-40,W-36,30,(150,66,140),3,2.3);[o.p([(20+i*22,b-12),(31+i*22,b-30),(42+i*22,b-12)],(AM,TQ,RO)[i%3],1.2,1.3) for i in range(12)];o.r(14,b-46,W-28,9,LT,2,2);[o.e(q,b-9,9,9,PR,1.6,1.8) or o.e(q,b-9,4,4,CO,.8,1) for q in(58,96,W-96,W-58)]
  o.r(48,b-78,W-96,34,(66,140,150),3,2.2);o.r(42,b-84,W-84,8,LT,2,1.9);[o.e(62+i*22,b-60,7,7,(AM,RO,VD,LJ)[i%4],1.6,1.5) for i in range(int((W-110)//22)+1)];o.r(96,b-112,W-192,30,VM,3,2.2);o.r(90,b-118,W-180,8,LT,2,1.9)
  for i in range(9):                                                     # a cauda do pavão
    a=math.radians(-168+i*19.5);x,y=C+math.cos(a)*78,b-122+math.sin(a)*84;n=(-math.sin(a),math.cos(a));o.p([(C+math.cos(a)*10,b-124+math.sin(a)*10),((C+x)/2+n[0]*11,(b-122+y)/2+n[1]*11),(x+n[0]*8,y+n[1]*8),(x+math.cos(a)*9,y+math.sin(a)*9),(x-n[0]*8,y-n[1]*8),((C+x)/2-n[0]*11,(b-122+y)/2-n[1]*11)],((66,140,150),(92,170,120),(70,110,170))[i%3],2.4,1.8);o.e(x,y,8,8,AM,1.4,1.4);o.e(x,y,4,4,(60,70,140),.8,1)
  o.p([(C-16,b-118),(C-12,b-146),(C-7,b-166),(C+7,b-166),(C+12,b-146),(C+16,b-118)],(70,110,170),3,2.1);o.e(C,b-172,12,12,(70,110,170),2.4,2);o.p([(C+9,b-174),(C+20,b-170),(C+9,b-168)],LJ,1,1.2);o.e(C+3,b-175,2,2.2,PR,.3,.4);[o.l([(C+d*.4,b-183),(C+d,b-194)],1.6,LT) or o.e(C+d,b-196,2.4,2.4,AM,.6,.9) for d in(-7,0,7)]
  o.pes(66,b-84,32,VM,'passista',1);o.pes(W-66,b-84,32,TQ,'passista',-1);o.pes(6,b,32,AZ,'tambor',1);o.pes(W-4,b,32,OC,'danca',-1)
@d('f03-casa-do-coelho',280,230)
def _(o,b,C,W):                                                          # Páscoa: casa em forma de ovo
  o.r(4,b-6,W-8,7,GR,1.4,1.8);P=[(C+72*math.cos(a)*(1+.0*math.sin(a)),b-88-(100 if math.sin(a)>0 else 84)*math.sin(a)) for a in[i*math.pi/24 for i in range(48)]];o.p(P,CH,5,2.5)
  def fx(y0,h,c):
    f=lambda y:72*math.sqrt(max(0,1-((y-88)/(100 if y>88 else 84))**2));o.p([(C-f(y0)+3,b-y0),(C-f(y0+h)+3,b-y0-h),(C+f(y0+h)-3,b-y0-h),(C+f(y0)-3,b-y0)],c,1.4,1.4)
  fx(118,16,RS);fx(140,9,AM);fx(52,14,TQ)
  [o.p([(C-58+i*14.5,b-124),(C-51+i*14.5,b-132),(C-43.500+i*14.500,b-124)],BR,.6,.9) for i in range(8)];[o.e(C-54+i*15.4,b-59,4,4,AM,.8,1) for i in range(8)]
  o.arco(C-17,b-48,34,48,VD,2,1.9);o.e(C+9,b-22,2.2,2.2,LT,.5,.8);[o.e(C+s*36,b-86,14,16,BR,2,1.8) or o.e(C+s*36,b-86,10,12,IN,1,1.2) or o.l([(C+s*36,b-98),(C+s*36,b-74)],1.4,BR) for s in(-1,1)];[o.p([(C-12+i*12,b-188+abs(i-1)*5),(C-6+i*12,b-199+abs(i-1)*3),(C+0+i*12,b-187+abs(i-1)*5)],VD2,1,1.2) for i in range(3)]
  for x,c,k in((26,AZ,1),(48,LJ,.8),(W-28,RX,1),(W-52,VM,.8)):o.e(x,b-13*k-3,10*k,13*k,c,2.4,1.7);o.l([(x-8*k,b-16*k),(x-3*k,b-12*k),(x+3*k,b-16*k),(x+8*k,b-12*k)],1.8,BR)
  o.pes(C-46,b-4,40,LL,'coelho',1);o.pes(C+48,b-4,40,OC,'crianca',-1);[flor(o,q,b-8,3.6,c) for q,c in((66,AM),(74,RS),(W-70,AM),(8,RO),(W-8,RS))]
@d('f06-arraial-de-sao-joao',320,220)
def _(o,b,C,W):                                                          # São João: capela, barraca, fogueira e bandeirinhas
  o.r(4,b-6,W-8,7,(206,160,104),1.4,1.8);cs=(VM,AM,AZ,VD,LJ,RS)
  for q in(20,W-20):o.r(q-3,b-168,6,164,MD,1.6,1.8)
  x=40;o.par(x,b-92,66,88,CR);o.p([(x-5,b-90),(x+33,b-128),(x+71,b-90)],AZ,3,2.2);o.p([(x+2,b-92),(x+33,b-120),(x+64,b-92)],CR,1.4,1.4);o.r(x+27,b-150,12,24,CR,1.6,1.7);o.p([(x+23,b-149),(x+33,b-162),(x+43,b-149)],AZ,1.6,1.7);o.l([(x+33,b-162),(x+33,b-174)],2,MD2);o.l([(x+28,b-170),(x+38,b-170)],2,MD2);o.jl(x+10,b-62,14,20,AZ,luz=1);o.jl(x+44,b-62,14,20,AZ,luz=1);o.prt(x+25,b-4,17,36,AZ)
  X=W-128;[o.r(q,b-86,5,82,MD,1.2,1.6) for q in(X+2,X+81)];o.tol(X-8,b-102,104,20,VM,AM);o.r(X+8,b-80,72,42,(96,62,50),1.4,1.5);o.pes(X+30,b-4,48,BR,'barista',1,pe=b-38);o.r(X-4,b-41,96,8,MD,1.8,1.8);o.r(X,b-34,88,30,(236,190,110),2,1.9);[o.p([(X+4+i*17,b-33),(X+12+i*17,b-22),(X+20+i*17,b-33)],cs[i],.8,1.1) for i in range(5)];[o.it(k,X+10+i*19,b-41,1) for i,k in enumerate(('bolo','bala','prato','cafe'))];o.sig(X+18,b-118,52,CR,VM,14)
  for a,c in(((-24,0,18,-14)),MD),((-18,-14,24,0),MD2),((-20,-6,20,-6),MD):o.ll([(C-4+a[0],b-4+a[1]),(C-4+a[2],b-4+a[3])],6,c,1.8)
  o.p([(C-18,b-12),(C-20,b-26),(C-12,b-34),(C-10,b-50),(C-2,b-40),(C+2,b-58),(C+8,b-38),(C+13,b-28),(C+11,b-12)],LJ,2.4,1.9);o.p([(C-11,b-12),(C-11,b-24),(C-4,b-34),(C+2,b-24),(C+6,b-12)],AM,1.4,1.2)
  varal(o,20,b-164,C,b-150,9,cs,12,11);varal(o,C,b-150,W-20,b-164,9,cs,12,11);varal(o,20,b-138,W-20,b-138,18,cs[::-1],16,10)
  o.pes(24,b-4,48,VM,'sanfona',1);o.pes(C-42,b-4,48,AZ,'danca',1);o.pes(C+30,b-4,48,RS,'danca',-1);o.pes(W-28,b-4,48,OC,'casal',-1)
@d('f09-galpao-crioulo',320,200)
def _(o,b,C,W):                                                          # Semana Farroupilha: galpão, fogo de chão e chimarrão
  o.r(4,b-6,W-8,7,GR,1.4,1.8);x=52;w=W-128;o.par(x,b-86,w,82,MD,'ripa',soco=PE);o.tel(x,x+w,b-86,46,26,(176,140,84),ab=9);o.r(x+w/2-32,b-66,64,62,(70,46,36),2,1.9);[o.p([(x+w/2+s*32,b-68),(x+w/2+s*58,b-68),(x+w/2+s*58,b-4),(x+w/2+s*32,b-4)],esc(MD,.86),1.6,1.8) or o.l([(x+w/2+s*34,b-64),(x+w/2+s*56,b-8)],2.4,MD2) for s in(-1,1)];[o.jl(q,b-60,18,18,MD2,luz=1) for q in(x+12,x+w-30)]
  o.sig(x+w/2-34,b-84,68,CR,VM,13);C0=x+w/2;[o.ll([(C0-9,b-6),(C0+9,b-14)],4,MD2,1.3),o.ll([(C0-9,b-14),(C0+9,b-6)],4,MD,1.3)];o.p([(C0-9,b-12),(C0-6,b-24),(C0,b-34),(C0+6,b-23),(C0+9,b-12)],LJ,1.6,1.5);o.l([(C0,b-60),(C0,b-38)],1.4,PR);o.p([(C0-7,b-40),(C0-5,b-31),(C0+5,b-31),(C0+7,b-40)],PR,1.2,1.3)
  for i,c in enumerate(((60,130,80),(206,60,56),(240,196,80))):o.ban(24+i*0,b-4,150 if i==0 else 1,c) if i==0 else None
  o.p([(26,b-153),(60,b-150),(60,b-141),(26,b-144)],(70,140,86),1,1.2);o.p([(26,b-144),(60,b-141),(60,b-132),(26,b-135)],(206,64,58),1,1.2);o.p([(26,b-135),(60,b-132),(60,b-123),(26,b-126)],(240,196,80),1,1.2)
  X=W-44;Q=(150,96,60)                                                    # o cavalo encilhado
  [o.ll([(X+a,b-34),(X+a+d_,b-4)],5,esc(Q,.9),1.8) for a,d_ in((-20,-1),(-13,2),(12,-1),(19,2))];o.p([(X-26,b-52),(X-22,b-60),(X+14,b-59),(X+22,b-74),(X+30,b-86),(X+34,b-80),(X+44,b-68),(X+40,b-62),(X+32,b-64),(X+26,b-46),(X+18,b-34),(X-18,b-33),(X-27,b-40)],Q,3.4,2.1);o.p([(X+30,b-86),(X+20,b-78),(X+12,b-60),(X+18,b-60),(X+27,b-76)],MD2,1.4,1.4);o.p([(X-26,b-54),(X-34,b-44),(X-32,b-24),(X-28,b-42)],MD2,1.4,1.4);o.p([(X-12,b-62),(X+8,b-62),(X+10,b-44),(X-14,b-44)],VM,1.6,1.6);o.p([(X-9,b-67),(X-4,b-63),(X+5,b-63),(X+8,b-67),(X+6,b-59),(X-8,b-59)],MD2,1.2,1.4);o.e(X+35,b-75,1.3,1.500,PR,.2,.2)
  o.pes(36,b-4,46,BR,'gaucho',1);o.pes(C0-24,b-4,46,VM,'senta',1);o.pes(C0+26,b-4,46,AZ,'violao',-1);o.pes(W-84,b-4,46,RS,'sacola',1)
@d('f10-roda-das-criancas',280,300)
def _(o,b,C,W):                                                          # Dia das Crianças: roda-gigante
  cy=b-154;R=108;[o.ll([(C,cy),(C+s*62,b-4)],8,VM,2.2) for s in(-1,1)];o.ll([(C-46,b-46),(C+46,b-46)],4,VM,1.8);o.r(C-76,b-12,152,12,LT,2,2.1);n=10
  T=[(C+R*math.cos(i*math.pi/24),cy+R*math.sin(i*math.pi/24)) for i in range(49)];o.l(T,8,OUT);o.l(T,5,TQ);T=[(C+R*.72*math.cos(i*math.pi/24),cy+R*.72*math.sin(i*math.pi/24)) for i in range(49)];o.l(T,4.400,OUT);o.l(T,2.4,TQ)
  for i in range(n):a=i*2*math.pi/n;o.ll([(C,cy),(C+R*math.cos(a),cy+R*math.sin(a))],2.4,BR,1.3)
  [o.e(C+R*math.cos(i*math.pi/15),cy+R*math.sin(i*math.pi/15),2.2,2.2,AM,.4,.8) for i in range(30)];o.e(C,cy,17,17,AM,3,2);o.p([(C+11*math.cos(k*math.pi/5-1.57)*(1 if k%2==0 else .45),cy+11*math.sin(k*math.pi/5-1.57)*(1 if k%2==0 else .45)) for k in range(10)],BR,1,1.1)
  for i in range(n):
    a=i*2*math.pi/n;x,y=C+R*math.cos(a),cy+R*math.sin(a);c=(VM,AM,AZ,VD,LJ)[i%5];o.l([(x,y),(x,y+7)],2,OUT);o.pes(x-6,y+42,30,(AZ,VM,OC,LL)[i%4],'',1,pe=y+21) if i%3!=1 else None;o.p([(x-16,y+20),(x-12,y+33),(x+12,y+33),(x+16,y+20)],c,2,1.7);o.p([(x-16,y+8),(x,y+1),(x+16,y+8)],c,1.6,1.6);[o.l([(x+d_,y+8),(x+d_,y+20)],1.600,OUT) for d_ in(-13,13)]
  o.pes(24,b,38,VM,'crianca',1);o.pes(W-30,b,38,TQ,'pipoca',-1);o.pes(C-6,b-12,28,AZ,'astronauta',1)
@d('f10-casa-assombrada',290,260)
def _(o,b,C,W):                                                          # Dia das Bruxas
  Z=(96,84,120);R_=(58,50,78);o.r(4,b-5,W-8,6,(90,110,84),1.2,1.6);o.par(70,b-104,140,100,Z,'tabua');o.p([(62,b-102),(98,b-150),(182,b-150),(218,b-102)],R_,4,2.3);[o.l([(66+i*16,b-104),(100+i*9,b-149)],1,esc(R_,.7)) for i in range(10)]
  o.par(168,b-168,46,164,Z,'tabua');o.p([(160,b-166),(191,b-232),(222,b-166)],R_,4,2.3);o.l([(191,b-232),(191,b-246)],2,OUT);o.p([(191,b-246),(206,b-241),(191,b-237)],LJ,1,1.200);o.arco(180,b-152,22,34,(246,196,90),1.4,1.6);o.l([(191,b-151),(191,b-119)],1.8,OUT);o.l([(181,b-136),(201,b-136)],1.8,OUT)
  for x,l in((84,1),(130,0)):o.r(x-2,b-88,24,30,R_,1.4,1.6);o.r(x+1,b-85,18,24,(246,196,90) if l else (44,40,66),.8,1);o.l([(x+10,b-85),(x+10,b-61)],1.6,OUT);o.l([(x+1,b-74),(x+19,b-74)],1.6,OUT)
  o.p([(x_,y_) for x_,y_ in((134,b-62),(134,b-74),(140,b-80),(146,b-74),(146,b-62),(143,b-65),(140,b-62),(137,b-65))],NV,.8,1);[o.e(q,b-73,1.1,1.6,PR,.1,0) for q in(138,142)]
  o.esa(112,b-4,50,2,5,PE,5);o.arco(98,b-54,28,40,(70,46,60),1.6,1.8);o.e(119,b-33,1.8,1.8,LT,.4,.7);[o.p([(q,b-6),(q,b-40),(q+3,b-46),(q+6,b-40),(q+6,b-6)],(52,48,60),.8,1.200) for q in(14,28,42,232,246,260)];o.l([(12,b-32),(54,b-32)],2,OUT);o.l([(230,b-32),(270,b-32)],2,OUT)
  def ab(x,s):
    [o.e(x+d_*s,b-3-8*s,7*s,8*s,LJ,1.8,1.5) for d_ in(-7,7,0)];o.r(x-1.500*s,b-3-20*s,3*s,5*s,VE,.6,1);[o.p([(x+d_*s-2.6*s,b-3-8*s),(x+d_*s,b-3-12*s),(x+d_*s+2.600*s,b-3-8*s)],(255,226,120),.2,.7) for d_ in(-4.500,4.500)];o.p([(x-7*s,b-3-5*s),(x-2*s,b-3-3.400*s),(x+2*s,b-3-3.400*s),(x+7*s,b-3-5*s),(x+3*s,b-3-1.600*s),(x-3*s,b-3-1.600*s)],(255,226,120),.2,.7)
  ab(62,1.1);ab(160,.9);ab(226,1.2);o.ll([(28,b-4),(30,b-60),(20,b-92)],6,(80,60,60),1.8);[o.ll(q,3.4,(80,60,60),1.4) for q in([(30,b-58),(46,b-84),(44,b-100)],[(29,b-70),(8,b-86)],[(22,b-88),(30,b-112)])]
  o.pes(82,b-4,46,RX,'bruxa',1);o.pes(196,b-4,46,LJ,'crianca',-1)
@d('f12-vila-de-natal',330,290)
def _(o,b,C,W):                                                          # Natal: a árvore da praça, a casa e o presépio
  o.r(4,b-6,W-8,7,(196,170,130),1.4,1.8);x=C
  o.r(x-9,b-24,18,20,MD,1.6,1.8);o.r(x-26,b-14,52,12,VM,2,2)
  for k in range(5):
    q=74-k*13.5;y=b-22-k*42;o.p([(x-q,y),(x-q*.62,y-22),(x-q*.42,y-42),(x,y-64),(x+q*.42,y-42),(x+q*.62,y-22),(x+q,y)]+[(x+q-2*q*i/8,y+(6 if i%2 else 0)) for i in range(1,8)],VE if k%2 else (54,120,86),4,2.200)
    P=[(x-q*.9+1.8*q*i/14,y-10+9*math.sin(i/14*math.pi)) for i in range(15)];lampadas(o,P,max(4,9-k))
  [o.e(x+a,b-e,5,5.4,c,1.6,1.500) for a,e,c in((-46,34,VM),(-14,42,AM),(24,36,AZ),(50,40,VM),(-32,78,AM),(8,84,VM),(36,80,LL),(-20,122,AZ),(20,126,AM),(-8,164,VM),(12,168,LL),(0,204,AM))]
  y=b-262;o.p([(x+17*math.cos(k*math.pi/5-1.57)*(1 if k%2==0 else .42),y+17*math.sin(k*math.pi/5-1.57)*(1 if k%2==0 else .42)) for k in range(10)],AM,2.4,1.9)
  h=14;o.par(h,b-74,82,70,(196,92,80),'tij',soco=PE);o.agu(h,h+82,b-74,40,(120,74,56),CR,oit=(214,110,92));o.jl(h+10,b-58,18,24,CR,luz=1);o.jl(h+54,b-58,18,24,CR,luz=1);o.prt(h+33,b-4,17,36,VD);[o.e(h+41.5+7*math.cos(a),b-30+7*math.sin(a),3,3,VE,.8,1) for a in[k*.785 for k in range(8)]];lampadas(o,[(h-4,b-74),(h+41,b-112),(h+86,b-74)],11);o.cha(h+58,b-88,13,26) if hasattr(O,'cha') else None
  X=W-92;[o.r(q,b-62,5,58,MD,1.2,1.600) for q in(X,X+72)];o.p([(X-10,b-58),(X+38,b-92),(X+87,b-58)],(206,170,100),3,2.2);[o.l([(X-6+i*11,b-59),(X+20+i*4.600,b-79)],1,(150,116,60)) for i in range(9)];o.r(X+5,b-56,67,50,(110,76,56),1.400,1.500)
  o.p([(X+31,b-6),(X+28,b-15),(X+48,b-15),(X+45,b-6)],MD,1,1.300);o.e(X+38,b-17,8,3.6,(240,206,120),.8,1);o.e(X+38,b-19,3.200,3.200,PL,.5,.9);o.p([(X+33+q,yy) for q,yy in((5,b-100),(7,b-94),(13,b-93),(8.500,b-89),(10,b-83),(5,b-86.500),(0,b-83),(1.500,b-89),(-3,b-93),(3,b-94))],AM,1,1.200)
  o.pes(X+16,b-5,40,AZ,'conversa',1);o.pes(X+60,b-5,42,OC,'bengala',-1)
  for a,c,k,l in((x-52,AZ,16,VM),(x+34,VM,18,AM),(x+54,VD,13,BR)):o.r(a,b-4-k,k,k,c,1.6,1.700);o.r(a+k/2-1.6,b-4-k,3.2,k,l,.3,.7);[o.e(a+k/2+s*3.400,b-6-k,3.400,2.200,l,.6,.9) for s in(-1,1)]
  o.pes(x-72,b-4,44,VM,'noel',1);o.pes(x+88,b-4,44,LL,'crianca',-1)
