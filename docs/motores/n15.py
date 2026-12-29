from kit2 import *
from pecas_rev import rede,esc_
BA=(248,244,232)
@ob('15-casa-colonial')
def _(o,b,C,W):
  x=20;w=W-40;o.par(x,b-98,w,98,BA,'',soco=AZ);o.r(x-2,b-98,6,98,AZ,1.4,1.6);o.r(x+w-4,b-98,6,98,AZ,1.4,1.6);o.tel(x,x+w,b-98,50,34,TE,ab=9);o.cha(x+w-60,b-140,14,20,BA)
  for q in(x+16,x+46,x+w-64,x+w-34):o.jl(q,b-80,18,46,AZ,arco=1,ven=None,luz=q in(x+46,))
  o.prt(C-15,b-5,30,66,AZ,1,CR,0,1);o.esa(C,b,58,2,2.6);[o.l([(q,b-98),(q,b-90)],1.2,PR) or o.r(q-3.4,b-90,6.8,9,IN,1,1.3) for q in(C-24,C+24)];o.ban_(x+18,b,34);o.vas(C-26,b,.85,TE,RO);o.vas(C+26,b,.85,TE,RO);arb(o,W-12,b,1.2,VE,(230,110,150));o.gen(x+w-24,b,RO,1.05)
@ob('15-chale')
def _(o,b,C,W):
  x=C-72;w=144;o.par(x,b-96,w,60,MD,'ripa');o.par(x,b-38,w,38,PE,'pedra');o.p([(x,b-94),(C,b-182),(x+w,b-94)],MD,3,2.2);[o.l([(C+d,b-96),(C+d,b-176+abs(d)*1.22)],.8,esc(MD,.6)) for d in range(-56,57,8)];o.cha(C+34,b-150,18,44,PE,1);o.agu(x-6,x+w+6,b-94,88,(150,70,56),CR,14);[o.e(x-10+i*(w+20)/11,b-88+0,0.1,0.1,CR,0,0) for i in range(0)]
  o.arco(C-17,b-146,34,40,CR,2,1.9);o.arco(C-13,b-142,26,35,IN,1.2,1.2);o.l([(C,b-141),(C,b-108)],1.5,CR);o.l([(C-12,b-124),(C+12,b-124)],1.5,CR);o.bal(x+10,b-98,w-20,12,CR,MD2);[o.e(x+16+i*12.6,b-111,4,3.4,(RO,VD2,AM,VD)[i%4],1,1) for i in range(10)]
  [o.jl(q,b-80,24,30,CR,luz=1,ven=VE,flor=1) for q in(x+24,x+w-48)];o.prt(C-14,b,28,56,VE,1,CR,1);[o.e(x+8+k*8-j*0,b-5-j*7,4,4,(214,164,106),1.2,1.2) for j in range(2) for k in range(4-j)];o.pin(20,b,92,36);o.gen(W-20,b,VM,1.05);o.pin(W-8,b,60,24)
@ob('15-sobrado')
def _(o,b,C,W):
  x=C-74;w=148;V=(116,180,150);o.par(x,b-184,w,184,V,'',soco=PE);o.tel(x,x+w,b-184,40,30,TE,ab=9);[o.r(q,b-184,7,184,CR,1.4,1.6) for q in(x-1,x+w-6)];o.r(x-3,b-94,w+6,6,CR,1.6,1.8)
  for i in range(3):q=x+18+i*45;o.jl(q,b-160,22,58,CR,arco=1,luz=i==1);o.bal(q-6,b-100,34,16,PR,CR)
  o.jl(x+16,b-74,22,44,CR,arco=1,luz=1,flor=1);o.jl(x+w-38,b-74,22,44,CR,arco=1,flor=1);o.prt(C-15,b-4,30,70,VE,1,CR,1,1);o.esa(C,b,54,2,2.4);poste(o,18,b,74);arv(o,W-22,b,1.35);o.gen(x-16+34-20+0,b,LL,1.0) if 0 else o.gen(W-46,b,OC,1)
@ob('15-casa-moderna')
def _(o,b,C,W):
  o.par(20,b-76,170,76,BA,'',soco=None);o.par(110,b-150,150,68,(92,100,112),'painel');o.r(104,b-158,162,10,CR,2.2,2);o.r(14,b-84,182,10,CR,2.2,2);o.r(196,b-82,64,6,CR,1.4,1.6);o.r(248,b-82,6,82,CR,1.6,1.8);o.r(120,b-140,130,48,CR,2,2);o.sal(123,b-137,124,42,CR,n=3,c=(VM,OC,TQ))
  o.sal(32,b-62,78,50,FE,n=2,c=(AZ,LL));o.prt(126,b,26,56,MD,m=FE);o.r(160,b-60,24,60,MD,1.4,1.6);[o.l([(163+k*5,b-58),(163+k*5,b-2)],1,MD2) for k in range(4)];o.car(222,b,1.12,VM);[o.r(30+i*16,b-88,0.1,0.1,CR,0,0) for i in range(0)];grade(o,22,b-94,86,10,FE,7);o.vas(34,b-84,.8);o.vas(94,b-84,.8);agua(o,20,b-6,92,7);arv(o,W-10,b,1.3);arb(o,10,b,1)
@ob('15-casa-geminada')
def _(o,b,C,W):
  for s,c,t,v in((0,(214,110,100),SL,VE),(1,(120,158,196),TE,CR)):
    x=22+s*(W/2-22);w=W/2-22;o.par(x,b-116,w,116,c,'tabua',soco=PE);o.agu(x+3,x+w-3,b-116,44,t,CR,5,oit=c);o.e(x+w/2,b-130,9,9,CR,1.6,1.7);o.e(x+w/2,b-130,6,6,VI,1,.9)
    o.jl(x+16,b-102,20,30,CR,ven=v,flor=1,luz=s);o.jl(x+w-36,b-102,20,30,CR,ven=v,flor=1);q=x+12 if s else x+w-42
    o.prt(q,b-5,26,50,((60,96,120),(170,60,56))[s],1,CR,1);o.esa(q+13,b,44,2,2.5);o.p([(q-8,b-60),(q+13,b-70),(q+34,b-60)],t,1.8,1.8);z=x+w-54 if s else x+12;o.sal(z,b-48,42,34,CR,n=1,c=((OC,VD)[s],))
  o.cha(C-9,b-140,18,34,TJ,1);o.cer(4,24,b,15);o.cer(W-24,W-4,b,15);arb(o,14,b,.9,VE,RO);arb(o,W-14,b,.9,VE,AM);o.r(C+24+0,b-20,0.1,.1,CR,0,0);o.gen(C-2,b,VM,.95)
@ob('15-casa-art-deco')
def _(o,b,C,W):
  P=(244,206,176);T=(94,168,170);o.par(20,b-128,W-40,128,P,'',soco=T);o.e(W-40,b-64,0.1,0.1,P,0,0);o.r(C-30,b-176,60,176,CR,4,2.3);[o.r(C-22+i*11+2,b-188+abs(i-2)*7,7,76-abs(i-2)*7,(T,LT)[i%2],1.6,1.7) for i in range(5)];o.p([(C-13*math.cos(k*math.pi/8),b-112-13*math.sin(k*math.pi/8)) for k in range(9)],LT,1.4,1.5)
  for y in(b-128,b-122):o.r(16,y-6,C-46-0,5,(CR,T)[y==b-122],1.2,1.5);o.r(C+30,y-6,W-46-C+0,5,(CR,T)[y==b-122],1.2,1.5)
  for y in(b-106,b-54):
    for q in(32,W-86):o.r(q-3,y-3,60,30,CR,1.6,1.8);[o.r(q+k*18.6,y,17,24,IN if (k+int(q))%3==0 else VI,.8,1) for k in range(3)];o.r(q-8,y+29,70,4,T,1,1.4);[o.l([(q-3,y+31+j*0),(q+57,y+31)],1,CR) for j in(0,)]
  [o.e(q,b-68,5,5,LT,1,1.2) for q in(40,W-40)];o.jl(C-9,b-96,18,24,LT,arco=1,luz=1);o.prt(C-16,b-5,32,56,(60,110,116),1,LT,1,1);o.esa(C,b,62,2,2.6);palm(o,14,b,110,1.05);palm(o,W-14,b,96,1);o.gen(C+40,b,VM,1.05)
@ob('15-casa-enxaimel')
def _(o,b,C,W):
  x=C-74;w=148;o.par(x,b-136,w,96,BA,'');o.par(x-3,b-42,w+6,42,PE,'pedra');o.p([(x,b-134),(C,b-212),(x+w,b-134)],BA,3,2.2);H=(110,64,42)
  for p in([(x+3,b-136),(x+3,b-42)],[(x+w-3,b-136),(x+w-3,b-42)],[(x,b-134),(x+w,b-134)],[(x,b-88),(x+w,b-88)],[(x,b-43),(x+w,b-43)],[(C-34,b-134),(C-34,b-43)],[(C+34,b-134),(C+34,b-43)],[(x+4,b-90),(C-36,b-132)],[(x+w-4,b-90),(C+36,b-132)],[(x+4,b-88),(C-36,b-45)],[(x+w-4,b-88),(C+36,b-45)],[(C,b-206),(C,b-134)],[(C-44,b-162),(C+44,b-162)],[(C-40,b-136),(C-4,b-160)],[(C+40,b-136),(C+4,b-160)]):o.ll(p,4,H,1.4)
  o.cha(x+w-46,b-176,16,44,TJ,1);o.agu(x,x+w,b-134,78,TE,CR,12);[o.jl(q,b-124,22,28,CR,luz=1,ven=VE,flor=1) for q in(C-11,)];[o.jl(q,b-80,20,28,CR,ven=VE,flor=1) for q in(x+16,x+w-36)];o.prt(C-15,b-4,30,72,VE,0,CR,1,1);o.esa(C,b,50,2,2.4);o.jl(C-8,b-182,16,16,CR,luz=1,sob=0);[o.jl(q,b-30,18,16,CR,sob=0) for q in(x+18,x+w-36)];arb(o,20,b,1.3,VE,VM);arb(o,W-18,b,1.2,VE,BR);o.bic(W-40,b,0.01) if 0 else None;o.gen(W-36,b,VM,1)
@ob('15-casa-mediterranea')
def _(o,b,C,W):
  o.par(18,b-92,150,92,BA,'');o.par(160,b-116,78,116,(250,232,204),'');o.tel(18,168,b-92,20,10,TE,ab=6);o.tel(160,238,b-116,18,12,TE,ab=7)
  for i in range(3):q=28+i*44;o.arco(q-3,b-70,40,70,PE,1.8,1.8);o.arco(q,b-67,34,67,(150,120,100),1.2,1.2);o.e(q+17,b-50,0.1,.1,CR,0,0)
  o.prt(76,b,26,48,AZ,1,CR,1);o.r(34,b-14,22,4,MD,.8,1.2);o.gen(38,b,VM,1);o.it('vaso',51,b-14,.8);o.vas(130,b,1.1,TE,(226,90,140));o.jl(182,b-98,18,30,AZ,arco=1,luz=1);o.bal(174,b-62,34,13,PR,CR);o.jl(208+4,b-46,16,26,AZ,arco=1);o.jl(178,b-46,16,26,AZ,arco=1)
  for i in range(14):o.e(20+i*10.4,b-78+8*math.sin(i*.9),5,4.6,(226,90,150) if i%3 else (190,60,130),1.4,1)
  o.cip(W-16,b,100,12);o.flo(22,72,b,0) if 0 else None;o.vas(W-36,b,.9,AZ,AM)
@ob('15-casa-japonesa',(196,200,176))
def _(o,b,C,W):
  T=(70,92,108);x=44;w=W-104;o.r(x-14,b-10,w+28,10,MD2,2,2);y=b-10;[o.r(q,b-4,6,4,CO,.6,1) for q in range(x-8,x+w+8,24)];o.par(x,y-58,w,58,BA,'');q0=x+w/2
  def teto(a,bb,Y,h,q):
    o.p([(a-22,Y-4),(a-6,Y-10),(a+q,Y-h),(bb-q,Y-h),(bb+6,Y-10),(bb+22,Y-4),(bb+8,Y+4),(a-8,Y+4)],T,4,2.3);[o.l([(a-4+i*(bb-a+8)/14,Y+1),(a+q+i*(bb-a-2*q)/14,Y-h+2)],1,esc(T,.6)) for i in range(1,14)];o.r(a+q-6,Y-h-5,bb-a-2*q+12,7,esc(T,.8),1.8,1.8)
  teto(x,x+w,y-62,36,34);o.par(q0-44,y-126,88,32,BA,'');[o.r(q0-38+i*20,y-120,16,20,(255,244,214),.8,1.3) or o.l([(q0-30+i*20,y-120),(q0-30+i*20,y-100)],1,MD2) or o.l([(q0-38+i*20,y-110),(q0-22+i*20,y-110)],1,MD2) for i in range(4)];teto(q0-46,q0+46,y-128,34,22)
  for i in range(5):
    q=x+4+i*(w-8)/5;ww=(w-8)/5
    if i==2:o.r(q,y-54,ww,54,IN,1,1.4);o.gen(q+ww/2-7,y-1,(90,110,160),1.2,cab=PR);o.r(q+ww/2+2,y-11,13,3,MD2,.6,1);o.it('flor',q+ww/2+8,y-11,.8)
    else:o.r(q,y-54,ww,54,(255,246,222),1,1.4);[o.l([(q+ww*k/4,y-54),(q+ww*k/4,y-14)],1.1,MD2) for k in(1,2,3)];[o.l([(q,y-54+k*10),(q+ww,y-54+k*10)],1.1,MD2) for k in(1,2,3,4)];o.r(q,y-14,ww,14,MD,.8,1.2)
  o.ll([(W-28,b),(W-30,b-26),(W-20,b-48)],4,MD2);[o.e(W-26+a,b-52+e,r,r*.8,c,2.4,1.6) for a,e,r,c in((-12,2,11,RS),(8,0,12,(240,176,190)),(-2,-10,12,RS))];X=20;o.r(X-8,b-7,16,7,CO,1.2,1.5);o.r(X-3.4,b-24,6.8,17,CO,1.2,1.4);o.r(X-7,b-34,14,11,IN,1,1.5);o.p([(X-13,b-33),(X,b-44),(X+13,b-33)],C2,1.8,1.7);[o.e(q,b-3,r,r*.6,C2,1.6,1.3) for q,r in((34,6),(W-44,7))]
@ob('15-casa-patio')
def _(o,b,C,W):
  c=(226,176,120);o.par(14,b-92,78,92,c,'',soco=PE);o.par(W-92,b-92,78,92,c,'',soco=PE);o.r(8,b-102,90,13,CR,2.2,2);o.r(W-98,b-102,90,13,CR,2.2,2);o.par(88,b-76,W-176,76,cla(c,.4),'bloco')
  [o.arco(98+i*32,b-60,27,60,PE,1.6,1.6) or o.arco(101+i*32,b-57,21,57,(134,96,76),1,1) for i in range(3)];o.r(86,b-82,W-172,8,TE,1.8,1.8);o.r(C-5,b-40,10,36,CR,1.6,1.7);o.e(C,b-40,17,4.6,CR,1.6,1.7);o.e(C,b-41.4,13,2.8,AG,.8,.9);o.r(C-2.4,b-54,4.8,13,CR,1,1.4);o.e(C,b-56,4,4,LT,1,1.2);[o.ll([(C+s*13,b-41),(C+s*19,b-30),(C+s*21,b-10)],1.6,(214,238,248),.6) for s in(-1,1)];o.r(C-42,b-12,84,12,CR,2.2,1.9);o.e(C,b-11,37,3.6,AG,1,1.1)
  for x0 in(14,W-92):o.jl(x0+12,b-78,20,30,CR,ven=TQ,flor=1,luz=x0==14);o.jl(x0+46,b-78,20,30,CR,flor=1,luz=x0>14)
  o.prt(42,b,26,42,TQ,0,CR);o.sal(W-80,b-38,52,30,CR,n=2,c=(VM,VD));o.vas(82,b,1);o.vas(W-82,b,1,TE,AM);o.gen(C-54,b,LL,1);[o.vas(q,b-102,.7,TE,(230,110,150)) for q in(24,82,W-82,W-24)]
@ob('15-casa-terrea')
def _(o,b,C,W):
  o.par(26,b-76,W-52,76,(246,222,170),'',soco=TJ);o.tel(26,W-26,b-76,44,30,TE,ab=10);o.cha(W-84,b-108,15,26,TJ,1);o.p([(C-42,b-74),(C,b-104),(C+42,b-74)],(246,222,170),2.4,2);o.agu(C-42,C+42,b-74,30,TE,CR,6);[o.r(q,b-72,6,72,CR,1.4,1.6) for q in(C-40,C+34)];o.prt(C-14,b-5,28,56,VE,1,CR,1);o.esa(C,b,72,2,2.6)
  for i,q in enumerate((42,84,W-104,W-62)):o.jl(q,b-60,20,28,CR,ven=VD,flor=1,luz=i in(1,2))
  o.ban_(38,b,0.1) if 0 else None;o.gen(C-28,b-3,AZ,1);o.cer(4,26,b,15);o.cer(W-26,W-4,b,15);arb(o,60,b,.9,VE,RO);arb(o,W-64,b,.9,VE,AM);arv(o,12,b,1.25);o.r(W-16,b-24,2.4,24,MD2,.4,1);o.r(W-23,b-34,16,11,VM,1.4,1.5)
@ob('15-casa-de-campo',VD2)
def _(o,b,C,W):
  x=52;w=W-122;o.par(x,b-124,w,124,(196,84,74),'ripa',soco=PE);o.tel(x,x+w,b-124,52,40,SL,ab=10);o.cha(x+w-52,b-160,15,34,PE,1);o.p([(C-30-9,b-140),(C-9,b-168),(C+21,b-140)],(196,84,74),2.4,2);o.agu(C-39,C+21,b-140,28,SL,CR,5);o.jl(C-16,b-156,14,14,CR,luz=1,sob=0)
  o.fil(x+18,x+w-18,4,b-112,18,28,m=CR,ven=CR,luz=.3);o.p([(x-14,b-66),(x-4,b-80),(x+w+4,b-80),(x+w+14,b-66)],SL,2.6,2.1);[o.r(q,b-66,5,66,CR,1.2,1.5) for q in(x-8,x+42,x+w-47,x+w+3)];grade(o,x-8,b-16,56,13,CR,5);grade(o,x+w-48,b-16,56,13,CR,5)
  o.jl(x+16,b-54,20,30,CR,luz=1);o.jl(x+w-36,b-54,20,30,CR);o.prt(x+w/2-14,b-4,28,52,CR and (90,120,90),1,CR,1);o.esa(x+w/2,b,56,2,2.4);o.r(x+52,b-20,14,3,MD,.8,1.1);o.gen(x+58,b-4,OC,.95);o.r(W-52,b-32,40,32,(196,84,74),2,2) ;o.p([(W-58,b-31),(W-50,b-46),(W-32,b-54),(W-14,b-46),(W-6,b-31)],SL,2.2,2);o.r(W-42,b-24,20,24,CR,1,1.4);o.l([(W-41,b-23),(W-23,b-1)],1.4,(196,84,74));o.l([(W-23,b-23),(W-41,b-1)],1.4,(196,84,74))
  arv(o,20,b,1.8);o.cer(2,42,b,14)
@ob('15-casa-elevada')
def _(o,b,C,W):
  x=C-86;w=172;o.par(x,b-138,w,74,(226,180,120),'tabua');o.tel(x,x+w,b-138,50,40,(86,150,150),ab=14);agua(o,4,b-6,W-8,9);y=b-64;[o.r(q,y,8,66,MD,1.8,1.8) for q in(x+4,x+50,x+w-58,x+w-12)];[o.ll([(q,y+9),(q+k,b-12)],2.6,MD2,1.3) or o.ll([(q+k,y+9),(q,b-12)],2.6,MD2,1.3) for q,k in((x+9,45),(x+w-53,45))]
  o.r(x-18,y-4,w+36,9,MD,2.2,2);grade(o,x-16,y-18,w+32,14,CR,7);o.jl(x+18,b-126,26,30,CR,luz=1,ven=TQ);o.jl(x+w-44,b-126,26,30,CR,ven=TQ);o.prt(C-14,y-4,28,56,TQ,1,CR,1);o.gen(x+58,y-3,VM,1.05);esc_(o,x+w+2,y,W-10,b-4,8)
  o.bar(C,b,.85,VM,0);palm(o,20,b,120,1.2);o.vas(x-8,y-4,.8)
@ob('15-casa-de-pedra',VD2)
def _(o,b,C,W):
  x=C-76;w=152;o.par(x,b-104,w,104,(178,170,156),'pedra',soco=C2);o.tel(x,x+w,b-104,56,36,SL,ab=9);o.cha(x+14,b-128,20,46,PE,1);o.p([(C-26,b-114),(C,b-142),(C+26,b-114)],(178,170,156),2.4,2);o.agu(C-26,C+26,b-114,28,SL,CR,5);o.jl(C-7,b-128,14,15,CR,luz=1,sob=0)
  for q in(x+20,x+w-46):o.r(q-6,b-84,38,46,cla(PE,.3),1.8,1.8);o.jl(q,b-78,26,32,CR,luz=q<C,flor=1)
  o.arco(C-22,b-72,44,72,cla(PE,.3),2,1.9);o.prt(C-15,b-5,30,58,VE,1,CR,1,1);o.esa(C,b,52,2,2.6)
  for i in range(16):o.e(x+4+((i*7)%19),b-6-i*6,5.4,4.6,VE if i%2 else VD2,1.4,1)
  [o.e(x+w-16+k%3*9,b-5-k//3*7,4.4,4,(214,164,106),1.2,1.2) for k in range(6)];o.pin(W-14,b,88,30);arb(o,16,b,1.2,VE,LL);o.gen(C+38,b,OC,1)
@ob('15-casa-de-tijolos')
def _(o,b,C,W):
  x=C-76;w=152;R_=(192,98,70);o.par(x,b-102,w,102,R_,'tij',soco=PE);o.tel(x,x+w,b-102,52,38,(96,100,112),ab=9);o.cha(x+w-38,b-124,20,44,R_,1);[o.r(q,b-102+k*14,(9,6)[k%2],14,CR,1,1.2) for q in(x-1,) for k in range(7)];[o.r(x+w+1-(9,6)[k%2],b-102+k*14,(9,6)[k%2],14,CR,1,1.2) for k in range(7)]
  o.r(C-32,b-146,64,40,CR,2,1.9);o.agu(C-32,C+32,b-146,22,(96,100,112),CR,5,oit=CR);[o.jl(q,b-138,18,22,CR,luz=1,ven=None,sob=0) for q in(C-22,C+4)]
  for q in(x+18,x+w-46):o.p([(q-5,b-76),(q-2,b-84),(q+30,b-84),(q+33,b-76)],CR,1.4,1.5);o.jl(q,b-74,28,34,CR,luz=q>C,flor=1,sob=0,ven=None);o.l([(q+14,b-74),(q+14,b-40)],1.6,CR)
  o.p([(C-26,b-66),(C,b-82),(C+26,b-66)],CR,2,2);[o.r(q,b-66,5,62,CR,1.2,1.5) for q in(C-23,C+18)];o.prt(C-14,b-5,28,54,(60,110,90),1,CR);o.esa(C,b,60,2,2.6);o.gen(18,b,AZ,1.05);arb(o,W-18,b,1.2,VE,AM);o.r(30,b-24,2.4,24,MD2,.4,1);o.r(23,b-34,16,11,AZ,1.4,1.5)
@ob('15-casa-vitoriana')
def _(o,b,C,W):
  L=(164,134,190);x=C-84;o.par(x+44,b-168,124,168,L,'tabua',soco=PE);o.par(x,b-206,54,206,cla(L,.16),'tabua',soco=PE);o.p([(x-8,b-204),(x+27,b-272),(x+62,b-204)],SL,4,2.3);[o.l([(x+27,b-268),(x-4+i*13,b-207)],.9,esc(SL,.6)) for i in range(1,5)];o.r(x+25.8,b-288,2.4,18,LT,.4,1);o.e(x+27,b-290,3,3,LT,.8,1);o.p([(x+44,b-166),(x+110,b-228),(x+168,b-166)],L,3,2.2);o.cha(x+134,b-200,14,42,TJ,1);o.agu(x+52,x+168,b-166,58,SL,CR,8)
  [o.p([(x+56+i*9,b-160),(x+60.5+i*9,b-153),(x+65+i*9,b-160)],CR,.6,1) for i in range(12)];o.e(x+110,b-186,11,11,CR,1.8,1.8);o.e(x+110,b-186,7.6,7.6,(226,130,150),1.2,1)
  for y,l in((b-190,1),(b-136,0),(b-80,1)):o.jl(x+17,y,20,34,CR,arco=1,luz=l,flor=1)
  [o.jl(x+72+i*44,b-142,22,38,CR,arco=1,luz=i,ven=(110,80,140)) for i in(0,1)];y=b-76;o.p([(x+48,y),(x+58,y-13),(x+168,y-13),(x+178,y)],SL,2.4,2);[o.r(q,y,5,72,CR,1.2,1.5) for q in(x+54,x+92,x+128,x+166)];[o.e(x+76+i*36,y+3,15,7,CR,1,1.3,180,360) for i in range(3)];grade(o,x+58,b-18,34,14,CR,5);grade(o,x+134,b-18,34,14,CR,5);o.prt(x+98,b-5,28,56,(110,60,120),1,CR,1);o.esa(x+112,b,54,2,2.6);o.jl(x+64,b-56,18,30,CR,luz=1);o.jl(x+142,b-56,18,30,CR);arb(o,18,b,1.3,VE,RS);arb(o,W-18,b,1.2,VE,LL);o.gen(W-36,b,VM,1)
@ob('15-casa-neoclassica')
def _(o,b,C,W):
  x=18;w=W-36;o.par(x,b-122,w,118,(238,230,208),'bloco',soco=PE);o.cor(x,b-122,w,CR,1);[o.r(x+4+i*10,b-141,5,11,CR,.8,1.1) for i in range(int(w/10))];o.r(x-2,b-144,w+4,4,CR,1,1.5)
  for s in(x+12,x+w-32):[o.jl(s,yy,20,34,CR,ven=(90,120,110),luz=(yy>b-80)==(s<C)) for yy in(b-110,b-58)]
  o.r(C-46,b-112,92,108,(206,190,164),1.2,1.4);o.jl(C-9,b-104,18,26,CR,arco=1,luz=1);o.prt(C-16,b-8,32,60,(80,110,100),1,CR,1,1);o.cols(C-42,C+42,4,b-8,104,10,CR,1);o.r(C-54,b-122,108,12,CR,2.2,2);o.fro(C-54,b-122,108,30,CR,(90,120,110),'sol');o.esa(C,b,108,3,2.8);o.cip(8,b,70,9);o.cip(W-8,b,70,9);o.gen(C+30,b-6,NO,1);o.vas(x+44,b,.9);o.vas(x+w-44,b,.9)
@ob('15-casa-tropical',VD2)
def _(o,b,C,W):
  x=C-86;w=172;o.par(x,b-90,w,84,(240,206,140),'ripa');o.p([(x-24,b-88),(C,b-168),(x+w+24,b-88)],(200,168,104),4.4,2.4);r=random.Random(4)
  for k in range(1,8):y=b-88-k*9.6;u=1-k/8.3;o.l([(C-(w/2+22)*u+i*9,y+r.random()*3) for i in range(int((w+44)*u//9)+1)],1,(140,104,56))
  [o.p([(x-22+i*(w+44)/22,b-90),(x-22+(i+1)*(w+44)/22,b-90),(x-22+(i+.5)*(w+44)/22,b-81)],(180,146,86),.8,1) for i in range(22)];o.e(C,b-120,13,13,CR,2,1.9);o.e(C,b-120,9,9,IN,1.2,1.1);o.l([(C,b-129),(C,b-111)],1.2,MD2)
  o.r(x-14,b-9,w+28,9,MD,2,2);y=b-9;o.sal(x+12,y-62,48,48,CR,n=1,c=(VM,));o.sal(x+w-60,y-62,48,48,CR,n=1,c=(TQ,));o.prt(C-16,y,32,62,(60,140,120),1,CR,1,1);[o.r(q,y-78,6,78,MD2,1.4,1.6) for q in(x-8,x+w+2)]
  palm(o,28,b,130,1.6);palm(o,W-26,b,142,1.6);rede(o,x+w+5,W-28,y-36,14,(230,120,90));[o.e(q,b-7,9,7,(VE,VD2)[i%2],2,1.5) or o.e(q+3,b-10,2.6,2.6,(VM,AM)[i%2],.8,.9) for i,q in enumerate((14,46,W-46,W-12))];o.gen(C+30,b,OC,1.05)
@ob('15-casa-sustentavel',VD2)
def _(o,b,C,W):
  x=30;w=W-86;o.par(x,b-96,w,96,(226,184,128),'ripa',soco=PE);o.p([(x-12,b-90),(x-12,b-104),(x+w+12,b-142),(x+w+12,b-128)],(110,150,96),3,2.3);o.sol(x+18,b-111,4,42,34,.176,11);o.p([(x+w-80,b-96),(x+w-80,b-116),(x+w,b-130),(x+w,b-96)],VZ,1.6,1.8);[o.l([(x+w-80+k*20,b-97),(x+w-80+k*20,b-116-k*3.4)],1.4,CR) for k in range(1,4)]
  o.sal(x+12,b-74,74,56,CR,n=2,c=(VD,OC));o.prt(x+100,b,28,60,VE,vid_=1,m=CR);o.jl(x+146,b-74,34,40,CR,luz=1,flor=1);[o.e(x+4+k%3*6,b-10-k*7,5,4.4,VE if k%2 else VD2,1.4,1) for k in range(11)]
  X=W-32;o.r(X-14,b-54,28,54,(80,140,190),3.4,2.1);[o.l([(X-13,b-q),(X+13,b-q)],1.4,(50,90,130)) for q in(14,30,44)];o.ll([(X,b-54),(X,b-124),(x+w+6,b-126)],3,FE,1.2);o.p([(X,b-30),(X+5,b-22),(X,b-17),(X-5,b-22)],BR,.8,.9);o.bic(x+w-2,b,.85,VM);[o.vas(6+i*0+8,b,1,TE,AM) for i in range(1)];arv(o,W-8,b,1.05) if 0 else None;o.r(8,b-150+40,2.4,110,FE,.6,1.2);[o.p([(9,b-110),(9+22*math.cos(a+.12),b-110+22*math.sin(a+.12)),(9+22*math.cos(a-.12),b-110+22*math.sin(a-.12))],BR,1,1.2) for a in(-1.2,.9,3)]
@ob('15-casa-com-varanda')
def _(o,b,C,W):
  x=28;w=W-56;o.par(x,b-122,w,122,(190,206,150),'tabua',soco=PE);o.p([(x,b-120),(C,b-176),(x+w,b-120)],(190,206,150),3,2.2);o.agu(x,x+w,b-120,56,TE,CR,12);o.arco(C-13,b-154,26,28,CR,1.8,1.8);o.arco(C-9,b-150,18,23,IN,1.2,1.1);o.fil(x+18,x+w-18,4,b-112,20,26,m=CR,ven=VE,luz=.4)
  o.p([(x-16,b-66),(x-4,b-80),(x+w+4,b-80),(x+w+16,b-66)],TE,2.6,2.1);[o.l([(x-6+i*(w+12)/17,b-68),(x+2+i*(w-4)/17,b-79)],1,esc(TE,.6)) for i in range(1,17)];o.r(x-14,b-8,w+28,8,MD,1.8,1.9);[o.r(q,b-66,6,58,CR,1.4,1.6) for q in(x-10,x+44,x+w-50,x+w+4)];grade(o,x-8,b-22,56,14,CR,5);grade(o,x+w-48,b-22,56,14,CR,5)
  o.jl(x+14,b-56,22,30,CR,luz=1);o.jl(x+w-36,b-56,22,30,CR);o.prt(C-15,b-8,30,52,VE,1,CR,1);rede(o,x-4,x+44,b-44,15,(230,130,100));o.gen(x+w-22,b-9,LL,1);[o.l([(q,b-66),(q,b-58)],1,PR) or o.e(q,b-54,6,5,VD2,1.6,1.2) or o.e(q+2,b-53,2,2,RO,.5,.7) for q in(x+18,x+w-18)];o.p([(C-18,b),(C-15,b-5),(C+15,b-5),(C+18,b)],CO,1,1.4);arb(o,10,b,1.1,VE,RO);arb(o,W-10,b,1.1,VE,AM)
@ob('15-casa-atelier')
def _(o,b,C,W):
  x=18;w=W-50;o.par(x,b-104,w,104,(130,142,196),'tij',soco=PE);[o.p([(x+4+i*w/3,b-104),(x+4+i*w/3,b-142),(x+w/3-2+i*w/3,b-104)],VZ,2,2.1) or o.l([(x+4+i*w/3+k*18,b-105),(x+4+i*w/3+k*18,b-140+k*18)],1.3,CR) or o.ll([(x+3+i*w/3,b-145),(x+w/3+i*w/3,b-105)],4,CR,1.6) for i in range(3) for k in(1,2)];o.r(x-4,b-108,w+8,7,CR,1.8,1.9)
  o.r(x+12,b-88,118,72,CR,2,2);o.r(x+15,b-85,112,66,IN,.8,1);[o.it('quadro',x+28+i*22,b-60,1.4) for i in range(5)];X=x+56;[o.ll([(X,b-52),(X+d,b-19)],2,MD2,1) for d in(-10,0,10)];o.r(X-15,b-51,30,22,BR,1.2,1.4);o.e(X-6,b-42,4,4,VM,.6,.6);o.p([(X-13,b-31),(X-2,b-40),(X+6,b-34),(X+13,b-38),(X+13,b-31)],VD2,.6,.7);o.gen(X+28,b-19,VM,1.3);o.ll([(X+24,b-38),(X+16,b-40)],1.6,PL,1);o.vit(x+96,b-34,28,15,['lata'],MD2,.7,0,vz=0)
  o.prt(x+146,b,32,66,(226,140,80),vid_=1,m=CR);[o.e(x+w-16+0,b-84+i*13,5,5,(VM,AM,VD,AZ)[i],1.4,1.4) for i in range(4)];o.p([(W-24,b),(W-30,b-16),(W-34,b-26),(W-20,b-46),(W-8,b-30),(W-14,b-16),(W-10,b)],(200,120,90),3,2);o.e(W-20,b-32,4,5,(62,68,90),.6,1.2);o.vas(10,b,1)
@ob('15-casa-em-fita')
def _(o,b,C,W):
  n=4;w=(W-28)/n;K=((222,120,100),(236,196,110),(130,180,160),(124,154,200));A=(118,132,112,126)
  for i,c in enumerate(K):
    x=14+i*w;h=A[i];o.par(x,b-h,w,h,c,('','tij','','tabua')[i],soco=PE)
    if i%2:o.tel(x+3,x+w-3,b-h,24,12,TE,ab=4)
    else:o.agu(x+4,x+w-4,b-h,28,SL,CR,4,oit=c)
    o.jl(x+w/2-20,b-h+16,15,28,CR,arco=i%2,luz=i==1,flor=1);o.jl(x+w/2+5,b-h+16,15,28,CR,arco=i%2,luz=i==2,flor=1);o.jl(x+10,b-46,17,28,CR,luz=i%2==0);o.prt(x+w-28,b-4,19,46,(VE,AZ,VM,(120,70,50))[i],1,CR,1);o.r(x+w-34,b-4,31,4,CO,.8,1.3)
    if i:o.cha(x-6,b-h-14,12,24,TJ,i==2)
  o.gen(52,b,LL,.95);o.bic(C+18,b,.8,AZ);o.vas(9,b,.8);o.vas(W-9,b,.8);o.gen(W-52,b,OC,.95)
@ob('15-casa-de-esquina')
def _(o,b,C,W):
  o.par(16,b-116,88,116,(236,196,150),'tij',soco=PE);o.par(W-104,b-116,88,116,(236,196,150),'tij',soco=PE);o.p([(C-32,b),(C-32,b-126),(C+32,b-126),(C+32,b)],CR,4.6,2.3);o.p([(C-39,b-124),(C,b-154),(C+39,b-124)],SL,3.4,2.2);o.e(C,b-156,3.4,3.4,LT,1,1.2);o.cor(16,b-116,86,CR,1);o.cor(W-102,b-116,86,CR,1)
  [o.r(C-24+i*17,b-116,14,38,CR,1,1.3) or o.r(C-22+i*17,b-113,10,32,(IN,VI,IN)[i],.8,1) for i in range(3)];o.bal(C-28,b-74,56,12,PR,CR);o.prt(C-15,b-5,30,58,VE,1,CR,1,1);o.esa(C,b,56,2,2.5)
  for x0 in(26,W-94):[o.jl(x0+k*28,yy,19,30,CR,ven=TQ if yy<b-80 else None,luz=(k+(yy>b-80)+(x0>99))%3==0,flor=yy<b-80) for k in(0,1) for yy in(b-104,b-48)]
  poste(o,8,b,60);o.gen(W-10,b,VM,.95);o.vas(C-38,b,.85);o.vas(C+38,b,.85)
@ob('15-casa-alpina',VD2)
def _(o,b,C,W):
  x=C-68;w=136;o.par(x,b-44,w,44,(186,180,168),'pedra');o.par(x-6,b-118,w+12,76,(176,112,62),'tabua');o.p([(x-6,b-116),(C,b-204),(x+w+6,b-116)],(176,112,62),3,2.2);o.cha(x+w-34,b-176,17,40,PE,1);o.agu(x-10,x+w+10,b-114,92,(96,72,60),CR,16);[o.p([(C-74+i*(148)/16*1,b-116),(C-70+i*9.2,b-108),(C-65+i*9.2,b-116)],CR,.6,1) for i in range(16)]
  o.arco(C-15,b-168,30,34,CR,1.8,1.8);o.arco(C-11,b-164,22,29,IN,1.2,1.1);[o.jl(q,b-102,22,28,CR,luz=i,ven=VM) for i,q in enumerate((x+16,x+w-38))];o.jl(C-10,b-102,20,28,CR,luz=1);o.r(x-16,b-54,w+32,7,MD2,1.6,1.8);[o.p([(x-12+i*10,b-54),(x-12+i*10,b-68),(x-8+i*10,b-68),(x-8+i*10,b-54)],CR,.6,1) for i in range(17)];o.r(x-16,b-71,w+32,4,CR,1,1.4);[o.e(x-8+i*11,b-73,4.4,4,(VM,VD2,BR,VE)[i%4],1.1,1) for i in range(15)]
  o.prt(C-15,b,30,40,VE,0,CR,1,1);[o.jl(q,b-34,20,20,CR,luz=1) for q in(x+14,x+w-34)];[o.ll([(x-22+k*5,b),(x-14+k*5,b-50)],2.4,(VM,AZ)[k%2],1) for k in(0,1)];o.pin(16,b,100,34);o.pin(W-14,b,76,28);o.gen(W-34,b,VM,1)
@ob('15-casa-com-mansarda')
def _(o,b,C,W):
  x=30;w=W-60;o.par(x,b-116,w,116,(238,222,190),'bloco',soco=PE);o.p([(x-6,b-114),(x+8,b-164),(x+w-8,b-164),(x+w+6,b-114)],SL,4.4,2.4);[o.l([(x-3+k*3.4,b-124-k*9),(x+w+3-k*3.4,b-124-k*9)],.9,esc(SL,.62)) for k in range(4)];o.r(x+6,b-170,w-12,7,CR,1.6,1.8);[o.cha(q,b-164,14,22,TJ,i) for i,q in enumerate((x+14,x+w-28))]
  for i in range(3):q=C-14+(i-1)*56;o.r(q-3,b-152,34,34,CR,1.8,1.8);o.p([(q-7,b-150),(q+14,b-165),(q+35,b-150)],CR,1.8,1.8);o.jl(q+4,b-146,20,24,CR,arco=1,luz=i!=1,sob=0)
  o.cor(x,b-116,w,CR,1);o.fil(x+16,x+w-16,5,b-100,18,30,m=CR,ven=(100,130,150),luz=.3);[o.jl(q,b-50,20,32,CR,ven=(100,130,150),luz=q>C) for q in(x+20,x+58,x+w-78,x+w-40)] if w>180 else 0;o.prt(C-15,b-5,30,56,(90,60,50),1,CR,1,1);o.bal(C-22,b-64,44,9,PR,CR);o.esa(C,b,54,2,2.6);o.cip(14,b,72,10);o.cip(W-14,b,72,10);o.gen(C+34,b,RS,1)
@ob('15-casa-com-jardim',VD2)
def _(o,b,C,W):
  x=C-40;w=148;o.par(x,b-96,w,96,(250,236,206),'tabua',soco=PE);o.tel(x,x+w,b-96,50,40,(196,86,70),ab=10);o.cha(x+w-42,b-126,15,32,TJ,1);[o.jl(q,b-78,26,32,CR,ven=VD,flor=1,luz=i) for i,q in enumerate((x+18,x+w-44))];o.prt(x+w/2-14,b-4,28,56,VD,1,CR,1);o.p([(x+w/2-24,b-62),(x+w/2,b-76),(x+w/2+24,b-62)],(196,86,70),1.8,1.8)
  arv(o,50,b,2.5);[o.e(50+a,b-e,3,3,VM,.9,1) for a,e in((-16,66),(4,80),(18,70),(-6,94),(12,100),(-22,78))];o.l([(66,b-62),(66,b-22)],1,PR);o.l([(80,b-62),(80,b-22)],1,PR);o.r(62,b-23,22,3,MD,.8,1.2);o.gen(73,b-19,RS,.85)
  o.p([(x+w/2-12,b-4),(x+w/2+12,b-4),(x+w/2+22,b),(x+w/2-22,b)],PE,1,1.3);[o.flo(q0,q1,b,6) for q0,q1 in((8,34),(x+4,x+w/2-26),(x+w/2+28,x+w-4),(x+w+8,W-10))];o.cer(x+w+4,W-4,b,15);o.cer(4,38,b,13);o.gen(100,b,OC,1.05);o.p([(106,b-14),(106,b-22),(116,b-22),(116,b-14)],CE,1.2,1.3);o.l([(116,b-18),(122,b-22)],1.6,CE);arb(o,W-22,b-0,1.0,VE,LL)
@ob('15-casa-modular')
def _(o,b,C,W):
  for x,y,w,h,c,t in((16,b-58,112,58,(226,226,220),'painel'),(128,b-58,118,58,(222,140,90),'ripa'),(66,b-114,112,56,(96,150,160),'painel'),(178,b-114,58,56,(240,206,120),'')):o.par(x,y,w,h,c,t);o.r(x-3,y-4,w+6,6,FE,1.4,1.6)
  o.sal(28,b-46,64,36,FE,n=2,c=(VM,AZ));o.prt(100,b,22,48,MD,vid_=1,m=FE);o.sal(140,b-46,60,36,FE,n=2,c=(VD,LL));o.r(210,b-46,28,46,PR,1.4,1.6);[o.l([(212,b-42+k*6),(236,b-42+k*6)],1,FE) for k in range(7)];o.sal(78,b-102,88,34,FE,n=3,c=(OC,TQ,RS));o.jl(192,b-100,30,30,FE,luz=1,sob=0);grade(o,18,b-74,46,12,FE,6);o.gen(32,b-62,AZ,.9);o.vas(50,b-62,.75);o.sol(76,b-117,4,26,20,0,11);o.ll([(246,b),(250,b-56),(240,b-114)],2.4,FE,1) if 0 else None;arb(o,W-8,b,.95);arb(o,8,b,.9)
@ob('15-casa-contemporanea')
def _(o,b,C,W):
  o.par(28,b-124,132,124,(236,232,222),'');o.p([(20,b-122),(20,b-132),(168,b-152),(168,b-140)],(80,86,98),3,2.3);o.p([(28,b-124),(160,b-140),(160,b-124)],VZ,1.4,1.7);o.par(156,b-84,104,84,(186,122,72),'ripa');o.r(150,b-93,118,11,(80,86,98),2.2,2)
  o.r(40,b-110,92,98,(80,86,98),2,2);o.r(44,b-106,84,90,IN,.8,1);o.r(44,b-62,84,5,CR,.8,1.1);grade(o,44,b-74,84,12,FE,8);o.gen(66,b-62,VM,1.05);o.gen(100,b-62,TQ,1.05);o.gen(74,b-17,OC,1.1);o.r(84,b-28,26,4,MD,.8,1.1);o.r(94,b-24,4,8,MD2,.6,.9);[o.l([(q,b-106),(q,b-16)],1.6,(80,86,98)) for q in(72,100)];o.l([(50,b-50),(74,b-98)],2,(255,255,255,90))
  o.prt(172,b,30,64,(60,66,78),vid_=1,m=CR);o.sal(212,b-66,38,44,CR,n=1,c=(LL,));o.r(130,b-5,80,5,CO,1,1.4);o.cip(12,b,86,11);arv(o,W-12,b,1.25);[o.vas(172+i*32,b-93,.7,CO,RO) for i in range(3)];o.gen(146,b-3,AZ,1)
@ob('15-bangalo',VD2)
def _(o,b,C,W):
  x=34;w=W-68;o.par(x,b-78,w,74,(206,160,104),'tabua');o.p([(x-24,b-74),(x+34,b-130),(x+w-34,b-130),(x+w+24,b-74)],(110,140,92),4.6,2.4);[o.l([(x-16+k*9,b-82-k*9),(x+w+16-k*9,b-82-k*9)],.9,(70,96,60)) for k in range(5)];o.r(C-44,b-134,88,28,(206,160,104),2.2,2);o.p([(C-58,b-130),(C-34,b-154),(C+34,b-154),(C+58,b-130)],(110,140,92),3,2.2);[o.jl(q,b-125,16,14,CR,luz=1,sob=0) for q in(C-32,C-8,C+16)];o.r(x-14,b-9,w+28,9,PE,2,2);y=b-9
  [o.p([(q-3,y),(q,y-64),(q+9,y-64),(q+12,y)],PE,2,1.8) for q in(x-6,x+52,x+w-61,x+w-3)];o.jl(x+18,y-52,24,32,CR,luz=1,ven=VE);o.jl(x+w-42,y-52,24,32,CR,ven=VE);o.prt(C-16,y,32,56,(90,60,40),1,CR,1,1);o.esa(C,b,52,2,3);o.ban_(x+62,y,0.1) if 0 else None;o.r(x+66,y-15,24,3,MD2,.8,1.1);o.gen(x+78,y-2,AZ,1);o.vas(C+30,y,.85);[o.l([(q,y-64),(q,y-56)],1,PR) or o.r(q-3.4,y-56,6.8,9,IN,.8,1.2) for q in(C-28,C+28)];arb(o,12,b,1.4,VE,RO);arb(o,W-12,b,1.4,VE,LJ);palm(o,W-30,b,118,1.2) if 0 else None
@ob('15-casa-terraco')
def _(o,b,C,W):
  o.par(18,b-82,W-36,82,(240,226,196),'',soco=PE);o.r(12,b-92,W-24,12,CR,2.4,2.1);o.par(86,b-140,122,48,(214,130,96),'');o.r(78,b-150,138,12,CR,2.4,2.1);o.sal(98,b-132,98,38,CR,n=2,c=(VM,AZ));grade(o,16,b-106,68,14,FE,7);grade(o,W-52,b-106,36,14,FE,7)
  o.r(40,b-140,2,48,CR,.4,1);[o.p([(41,b-148),(20+i*8.4,b-134+abs(i-2)*1.4),(28.4+i*8.4,b-134+abs(i-1.5)*1.4)],(AM,BR)[i%2],1,1.1) for i in range(5)];o.gen(30,b-92,OC,.95);o.gen(56,b-92,LL,.95);o.vas(74,b-92,.75);[o.vas(q,b-92,.8) for q in(W-44,W-26)];[o.vas(q,b-150,.65,TE,AM) for q in(90,204)]
  o.sal(32,b-66,70,48,CR,n=2,c=(TQ,RS));o.prt(C-15,b,30,60,(80,120,110),vid_=1,m=CR);o.sal(W-102,b-66,70,48,CR,n=2,c=(VD,OC));arb(o,8,b,1);arb(o,W-8,b,1);o.gen(C+28,b,AZ,1)
@ob('15-casa-sobre-pilotis',VD2)
def _(o,b,C,W):
  x=22;w=W-44;o.par(x,b-140,w,66,(240,238,230),'');o.r(x-6,b-148,w+12,10,CR,2,2);o.r(x-4,b-78,w+8,8,CR,1.8,1.9);o.r(x+22,b-155,w-44,8,MD2,1.6,1.6);[o.e(x+33+i*22.4,b-157-(i%2)*2,12.6,7,(VE,VD2)[i%2],2.4,1.5) or (o.e(x+37+i*22.4,b-160,2,2,(RO,AM,BR)[i%3],.5,.7) if i%2 else 0) for i in range(9)];o.r(x+10,b-130,w-20,40,FE,1.8,1.9);[o.sal(x+13+i*(w-26)/4,b-127,(w-26)/4-4,34,FE,n=1,c=((VM,OC,TQ,LL)[i],)) for i in range(4)]
  [o.p([(q-6,b),(q-3.4,b-70),(q+3.4,b-70),(q+6,b)],CR,2,1.9) for q in(x+14,x+66,x+w-66,x+w-14)];o.r(C-26,b-70,52,70,VZ,1.8,1.9);[o.l([(C-26+k*13,b-69),(C-26+k*13,b-1)],1.3,CR) for k in(1,2,3)];[o.r(C-22+i*5.4,b-4-(i+1)*8,6.4,3.2,PE,.8,1.2) for i in range(8)];o.ll([(C-22,b-5),(C+22,b-69)],2.2,MD2,1.2);o.ll([(C-22,b-24),(C+10,b-69)],1.4,FE,1)
  o.car(x+40,b,1.05,TQ);[o.ll([(q,b-70),(q,b-19)],1.2,CR,1.1) for q in(x+w-47,x+w-31)];o.r(x+w-50,b-20,22,3.4,MD,.8,1.2);o.gen_(x+w-39,b-15,VM,.86);arv(o,W-8,b,1.25);o.gen(C+38,b,OC,1);arb(o,10,b,1.1,VE,RO)
@ob('15-casa-georgiana')
def _(o,b,C,W):
  x=24;w=W-48;R_=(168,74,66);o.par(x,b-140,w,140,R_,'tij',soco=PE);o.tel(x,x+w,b-140,34,26,SL,ab=7);[o.cha(q,b-156,20,40,R_,i) for i,q in enumerate((x+6,x+w-26))];o.cor(x,b-140,w,CR,1);[o.r(q-8,b-168,16,16,CR,1.4,1.5) or o.p([(q-11,b-167),(q,b-178),(q+11,b-167)],CR,1.6,1.6) or o.jl(q-4.5,b-165,9,10,CR,luz=1,sob=0) for q in(C-34,C,C+34)]
  o.fil(x+18,x+w-18,5,b-122,19,32,m=CR,luz=.35);[o.jl(q,b-66,19,36,CR,luz=i%3==0) for i,q in enumerate((x+18,x+55,x+w-74,x+w-37))];o.r(x-1,b-80,w+2,5,CR,1.2,1.5);o.r(C-24,b-66,48,62,CR,2,1.9);o.fro(C-24,b-60,48,15,CR);o.prt(C-14,b-7,28,46,(40,60,80),1,CR,1);o.esa(C,b,62,3,2.6);o.col(C-20,b-7,54,6);o.col(C+20,b-7,54,6);o.cip(12,b,62,9);o.cip(W-12,b,62,9);[o.r(q,b-9,24,9,VE,3,1.5) for q in(x+20,x+w-44)];o.gen(C+40,b,NO,1.05)
@ob('15-casa-neogotica')
def _(o,b,C,W):
  P=(196,186,170);x=C-70;w=140;o.par(x,b-110,w,110,P,'bloco',soco=C2)
  o.p([(x-4,b-106),(C,b-206),(x+w+4,b-106)],P,3.4,2.2);o.agu(x,x+w,b-106,100,(86,80,104),CR,8);[o.p([(q-7,b-104),(q,b-160),(q+7,b-104)],(86,80,104),2.4,2) or o.par(q-6,b-116,12,116,P,'') or o.e(q,b-162,2.6,2.6,LT,.8,1) for q in(x+2,x+w-2)];o.r(C-1.4,b-236,2.8,24,LT,.6,1.1);o.e(C,b-238,3.4,3.4,LT,1,1.2)
  o.e(C,b-142,19,19,CR,2.2,2);[o.e(C+9.4*math.cos(k*math.pi/3),b-142+9.4*math.sin(k*math.pi/3),4.8,4.8,((90,130,210),VM,AM)[k%3],.8,1) for k in range(6)];o.e(C,b-142,4.4,4.4,LT,1,1)
  for q in(x+20,x+w-42):o.ogiva(q-3,b-92,28,64,CR,1.7);o.ogiva(q,b-87,22,58,IN,1.2);o.l([(q+11,b-84),(q+11,b-30)],1.5,CR);[o.l([(q+1,b-60+k*14),(q+21,b-60+k*14)],1.1,CR) for k in(0,1)];o.r(q-5,b-29,32,4,CR,.8,1.2)
  o.ogiva(C-21,b-86,42,86,CR,2);o.ogiva(C-16,b-79,32,79,(96,60,50),1.7);o.l([(C,b-74),(C,b-1)],1.4);[o.ll([(C-14,b-q),(C-4,b-q)],1.2,PR,.5) or o.ll([(C+4,b-q),(C+14,b-q)],1.2,PR,.5) for q in(20,48)];o.esa(C,b,56,2,2);o.pin(18,b,84,28);poste(o,W-20,b,70);[o.e(x+6+k%3*5,b-8-k*8,5,4.4,VE,1.4,1) for k in range(9)];o.gen(C+36,b,(120,60,90),1)
@ob('15-casa-prairie',VD2)
def _(o,b,C,W):
  P=(214,150,96);o.par(46,b-66,W-92,66,P,'tij',soco=PE);o.p([(14,b-64),(34,b-78),(W-34,b-78),(W-14,b-64),(W-18,b-59),(18,b-59)],(126,74,54),3,2.2);o.par(C-70,b-122,140,46,P,'tij');o.p([(C-104,b-120),(C-82,b-136),(C+82,b-136),(C+104,b-120),(C+100,b-115),(C-100,b-115)],(126,74,54),3,2.2);o.cha(C-16,b-134,34,30,PE,1)
  o.r(C-62,b-112,124,26,CR,1.6,1.7);[o.r(C-59+i*20.4,b-109,17,20,(IN,VZ)[i%2],.8,1) or o.l([(C-59+i*20.4+8.5,b-109),(C-59+i*20.4+8.5,b-89)],1,MD2) or o.r(C-54+i*20.4,b-108,3.4,3.4,VM,.3,.5) for i in range(6)]
  o.r(58,b-52,96,32,CR,1.6,1.7);[o.r(61+i*18.4,b-49,15.4,26,(VZ,IN)[i%2],.8,1) or o.r(66+i*18.4,b-48,3.4,3.4,AM,.3,.5) for i in range(5)];o.r(W-154,b-52,96,32,CR,1.6,1.7);[o.r(W-151+i*18.4,b-49,15.4,26,(IN,VZ)[i%2],.8,1) for i in range(5)]
  o.prt(C-15,b,30,52,(110,60,44),vid_=1,m=CR);[o.r(q-9,b-24,18,24,PE,2,1.8) or o.e(q,b-27,11,6,VE,2,1.4) or o.e(q+3,b-29,2.2,2.2,RO,.6,.8) for q in(C-38,C+38)];o.r(24,b-22,24,22,P,2,1.9);o.r(W-48,b-22,24,22,P,2,1.9);arv(o,18,b,1.3);arv(o,W-16,b,1.4);o.gen(C+62,b,TQ,1)
@ob('15-casa-ribeirinha',VD2)
def _(o,b,C,W):
  agua(o,3,b-7,W-6,16);x=C-74;w=134;o.par(x,b-130,w,66,(120,180,170),'tabua');o.p([(x-14,b-128),(x+30,b-168),(x+w-30,b-168),(x+w+14,b-128)],(180,150,96),4.2,2.3);r=random.Random(2);[o.l([(x-8+k*9+i*10,b-134-k*8+r.random()*3) for i in range(int((w+20-18*k)//10)+1)],1,(130,100,56)) for k in range(4)]
  y=b-62;[o.r(q,y,7,60,MD2,1.6,1.7) for q in(x-12,x+30,x+74,x+w+2,x+w+34)];o.r(x-20,y-4,w+66,8,MD,2,1.9);grade(o,x+w+4,y-18,40,14,MD2,6);grade(o,x-18,y-18,17,14,MD2,6);o.jl(x+16,b-116,24,28,CR,luz=1,ven=(200,90,70));o.jl(x+w-40,b-116,24,28,CR,ven=(200,90,70));o.prt(C-20,y-4,26,52,(200,90,70),0,CR,1);o.gen(x+w+18,y-4,AM,1.05);o.l([(x+w+24,y-20),(x+w+52,y-34),(x+w+54,b-6)],.9,PR);[o.ll([(x+w+34+d,y+2),(x+w+46+d,b-4)],2.6,MD,1.4) for d in(0,11)];[o.ll([(x+w+35+k*2.2,y+9+k*10),(x+w+48+k*2.2,y+9+k*10)],2,LT,1.2) for k in range(5)]
  o.bar(48,b,1,(210,100,60),0);o.gen(44,b-6,AZ,.9);o.ll([(52,b-22),(70,b+2)],1.6,MD,1);palm(o,W-16,b-6,130,1.4);palm(o,18,b-6,108,1.2)
@ob('15-casa-em-l')
def _(o,b,C,W):
  o.par(20,b-138,92,138,(108,150,190),'tabua',soco=PE);o.agu(20,112,b-138,46,TE,CR,9,oit=(108,150,190));o.par(108,b-82,148,82,CR,'',soco=PE);o.p([(104,b-80),(108,b-114),(250,b-98),(266,b-80)],TE,3.6,2.2);[o.l([(114+i*15,b-82),(116+i*14,b-112+i*1.4)],.9,esc(TE,.6)) for i in range(1,10)]
  o.jl(56,b-152,20,18,CR,luz=1,sob=0);[o.jl(q,b-124,22,32,CR,ven=CR and (70,100,140),luz=q>50,flor=1) for q in(34,76)];o.jl(34,b-62,24,34,CR,luz=1);o.prt(76,b-4,26,54,(170,64,56),1,CR,1);o.r(68,b-4,42,4,CO,1,1.3);o.sal(122,b-62,56,42,CR,n=2,c=(OC,LL));o.r(192,b-64,56,64,CR,1.4,1.7);[o.r(195,b-60+k*15,50,13,(220,214,196),1,1.1) for k in range(4)];o.cha(212,b-94,14,24,TJ,1);o.car(176,b,.01) if 0 else None;arb(o,10,b,1.1,VE,RO);arb(o,W-10,b,1.1);o.bic(158,b,.8,VM)
@ob('15-casa-com-atrio')
def _(o,b,C,W):
  P=(206,120,84);o.par(16,b-84,W-32,84,(236,200,150),'',soco=(150,60,50));o.tel(16,96,b-84,28,18,P,ab=7);o.tel(W-96,W-16,b-84,28,18,P,ab=7);o.r(96,b-90,W-192,90,(196,216,220),1.4,1.6);o.r(92,b-96,W-184,8,CR,1.8,1.8)
  o.r(100,b-86,W-200,84,(214,236,238),.6,1);arv(o,C,b-8,1.75);o.r(104,b-10,W-208,10,CO,1.4,1.5);agua(o,112,b-7,W-224,6);[o.col(q,b,86,9) for q in(102,W-102)];o.gen(C-28,b-8,BR,1);o.gen(C+28,b-8,(200,90,90),1)
  for x0 in(16,W-96):o.jl(x0+12,b-68,18,30,CR,arco=1,luz=x0==16,flor=1);o.jl(x0+50,b-68,18,30,CR,arco=1,luz=x0>16,flor=1);o.r(x0+32,b-50,0.1,.1,CR,0,0)
  o.prt(42,b,26,46,(150,60,50),0,CR);o.prt(W-68,b,26,46,(150,60,50),0,CR);o.vas(82,b,.95);o.vas(W-82,b,.95,TE,AM);o.cip(8,b,60,8);o.cip(W-8,b,60,8)
@ob('15-casa-circular',VD2)
def _(o,b,C,W):
  x=34;w=W-68;o.par(x,b-74,w,74,(236,206,156),'',soco=TJ);[o.l([(C+(w/2-3)*math.sin(a),b-73),(C+(w/2-3)*math.sin(a),b-10)],.8,(170,130,90)) for a in(-1.2,-.9,.9,1.2)];o.p([(x-22,b-70)]+[(C-(w/2+16)*math.cos(math.pi*i/20),b-74-68*math.sin(math.pi*i/20)**.8) for i in range(21)]+[(x+w+22,b-70)],(196,160,92),5,2.4)
  [o.l([(C+(w/2+14)*u,b-73),(C+(w/2+14)*u*.6,b-74-48*math.sqrt(1-u*u*.7)),(C,b-141)],1,(134,100,52)) for u in(-.85,-.6,-.35,-.12,.12,.35,.6,.85)];[o.p([(x-20+i*(w+40)/22,b-73),(x-20+(i+1)*(w+40)/22,b-73),(x-20+(i+.5)*(w+40)/22,b-64)],(176,140,78),.7,1) for i in range(22)];o.e(C,b-142,12,7,TJ,2,1.8);o.e(C,b-150,4,5,LT,1.2,1.4)
  [o.e(q,b-42,14,14,CR,1.8,1.8) or o.e(q,b-42,10,10,IN,1.2,1.1) or o.l([(q-10,b-42),(q+10,b-42)],1.2,CR) or o.l([(q,b-52),(q,b-32)],1.2,CR) for q in(x+28,x+w-28)];o.prt(C-16,b-4,32,56,(96,140,110),1,CR,1);[o.p([(x+4+i*12,b-14),(x+10+i*12,b-22),(x+16+i*12,b-14)],(TJ,OC,VE)[i%3],.7,.9) for i in range(int(w//12)-1) if abs(x+10+i*12-C)>26];arb(o,14,b,1.3,VE,RO);o.gen(W-20,b,OC,1.05);o.vas(W-36,b,.9)
@ob('15-casa-bandeirista')
def _(o,b,C,W):
  x=30;w=W-60;o.par(x,b-90,w,86,BA,'',soco=PE);o.p([(x-26,b-86),(x+44,b-142),(x+w-44,b-142),(x+w+26,b-86),(x+w+20,b-80),(x-20,b-80)],TE,4.6,2.4);[o.l([(x-22+i*(w+44)/20,b-86),(x+46+i*(w-92)/20,b-140)],1,esc(TE,.6)) for i in range(1,20)];o.r(x+40,b-147,w-80,7,esc(TE,.8),1.8,1.8);o.r(x-8,b-6,w+16,6,CO,1.4,1.7)
  o.r(C-52,b-80,104,74,(120,84,62),1.4,1.6);[o.r(q,b-80,7,74,MD2,1.4,1.6) for q in(C-55,C-22,C+15,C+48)];o.r(C-56,b-84,112,6,MD,1.4,1.6);o.prt(C-13,b-6,26,54,(70,100,120),0,MD2);o.ban_(C-50,b-6,24) if 0 else None;o.gen(C-36,b-6,OC,1.05);o.vas(C+36,b-6,.9);o.r(C+28,b-14,0.1,.1,CR,0,0)
  [o.r(q-3,b-66,28,34,MD2,1.6,1.7) or [o.r(q+k*5.4,b-63,3,28,MD,.6,1) for k in range(4)] for q in(x+18,x+w-40)];o.r(x+6,b-4,0.1,.1,CR,0,0);arv(o,14,b,1.3);o.e(W-34,b-9,8,9,TE,2.4,1.7);o.r(W-38,b-20,8,4,TE,.8,1.3);[o.e(W-14+a,b-6-e,4,4,(214,164,106),1,1.1) for a,e in((-5,0),(4,0),(0,7))]
@ob('15-casa-de-madeira',VD2)
def _(o,b,C,W):
  x=C-82;w=164;o.par(x,b-98,w,92,(216,158,96),'tabua');o.p([(x,b-96),(C,b-160),(x+w,b-96)],(216,158,96),3,2.2);[o.l([(C-(160-q)*1.28+4,b-q),(C+(160-q)*1.28-4,b-q)],.9,(140,92,50)) for q in range(104,156,7)];o.cha(x+w-44,b-138,16,38,PE,1);o.agu(x,x+w,b-96,64,(150,66,60),CR,13);o.r(x-8,b-12,w+16,12,PE,2,2);o.jl(C-12,b-134,24,26,CR,luz=1,ven=(90,130,100))
  [o.r(q,b-98,7,86,CR,1.4,1.5) for q in(x-1,x+w-6)];[o.jl(q,b-78,28,34,CR,ven=(90,130,100),flor=1,luz=i) for i,q in enumerate((x+22,x+w-50))];o.prt(C-15,b-12,30,58,(90,130,100),1,CR,1);o.esa(C,b,58,3,4);[o.r(x+6+i*9,b-20,6,8,(214,164,106),1.4,1.1) for i in range(0)];[o.e(16+k%2*9,b-5-k//2*8,4.6,4.4,(214,164,106),1.2,1.2) for k in range(6)];o.gen(W-20,b,VM,1.05);arb(o,W-36,b,.9,VE,BR);o.r(x+8,b-20,0.1,.1,CR,0,0)
@ob('15-casa-acoriana')
def _(o,b,C,W):
  x=C-80;w=160;o.par(x,b-112,w,112,BA,'',soco=AZ);[o.r(q,b-112,8,112,AZ,1.6,1.7) for q in(x-2,x+w-6)];o.tel(x,x+w,b-112,50,40,TE,ab=9);[o.p([(q-s*6,b-109),(q-s*6,b-116),(q+s*8,b-120),(q+s*13,b-127),(q+s*10,b-112)],TE,1.4,1.5) for q,s in((x-7,-1),(x+w+7,1))];o.cha(x+20,b-142,14,28,BA,1)
  [o.jl(q,b-90,24,42,AZ,ven=None,luz=i,arco=1) for i,q in enumerate((x+20,x+w-44))];[o.r(q-6,b-46,36,5,AZ,1,1.4) for q in(x+20,x+w-44)];[o.e(q+k*9,b-49,4,3.6,(RO,VD2,RS,VD)[k],1,1) for q in(x+18,x+w-46) for k in range(4)];o.prt(C-16,b-5,32,72,AZ,1,CR,0,1);o.esa(C,b,54,2,2.5);o.r(C-13,b-100,26,14,CR,1.2,1.4);[o.e(C-7+i*7,b-93,2.6,2.6,AZ,.6,.8) for i in range(3)];o.gen(18,b,VM,1.05);[o.ll([(W-28,b),(W-24,b-34),(W-12,b-34),(W-8,b)],1.8,MD,1)];[o.it('peixe',W-24+i*6,b-27,.6) for i in range(3)];o.vas(x+46+8,b,.0+.8,TE,RO)
@ob('15-vila-operaria')
def _(o,b,C,W):
  n=5;w=(W-24)/n;x0=12;o.par(x0,b-98,W-24,98,(186,90,70),'tij',soco=PE);o.tel(x0,W-12,b-98,38,14,SL,ab=6);[o.cha(x0+w*(i+1)-8,b-124,16,30,(186,90,70),i%2==0) for i in range(4)];[o.p([(x0+w*(i+.5)-16,b-104),(x0+w*(i+.5),b-122),(x0+w*(i+.5)+16,b-104)],(186,90,70),1.6,1.7) or o.agu(x0+w*(i+.5)-16,x0+w*(i+.5)+16,b-104,18,SL,CR,3,tx=0) or o.e(x0+w*(i+.5),b-110,4,4,IN,.8,1.2) for i in range(n)]
  for i in range(n):
    x=x0+i*w;o.l([(x,b-98),(x,b)],2,CR) if i else 0;[o.jl(x+9+k*25,b-88,16,26,CR,luz=(i+k)%3==0) for k in(0,1)];o.r(x+3,b-54,w-6,4,CR,.8,1.2);o.jl(x+8,b-42,20,26,CR,luz=i%2,flor=1);o.prt(x+w-24,b-3,17,42,(VE,AZ,VM,TQ,OC)[i],0,CR);o.r(x+w-28,b-3,25,3,CO,.6,1.1)
  o.l([(x0+8,b-48),(x0+w*2,b-44),(x0+w*3,b-48)],.0+.8,PR) if 0 else None;o.gen(C-34,b,AZ,1);o.gen(C+30,b,OC,1);o.bic(W-44,b,.8,VM);o.vas(8,b,.8)
@ob('15-casa-sertaneja',(226,180,110))
def _(o,b,C,W):
  x=C-82;w=164;o.par(x,b-78,w,78,(246,226,180),'',soco=(196,110,70));o.p([(x-18,b-74),(x+14,b-116),(x+w-14,b-116),(x+w+18,b-74)],TE,4.2,2.3);[o.l([(x-16+i*(w+32)/18,b-75),(x+16+i*(w-32)/18,b-114)],1,esc(TE,.6)) for i in range(1,18)];o.jl(x+20,b-60,22,28,(70,120,160),v=(70,120,160),sob=1);o.jl(x+w-42,b-60,22,28,(190,70,60),luz=1);o.prt(C-15,b,30,56,(70,120,160),0,CR,0,1)
  [o.r(q,b-72,5,72,MD2,1.2,1.5) for q in(x-12,x+w+7)];X=26;[o.ll(p,7,(96,150,90),2) for p in([(X,b),(X,b-62)],[(X,b-26),(X-13,b-28),(X-13,b-44)],[(X,b-34),(X+13,b-36),(X+13,b-54)])];o.e(X,b-66,3,3,RS,.8,1);X=W-22;[o.ll(p,7,(96,150,90),2) for p in([(X,b),(X,b-44)],[(X,b-18),(X+11,b-20),(X+11,b-34)])];o.e(x+w+20-2,b-9,8,9,TE,2.4,1.7);o.r(C+34,b-14,26,3,MD,.8,1.2);o.r(C+37,b-11,3,11,MD2,.5,1);o.r(C+54,b-11,3,11,MD2,.5,1);o.gen(C+47,b-3,OC,1);o.e(C+47,b-28.4,7.6,2.4,(200,160,100),.8,1.2);[o.e(48+k*9,b-4,4.6,3.6,(230,226,214),1.2,1.1) or o.p([(44+k*9,b-7),(41.5+k*9,b-11),(45+k*9,b-9)],(230,226,214),.5,.9) for k in(0,1)]
@ob('15-sede-de-fazenda',VD2)
def _(o,b,C,W):
  x=30;w=W-60;o.par(x,b-122,w,118,BA,'',soco=PE);o.tel(x,x+w,b-122,48,44,TE,ab=12);o.r(C-22,b-172,44,26,BA,2,1.9);o.p([(C-30,b-170),(C,b-188),(C+30,b-170)],TE,2.4,2);o.arco(C-7,b-168,14,20,PR,1.2,1.3);o.p([(C-4,b-150),(C-2.8,b-158),(C+2.8,b-158),(C+4,b-150)],LT,.8,1)
  o.fil(x+16,x+w-16,7,b-108,20,34,m=AZ,luz=.3);o.p([(x-14,b-58),(x-2,b-70),(x+w+2,b-70),(x+w+14,b-58)],TE,2.4,2);[o.col(x-6+i*(w+12)/7,b-8,50,7,BA) for i in range(8)];grade(o,x-6,b-20,(w+12)*3/7,12,CR,5);grade(o,x+w+6-(w+12)*3/7,b-20,(w+12)*3/7,12,CR,5);[o.jl(q,b-52,18,26,AZ,luz=i%2,sob=0) for i,q in enumerate((x+18,x+60,x+w-78,x+w-36))];o.prt(C-15,b-8,30,48,AZ,1,CR,0,1);o.esa(C,b,60,3,2.8);o.gen(x+88,b-8,OC,.95)
  palm(o,14,b,150,1.3);palm(o,W-14,b,150,1.3);o.flo(x+4,C-36,b,8);o.flo(C+36,x+w-4,b,8);o.e(W-34,b-10,12,8,MD,3,1.7);[o.r(W-43+k*6,b-5,2.6,5,MD2,.4,.8) for k in(0,1,2,3)];o.p([(W-26,b-14),(W-19,b-26),(W-12,b-24),(W-14,b-19),(W-22,b-9)],MD,1.8,1.5)
@ob('15-cabana-de-troncos',VD2)
def _(o,b,C,W):
  x=C-78;w=156;[o.r(x-6,b-9.6*(k+1),w+12,9.8,(MD,(184,124,70))[k%2],3,1.7) for k in range(10)];[o.e(q,b-4.8-9.6*k,4.4,4.6,(224,176,116),1.2,1.2) or o.e(q,b-4.8-9.6*k,1.8,1.9,MD,.4,.4) for k in range(10) for q in(x-5,x+w+5)];o.p([(x-4,b-96),(C,b-154),(x+w+4,b-96)],(184,124,70),3,2.2);[o.l([(C-(154-q)*1.42+4,b-q),(C+(154-q)*1.42-4,b-q)],1.1,MD2) for q in range(106,150,9)];o.par(x+w-34,b-168,24,70,PE,'pedra');o.r(x+w-38,b-173,32,7,CO,1.4,1.7);[o.e(x+w-22+d,b-184-k,q,q*.86,(236,236,238),1.6,1.3) for d,k,q in((1,0,5),(5,9,6))];o.agu(x-2,x+w+2,b-96,58,VE,CR,14)
  o.r(C-13,b-132,26,24,CR,1.4,1.6);o.r(C-10,b-129,20,18,IN,.8,1);o.l([(C,b-129),(C,b-111)],1.4,CR);[o.ll([(C+s*6,b-138),(C+s*17,b-146),(C+s*15,b-152)],2,CR,1) or o.ll([(C+s*12,b-143),(C+s*20,b-142)],1.8,CR,1) for s in(-1,1)];[o.jl(q,b-72,28,32,CR,luz=1,ven=VM) for q in(x+22,x+w-50)];o.prt(C-15,b-3,30,58,VM,0,CR);[o.e(12+k%3*9-(k//3)*0,b-5-k//3*8,4.6,4.4,(224,176,116),1.2,1.2) for k in range(9)];o.gen(W-14,b,(200,60,56),1.1);o.ll([(W-6,b-4),(W-10,b-22)],1.8,MD,1)
@ob('15-casa-na-arvore',VD2)
def _(o,b,C,W):
  o.p([(C-32,b),(C-17,b-40),(C-15,b-120),(C-52,b-176),(C-42,b-182),(C-8,b-138),(C+4,b-200),(C+15,b-200),(C+14,b-138),(C+48,b-184),(C+58,b-178),(C+19,b-116),(C+20,b-40),(C+36,b)],MD,5,2.4);[o.l([(C-8+d,b-10),(C-6+d*.6,b-110)],1.1,MD2) for d in(0,10,18)]
  for a,e,r,c in((-66,190,42,VE),(66,188,42,VE),(-34,226,46,VD2),(36,228,46,VD),(0,252,44,VD2),(-80,158,26,VD),(82,158,26,VD2)):o.e(C+a,b-e,r,r*.9,c,7,2.2);[o.e(C+a-r*.3+i*r*.32,b-e-r*.2+(i%2)*r*.36,r*.15,r*.11,cla(c,.22),1,0) for i in range(3)]
  y=b-116;o.r(C-62,y,124,9,MD2,2.2,2);[o.ll([(C+s*50,y+8),(C+s*18,y+38)],4,MD2,1.6) for s in(-1,1)];o.par(C-44,y-58,80,58,(224,162,92),'ripa');o.agu(C-48,C+40,y-56,34,VM,CR,8,oit=(224,162,92));o.jl(C-34,y-46,22,24,CR,luz=1,flor=1);o.prt(C+6,y,20,40,VE,1,CR);o.e(C-4,y-68,5.4,5.4,CR,1,1.4);o.e(C-4,y-68,3,3,VI,.6,.6);grade(o,C-60,y-14,18,13,CR,5);grade(o,C+38,y-14,22,13,CR,5);o.gen(C+50,y-1,VM,1)
  [o.ll([(C+54+d,y+6),(C+62+d,b)],2.4,LT,1.1) for d in(0,13)];[o.ll([(C+55+k*.8,y+16+k*11),(C+68+k*.8,y+16+k*11)],2,LT,1) for k in range(9)];[o.l([(C-70+d,b-150),(C-70+d,b-26)],1.2,PR) for d in(-8,8)];o.r(C-82,b-28,24,4,MD,1,1.3);o.gen(C-70,b-24,AZ,.9);[o.e(C+a,b-e,3.6,3.6,VM,1,1) for a,e in((-78,204),(-30,244),(30,250),(74,206),(-50,170),(58,226))];o.flo(8,46,b,5);arb(o,W-14,b,1,VE,RO)
@ob('15-casa-conteiner')
def _(o,b,C,W):
  def ct(x,y,w,h,c):
    o.r(x,y,w,h,c,3,2.3);[o.l([(x+6+i*6,y+5),(x+6+i*6,y+h-5)],1.6,esc(c,.76)) for i in range(int((w-8)//6))];o.r(x,y,w,5,cla(c,.2),1,1.4);o.r(x,y+h-5,w,5,esc(c,.86),1,1.4);[o.r(q,r_,6,6,esc(c,.6),.8,1) for q in(x,x+w-6) for r_ in(y,y+h-6)]
  ct(16,b-58,128,58,(206,84,72));ct(146,b-58,126,58,(74,130,180));ct(70,b-116,150,58,(236,176,84));o.sal(30,b-46,72,36,CR,n=2,c=(AZ,VD));o.prt(110,b,24,48,CR and (90,96,108),vid_=1,m=CR);o.sal(160,b-46,60,36,CR,n=2,c=(LL,OC));o.r(230,b-46,32,46,(60,100,140),1.4,1.6);o.l([(246,b-45),(246,b-1)],1.6,PR);[o.ll([(q,b-42),(q,b-4)],1.4,CO,.8) for q in(238,254)];o.sal(84,b-104,122,38,CR,n=3,c=(VM,TQ,RS))
  o.r(222,b-64,50,6,MD,1.2,1.4);grade(o,222,b-76,50,13,FE,6);o.gen(236,b-64,OC,.95);o.vas(260,b-64,.75);o.r(18,b-64,50,6,MD,1.2,1.4);[o.vas(q,b-64,.75,TE,AM) for q in(26,42,58)];o.sol(84,b-116,4,33,26,0,12);arb(o,8,b,1);arb(o,W-8,b,1);o.bic(C-2,b,.8,VM)
@ob('15-casa-a-frame',VD2)
def _(o,b,C,W):
  o.p([(C-92,b-8),(C,b-214),(C+92,b-8)],(216,160,96),3,2.2);o.p([(C-74,b-10),(C,b-182),(C+74,b-10)],IN,1.4,1.7);[o.l([(C-74*(1-u),b-10-172*u),(C+74*(1-u),b-10-172*u)],2.4 if k==1 else 1.6,(130,84,48)) for k,u in enumerate((.32,.4,.64))];[o.l([(C+d,b-10),(C+d,b-10-172*(1-abs(d)/74))],1.8,(130,84,48)) for d in(-46,-20,20,46)]
  o.r(C-46,b-76,92,6,MD,1.2,1.5);grade(o,C-44,b-88,88,12,MD2,7);o.gen(C-24,b-76,VM,1.1);o.r(C+2,b-86,28,7,(200,220,230),1.2,1.2);o.gen(C-34,b-10,AZ,1.15);o.r(C+26,b-22,18,4,MD,.8,1.1);o.e(C+34,b-26,4,3.4,LJ,.8,.9)
  for s in(-1,1):o.p([(C+s*108,b-6),(C-s*0,b-232),(C,b-206),(C+s*88,b-6)],(96,74,64),3.4,2.3);[o.l([(C+s*(106-104*u),b-8-218*u),(C+s*(88-86*u),b-8-198*u)],1,(60,44,38)) for u in[i/14 for i in range(1,14)]]
  o.prt(C-12,b-8,24,46,VE,vid_=1,m=CR);o.r(C-96,b-9,192,9,MD,2,2);o.pin(20,b,120,40);o.pin(W-18,b,94,34);[o.e(W-50+k%2*8,b-5-k//2*7,4,4,(224,176,116),1.1,1.1) for k in range(4)]
@ob('15-casa-de-azulejos')
def _(o,b,C,W):
  x=20;w=W-40;o.par(x,b-138,w,138,(226,236,242),'az',soco=PE);o.cor(x,b-138,w,CR,1);[o.r(x+2+i*10,b-157,5,11,CR,.8,1.1) for i in range(int(w/10))];o.r(x-3,b-160,w+6,4,CR,1,1.5);o.e(C,b-154,20,12,CR,2.4,2,180,360);[o.vas(q,b-160,.6,CR,AM) for q in(x+4,x+w-4)]
  for i in range(3):q=x+22+i*66;o.jl(q,b-124,24,48,CR,arco=1,ven=None,luz=i!=1,sob=0);o.bal(q-8,b-74,40,15,PR,CR)
  [o.arco(q-4,b-58,34,58,CR,1.6,1.7) for q in(x+16,x+w-46)];[o.jl(q,b-54,26,36,CR,arco=1,luz=1) for q in(x+16,x+w-46)];o.prt(C-16,b-5,32,58,(52,96,150),1,CR,1,1);o.esa(C,b,50,2,2.5);o.gen(x-8,b,VM,1);o.gen(W-12,b,OC,1);poste(o,C+36,b,46)
@ob('15-casa-ecletica')
def _(o,b,C,W):
  x=20;w=W-40;P=(214,142,160);o.par(x,b-138,w,138,P,'',soco=PE);o.cor(x,b-138,w,CR,1);o.p([(x+4,b-144),(x+44,b-164),(x+84,b-144)],CR,2.4,2);o.e(x+44,b-150,4.6,4.6,LT,1,1.2);o.p([(x+w-88,b-144)]+[(x+w-48-40*math.cos(math.pi*i/14),b-144-22*math.sin(math.pi*i/14)) for i in range(15)]+[(x+w-8,b-144)],CR,2.4,2);o.p([(x+w-60,b-146),(x+w-48,b-158),(x+w-36,b-146)],LT,1.2,1.2);[o.r(q,b-138,9,138,CR,1.8,1.8) for q in(x-1,C-4,x+w-8)];[o.e(q+4,b-166+16,4,5,CR,1.2,1.4) for q in(x,C-4,x+w-8)]
  for x0 in(x+18,C+20):
    for k in(0,1):q=x0+k*36;o.e(q+10,b-122,9,6,CR,1,1.2,180,360);o.jl(q,b-116,20,38,CR,arco=x0<C,luz=(k+(x0>C))%2)
    o.bal(x0-6,b-72,68,14,PR,CR)
  o.jl(x+18,b-52,20,34,CR,arco=1,luz=1);o.prt(x+52,b-5,28,56,(110,60,80),1,CR,1,1);o.r(x+44,b-5,44,5,CO,1,1.4);[o.jl(C+20+k*36,b-52,20,34,CR,luz=k) for k in(0,1)];o.vas(9,b,1);o.vas(W-9,b,1);o.gen(C+2,b,AZ,.98)
@ob('15-casa-tudor')
def _(o,b,C,W):
  x=30;w=W-60;H=(100,64,48);o.par(x,b-62,w,62,(184,120,90),'tij',soco=PE);o.par(x-3,b-128,w+6,68,BA,'')
  o.p([(x-3,b-126),(x+54,b-206),(x+111,b-126)],BA,3,2.2);[o.ll(p,4,H,1.2) for p in([(x-1,b-128),(x-1,b-62)],[(x+w+1,b-128),(x+w+1,b-62)],[(x-3,b-126),(x+w+3,b-126)],[(x-3,b-63),(x+w+3,b-63)],[(x+30,b-126),(x+30,b-63)],[(x+78,b-126),(x+78,b-63)],[(x+112,b-126),(x+112,b-63)],[(x+146,b-126),(x+146,b-63)],[(x+54,b-196),(x+54,b-126)],[(x+20,b-158),(x+88,b-158)],[(x+2,b-124),(x+28,b-66)],[(x+144,b-124),(x+114,b-66)],[(x+148,b-66),(x+w-2,b-124)],[(x+24,b-128),(x+52,b-156)],[(x+84,b-128),(x+56,b-156)])]
  o.p([(x+100,b-126),(x+122,b-170),(x+w-16,b-170),(x+w+12,b-126)],(110,84,72),4,2.3);[o.l([(x+104+k*5,b-134-k*9),(x+w+8-k*7,b-134-k*9)],.9,(66,48,42)) for k in range(4)];o.cha(x+w-46,b-166,22,44,(184,120,90),1);o.agu(x-3,x+111,b-126,80,(110,84,72),CR,10)
  o.jl(x+42,b-184,24,20,CR,luz=1,sob=0);[o.r(q-2,b-112,32,36,H,1.4,1.5) or [o.r(q+k*14.5,b-109,13,30,(IN,CE)[(k+j)%2],.8,1) for k in(0,1)] or o.l([(q,b-94),(q+28,b-94)],1.2,H) for j,q in enumerate((x+40,x+w-46))];o.jl(x+14,b-46,24,28,CR,luz=1);o.jl(x+w-44,b-46,24,28,CR);o.ogiva(C-22,b-58,38,58,PE,1.9);o.ogiva(C-17,b-52,28,52,H,1.5);o.l([(C-3,b-48),(C-3,b-1)],1.3);arb(o,14,b,1.3,VE,VM);arb(o,W-14,b,1.3);o.gen(C+28,b,(60,90,120),1)
@ob('15-casa-cape-cod')
def _(o,b,C,W):
  x=30;w=W-60;o.par(x,b-94,w,94,(236,232,220),'tabua',soco=PE);o.tel(x,x+w,b-94,72,40,SL,ab=9);o.cha(C-12,b-164,24,30,TJ,1);[o.par(q-17,b-148,34,42,(236,232,220),'tabua') or o.agu(q-17,q+17,b-148,20,SL,CR,5,oit=(236,232,220)) or o.jl(q-8,b-140,16,24,CR,luz=i,sob=0) for i,q in enumerate((x+46,x+w-46))]
  [o.jl(q,b-74,24,36,CR,ven=(66,104,150),flor=1,luz=i in(1,)) for i,q in enumerate((x+24,x+w-48))];o.p([(C-30,b-74),(C,b-92),(C+30,b-74)],CR,2.4,2);[o.r(q,b-74,6,70,CR,1.4,1.6) for q in(C-27,C+21)];o.prt(C-15,b-6,30,60,(180,60,56),1,CR,1);o.esa(C,b,62,2,3);o.cer(3,x-2,b,16);o.cer(x+w+4,W-3,b,16);o.e(18,b-14,10,9,(120,140,210),2.4,1.6);o.e(W-16,b-14,10,9,(120,140,210),2.4,1.6);o.gen(C-40,b,AM,1);o.it('ca',C+44,b,1.2)
@ob('15-casa-holandesa')
def _(o,b,C,W):
  x=C-46;w=92;R_=(170,70,60);P=[(x,b)]+[p for k in range(6) for p in((x+k*7.4,b-126-k*11),(x+k*7.4,b-137-k*11))][:-0 or None]
  L=[(x,b),(x,b-130)];[L.extend([(x+k*8,b-130-k*11),(x+k*8,b-141-k*11)]) for k in range(5)];L+=[(C-10,b-196),(C-10,b-206),(C+10,b-206),(C+10,b-196)]
  for k in range(4,-1,-1):L+=[(x+w-k*8,b-141-k*11),(x+w-k*8,b-130-k*11)]
  L+=[(x+w,b)];o.p(L,R_,4,2.4);[o.l([(x+3,b-6-k*6),(x+w-3,b-6-k*6)],.7,(110,40,36)) for k in range(21)]
  for k in range(5):[o.r(q,b-144-k*11,9,4.6,CR,.9,1.2) for q in(x+k*8-2,x+w-k*8-7)]
  o.r(C-12,b-210,24,6,CR,1.2,1.5);o.ll([(C,b-196),(C,b-186)],2,PR,1);o.r(C-7,b-198,14,4,MD2,.8,1.2);o.jl(C-9,b-178,18,24,CR,arco=1,luz=1);[o.jl(q,b-138,18,28,CR,ven=VE,luz=i) for i,q in enumerate((x+16,x+w-34))];[o.jl(x+10+i*27,b-94,18,32,CR,flor=1,luz=i==1) for i in range(3)];o.r(x-2,b-54,w+4,4,CR,.8,1.2);o.prt(x+12,b-5,26,46,VE,1,CR,1);o.r(x+6,b-5,38,5,CO,1,1.3);o.sal(x+50,b-44,32,32,CR,n=1,c=(OC,));o.bic(W-26,b,1.05,(60,90,120));[o.p([(8+i*8,b),(8+i*8,b-9)],VE,0,0) if 0 else (o.l([(9+i*7,b),(9+i*7,b-10)],1.4,VE),o.p([(6+i*7,b-10),(6+i*7,b-16),(9+i*7,b-13),(12+i*7,b-16),(12+i*7,b-10)],(VM,AM,RS,LJ)[i%4],.8,.9)) for i in range(4)]
@ob('15-casa-escandinava',(236,240,244))
def _(o,b,C,W):
  x=C-76;w=152;R_=(190,62,54);o.par(x,b-108,w,108,R_,'ripa',soco=PE);o.p([(x,b-106),(C,b-184),(x+w,b-106)],R_,3,2.2);[o.l([(C+d,b-108),(C+d,b-178+abs(d)*1.02)],.8,(130,36,32)) for d in range(-63,64,7)];o.cha(C+36,b-160,16,44,PE,1);o.agu(x,x+w,b-106,78,(80,88,100),BR,11);[o.r(q,b-108,7,108,BR,1.4,1.5) for q in(x-1,x+w-6)];o.r(x,b-110,w,5,BR,1,1.4)
  o.p([(C-w/2-18,b-103),(C,b-202),(C+w/2+18,b-103),(C+w/2+11,b-99),(C,b-192),(C-w/2-11,b-99)],BR,2.4,1.8)
  o.jl(C-12,b-152,24,28,BR,luz=1);[o.jl(q,b-86,30,38,BR,luz=i,flor=0) for i,q in enumerate((x+20,x+w-50))];[o.e(q+k*8,b-46,5,2.6,BR,1.2,.9) for q in(x+20,x+w-50) for k in range(4)];o.prt(C-15,b-5,30,62,(70,110,150),1,BR,1);o.esa(C,b,54,2,2.5,BR);o.pin(16,b,96,36);o.pin(W-16,b,74,30);[o.e(q,b-e,8,3.4,BR,1.6,.9) for q,e in((14,60),(20,34),(W-16,42))];X=W-42;o.e(X,b-7,8,7.6,BR,2,1.6);o.e(X,b-18,5.6,5.4,BR,1.6,1.5);o.p([(X+1,b-18),(X+8,b-17),(X+1,b-16)],LJ,.5,.7);o.l([(X-5,b-12.6),(X+5,b-12.6)],2.4,VM)
@ob('15-casa-provencal')
def _(o,b,C,W):
  x=28;w=W-56;o.par(x,b-114,w,114,(232,206,160),'pedra');o.tel(x,x+w,b-114,36,30,(206,130,84),ab=9);o.cha(x+30,b-134,16,30,PE,1);o.fil(x+24,x+w-24,4,b-102,20,30,m=CR,ven=(130,150,190),luz=.3,flor=0);[o.jl(q,b-54,24,34,CR,ven=(130,150,190),flor=1,luz=i) for i,q in enumerate((x+24,x+w-48))];o.arco(C-20,b-64,40,64,PE,1.8,1.8);o.prt(C-15,b-4,30,54,(130,150,190),1,CR,1,1)
  [o.e(C-26+i*5.4,b-66-9*math.sin(i/10*math.pi),4.6,4,(VD2,VE)[i%2],1.3,1) for i in range(11)]
  for q0,q1 in((6,x+40),(x+w-40,W-6)):
    for i in range(int((q1-q0)//5)):q=q0+i*5;h=12+i*5%7;o.l([(q,b),(q+(i%3-1),b-h)],1.4,VE);o.e(q+(i%3-1),b-h-3,2.2,5,(150,110,200) if i%2 else (180,140,220),.8,.8)
  o.cip(W-14,b,104,12);o.vas(C-32,b,.9,TE,LL);o.vas(C+32,b,.9,TE,LL);o.bic(C+58,b,.85,(130,150,190))
@ob('15-casa-marroquina',(226,190,130))
def _(o,b,C,W):
  x=26;w=W-52;P=(222,140,92);o.par(x,b-122,w,122,P,'',soco=(180,96,64));[o.p([(x+i*(w/9)+1,b-120),(x+i*(w/9)+1,b-130),(x+i*(w/9)+w/18+1,b-138),(x+(i+1)*(w/9)-1,b-130),(x+(i+1)*(w/9)-1,b-120)],P,1.6,1.7) for i in range(9)];o.r(x-2,b-120,w+4,8,TQ,1.4,1.6);[o.p([(x+4+i*9,b-116),(x+8+i*9,b-119.4),(x+12+i*9,b-116),(x+8+i*9,b-112.6)],BR,.3,.5) for i in range(int(w//9)-1)]
  def fer(X,Y,ww,h,c):o.p([(X+ww*.1,Y+h),(X+ww*.1,Y+h*.52),(X,Y+h*.4),(X+ww*.06,Y+h*.2),(X+ww/2,Y),(X+ww*.94,Y+h*.2),(X+ww,Y+h*.4),(X+ww*.9,Y+h*.52),(X+ww*.9,Y+h)],c,1.8,1.7)
  fer(C-32,b-104,64,104,BR);fer(C-25,b-96,50,96,(40,110,130));o.r(C-15,b-58,30,58,(110,66,44),1.6,1.6);o.l([(C,b-57),(C,b-1)],1.4);[o.e(C+a,b-e,1.6,1.6,LT,.4,.6) for a in(-10,-5,5,10) for e in(10,24,38,50)];[o.p([(C-18+i*9,b-66),(C-13.5+i*9,b-72),(C-9+i*9,b-66),(C-13.5+i*9,b-60)],(AM,BR)[i%2],.4,.7) for i in range(4)]
  for q in(x+14,x+w-44):fer(q,b-94,30,46,BR);fer(q+4,b-89,22,40,IN);[o.l([(q+8+k*4.6,b-84),(q+8+k*4.6,b-50)],1.1,MD2) for k in range(4)];[o.l([(q+6,b-76+k*9),(q+24,b-76+k*9)],1.1,MD2) for k in range(3)];o.r(q-2,b-48,34,4,BR,.8,1.2);[o.p([(q-1+i*8.4,b-30),(q+3.2+i*8.4,b-35),(q+7.4+i*8.4,b-30),(q+3.2+i*8.4,b-25)],(TQ,AM)[i%2],.5,.8) for i in range(4)]
  palm(o,13,b,112,1.15);o.e(W-15,b-11,8,10,(TE),2.6,1.7);o.r(W-19,b-24,8,4,TE,.8,1.3);[o.l([(q,b-112+8),(q,b-98)],1,PR) or o.p([(q-4,b-92),(q,b-99),(q+4,b-92),(q,b-84)],AM,1,1.2) for q in(C-40,C+40)];o.gen(C+40,b,BR,1.05)
@ob('15-casa-chinesa')
def _(o,b,C,W):
  V=(178,54,48);T=(84,96,104);x=44;w=W-88;o.r(x-16,b-10,w+32,10,PE,2.2,2);y=b-10;o.par(x,y-66,w,66,BA,'')
  o.p([(x-38,y-84),(x-26,y-74),(x-6,y-72),(x+36,y-112),(x+w-36,y-112),(x+w+6,y-72),(x+w+26,y-74),(x+w+38,y-84),(x+w+20,y-64),(x-20,y-64)],T,4.6,2.4);[o.l([(x-6+i*(w+12)/18,y-66),(x+38+i*(w-76)/18,y-110)],1.2,esc(T,.6)) for i in range(1,18)];o.r(x+28,y-118,w-56,8,T,2,1.9);[o.p([(q,y-116),(q+s*8,y-126),(q+s*3,y-116)],T,1,1.4) for q,s in((x+34,-1),(x+w-34,1))];o.r(x-14,y-66,w+28,6,(60,120,110),1.2,1.5);[o.r(x-10+i*12,y-65,6,4,AM,.4,.7) for i in range(int((w+22)//12))]
  [o.r(q,y-60,7,60,V,1.6,1.7) for q in(x-3,x+44,x+w-51,x+w-4)]
  for q in(x+10,x+w-42):o.r(q,y-52,32,34,V,1.4,1.6);o.r(q+3,y-49,26,28,IN,.8,1);o.e(q+16,y-35,9,9,IN,0,1.2);[o.l([(q+3,y-49+k*7),(q+29,y-49+k*7)],1,V) for k in(1,2,3)];[o.l([(q+3+k*6.5,y-49),(q+3+k*6.5,y-21)],1,V) for k in(1,2,3)]
  o.r(C-38,y-56,76,56,(120,60,50),1.2,1.4);[o.r(C-34+i*17.4,y-52,16,52,V,1.2,1.4) or o.r(C-31.6+i*17.4,y-49,11,24,IN,.6,.8) or o.l([(C-26+i*17.4,y-49),(C-26+i*17.4,y-25)],.9,V) for i in range(4)];[o.e(C+s*4,y-20,1.8,1.8,LT,.4,.6) for s in(-1,1)];o.r(C-24,y-74+4,48,11,(40,60,70),1.2,1.5);o.l([(C-14,y-64.5),(C+14,y-64.5)],2,AM)
  for q in(x-14,x+w+14):o.l([(q,y-62),(q,y-54)],1.2,PR);o.e(q,y-46,7.4,7,V,2,1.6);o.r(q-3.4,y-54.6,6.8,2.6,LT,.5,.8);o.r(q-3.4,y-40,6.8,2.6,LT,.5,.8);o.l([(q,y-37),(q,y-31)],1.6,AM)
  o.esa(C,b,64,3,3.4);[o.r(q-6,b-12,12,12,PE,1.4,1.5) or o.e(q,b-18,6,6,CO,1.8,1.5) for q in(C-46,C+46)];[o.ll([(12+i*6,b),(11+i*7,b-54-i*8)],2.6,(130,176,90),1.3) for i in range(3)];[o.p([(12+i*6,b-40-i*8),(24+i*5,b-47-i*8),(15+i*6,b-34-i*8)],VD2,.8,1) for i in range(3)];o.gen(W-16,b,(60,110,150),1.05,cab=PR)
@ob('15-casa-coreana')
def _(o,b,C,W):
  T=(74,84,96);x=40;w=W-80;o.r(x-18,b-20,w+36,20,PE,2.4,2.1);[o.r(x-14+i*24,b-(17 if k==0 else 8),20,7,cla(PE,.2),1,1) for i in range(int((w+28)//24)) for k in(0,1)];y=b-20;o.par(x,y-56,w,56,BA,'')
  o.p([(x-34,y-74),(x-14,y-66),(x+26,y-98),(x+w-26,y-98),(x+w+14,y-66),(x+w+34,y-74),(x+w+18,y-56),(C,y-50),(x-18,y-56)],T,4.6,2.4);[o.l([(x-10+i*(w+20)/20,y-56+3*math.sin(i/20*math.pi)),(x+28+i*(w-56)/20,y-96)],1.4,esc(T,1.3)) for i in range(1,20)];o.r(x+18,y-105,w-36,8,(230,230,226),1.6,1.7);[o.e(x-14+i*12,y-54+4*math.sin(i/20*math.pi),2.4,2.4,(60,130,110),.5,.8) for i in range(int((w+30)//12))]
  [o.r(q,y-50,6,50,MD2,1.4,1.5) for q in(x-2,x+50,C-34,C+28,x+w-56,x+w-4)]
  for q in(x+10,x+w-44):o.r(q,y-44,34,36,MD,1.2,1.4);[o.r(q+3+k*15,y-41,13,30,(255,246,224),.6,.9) or o.l([(q+9.5+k*15,y-41),(q+9.5+k*15,y-11)],.9,MD2) or [o.l([(q+3+k*15,y-41+j*7.5),(q+16+k*15,y-41+j*7.5)],.9,MD2) for j in(1,2,3)] for k in(0,1)]
  o.r(C-28,y-48,56,48,IN,1,1.4);o.r(C-28,y-9,56,9,MD,1.2,1.4);o.gen(C-14,y-8,(220,110,140),1.1,cab=PR);o.gen(C+14,y-8,(90,130,190),1.1,cab=PR);o.r(C-7,y-17,14,3,MD2,.6,.9);o.it('cafe',C,y-17,.6);o.esa(C,b,54,3,5,CO,5)
  o.ll([(16,b),(18,b-30),(10,b-50)],4,MD2,1.5);[o.e(16+a,b-e,12,6.4,VE if a>0 else VD2,2.6,1.6) for a,e in((-8,50),(8,60),(10,42))];[o.e(W-22+i*11-6,b-8,6,8,(130,80,60),2.2,1.6) or o.r(W-27+i*11-6,b-18,10,3.4,(110,66,50),.8,1.2) for i in range(3)]
@ob('15-casa-tailandesa',VD2)
def _(o,b,C,W):
  x=C-56;w=112;T=(186,74,54);[o.r(q,b-54,7,54,MD2,1.6,1.7) for q in(x-10,x+22,x+w-29,x+w+3)];y=b-54;o.r(x-22,y-6,w+44,8,MD,2,1.9);grade(o,x-20,y-19,w+40,13,MD2,6);o.p([(x-4,y-6),(x+4,y-70),(x+w-4,y-70),(x+w+4,y-6)],(190,120,70),3,2.2);[o.l([(x+12+i*11,y-68),(x+7+i*12,y-8)],.9,MD2) for i in range(9)]
  for s_,h,c in((1.0,84,T),(.72,112,(206,96,60))):o.p([(C-(w/2+26)*s_,y-62),(C-(w/2-4)*s_*.5,y-62-h*.5),(C,y-62-h),(C+(w/2-4)*s_*.5,y-62-h*.5),(C+(w/2+26)*s_,y-62),(C+(w/2+10)*s_,y-56),(C-(w/2+10)*s_,y-56)],c,4,2.3);[o.l([(C-(w/2+16)*s_*(1-u)**1.4,y-62-h*u),(C+(w/2+16)*s_*(1-u)**1.4,y-62-h*u)],1,esc(c,.6)) for u in(.15,.3,.45,.6,.75)]
  for s in(-1,1):o.ll([(C+s*(w/2+24),y-62),(C+s*(w/2+38),y-74),(C+s*(w/2+34),y-84)],4,LT,1.6);o.ll([(C+s*2,y-176),(C+s*8,y-188)],3,LT,1.4)
  o.p([(C-22,y-66),(C,y-104),(C+22,y-66)],LT,2,1.7);o.p([(C-13,y-69),(C,y-92),(C+13,y-69)],T,1.2,1.1);[o.jl(q,y-50,20,28,LT,luz=1,sob=0) for q in(x+10,x+w-30)];o.prt(C-13,y-6,26,46,(130,60,44),0,LT,0,1);o.ll([(x+w+12,y),(x+w+34,b)],3,MD);o.ll([(x+w+0,y),(x+w+20,b)],3,MD);[o.ll([(x+w+3+k*4,y+9+k*9.6),(x+w+14+k*4.2,y+9+k*9.6)],1.8,LT,.9) for k in range(5)];o.gen(x-10,y-6,LJ,1);palm(o,18,b,118,1.2);[o.e(C-30+i*22,b-9,7,9,TE,2.2,1.6) for i in range(3)];o.flo(W-34,W-8,b,4)
@ob('15-casa-grega',(216,206,184))
def _(o,b,C,W):
  A=(50,110,190);o.par(20,b-96,130,96,BR,'');o.par(118,b-150,100,150,BR,'');o.par(52,b-126,66,34,BR,'');[o.r(q,y-5,w,6,cla(BR,.4),1.4,1.6) for q,y,w in((17,b-96,103),(115,b-150,106),(49,b-126,69))];o.cup(168,b-154,40,38,A,5);o.r(166.6,b-214-1,2.8,14,BR,.4,1.1);o.r(162.6,b-210,10.8,2.6,BR,.4,1)
  o.jl(130,b-136,18,26,A,arco=1,luz=1);o.jl(184,b-136,18,26,A,arco=1,ven=None);o.bal(178,b-104,32,12,A,BR);o.jl(74,b-118,20,20,A,luz=0,ven=A);o.jl(34,b-78,20,28,A,ven=A,flor=1);o.prt(76,b,28,54,A,1,CR);o.prt(156,b-6,28,58,A,1,CR);o.jl(196,b-60,14,24,A,luz=1);[o.r(118+i*8,b-6*(5-i),34-i*0 if 0 else 8,6*(5-i),BR,1,1.3) for i in range(5)]
  for i in range(18):o.e(64+i*3.4,b-58-13*math.sin(i/17*math.pi)+(i%3)*2,5,4.4,(226,80,150) if i%3 else (190,60,130),1.3,.9)
  [o.vas(q,b,1,AZ,VM) for q in(30,56)];o.gen(W-14,b,AZ,1.05);o.r(24,b-104,2,8,CR,0,0);o.r(34,b-134+30,2,.1,CR,0,0);o.ll([(30,b-97),(30,b-116),(48,b-116)],2,MD2,1) if 0 else None;o.it('gato',112,b,1.3)
@ob('15-casa-toscana')
def _(o,b,C,W):
  P=(232,184,120);o.par(24,b-116,176,116,P,'pedra');o.par(186,b-168,70,168,cla(P,.12),'',soco=PE);o.tel(24,192,b-116,32,20,TE,ab=9);o.p([(176,b-166),(186,b-186),(256,b-186),(266,b-166)],TE,3.4,2.2);[o.l([(180+i*10,b-168),(188+i*8.4,b-184)],1,esc(TE,.6)) for i in range(1,9)];o.r(200,b-206,42,20,cla(P,.12),1.8,1.8);[o.arco(204+k*12,b-203,9,16,PR,.8,1.1) for k in range(3)];o.p([(192,b-205),(221,b-220),(250,b-205)],TE,2,1.9);o.cha(50,b-138,14,28,P,1)
  o.fil(36,182,4,b-102,20,30,m=CR,ven=VE,luz=.3);[o.arco(36+i*48,b-56,40,56,CR,1.8,1.7) or o.arco(40+i*48,b-52,32,52,(120,84,64),1.2,1.1) for i in range(3)];o.prt(90,b,28,46,MD,0,CR);o.r(44,b-13,24,3,MD,.8,1.1);o.it('garrafa',56,b-13,.9);o.gen(52,b,VM,1);o.gen(150,b,OC,1);o.e(162,b-9,9,9,MD,2.4,1.6);o.l([(154,b-13),(170,b-13)],1.4,PR);o.l([(154,b-5),(170,b-5)],1.4,PR);[o.jl(210,yy,22,32,CR,arco=1,luz=k%2,ven=VE) for k,yy in enumerate((b-150,b-98))];o.prt(207,b-4,28,44,VE,1,CR,1);[o.cip(q,b,h,11) for q,h in((12,96),(W-14,130),(W-32,74))]
@ob('15-casa-colonial-espanhola')
def _(o,b,C,W):
  x=20;w=W-40;o.par(x,b-104,w,104,BA,'',soco=TE);o.r(C-32,b-136,64,36,BA,2.4,2);o.p([(C-36,b-134),(C-22,b-142),(C-14,b-154),(C+14,b-154),(C+22,b-142),(C+36,b-134)],BA,2.4,2);o.arco(C-10,b-144,20,26,PR,1.4,1.4);o.p([(C-6,b-122),(C-4,b-133),(C+4,b-133),(C+6,b-122)],LT,1.4,1.3)
  [o.e(x+4+i*(w-8)/19,b-106,6.6,7,TE if i%2 else esc(TE,.86),2,1.4,180,360) for i in range(20)];o.r(x-5,b-106,w+10,5,esc(TE,.8),1.2,1.5)
  for i in range(4):
    q=x+10+i*(w-20-44)/3
    o.arco(q-3,b-82,50,82,PE,1.8,1.8);o.arco(q+1,b-78,42,78,(136,92,68),1.4,1.2)
    if i in(1,2):o.prt(q+9,b,26,50,(60,110,110) if i==1 else MD2,1,CR)
    else:o.jl(q+12,b-56,20,28,CR,luz=1);o.r(q+6,b-12,32,3,MD,.8,1.1);o.gen(q+13 if i else q+30,b,(VM,0,0,AZ)[i],1)
    o.l([(q+22,b-78),(q+22,b-70)],1,PR);o.r(q+19,b-70,6,8,IN,.8,1.1)
  [o.vas(q,b,1,TE,(230,90,140)) for q in(x+63+4,C,x+w-66)];X=9;[o.ll(p,6,(96,150,90),1.8) for p in([(X,b),(X,b-46)],[(X,b-18),(X+9,b-20),(X+9,b-32)])];arb(o,W-9,b,1.1,VE,VM)
@ob('15-casa-rancho',(214,180,120))
def _(o,b,C,W):
  o.par(34,b-70,W-68,64,(196,134,80),'tabua');o.p([(12,b-68),(52,b-112),(W-52,b-112),(W-12,b-68),(W-18,b-62),(18,b-62)],(104,84,74),4.4,2.4);[o.l([(24+k*8,b-76-k*8),(W-24-k*8,b-76-k*8)],1,(66,50,44)) for k in range(4)];o.par(W-104,b-134,28,36,PE,'pedra');o.r(W-108,b-138,36,6,CO,1.2,1.5);o.r(24,b-8,W-48,8,MD,1.8,1.9);[o.r(q,b-62,6,54,MD2,1.4,1.6) for q in(28,86,146,W-152,W-92,W-34)]
  [o.jl(q,b-54,28,30,CR,luz=i%2,ven=(110,60,50)) for i,q in enumerate((50,104,W-132,W-78))];o.prt(C-15,b-8,30,50,(110,60,50),0,CR,0,1);[o.ll([(C+s*8,b-88),(C+s*22,b-100),(C+s*20,b-108)],3,CR,1.3) for s in(-1,1)];o.p([(C-9,b-92),(C-5,b-76),(C+5,b-76),(C+9,b-92)],CR,1.6,1.5);o.gen(164,b-9,VM,1);o.e(164,b-34,8,2.4,(150,100,60),.8,1.2);o.r(158,b-14,0.1,.1,CR,0,0)
  X=22;[o.ll([(4,b-q),(38,b-q)],3,MD,1.4) for q in(8,18)];[o.r(q,b-24,4,24,MD2,1,1.4) for q in(5,33)];o.p([(W-46,b-12),(W-46,b-25),(W-24,b-27),(W-14,b-42),(W-6,b-39),(W-4,b-32),(W-13,b-31),(W-18,b-13)],(140,86,54),2.8,1.8);[o.r(q,b-13,3.4,13,(140,86,54),.6,1.1) for q in(W-44,W-37,W-25,W-20)];o.ll([(W-46,b-24),(W-52,b-10)],2.4,PR,.6);o.e(C-60,b-14-0,9,9,MD,2,1.6);[o.l([(C-60,b-14),(C-60+8*math.cos(a),b-14+8*math.sin(a))],1.1,LT) for a in[k*math.pi/4 for k in range(8)]]
@ob('15-casa-com-pergolado')
def _(o,b,C,W):
  o.par(18,b-92,146,92,BA,'',soco=PE);o.r(12,b-102,158,12,(150,96,60),2.2,2);[o.vas(30+i*28,b-102,.72,TE,(RO,AM,LL)[i%3]) for i in range(5)];o.sal(30,b-76,72,54,(150,96,60),n=2,c=(VM,TQ));o.prt(118,b,30,64,(90,130,110),vid_=1,m=(150,96,60))
  x0,x1=170,W-12;[o.r(q,b-92,8,92,MD,1.8,1.8) for q in(x0+4,x1-12)];o.r(x0-2,b-100,x1-x0+4,9,MD,1.8,1.8);[o.r(x0-2+i*13,b-108,6,16,MD2,1.2,1.4) for i in range(8)]
  for i in range(26):o.e(x0+2+i*4,b-100+((i*7)%13)-4,6,5,(VE,VD2,VD)[i%3],1.5,1)
  for i in range(8):q=x0+8+i*12;[o.e(q,b-88+k*6,3.6-k*.8,3.6,(170,120,210),1,.8) for k in range(3)]
  o.r(x0+22,b-22,56,4,MD,1,1.4);o.r(x0+30,b-18,4,18,MD2,.8,1.2);o.r(x0+66,b-18,4,18,MD2,.8,1.2);o.gen(x0+18,b,OC,1.1);o.gen(x0+84,b,LL,1.1);o.it('fruta',x0+40,b-22,.9);o.it('garrafa',x0+60,b-22,.8);arb(o,8,b,1.1,VE,RO);o.l([(x0+50,b-92),(x0+50,b-72)],1,PR);o.p([(x0+42,b-64),(x0+46,b-72),(x0+54,b-72),(x0+58,b-64)],AM,1,1.2)
@ob('15-casa-duplex')
def _(o,b,C,W):
  for s,c in((0,(98,122,176)),(1,(226,150,96))):
    x=20+s*(W/2-20);w=W/2-20;o.par(x,b-160,w,160,c,'',soco=PE);o.r(x-3+s*3,b-170,w+3,12,CR,2.2,2);o.sal(x+16,b-150,w-32,42,CR,n=2,c=((VM,AM),(TQ,LL))[s]);o.bal(x+10,b-104,w-20,14,FE,CR);o.vas(x+20,b-104,.7);o.gen(x+w-26,b-104,(OC,VD)[s],.9)
    o.jl(x+(14 if s==0 else w-40),b-72,26,30,CR,luz=s,flor=1);o.prt(x+(w-42 if s==0 else 14),b-4,28,58,((60,70,120),(150,70,50))[s],1,CR,1);q=x+(w-28 if s==0 else 28);o.r(q-22,b-72,44,6,CR,1.2,1.5);o.r(q-20,b-4,40,4,CO,.8,1.2);o.r(x+(12 if s==0 else w-44),b-22,32,22,(120,80,54),1.4,1.5) if 0 else None
  o.r(C-4,b-176,8,176,CR,2,1.9);[o.r(C+s*56-13,b-186,26,16,CO,1.6,1.6) for s in(-1,1)];o.ll([(C-88,b-170),(C-88,b-190)],1.6,FE,1);o.ll([(C-96,b-186),(C-80,b-190)],1.4,FE,1);arb(o,10,b,1.1,VE,RO);arb(o,W-10,b,1.1,VE,AM);o.bic(C,b,.85,VM)
@ob('15-casa-com-torreao')
def _(o,b,C,W):
  P=(238,218,180);o.par(20,b-104,142,104,P,'',soco=PE);o.agu(20,162,b-104,48,TE,CR,10,oit=P);o.e(91,b-122,10,10,CR,1.8,1.8);o.e(91,b-122,6.6,6.6,(120,170,210),1,1);o.par(156,b-172,64,172,(206,110,90),'tij',soco=PE);o.r(150,b-180,76,10,CR,2,2);[o.r(151+i*16,b-191,10,12,CR,1.4,1.6) for i in range(5)];o.p([(162,b-186),(188,b-216),(214,b-186)],SL,3,2.1);o.ban(188,b-214,22,AM)
  [o.jl(177,yy,22,32,CR,arco=1,luz=k%2==0) for k,yy in enumerate((b-160,b-110))];o.bal(170,b-72,36,11,PR,CR);o.prt(174,b-4,28,50,(90,60,50),1,CR,1);[o.jl(q,b-84,24,34,CR,ven=(90,130,130),flor=1,luz=i) for i,q in enumerate((36,118))];o.jl(80,b-84,22,34,CR,arco=1,luz=1);o.r(28,b-36,124,4,CR,.8,1.2);[o.e(32+i*9,b-6,6,6,(VE,VD2)[i%2],1.8,1.3) or o.e(33+i*9,b-9,2,2,(RO,AM,BR)[i%3],.5,.6) for i in range(14)];o.cip(W-14,b,88,11);o.gen(W-32,b,LL,1)
