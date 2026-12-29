from kit2 import *
from n05 import flor,peixe
BA=(248,244,232)
def estr(o,x,y,r,c=AM):o.p([(x+r*math.cos(a-1.57)*(1 if k%2==0 else .45),y+r*math.sin(a-1.57)*(1 if k%2==0 else .45)) for k,a in enumerate([j*math.pi/5 for j in range(10)])],c,1,1.1)
def cruz(o,x,y,s,c=VM):
  for lw in(1.6,0):o.r(x-s*.33,y-s,s*.66,2*s,c,1.4,lw);o.r(x-s,y-s*.33,2*s,s*.66,c,1.4,lw)
def ant(o,x,b,h=30):o.ll([(x,b),(x,b-h)],2,CO,1.2);[o.l([(x-5+k,b-h*.5-k*4),(x+5-k,b-h*.5-k*4)],1.4,CO) for k in(0,2)];o.e(x,b-h,2.4,2.4,VM,.8,1)
def rua(o,b,W,c=AZ,L=((40,VM),)):[o.gen(q,b,c_,.95) for q,c_ in L]
def cxd(o,x,b,w=20,h=11):o.r(x,b-h,w,h,CO,1.6,1.6);o.l([(x+3,b-h*.4),(x+w-3,b-h*.4)],1,C2)
def oni(o,x,b,s=1,c=AZ,n=5):
  w=72*s;o.r(x-w/2,b-34*s,w,29*s,c,3,2);[o.r(x-w/2+4*s+i*(w-8*s)/n,b-30*s,(w-8*s)/n-2,11*s,IN,.9,1.1) for i in range(n)];o.r(x-w/2,b-16*s,w,3.4*s,BR,.6,.8);[o.e(x+d*s,b-5.4*s,5.4*s,5.4*s,PR,1.2,1.4) or o.e(x+d*s,b-5.4*s,2.3*s,2.3*s,CO,.6,.8) for d in(-20,21)]
@ob('50-torre-residencial')
def _(o,b,C,W):
  x=C-52;w=104;o.par(x,b-330,w,330,(226,150,108),'',soco=PE);o.r(x-6,b-340,w+12,12,CR,2.4,2);cxd(o,x+10,b-340,26,14);[o.e(q,b-346,7,7,(VE,VD2)[int(q)%2],2,1.4) for q in range(int(x+50),int(x+w-4),11)];ant(o,x+22,b-354,20);n=9;r=random.Random(3)
  for k in range(n):
    y=b-322+k*31
    for s in(0,1):q=x+7+s*50;o.r(q,y,40,20,CR,1.2,1.4);[o.r(q+2+j*12.6,y+2,11,16,IN if r.random()<.35 else VI,.7,.8) for j in range(3)];o.r(q-2,y+20,44,3.6,CR,.8,1.2);grade(o,q-1,y+11,42,9,FE,5);(o.e(q+6+r.random()*22,y+10,4,3.4,VD2,1,1) or o.e(q+31,y+10,3.4,3,RO,.8,.9)) if r.random()<.6 else (o.gen(q+20,y+20,(VM,AZ,OC,TQ)[k%4],.62) if r.random()<.6 else None)
  o.r(x-6,b-38,w+12,7,CR,1.6,1.8);vid(o,x+8,b-30,30,30,2,1);o.prt(C-13,b,26,30,(90,60,50),vid_=1);vid(o,x+w-38,b-30,30,30,2,1);arv(o,20,b,1.35);arv(o,W-20,b,1.2);o.gen(C+34,b,AZ,.8)
@ob('50-hotel')
def _(o,b,C,W):
  x=C-68;w=136;R_=(180,74,76);o.par(x,b-296,w,296,R_,'',soco=PE);o.cor(x,b-296,w,CR,1,9);o.r(C-46,b-332,92,24,NO,2.4,2);[estr(o,C-34+i*17,b-320,7) for i in range(5)];[o.r(q,b-312,4,8,FE,.6,1.1) for q in(C-36,C+32)]
  for k in range(6):
    y=b-282+k*36;o.fil(x+14,x+w-14,5,y,17,25,m=CR,luz=.42)
    if k%2==0:o.bal(x+8,y+29,w-16,8,LT,CR)
  o.cor(x,b-68,w,CR,1);o.r(x+w-6,b-262,16,120,NO,2,1.9);[o.r(x+w-2.4,b-256+i*18,9,12,AM,1,1) for i in range(6)];o.p([(C-36,b-44),(C-28,b-58),(C+28,b-58),(C+36,b-44)],VM,2.4,2);[o.p([(C-36+i*8,b-44),(C-32+i*8,b-39),(C-28+i*8,b-44)],LT,.6,.9) for i in range(9)];o.sal(x+8,b-52,34,40,LT,n=1,c=(VM,));o.sal(x+w-42,b-52,34,40,LT,n=1,c=(AZ,));o.prt(C-17,b,34,40,(110,60,44),vid_=1,dup=1,m=LT);o.r(C-24,b-3,48,4,VM,.6,1)
  [o.cip(q,b,56,8) for q in(x-14,x+w+14)];o.gen(C+26,b,VM,.95);o.r(C+34,b-10,9,10,MD,1,1.2);o.car(28,b,.9,AM)
@ob('50-hospital')
def _(o,b,C,W):
  o.par(20,b-140,W-40,140,BR,'painel',soco=TQ);o.par(C-46,b-230,92,230,(236,244,244),'painel',soco=TQ);o.r(C-52,b-240,104,12,TQ,2.4,2);o.r(14,b-150,C-52-14,12,TQ,2.2,2);o.r(C+52,b-150,C-66,12,TQ,2.2,2);cruz(o,C,b-206,17);o.e(C-66,b-162,0.1,.1,CR,0,0)
  o.r(C+72,b-158,58,6,FE,1.2,1.5);o.p([(C+80,b-158),(C+86,b-172),(C+102,b-176),(C+112,b-168),(C+130,b-168),(C+130,b-164),(C+110,b-160),(C+106,b-156),(C+84,b-156)],VM,2.4,1.8);o.p([(C+84,b-164),(C+88,b-171),(C+96,b-173),(C+96,b-164)],VZ,1,1.1);o.ll([(C+76,b-181),(C+122,b-181)],1.8,FE,1)
  [o.fil(C-36,C+36,3,y,18,24,m=CR,luz=.4) for y in(b-178,b-146,b-114)];[o.fil(x0,x1,4,y,20,26,m=CR,luz=.35) for x0,x1 in((28,C-54),(C+54,W-28)) for y in(b-128,b-88,b-48)]
  o.r(C-40,b-66,80,14,VM,2,1.9);o.l([(C-26,b-59),(C+26,b-59)],2.6,BR);o.prt(C-22,b,44,48,TQ,vid_=1,dup=1,m=BR);X=56;o.r(X-34,b-38,46,32,BR,2.6,2);o.p([(X+11,b-6),(X+11,b-32),(X+22,b-30),(X+32,b-18),(X+32,b-6)],BR,2.2,1.9);o.p([(X+14,b-28),(X+20,b-27),(X+27,b-18),(X+14,b-18)],VZ,1,1.1);cruz(o,X-12,b-26,7);o.r(X-34,b-14,66,3,VM,.4,.6);o.r(X-2,b-42,10,5,AZ,.8,1.1);[o.e(q,b-6,6,6,PR,1.2,1.4) or o.e(q,b-6,2.6,2.6,CO,.6,.8) for q in(X-20,X+18)]
  o.gen(C+32,b,BR,1.05);o.gen(W-50,b,TQ,1);arb(o,W-16,b,1.3)
@ob('50-universidade')
def _(o,b,C,W):
  P=(236,216,176);o.par(18,b-154,W-36,154,P,'bloco',soco=PE);o.tel(18,W-18,b-154,34,24,TE,ab=6);o.par(C-46,b-190,92,190,cla(P,.2),'bloco',soco=PE);o.cor(C-46,b-190,92,CR,1);o.r(C-34,b-232,68,38,P,2.6,2.1);o.rel(C,b-212,14,LT);o.r(C-39,b-238,78,7,CR,1.6,1.7);[o.col(C+d,b-238,30,6,CR) for d in(-24,-8,8,24)];o.r(C-32,b-274,64,7,CR,1.6,1.7);o.cup(C,b-275,27,26,(76,130,124),5)
  o.fro(C-52,b-130,104,30,CR,(76,120,116),lambda x,y:(o.p([(x-12,y+5),(x-1,y+7),(x-1,y-4),(x-12,y-6)],BR,1,1),o.p([(x+12,y+5),(x+1,y+7),(x+1,y-4),(x+12,y-6)],BR,1,1)));o.r(C-44,b-130,88,116,(206,180,136),1.2,1.4);o.prt(C-17,b-14,34,66,MD2,1,CR,1,1);[o.jl(q,b-116,16,28,CR,arco=1,luz=1) for q in(C-32,C-8,C+16)];o.cols(C-40,C+40,4,b-14,114,10,CR,1);o.esa(C,b,122,4,3.6)
  for x0,x1 in((28,C-56),(C+56,W-28)):o.fil(x0,x1,3,b-138,20,38,m=CR,arco=1);o.fil(x0,x1,3,b-84,20,30,m=CR);o.fil(x0,x1,3,b-40,20,26,m=CR)
  for q,c in((40,NO),(56,NO),(W-48,NO)):o.gen(q,b,c,1.15);o.p([(q-7,b-31),(q,b-35),(q+7,b-31),(q,b-28)],PR,.6,1);o.l([(q+6,b-31),(q+7,b-26)],1,AM)
  arv(o,14,b,1.4);arv(o,W-14,b,1.4)
@ob('50-centro-cultural')
def _(o,b,C,W):
  o.par(18,b-106,W-36,106,BA,'painel',soco=PE);T=[(8,b-104)]+[(8+i*(W-16)/24,b-126-30*math.sin(i/24*math.pi*2.2)*(1-i/48)) for i in range(25)]+[(W-8,b-104)];o.p(T,(150,86,170),4.6,2.4);[o.l([(8+i*(W-16)/14,b-106),(8+i*(W-16)/14,b-124-30*math.sin(i/14*math.pi*2.2)*(1-i/28))],1,(100,52,120)) for i in range(1,14)]
  o.r(30,b-90,136,78,LT,2.2,2);o.r(34,b-86,128,70,IN,.8,1);o.gen(60,b-18,(RS),1.35);o.ll([(56,b-46),(46,b-56)],1.8,PL,1);o.ll([(64,b-46),(74,b-56)],1.8,PL,1);o.gen(100,b-18,TQ,1.35);o.it('violino',108,b-34,1.2);o.gen(138,b-18,VM,1.35);o.e(138,b-54,9,2.6,AM,.8,1.1);[o.l([(q,b-86),(q,b-78)],1.2,PR) or o.p([(q-6,b-70),(q-3,b-78),(q+3,b-78),(q+6,b-70)],AM,1,1.1) for q in(80,120)];[o.l([(q,b-86),(q,b-16)],1.6,LT) for q in(77,119)]
  [o.r(182+i*34,b-90,28,42,((214,80,90),AM,TQ)[i],1.4,1.6) for i in range(3)];o.e(196,b-74,6,7,BR,1,1.1);o.e(194,b-75,1,1.4,PR,0,0);o.e(198,b-75,1,1.4,PR,0,0);o.it('violao',230,b-56,1.5);estr(o,264,b-70,9,BR);o.prt(188,b,42,42,(110,60,130),vid_=1,dup=1,m=LT);o.vit(242,b-40,38,28,['quadro','vaso'],LT,1.1,0);o.gen(12,b,AZ,1.1);o.gen(W-12,b,OC,1.1);o.ban(20,b-106,40,VM) if 0 else None
@ob('50-edificio-art-deco')
def _(o,b,C,W):
  P=(232,206,160);o.par(C-86,b-150,172,150,P,'',soco=PE);o.par(C-62,b-236,124,236,P,'');o.par(C-42,b-306,84,306,cla(P,.15),'');o.r(C-26,b-342,52,38,P,3,2.1);o.p([(C-20,b-341),(C-9,b-366),(C+9,b-366),(C+20,b-341)],TQ,2.6,2);o.p([(C-5,b-366),(C,b-398),(C+5,b-366)],LT,1.8,1.7)
  for q,y,w in((C-88,b-152,28),(C+60,b-152,28),(C-64,b-238,24),(C+40,b-238,24),(C-45,b-308,90)):o.r(q,y,w,7,LT,1.4,1.6)
  [o.p([(C-18*math.cos(k*math.pi/8),b-308-18*math.sin(k*math.pi/8)) for k in range(9)],LT,1.4,1.5) or [o.l([(C,b-308),(C-17*math.cos(a),b-308-17*math.sin(a))],1,MD2) for a in[j*math.pi/6 for j in range(1,6)]] for _ in(0,)]
  for i in range(4):q=C-33+i*18.6;o.r(q,b-290,11,218,(70,86,110),1.2,1.3);[o.r(q+1.4,b-286+k*18,8.2,12,IN if (i*3+k*5)%7<2 else VZ,.6,.7) or o.r(q,b-272+k*18,11,3.4,LT,.4,.6) for k in range(12)]
  for x0 in(C-57,C+46):[o.r(x0,b-224+k*19,11,13,IN if (k+int(x0))%4==0 else VI,.8,1) for k in range(8)]
  for x0 in(C-81,C+66):[o.r(x0,b-138+k*19,15,13,IN if (k+int(x0))%3==0 else VI,.8,1) for k in range(4)]
  o.r(C-48,b-68,96,8,LT,1.8,1.8);[o.p([(C-44+i*11,b-60),(C-38.5+i*11,b-52),(C-33+i*11,b-60)],TQ,.7,1) for i in range(8)];o.prt(C-19,b-4,38,48,(60,80,90),vid_=1,dup=1,m=LT);[o.vit(q,b-46,36,34,['quadro','anel'],LT,1,1) for q in(C-82,C+46)];[o.r(q,b-50,5,46,LT,1,1.3) for q in(C-32,C+27)];o.cip(14,b,64,9);o.cip(W-14,b,64,9);o.gen(C+34,b,NO,.95);o.car(30,b,.01) if 0 else None
@ob('50-edificio-modernista')
def _(o,b,C,W):
  x=26;w=W-52;o.r(C+36,b-316,52,34,CO,2.6,2);o.e(C-50,b-292,34,18,BR,3,2.1,180,360);o.r(x+20,b-296,w-40,6,CO,1.4,1.6);[o.e(x+14+i*13,b-296,7,6,(VE,VD2)[i%2],1.8,1.3) for i in range(5)];o.r(x-4,b-290,w+8,206,BR,3.6,2.4)
  for k in range(6):
    y=b-280+k*32
    for i in range(8):
      q=x+8+i*(w-16)/8;ww=(w-16)/8;l=(i*3+k*5)%7==0;o.r(q,y,ww-2,24,IN if l else VZ,.8,1);[o.r(q+ww*.5,y+j*6,ww*.44,4,(210,214,206),.5,.7) for j in range(4)] if (i+k)%3 else o.gen(q+ww*.5,y+24,(VM,AZ,OC,TQ)[(i+k)%4],.75) if l else None
    o.r(x-4,y+25,w+8,4,CO,.8,1.3)
  [o.p([(q-10,b-84),(q-4,b),(q+4,b),(q+10,b-84)],BR,2.6,2) for q in(x+12,x+72,x+w-72,x+w-12)];o.r(C-40,b-70,80,70,VZ,2,1.9);[o.l([(C-40+i*16,b-69),(C-40+i*16,b-1)],1.4,CR) for i in range(1,5)];[o.r(C-36+i*7+0,b-62+k*8,6,7,(AZ,BR,CE)[(i*2+k)%3],.4,.5) for i in range(3) for k in range(7)];o.gen(C+14,b,VM,1.2);o.car(x+42,b,1.1,(230,150,60));palm(o,W-16,b,110,1.2);palm(o,12,b,86,1);o.gen(W-52,b,AZ,1.05)
@ob('50-edificio-brutalista')
def _(o,b,C,W):
  P=(176,168,154);x=22;w=W-44;o.par(x+26,b-118,w-52,118,esc(P,.9),'painel');[o.p([(q,b),(q+6,b-122),(q+22,b-122),(q+28,b)],P,3.4,2.2) for q in(x+12,x+62,x+w-90,x+w-40)];o.par(x,b-276,w,158,P,'painel');r=random.Random(5)
  for k in range(4):
    for i in range(7):q=x+9+i*(w-14)/7;ww=(w-14)/7-6;y=b-268+k*37;o.p([(q,y),(q+ww,y),(q+ww,y+28),(q,y+28)],esc(P,.62),1.4,1.7);o.r(q+4,y+5,ww-4,23,IN if r.random()<.3 else VI,.8,1);(o.e(q+ww*.4,y+27,6,4,VD2,1.4,1.1),o.e(q+ww*.7,y+30,4,5,VE,1.2,1)) if r.random()<.35 else None
  o.r(x-4,b-284,w+8,10,cla(P,.2),2,1.9);cxd(o,x+30,b-284,36,18);[o.e(x+96+i*12,b-287,8,7,(VE,VD2)[i%2],2,1.4) for i in range(9)];o.r(C-30,b-60,60,60,VZ,1.8,1.9);[o.l([(C-30+i*15,b-59),(C-30+i*15,b-1)],1.5,FE) for i in(1,2,3)];o.r(C-42,b-72,84,13,LJ,2,1.9);o.l([(C-24,b-65.5),(C+24,b-65.5)],2.4,BR);o.gen(C+42,b,AZ,1.2);o.gen(C-44,b,OC,1.15);arv(o,14,b,1.4);arv(o,W-12,b,1.3);o.bic(W-46,b,.9,VM)
@ob('50-centro-de-convencoes')
def _(o,b,C,W):
  o.par(20,b-84,W-40,84,BA,'painel',soco=PE);o.p([(6,b-82)]+[(6+i*(W-12)/24,b-94-46*math.sin(i/24*math.pi)) for i in range(25)]+[(W-6,b-82)],(60,120,150),4.4,2.4);o.p([(40,b-84)]+[(40+i*(W-80)/24,b-88-32*math.sin(i/24*math.pi)) for i in range(25)]+[(W-40,b-84)],VZ,1.8,1.8);[o.l([(40+i*(W-80)/12,b-85),(40+i*(W-80)/12,b-88-32*math.sin(i/12*math.pi))],1.5,BR) for i in range(1,12)]
  for i in range(7):q=34+i*(W-68)/7;ww=(W-68)/7-4;(o.sal(q,b-66,ww,50,CR,n=2,c=((VM,AZ),(OC,TQ),(LL,VD))[i%3],mob='' if i%2 else 'mesa') if i!=3 else o.prt(q,b,ww,66,(50,90,120),vid_=1,dup=1,m=CR))
  o.sig(C-66,b-84+0,132,(50,90,120),BR,16);[o.ban(q,b-88,40,c) for q,c in((24,VM),(50,AM),(W-50,VD),(W-24,AZ))];[o.gen(q,b,c,1.05) for q,c in((C-46,NO),(C+44,VM),(C+60,OC),(22,TQ))];arb(o,W-14,b,1.2);o.r(C+66,b-10,8,10,MD,.8,1.1)
@ob('50-shopping')
def _(o,b,C,W):
  o.par(14,b-128,W-28,128,(236,150,130),'',soco=PE);o.r(8,b-138,W-16,12,CR,2.4,2.1);o.par(C-54,b-190,108,190,CR,'');o.r(C-60,b-200,120,12,VM,2.4,2.1);o.e(C,b-158,24,24,VM,3,2.1);o.p([(C-12,b-164),(C+12,b-164),(C+15,b-144),(C-15,b-144)],BR,1.4,1.5);o.l([(C-6+6*math.cos(math.pi+i*math.pi/8)+6,b-164+7*math.sin(math.pi+i*math.pi/8)) for i in range(9)],2,BR);vid(o,C-44,b-122,88,60,5,3);o.gen(C-20,b-64,AZ,1.1);o.gen(C+18,b-64,RS,1.1)
  for i,(q,L,c) in enumerate(((24,('roupa','vestido'),VM),(76,('sapato','bota'),TQ),(W-118,('urso','cubo','robo'),AM),(W-66,('disco','camera'),RX))):o.sig(q,b-118,44,c,BR,14);o.vit(q,b-98,44,34,L,CR,1.1,0,gente_=(VD,OC,AZ,LL)[i]);o.tol(q-2,b-56,48,11,c);o.vit(q,b-40,44,32,L[::-1],CR,1.1,0)
  o.p([(C-50,b-48),(C-40,b-60),(C+40,b-60),(C+50,b-48)],VM,2.4,2);o.prt(C-26,b,24,46,(80,90,110),vid_=1);o.prt(C+3,b,24,46,(80,90,110),vid_=1);[o.gen(q,b,c,1.05) for q,c in((C-46,LL),(C+44,OC),(W-30,VM))];o.r(C+50,b-13,8,9,AM,.8,1.1);o.r(C+34,b-13,7,8,TQ,.8,1.1);[o.vas(q,b,1.1) for q in(12,W-10)];o.ban(28,b-138,34,AM);o.ban(W-28,b-138,34,AM)
@ob('50-estacao-rodoviaria')
def _(o,b,C,W):
  o.r(4,b-3,W-8,4,(84,86,96),.8,1.3);T=[(8+i*(W-16)/24,b-118-16*abs(math.sin(i/24*math.pi*3))) for i in range(25)];o.p([(8,b-108)]+T+[(W-8,b-108)],LJ,3.4,2.3);[o.p([(q-4,b-3),(q-3,b-84),(q-22,b-110),(q+22,b-110),(q+3,b-84),(q+4,b-3)],CR,2.4,2) for q in(40,C-52,C+52,W-40)];o.par(C-44,b-96,88,93,BA,'painel',soco=TQ);o.sig(C-38,b-90,76,NO,AM,24);o.l([(C-30,b-73.5),(C+16,b-73.5)],1.8,(140,220,170));o.sal(C-38,b-58,42,36,CR,n=2,c=(VM,OC));o.prt(C+10,b-3,26,54,TQ,vid_=1,m=CR);o.rel(C,b-106,9,LT) if 0 else None
  oni(o,82,b-2,1.18,(70,130,170),5);oni(o,W-84,b-2,1.18,(206,84,72),5);[o.gen(q,b-1,c,1.15) for q,c in((C-52,AZ),(C+48,VM),(24,OC))];o.r(C-62,b-13,9,11,MD,1,1.2);o.r(C+56,b-15,10,13,VD,1,1.2);o.rel(C,b-140,11,LT)
@ob('50-centro-tecnologico')
def _(o,b,C,W):
  o.r(34,b-282,112,282,(60,96,140),4,2.4);[o.p([(34+i*28,b-282+k*28),(62+i*28,b-282+k*28),(34+i*28,b-254+k*28)],((120,176,214),(88,146,196),(150,200,226))[(i+k)%3],.8,.9) or o.p([(62+i*28,b-282+k*28),(62+i*28,b-254+k*28),(34+i*28,b-254+k*28)],((88,146,196),(110,166,208),AM)[(i*2+k)%3 if (i+k)%4 else 0],.8,.9) for i in range(4) for k in range(8)];ant(o,90,b-284,30);o.p([(62,b-284),(66,b-296),(84,b-300),(80,b-286)],BR,1.8,1.6)
  o.par(150,b-172,124,172,BR,'painel');o.r(145,b-181,134,11,TQ,2.2,2);[o.sal(160,b-164+k*44,104,30,FE,n=3,c=((VM,TQ,OC),(AZ,LL,VD),(RS,BR,AM))[k],fu=(226,240,246)) for k in range(3)];o.p([(198,b-182),(204,b-200),(226,b-200),(232,b-182)],CO,2,1.8);o.e(215,b-206,19,10,BR,2.6,1.9,150,350);o.ll([(215,b-204),(224,b-218)],2,CO,1)
  X=C;o.r(40,b-52,100,10,CR,1.8,1.9);o.prt(74,b,34,42,(40,60,90),vid_=1,dup=1,m=CR);o.r(170,b-32,34,32,(226,240,246),1.4,1.6);o.it('robo',187,b-6,1.6);o.r(212,b-32,50,32,NO,1.4,1.6);[o.l([(218,b-26+k*7),(218+(30,20,36)[k],b-26+k*7)],1.8,(120,230,170)) for k in range(3)];o.gen(122,b,OC,1.1);arv(o,18,b,1.4);arb(o,W-16,b,1.4);o.e(24,0,0,0,CR,0,0)
@ob('50-escola-tecnica')
def _(o,b,C,W):
  o.par(16,b-138,W-32,138,(206,112,78),'tij',soco=PE);[o.p([(20+i*48,b-138),(20+i*48,b-170),(66+i*48,b-138)],VZ,1.8,1.9) or o.l([(35+i*48,b-139),(35+i*48,b-159)],1.3,CR) or o.ll([(19+i*48,b-172),(67+i*48,b-139)],4,FE,1.5) for i in range(6)];o.r(10,b-143,W-20,8,CR,1.8,1.9);X=C;o.e(X,b-150,21,21,AM,3,2.1);[o.r(X+23*math.cos(a)-4,b-150+23*math.sin(a)-4,8,8,AM,1.4,1.5) for a in[k*math.pi/4 for k in range(8)]];o.e(X,b-150,20,20,AM,2,0);o.it('chave',X-2,b-156+12,1.6)
  [o.sal(26+i*56,b-122,44,34,CR,n=2,c=((VM,TQ),(OC,AZ),(LL,VD),(AM,RS),(TQ,VM))[i]) for i in(0,1,3,4)] ;o.sig(C-46,b-116,92,CR,(120,60,44),18);o.r(26,b-70,98,58,CR,2,2);o.r(29,b-67,92,52,IN,.8,1);o.car(66,b-15,1.05,TQ);o.gen(106,b-15,LJ,1.25);o.r(W-124,b-70,98,58,CR,2,2);o.r(W-121,b-67,92,52,IN,.8,1);[o.r(W-116+i*30,b-32,22,17,FE,1.2,1.3) or o.gen(W-105+i*30,b-32,(AZ,VM,VD)[i],.85) for i in range(3)]
  o.prt(C-20,b,40,72,(60,90,100),vid_=1,dup=1,m=CR);o.gen(C-34,b,AM,1.15);o.gen(C+34,b,OC,1.15);arb(o,10,b,1.1);arb(o,W-10,b,1.1);o.ban(30,b-140,0.1,VM) if 0 else None
@ob('50-arquivo-publico')
def _(o,b,C,W):
  o.par(18,b-154,W-36,154,(200,186,158),'bloco',soco=C2);o.cor(18,b-154,W-36,CR,1,10);o.r(C-60,b-190,120,28,CR,2.4,2.1);[o.r(C-50+i*17,b-186,14,20,(MD,(150,60,56),(60,90,120))[i%3],1,1.2) or o.r(C-46+i*17,b-180,6,5,CR,.4,.7) for i in range(6)]
  for q in(30,62,94,W-116,W-84,W-52):
    o.r(q-2,b-138,24,102,CR,1.6,1.7);o.r(q+1,b-135,18,96,IN,.8,1);[o.r(q+2.4+j*4,b-124+k*16-(j%2)*2,3.4,10+(j%2)*2,((150,60,56),(60,90,120),OC,VE)[(j+k)%4],.4,.6) for j in range(4) for k in range(5)];[o.l([(q+1,b-113+k*16),(q+19,b-113+k*16)],1.4,MD) for k in range(5)]
  o.arco(C-32,b-120,64,112,CR,2.4,2.1);o.arco(C-26,b-114,52,106,(120,90,66),1.6,1.5);o.prt(C-17,b-8,34,62,MD2,1,LT,0,1);[o.r(C-20+i*14,b-92,12,11,MD,1,1.2) or o.e(C-14+i*14,b-86.5,1.6,1.6,LT,.3,.5) for i in range(3)];o.esa(C,b,92,3,3);o.gen(C+38,b,AZ,1.15);o.cxs(C-60,b,((0,0),(0,11)),(206,170,120),11);[o.r(q-9,b-18,18,18,PE,1.8,1.8) or o.e(q,b-24,9,9,CO,2.2,1.8) for q in(12,W-12)];o.gen(W-34,b,OC,1.1);o.r(W-29,b-18,9,7,BR,.6,.9)
@ob('50-centro-administrativo')
def _(o,b,C,W):
  o.par(16,b-146,W-32,146,BA,'painel',soco=PE);o.r(10,b-156,W-20,12,CR,2.2,2);o.pis(C-48,b-328,96,300,5,12,la=CR,m=(110,146,150));o.r(C-54,b-338,108,12,CR,2.2,2);[o.ban(C+d,b-338,28,c) for d,c in((-34,VD),(0,AM),(34,AZ))]
  for x0,x1 in((24,C-58),(C+58,W-24)):[o.fil(x0,x1,4,y,17,24,m=CR,luz=.35) for y in(b-136,b-102,b-68)]
  o.r(C-66,b-46,132,10,TQ,2.2,2);[o.r(q,b-36,5,36,CR,1.2,1.5) for q in(C-62,C-30,C+25,C+57)];o.prt(C-20,b,40,36,(60,90,100),vid_=1,dup=1,m=CR);[o.sal(q,b-36,60,26,CR,n=2,c=c) for q,c in((24,(VM,OC)),(W-84,(AZ,LL)))];o.p([(C+80,b),(C+84,b-10),(C+104,b-10),(C+108,b)],CO,1.4,1.5) if 0 else None;[o.gen(q,b,c,1) for q,c in((C-42,NO),(C+42,VM),(W-16,OC))];arv(o,12,b,1.3);cxd(o,30,b-156,22,12);cxd(o,W-56,b-156,22,12)
@ob('50-edificio-sustentavel')
def _(o,b,C,W):
  x=C-58;w=116;o.r(x,b-336,w,336,BR,4,2.4);r=random.Random(9);n=10
  for k in range(n):
    y=b-326+k*32;[o.r(x+7+i*17.4,y,15.4,19,IN if r.random()<.25 else VZ,.8,1) for i in range(6)];d=(-1)**k*6;o.r(x-9+d,y+20,w+18,6,(214,170,116),1.4,1.6);[o.e(x-5+d+i*13,y+17,7,6+i%3,(VE,VD2,VD)[(i+k)%3],1.8,1.2) for i in range(10) if (i+k)%4!=2];(arv(o,x-2+d+(w if k%4<2 else 4),y+21,.62) if k%2==0 else o.gen(x+w*.5+d,y+20,(VM,OC,AZ)[k%3],.62))
  o.r(x-4,b-344,w+8,10,CR,2,1.9);[o.p([(x+4+i*30,b-347),(x+26+i*30,b-353),(x+31+i*30,b-369),(x+9+i*30,b-363)],(58,86,140),1.6,1.6) or o.l([(x+15+i*30,b-350),(x+20+i*30,b-366)],1,CE) for i in range(3)];X=x+w-8;o.ll([(X,b-344),(X,b-376)],2,CO,1.1);[o.p([(X,b-376),(X+16*math.cos(a+.13),b-376+16*math.sin(a+.13)),(X+16*math.cos(a-.13),b-376+16*math.sin(a-.13))],BR,.8,1.1) for a in(-1.3,.8,2.9)];o.prt(C-17,b,34,17,VE,vid_=1,dup=1,m=CR);arv(o,20,b,1.6);arv(o,W-20,b,1.5);o.bic(C-44-30,b,.01) if 0 else o.gen(C+44+26,b,TQ,.95)
@ob('50-torre-escalonada')
def _(o,b,C,W):
  P=(222,178,120);y=b
  for i,(w,h) in enumerate(((190,84),(146,74),(104,70),(64,50))):
    o.par(C-w/2,y-h,w,h,(P,cla(P,.12),P,cla(P,.2))[i],'tij' if i<1 else '',soco=PE if i==0 else None);o.cor(C-w/2,y-h,w,CR);n=int(w//22)
    if i:[o.e(C-w/2-14+k*0-0,y-3,8,7,VE,2,1.3) or o.e(C+w/2+14,y-3,8,7,VD2,2,1.3) or o.e(C-w/2-4,y-4,6,6,RO,1.6,1.2) or o.e(C+w/2+4,y-4,6,6,AM,1.6,1.2) for k in(0,)]
    if i:o.fil(C-w/2+8,C+w/2-8,n,y-h+11,14,19,m=CR,luz=.35);o.fil(C-w/2+8,C+w/2-8,n,y-h+41,14,17,m=CR,luz=.3) if h>60 else None
    else:o.fil(C-w/2+10,C+w/2-10,8,y-h+12,15,20,m=CR,luz=.3)
    y-=h+7
  o.p([(C-22,y+1),(C,y-22),(C+22,y+1)],TQ,2.6,2);ant(o,C,y-20,24);o.tol(C-34,b-46,68,11,VM);o.prt(C-15,b,30,34,MD2,vid_=1,dup=1);[o.vit(q,b-38,42,28,L,CR,1,0) for q,L in((C-86,('pao','cafe')),(C+44,('livro','flor')))];o.gen(C+28,b,AZ,1);arv(o,16,b,1.4);arv(o,W-16,b,1.4)
@ob('50-edificio-patio')
def _(o,b,C,W):
  P=(214,120,84);o.r(110,b-122,W-220,122,(240,216,170),2.4,2);o.r(106,b-130,W-212,10,CR,1.8,1.9);[o.arco(119+i*31,b-60,25,60,PE,1.6,1.7) or o.arco(122+i*31,b-57,19,57,(140,96,76),1,1.1) for i in range(3)];o.fil(118,W-118,3,b-112,20,34,m=CR,arco=1,luz=.5)
  for x0 in(14,W-112):
    o.par(x0,b-206,98,206,P,'tij',soco=PE);o.tel(x0,x0+98,b-206,24,16,SL,ab=6)
    for k in range(4):o.fil(x0+12,x0+86,3,b-194+k*44,18,27,m=CR,luz=.35);o.bal(x0+8,b-162+k*44,82,9,PR,CR) if k in(0,2) else None
  arv(o,C,b,2.5);[o.e(C+a,b-e,3.4,3.4,LJ,.9,1) for a,e in((-14,74),(6,86),(16,72),(-4,96),(-20,86))];o.e(C-34,b-2,14,4,CO,1.4,1.4);o.gen(C-26,b,VM,1.1);o.ban_(C+8,b,34);o.gen(C+26,b-2,AZ,1.05);o.prt(50,b,26,18+16,VE,0,CR) if 0 else None;[o.vas(q,b,1) for q in(118,W-118)]
@ob('50-centro-esportivo')
def _(o,b,C,W):
  o.r(4,b-4,W-8,5,GR and VD2,1,1.4);
  for q in(30,W-30):o.r(q-3,b-214,6,210,FE,1.6,1.8);o.r(q-20,b-232,40,22,FE,2,1.9);[o.e(q-13+i*13,b-226+k*10,4.4,4.4,(255,246,200),.9,1) for i in range(3) for k in(0,1)]
  o.p([(52,b-60),(70,b-150),(W-70,b-150),(W-52,b-60)],CO,3.4,2.3);cs=(VM,AZ,OC,VD,BR,LL,TQ)
  for k in range(6):y=b-140+k*13;x0=68-k*2.4;o.l([(x0,y+9),(W-x0,y+9)],1.2,C2);[o.e(x0+7+i*10.6,y+3,3.6,3.8,PL,.7,.8) or o.r(x0+3.6+i*10.6,y+5,7,5,cs[(i*3+k*2)%7],.6,.7) for i in range(int((W-2*x0-6)//10.6)) if (i*5+k*3)%8]
  o.p([(44,b-150),(60,b-176),(W-60,b-176),(W-44,b-150)],TQ,3,2.2);[o.l([(48+i*(W-96)/12,b-151),(62+i*(W-124)/12,b-175)],1.1,esc(TQ,.65)) for i in range(1,12)];o.p([(20,b-4),(46,b-62),(W-46,b-62),(W-20,b-4)],(92,170,96),2.6,2.1);[o.p([(20+i*(W-40)/8,b-5),(46+i*(W-92)/8,b-61),(46+(i+1)*(W-92)/8,b-61),(20+(i+1)*(W-40)/8,b-5)],(110,188,110),0,0) for i in(1,3,5)];[o.l(p,1.8,BR) for p in([(27,b-9),(50,b-57),(W-50,b-57),(W-27,b-9),(27,b-9)],[(C,b-57),(C,b-9)],[(C+22*math.cos(i*.314),b-32+10*math.sin(i*.314)) for i in range(21)])]
  for s in(-1,1):X=C+s*(W/2-50);o.ll([(X,b-20),(X,b-44),(X+s*9,b-40),(X+s*9,b-16)],2,BR,1)
  [o.gen(q,yb,c,s) for q,yb,c,s in((C-62,b-22,VM,1),(C-20,b-34,AZ,.9),(C+24,b-16,VM,1.1),(C+66,b-36,AZ,.9),(C+92,b-20,AM,1))];o.e(C+8,b-14,4,4,BR,1,1.1)
@ob('50-observatorio')
def _(o,b,C,W):
  P=(236,226,204);o.par(24,b-116,W-48,116,P,'bloco',soco=PE);o.cor(24,b-116,W-48,CR,1);o.par(C-54,b-160,108,46,P,'');o.r(C-60,b-168,120,10,CR,2,1.9);[o.r(C-50+i*17,b-154,13,22,NO,1,1.3) for i in range(6)];o.e(C,b-168,54,58,(190,200,208),6,2.5,180,360);[o.l([(C+54*u*math.cos(t*math.pi/16),b-168-58*math.sin(t*math.pi/16)) for t in range(9)],1.1,(130,142,152)) for u in(-.75,-.45,.5,.8)]
  a=-.95;o.p([(C-2,b-168),(C+3,b-224),(C+30,b-212),(C+34,b-168)],NO,1.6,1.8);Q=lambda u,v:(C+12+math.cos(a)*u-math.sin(a)*v,b-180+math.sin(a)*u+math.cos(a)*v);o.p([Q(0,-9),Q(62,-9),Q(62,9),Q(0,9)],LT,3,2.1);o.p([Q(62,-12),Q(78,-13),Q(78,13),Q(62,12)],BR,2.4,2);o.p([Q(78,-9),Q(81,-9),Q(81,9),Q(78,9)],CE,.8,1.1);o.p([Q(20,-11),Q(26,-11),Q(26,11),Q(20,11)],MD2,1,1.2)
  o.fil(36,C-40,2,b-100,20,34,m=CR,arco=1,luz=.5);o.fil(C+40,W-36,2,b-100,20,34,m=CR,arco=1,luz=.5);o.e(C,b-88,17,17,NO,2.4,2);[o.e(C+d,b-88+e,r,r,c,.6,.6) for d,e,r,c in((0,0,4,AM),(8,-5,2,CE),(-9,4,2.4,RS),(3,10,1.6,BR),(-6,-9,1.6,BR))];o.prt(C-17,b-6,34,54,(70,90,130),1,CR,1,1);o.esa(C,b,78,2,3)
  [o.sal(q,b-50,44,34,CR,n=1,c=(c,),mob='') for q,c in((34,VM),(W-78,TQ))];X=W-22;[o.l([(X,b-26),(X+d,b)],1.8,PR) for d in(-7,0,7)];o.p([(X-12,b-24),(X-13,b-30),(X+10,b-40),(X+12,b-33)],AZ,1.6,1.6);o.gen(X-20,b,OC,1.05);o.cip(12,b,70,9);[estr(o,C+d,b-e,4) for d,e in((-78,200),(86,216),(-52,238))]
@ob('50-planetario')
def _(o,b,C,W):
  o.par(20,b-88,W-40,88,BA,'painel',soco=NO);o.r(14,b-98,W-28,12,CR,2.4,2.1);R1,R2=96,92;o.e(C,b-98,R1,R2,(70,64,120),7,2.5,180,360);o.p([(C-76,b-100)]+[(C-76*math.cos(math.pi*i/20),b-100-72*math.sin(math.pi*i/20)) for i in range(21)]+[(C+76,b-100)],NO,2,1.6);[o.l([(C+R1*u*math.cos(t*math.pi/16),b-98-R2*math.sin(t*math.pi/16)) for t in range(3)],1.1,(130,120,180)) for u in(-.95,.95)]
  o.e(C-10,b-134,17,17,LJ,3,1.6);o.p([(C-10+(28 if i%2==0 else 28)*math.cos(i*.314),b-134+7*math.sin(i*.314)-(math.cos(i*.314))*6) for i in range(20)]+[(C-10+22*math.cos(i*.314),b-134+4*math.sin(i*.314)-(math.cos(i*.314))*5) for i in range(20,-1,-1)],AM,1,1);o.e(C-10,b-138,15,12,LJ,1,0,190,350);o.e(C+36,b-146,8,8,(120,190,220),2,1.3);o.e(C-46,b-122,6,6,RS,1.6,1.2);o.e(C+22,b-116,5,5,(150,210,150),1.4,1.1);[estr(o,C+d,b-e,r,(255,240,190)) for d,e,r in((-34,150,4),(8,160,4.6),(50,122,4),(-62,108,3),(60,106,3),(-24,164,2.6))]
  o.l([(C+40*math.cos(i*.2-2.6)-0,b-128+30*math.sin(i*.2-2.6)) for i in range(11)],.8,(120,120,170))
  for x0 in(30,W-108):o.sal(x0,b-74,78,52,CR,n=3,c=((VM,AM,TQ),(LL,VD,OC))[x0>99],fu=(70,74,120),mob='')
  o.r(C-32,b-76,64,14,NO,1.8,1.8);o.l([(C-18,b-69),(C+18,b-69)],2.2,AM);o.prt(C-20,b,40,58,(70,64,120),1,CR,1,1);X=14;o.p([(X-7,b),(X-7,b-40),(X,b-60),(X+7,b-40),(X+7,b)],BR,2.6,1.9);o.e(X,b-38,3.4,3.4,VZ,.9,1);o.p([(X-7,b-8),(X-13,b),(X-7,b)],VM,1,1.3);o.p([(X+7,b-8),(X+13,b),(X+7,b)],VM,1,1.3);o.p([(X-5,b-46),(X,b-60),(X+5,b-46)],VM,1.2,1.1);o.gen(W-14,b,AZ,1.05);o.gen(W-28,b,OC,.8)
@ob('50-aquario')
def _(o,b,C,W):
  A=(60,140,186);o.par(20,b-126,W-40,126,(226,236,238),'painel',soco=(50,100,130));T=[(6,b-122)]+[(6+i*(W-12)/24,b-136-34*math.sin(i/24*math.pi)-5*math.sin(i/24*math.pi*6)) for i in range(25)]+[(W-6,b-122)];o.p(T,TQ,4.6,2.4);o.l([(12+i*(W-24)/24,b-131-24*math.sin(i/24*math.pi)-5*math.sin(i/24*math.pi*6)) for i in range(25)],2,CE)
  o.r(30,b-112,W-60,64,FE,2.6,2.1);o.r(34,b-108,W-68,56,A,1,1.2);o.p([(36,b-108),(70,b-108),(56,b-53),(36,b-53)],(90,170,206),0,0);[o.ll([(44+i*22,b-53),(41+i*22,b-66),(46+i*22,b-78-i%3*6)],2.4,(70,160,110),1) for i in(0,1,6,9,10)];[o.p([(80+i*0,b-53),(84,b-64),(90,b-58),(96,b-68),(102,b-53)],RS,1,1.1) for i in(0,)];o.p([(190,b-53),(194,b-62),(202,b-57),(208,b-66),(214,b-53)],LJ,1,1.1)
  peixe(o,78,b-92,1.7,LJ);peixe(o,126,b-72,1.4,AM);peixe(o,236,b-70,1.5,RS);peixe(o,104,b-98,1.1,(190,120,210));X,Y=172,b-86;o.p([(X-38,Y+2),(X-24,Y-9),(X-4,Y-12),(X+2,Y-22),(X+9,Y-10),(X+26,Y-5),(X+40,Y-14),(X+37,Y+2),(X+42,Y+12),(X+26,Y+5),(X,Y+9),(X-6,Y+16),(X-12,Y+8),(X-28,Y+7)],(120,140,160),3,1.9);o.e(X-26,Y-2,1.6,1.6,PR,.2,.2);o.p([(X-34,Y+4),(X-20,Y+7),(X-2,Y+7),(X-20,Y+3)],BR,.4,.4);[o.e(q,b-e,2,2,(214,238,246),.4,.6) for q,e in((62,98),(65,90),(148,100),(222,96),(256,90),(252,98))]
  [o.gen(q,b-49+6,c,.85) for q,c in()];o.sig(C-46,b-132,92,CR,(50,100,130),16);[o.vit(q,b-38,60,26,('peixe','urso'),CR,1.1,0) for q in(34,W-94)];o.prt(C-22,b,44,40,(50,100,130),vid_=1,dup=1,m=CR);[o.gen(q,b,c,1.2) for q,c in((C-46,VM),(C-34,OC),(C+40,AZ))];agua(o,4,b-4,24,5);o.p([(W-26,b),(W-24,b-10),(W-14,b-20),(W-8,b-14),(W-6,b)],PR,2.4,1.7);o.e(W-14,b-20,6,6,PR,1.6,1.4);o.p([(W-18,b-2),(W-17,b-12),(W-11,b-14),(W-10,b-2)],BR,1,.8);o.p([(W-20,b-20),(W-26,b-18),(W-19,b-17)],LJ,.4,.7)
@ob('50-centro-de-pesquisa')
def _(o,b,C,W):
  o.pis(28,b-266,108,250,4,9,la=CR,m=BR,c=(120,186,190));o.r(22,b-276,120,12,TQ,2.4,2.1);o.r(28,b-18,108,18,PE,2,1.9);o.r(38,b-292,26,16,CO,1.8,1.8);ant(o,118,b-276,30);o.par(140,b-140,162,140,BR,'painel',soco=TQ);o.r(134,b-150,174,12,TQ,2.4,2.1);o.e(262,b-150,30,32,(206,216,222),4,2.2,180,360);o.p([(258,b-152),(262,b-180),(276,b-174),(276,b-152)],NO,1,1.3)
  X=196;[o.l([(X+22*math.cos(t*.314)*math.cos(r_)-8*math.sin(t*.314)*math.sin(r_),b-174+22*math.cos(t*.314)*math.sin(r_)+8*math.sin(t*.314)*math.cos(r_)) for t in range(21)],2.2,AZ) for r_ in(0,1.05,2.1)];o.e(X,b-174,5.4,5.4,LJ,1.4,1.4);o.l([(X,b-150),(X,b-168)],2,FE) if 0 else None
  for k,L in enumerate((((BR),(TQ),(BR)),((BR),(VD),(BR)))):
    y=b-128+k*48;o.r(150,y,142,38,CR,1.8,1.8);o.r(153,y+3,136,32,(226,242,244),.8,1);[o.gen(172+i*46,y+34,L[i],1.0) or o.r(180+i*46,y+24,22,3,CO,.6,.9) or o.it(('frasco','cubo','robo')[(i+k)%3],191+i*46,y+24,.8) for i in range(3)]
  o.prt(156,b,36,30,TQ,vid_=1,dup=1,m=CR);o.vit(204,b-28,84,20,['frasco','flor'],CR,.9,0,fu=(226,242,244));o.gen(C-20-12,b,BR,1.05);arv(o,14,b,1.3);arb(o,W-10,b,1.2)
@ob('50-edificio-de-esquina')
def _(o,b,C,W):
  P=(206,112,100);
  for x0 in(18,C+34):
    w=C-52;o.par(x0,b-264,w,264,P,'tij',soco=PE);o.cor(x0,b-264,w,CR,1,9)
    for k in range(5):o.fil(x0+10,x0+w-10,3,b-248+k*40,18,28,m=CR,luz=.35);o.bal(x0+6,b-215+k*40,w-12,8,PR,CR) if k%2==0 else None
    o.tol(x0,b-46,w,12,VE);o.vit(x0+8,b-32,w-16,24,('livro','cafe','pao') if x0<50 else ('roupa','flor'),CR,1,0)
  o.p([(C-38,b),(C-38,b-290),(C+38,b-290),(C+38,b)],CR,5,2.4);o.r(C-44,b-298,88,10,CR,2.2,2);[o.arco(C-28+k*20,b-318,16,20,NO,1,1.4) for k in range(3)];o.r(C-34,b-322,68,6,CR,1.4,1.6);o.r(C-34,b-320,6,22,CR,1,1.3);o.r(C+28,b-320,6,22,CR,1,1.3);o.cup(C,b-322,34,34,(76,130,124),5)
  for k in range(5):o.jl(C-24,b-278+k*42,20,31,CR,arco=1,luz=k%2,sob=0);o.jl(C+4,b-278+k*42,20,31,CR,arco=1,luz=k%3==0,sob=0);o.bal(C-32,b-243+k*42,64,9,PR,CR)
  o.prt(C-18,b,36,52,(96,56,44),1,LT,1,1);poste(o,8,b,78);o.gen(W-10,b,AZ,1);o.gen(C+28,b,OC,.95)
@ob('50-complexo-misto')
def _(o,b,C,W):
  o.pis(40,b-300,78,212,4,9,la=CR,m=(230,170,120));o.r(35,b-309,88,11,CR,2,2);o.pis(132,b-342,90,254,4,10,la=None,m=(70,110,150),c=(130,186,214));o.r(127,b-350,100,10,FE,2,2);ant(o,177,b-350,0.1) if 0 else None;o.pis(236,b-250,72,162,3,7,la=CR,m=(150,176,140));[o.e(240+i*12,b-254,8,7,(VE,VD2)[i%2],2,1.4) for i in range(6)];[o.e(44+i*13,b-312,7,6,(VD2,VE)[i%2],1.8,1.3) for i in range(6)]
  o.par(18,b-90,W-36,90,BA,'painel',soco=PE);o.r(12,b-99,W-24,11,CR,2.2,2);[arv(o,q,b-98,.6) for q in(26,122,230,W-24)];o.gen(128,b-99,VM,.0001) if 0 else None
  for i in range(6):q=26+i*(W-52)/6;ww=(W-52)/6-6;(o.tol(q-1,b-80,ww+2,11,(VM,TQ,0,AM,RX,VD)[i]),o.vit(q+2,b-64,ww-4,50,(('pao','cafe'),('livro','disco'),0,('roupa','vestido'),('bala','urso'),('flor','fruta'))[i],CR,1.05,1,gente_=(AZ,None,0,OC,None,VM)[i])) if i!=2 else (o.r(q,b-78,ww,78,(60,90,120),2,1.9),o.prt(q+8,b,ww-16,62,(60,90,120),vid_=1,dup=1,m=CR))
  [o.gen(q,b,c,1) for q,c in((14,LL),(C+2,VM),(W-14,AZ))]
@ob('50-fabrica')
def _(o,b,C,W):
  x=16;w=W-92;R_=(190,98,72);[o.cha(q,b,24,h,(206,120,90),1) or [o.r(q-1,b-h+18+k*18,26,7,BR,.8,1.2) for k in(0,1)] for q,h in((W-68,226),(W-38,204))];o.par(x,b-118,w,118,R_,'tij',soco=PE);[o.p([(x+4+i*47,b-118),(x+4+i*47,b-152),(x+49+i*47,b-118)],VZ,1.8,1.9) or [o.l([(x+4+i*47+k*11,b-119),(x+4+i*47+k*11,b-151+k*8.4)],1.2,CR) for k in(1,2)] or o.ll([(x+3+i*47,b-154),(x+50+i*47,b-119)],4,FE,1.6) for i in range(5)];o.r(x-5,b-123,w+10,8,CR,1.8,1.9)
  o.fil(x+14,x+w-14,6,b-104,28,32,m=CR,arco=1,luz=.5);o.r(x+12,b-62,120,62,CR,2.2,2);o.r(x+15,b-59,114,59,(74,62,62),.8,1);o.r(x+18,b-22,108,6,CO,1.2,1.4);[o.e(x+26+i*16,b-15,4.4,4.4,FE,1,1.2) for i in range(7)];[o.r(x+22+i*26,b-36,15,14,(MD,AM,MD,TQ)[i],1.4,1.4) for i in range(4)];o.gen(x+60,b-3,AM,1.0);o.gen(x+108,b-3,AM,1.0);[o.e(x+30+i*36+4,b-52,6,6,(FE,CO,FE)[i],1.4,1.4) for i in range(3)];o.prt(x+150,b,30,52,FE,vid_=1);o.r(x+194,b-52,48,52,CO,1.6,1.8);[o.l([(x+195,b-46+k*8),(x+241,b-46+k*8)],1.1,C2) for k in range(6)];o.cxs(x+w-4+6,b,((0,0),(15,0),(7,14)),MD,14) if 0 else None;o.gen(8,b,AZ,1.1);o.gen(W-78,b,OC,1.1)
@ob('50-edificio-circular')
def _(o,b,C,W):
  n=9;R1=76
  for k in range(n):
    y=b-276+k*28;f=R1+6*math.sin((k+1)/n*math.pi)*2.2-6;o.r(C-f+4,y,2*(f-4),20,VZ,3,1.8);[o.l([(C+(f-6)*math.sin(a),y+1),(C+(f-6)*math.sin(a),y+19)],1.3,FE) for a in(-1.15,-.8,-.5,-.22,0,.22,.5,.8,1.15)];[o.r(C+(f-6)*math.sin(a)+1,y+2,(f)*.24,16,AM,.4,.5) for a in((-.5,.22),(-.8,),(0,),(.5,-.22),(-.22,),(.22,.0),(-.5,),(.0,),(-.8,.5))[k]];o.gen(C+(-1)**k*30,y+20,(VM,TQ,OC)[k%3],.66) if k%2 else None;o.e(C,y+23,f+3,6.4,BR,1.8,1.9);[o.e(C+d,y+19,5,4,(VE,VD2)[d>0],1.2,1) for d in(-f+8,f-10)] if k%3==1 else None
  o.e(C,b-279,66,8,BR,2,1.9);o.e(C,b-284,50,6,CO,1.8,1.7);cxd(o,C-16,b-284,32,14);o.r(C-56,b-24,112,24,VZ,1.8,1.9);[o.l([(C-56+i*14,b-23),(C-56+i*14,b-1)],1.3,CR) for i in range(1,8)];o.prt(C-15,b,30,22,(50,80,100),vid_=1,dup=1,m=CR);o.r(C-78,b-28,156,6,CO,1.4,1.7);arv(o,22,b,1.5);arv(o,W-22,b,1.4);o.gen(C+78,b,AZ,.95)
@ob('50-edificio-ponte')
def _(o,b,C,W):
  for x0 in(18,W-106):o.pis(x0,b-280,88,264,4,9,la=CR,m=(80,150,146),c=(170,214,220));o.r(x0-5,b-290,98,12,CR,2.2,2);o.r(x0,b-18,88,18,PE,2,1.9);o.prt(x0+30,b,28,36,(50,90,96),vid_=1,dup=1,m=CR);[o.e(x0+10+i*14,b-293,8,7,(VE,VD2)[i%2],2,1.4) for i in range(6)]
  y=b-238;o.r(100,y,W-200,54,CR,3,2.3);o.r(104,y+8,W-208,36,IN,.8,1.1);[o.l([(104+i*(W-208)/8,y+8),(104+i*(W-208)/8,y+44)],1.4,CR) for i in range(1,8)];[o.gen(118+i*28,y+43,(VM,AZ,OC,LL,TQ)[i],1.05) for i in range(5)];o.p([(100,y+54),(112,y+70),(W-112,y+70),(W-100,y+54)],(80,150,146),2,2);[o.ll([(112+i*(W-224)/6,y+69),(112+(i+.5)*(W-224)/6,y+56),(112+(i+1)*(W-224)/6,y+69)],2,CR,1) for i in range(6)];o.r(104,y-10,W-208,10,CO,1.8,1.9);[arv(o,q,y-9,.7) for q in(124,C,W-124)];grade(o,106,y-18,W-212,9,FE,7)
  o.e(C,b-6,46,8,CO,2,1.8);o.e(C,b-8,40,5.4,AG,1.2,1.2);[o.ll([(C,b-8),(C+s*8,b-38),(C+s*22,b-9)],1.6,(214,238,246),.5) for s in(-1,1)];o.ll([(C,b-8),(C,b-44)],2,(214,238,246),.5);arv(o,C-62+4,b,1.3);arv(o,C+62-4,b,1.3);o.gen(C-34,b+1,VM,1);o.gen(C+36,b+1,AZ,1)
@ob('50-tribunal-regional')
def _(o,b,C,W):
  P=(232,222,200);o.par(C-56,b-242,112,90,P,'bloco');o.cor(C-56,b-242,112,CR,1);o.fil(C-44,C+44,4,b-228,16,26,m=CR,luz=.4);o.fil(C-44,C+44,4,b-190,16,22,m=CR,luz=.3);o.par(18,b-160,W-36,146,P,'bloco');o.r(12,b-172,W-24,15,CR,2.8,2.2);X=C;o.ll([(X,b-178),(X,b-200+34)],0.1,LT,0) if 0 else None
  o.r(30,b-150,W-60,134,(110,90,78),1.4,1.6);[o.jl(38+i*(W-76-20)/6,b-138,20,46,LT,luz=i%2,sob=0) for i in range(7) if i!=3];o.prt(C-20,b-14,40,74,MD2,1,LT,1,1);o.cols(38,W-38,8,b-14,136,13,CR);o.r(C-46,b-170,92,12,NO,1.2,1.4);o.l([(C-34,b-164),(C+34,b-164)],2.4,LT)
  y=b-216+0;S_=b-116;o.ll([(C,S_-6),(C,S_+22)],2.6,LT,1.2);o.ll([(C-19,S_),(C+19,S_-0)],2.4,LT,1.2);[o.l([(C+s*19,S_),(C+s*(19+d),S_+14)],1,LT) for s in(-1,1) for d in(-6,6)];[o.e(C+s*19,S_+14,8,4,LT,1,1.2,0,180) for s in(-1,1)];o.e(C,S_-8,3,3,LT,.8,1);o.esa(C,b,W-20,4,3.6,CR,8);[o.r(q-12,b-18,24,18,PE,2,1.9) or o.gen(q,b-18,(200,190,168),1.5,(200,190,168),(200,190,168),(200,190,168)) for q in(28,W-28)];o.gen(C-38,b-7,NO,1.15);o.gen(C+40,b-3,NO,1.15);o.r(C+45,b-14,9,8,MD,.8,1.1)
@ob('50-galeria-comercial')
def _(o,b,C,W):
  o.par(14,b-126,W-28,126,(240,214,170),'',soco=PE);o.cor(14,b-126,W-28,CR,1,9);o.arco(C-50,b-158,100,158,CR,3.4,2.3);o.arco(C-42,b-150,84,150,VZ,2,1.8);[o.l([(C,b-108),(C-42*math.cos(a),b-108-42*math.sin(a))],1.8,CR) for a in[math.pi*i/8 for i in range(1,8)]];[o.l([(C-42,b-108+k*0),(C+42,b-108+k*0)],2.4,CR) for k in(0,)];o.r(C-40,b-104,80,104,IN,.8,1)
  [o.p([(C+s*40,b-104),(C+s*16,b-78),(C+s*16,b-22),(C+s*40,b)],((226,130,110),(120,170,176))[s>0],1.2,1.4) or o.r(C+s*28-6,b-70,12,30,CR,.8,1.1) or o.p([(C+s*40,b-86),(C+s*16,b-64),(C+s*16,b-58),(C+s*40,b-76)],(VM,TQ)[s>0],.8,1) for s in(-1,1)];o.r(C-16,b-78,32,56,(250,236,200),.6,1);o.p([(C-40,b),(C-16,b-22),(C+16,b-22),(C+40,b)],PE,.8,1.1);[o.l([(C,b-104),(C,b-90)],1.2,PR)];o.e(C,b-84,7,7,AM,1.6,1.5);[o.gen(C+d,b-e,c,s) for d,e,c,s in((-8,18,VM,.8),(9,20,AZ,.7),(-20,2,OC,1.15),(22,1,LL,1.15))];o.rel(C,b-170,14,LT)
  for i,(q,L,c) in enumerate(((22,('sapato','bota'),VM),(70,('livro','caderno'),VD),(W-112,('relogio','anel'),RX),(W-64,('roupa','vestido'),AZ))):o.jl(q+4,b-112,14,26,CR,luz=i%2);o.jl(q+24,b-112,14,26,CR,luz=i%3==0);o.sig(q,b-72,42,CR,c,13);o.tol(q-1,b-57,44,11,c);o.vit(q+2,b-42,38,34,L,CR,1,1)
  o.gen(8,b,TQ,1.05);o.vas(W-10,b,1.1)
@ob('50-edificio-suspenso')
def _(o,b,C,W):
  x=28;w=W-56;[o.p([(q,b),(q+4,b-318),(q+18,b-318),(q+22,b)],(196,96,74),3.4,2.3) for q in(x-6,x+w-16)];o.r(x-12,b-320,w+24,20,(196,96,74),3,2.3);[o.ll([(x+28+i*(w-56)/6,b-300),(x+28+i*(w-56)/6,b-108)],2.4,CO,1.2) for i in range(7)];o.r(x+16,b-280,w-32,186,BR,3.6,2.4)
  for k in range(5):
    y=b-272+k*35;[o.r(x+22+i*(w-44)/7,y,(w-44)/7-2.4,25,IN if (i*2+k*3)%5==0 else VZ,.8,1) for i in range(7)];[o.gen(x+34+i*(w-44)/7,y+25,(VM,TQ,OC,AZ)[(i+k)%4],.78) for i in range(7) if (i*2+k*3)%5==0];o.r(x+12,y+26,w-24,5,CO,1,1.4)
  [o.e(x+30+i*14,b-284,8,7,(VE,VD2)[i%2],2,1.4) for i in range(4)];o.r(C-44,b-62,88,62,(226,240,244),2.4,2.1);o.r(C-50,b-70,100,10,CO,2,1.9);vid(o,C-38,b-54,26,46,2,2);vid(o,C+12,b-54,26,46,2,2);o.prt(C-9,b,20,52,(60,90,110),vid_=1,m=CR);arv(o,C-74+4,b,1.4);arv(o,C+72,b,1.25);o.gen(C+52,b,VM,1.1);o.gen(C-54+2,b,AZ,1.05);o.bic(14,b,.9,AM)
@ob('50-torre-jardim')
def _(o,b,C,W):
  x=C-54;w=108;o.r(x,b-372,w,372,(214,206,190),4,2.4);r=random.Random(12);n=11
  for k in range(n):
    y=b-364+k*32;[o.r(x+8+i*19,y,16.6,20,IN if r.random()<.28 else VI,.8,1) for i in range(5)];L=(k*7)%3;q0=x-20 if k%2 else x+30;ww=98;o.r(q0,y+20,ww,7,BR,1.6,1.7);T=q0+12+(k*29)%60;arv(o,T,y+21,.66+(k%3)*.08);[o.e(q0+4+i*11,y+18,7,5.4,(VE,VD2,VD)[(i+k)%3],1.7,1.2) for i in range(int(ww//11)+1)];[flor(o,q0+9+i*31,y+15,2.8,(RS,AM,RO)[(i+k)%3]) for i in range(3)]
  arv(o,C-26,b-371,1.0);arv(o,C+24,b-371,1.15);o.r(x-4,b-376,w+8,8,BR,1.6,1.8);o.prt(C-15,b,30,18,VE,vid_=1,dup=1,m=CR);arv(o,20,b,1.7);arv(o,W-20,b,1.6);o.gen(C+62,b,AZ,.9);[o.l([(q,b-376-0),(q+4,b-380),(q+8,b-376)],1,PR) for q in()]
@ob('50-estadio')
def _(o,b,C,W):
  for q in(34,W-34):o.ll([(q-8,b),(q,b-206),(q+8,b)],3,FE,1.4);[o.l([(q-7+k*.7,b-20-k*22),(q+7-k*.7,b-34-k*22)],1.4,FE) for k in range(8)];o.r(q-22,b-226,44,22,FE,2,1.9);[o.e(q-15+i*10,b-220+k*10,3.6,3.6,(255,246,200),.8,1) for i in range(4) for k in(0,1)]
  o.p([(22,b),(8,b-96),(W-8,b-96),(W-22,b)],BA,4.4,2.4);n=15
  for i in range(n):u0=i/n;u1=(i+1)/n;xa=16+u0*(W-32);xb=16+u1*(W-32);k=.93;f=lambda x,t:C+(x-C)*(1-t*.045);o.p([(f(xa,1)+4,b-4),(f(xa,0)+4,b-90),(f(xb,0)-3,b-90),(f(xb,1)-3,b-4)],((90,160,110),(236,214,130))[i%2] if i!=7 else (80,60,60),1.6,1.6);(o.arco(f((xa+xb)/2,.6)-6,b-34,12,34,(90,70,64),.8,1.1),o.gen((xa+xb)/2,b-1,(VM,AZ,OC,TQ)[i%4],.85)) if i%2 and i!=7 else None
  o.p([(2,b-94),(26,b-128),(W-26,b-128),(W-2,b-94)],BR,3.6,2.3);[o.l([(6+i*(W-12)/20,b-95),(28+i*(W-56)/20,b-127)],1.1,(170,176,180)) for i in range(1,20)];o.p([(26,b-128),(46,b-142),(W-46,b-142),(W-26,b-128)],(90,160,110),2,2);[o.ban(60+i*(W-120)/7,b-140,24,(VD,AM,AZ,BR)[i%4]) for i in range(8)];o.r(C-52,b-80,104,28,CR,2.4,2);o.e(C-34,b-66,9,9,BR,1.8,1.6);o.p([(C-34+4*math.cos(a),b-66+4*math.sin(a)) for a in[j*math.pi*2/5 for j in range(5)]],PR,.4,.4);o.l([(C-18,b-66),(C+40,b-66)],3,VE);o.prt(C-13,b,12,40,VE,vid_=1);o.prt(C+3,b,12,40,VE,vid_=1);o.gen(16,b,VD,1.05);o.gen(W-16,b,AM,1.05)
@ob('50-quartel-central')
def _(o,b,C,W):
  R_=(186,62,58);x=16;w=W-104;o.par(x,b-164,w,164,R_,'tij',soco=PE);o.cor(x,b-164,w,CR,1,9);X=x+w-6;o.par(X,b-268,70,268,R_,'tij',soco=PE);o.cor(X,b-268,70,CR,1,9);[o.arco(X+8+k*19,b-298,15,28,CR,1,1.4) or o.arco(X+10+k*19,b-295,11,25,NO,.8,1) for k in range(3)];o.r(X+2,b-302,66,6,CR,1.4,1.6);o.p([(X-4,b-301),(X+35,b-330),(X+74,b-301)],SL,3.4,2.2);o.e(X+35,b-281+40,16,16,CR,2,2) if 0 else None;o.rel(X+35,b-240,16,CR);[o.jl(X+24,yy,22,34,CR,arco=1,luz=k%2) for k,yy in enumerate((b-206,b-154,b-102))];o.prt(X+22,b,26,42,PR,vid_=1,dup=1,m=CR)
  o.fil(x+14,x+w-24,6,b-146,22,32,m=CR,arco=1,luz=.4);o.sig(x+40,b-102,w-86,CR,R_,16)
  for i in range(3):
    q=x+10+i*72;o.arco(q-3,b-82,68,82,CR,2,1.9) if 0 else o.r(q-3,b-80,68,80,CR,2,1.9);o.r(q+1,b-76,60,76,PR,1.2,1.3);o.r(q+1,b-76,60,9,CO,1,1.2)
    if i<2:o.r(q+6,b-52,50,43,VM,3,2);o.r(q+10,b-47,42,16,VZ,1.2,1.3);o.gen(q+22,b-32,AM,.66);o.gen(q+40,b-32,AM,.66);o.r(q+6,b-24,50,5,BR,.6,.8);[o.e(d,b-16,4,4,AM,1,1.2) for d in(q+14,q+48)];[o.r(d,b-10,12,10,PR,1.4,1.4) for d in(q+9,q+41)];o.r(q+16,b-57,11,5,AZ,.8,1.1);o.r(q+35,b-57,11,5,VM,.8,1.1)
    else:o.r(q+42,b-67,4,67,LT,.8,1.2);o.gen(q+16,b,AM,1.5,calca=(120,96,50));o.p([(q+8,b-37),(q+11,b-44),(q+22,b-44),(q+25,b-37)],VM,1.2,1.2);o.gen(q+44,b-26,AM,1.2,calca=(120,96,50))
  o.r(W-22,b-22,11,22,VM,1.8,1.7);o.e(W-16.5,b-22,7,6,VM,1.4,1.5,180,360);o.r(W-26,b-16,19,5,VM,1,1.2);o.ban(30,b-172,44,AM)
@ob('50-maternidade')
def _(o,b,C,W):
  P=(250,226,214);o.par(18,b-196,W-36,196,P,'',soco=(150,110,150));o.cor(18,b-196,W-36,(196,150,190),1,9);o.e(C,b-222,24,24,BR,3,2.2);o.e(C-6,b-226,8,8.6,PL,2,1.5);o.p([(C-16,b-206),(C-14,b-217),(C+2,b-218),(C+14,b-212),(C+15,b-206)],(196,150,190),1.6,1.4);o.e(C+7,b-218,5,5.4,PL,1.4,1.2)
  for k in range(3):
    for i in range(7):
      if i==3 and k==2:continue
      q=30+i*(W-60-26)/6;o.jl(q,b-178+k*42,26,26,CR,luz=(i*2+k)%3==0,ven=None,flor=(i+k)%4==0)
      if (i*3+k)%5==1:o.r(q+5,b-160+k*42,16,8,(RS,CE)[i%2],1.2,1.2);o.e(q+9,b-162+k*42,3,3,PL,.7,.8)
  o.p([(C-54,b-52),(C-44,b-66),(C+44,b-66),(C+54,b-52)],(196,150,190),2.6,2.1);o.r(C-50,b-52,6,52,CR,1.2,1.5);o.r(C+44,b-52,6,52,CR,1.2,1.5);o.prt(C-22,b,44,48,(150,110,150),vid_=1,dup=1,m=BR);[o.sal(q,b-50,74,38,CR,n=2,c=c) for q,c in((30,(BR,RS)),(W-104,(CE,BR)))]
  o.gen(C+62,b,AZ,1.2);o.gen(C+76,b,RS,1.15);X=C+92;o.p([(X-11,b-20),(X+9,b-20),(X+6,b-8),(X-7,b-8)],TQ,1.8,1.6);o.e(X-3,b-20,8,8,TQ,1.8,1.5,180,300);[o.e(X+d,b-3.6,3.6,3.6,PR,.7,1.1) for d in(-6,5)];o.l([(X-10,b-18),(X-16,b-20)],1.6,PR);arb(o,12,b,1.4,VE,RS);arb(o,W-12,b,1.4,VE,LL);X=C-74;o.p([(X-8,b-8),(X-10,b-16)],BR,0,0)
@ob('50-sede-de-banco')
def _(o,b,C,W):
  o.pis(C-66,b-346,132,300,6,13,la=None,m=(70,96,120),c=(120,166,196),luz=.16);[o.r(C-68+i*44,b-346,4.4,300,LT,1,1.4) for i in range(4)];o.r(C-74,b-358,148,14,CR,2.6,2.2);o.e(C,b-376,18,18,LT,3,2.1);o.e(C,b-376,13,13,AM,1.4,1.2);o.l([(C+5,b-382),(C-3,b-384),(C-5,b-379),(C+5,b-374),(C+3,b-368),(C-5,b-370)],2.2,MD2);o.l([(C,b-387),(C,b-365)],1.6,MD2)
  o.par(C-96,b-64,192,64,(206,200,186),'bloco',soco=PE);o.r(C-102,b-74,204,12,CR,2.4,2.1);[o.col(q,b,62,11,CR) for q in(C-86,C-54,C-28,C+28,C+54,C+86)];o.prt(C-19,b,38,50,(90,70,50),vid_=1,dup=1,m=LT);[o.sal(q,b-50,22,38,LT,n=1,c=(c,),mob='') for q,c in((C-81,NO),(C+59,VM))];o.gen(C+38,b,NO,1);o.gen(16,b,AZ,1.05);o.r(W-32,b-12,24,12,PE,1.6,1.6);o.p([(W-30,b-12),(W-31,b-22),(W-24,b-28),(W-14,b-26),(W-10,b-20),(W-10,b-12)],LT,2,1.6);o.p([(W-28,b-26),(W-32,b-32),(W-25,b-29)],LT,.8,1.1)
@ob('50-bolsa-de-valores')
def _(o,b,C,W):
  P=(230,220,196);o.par(14,b-146,W-28,136,P,'bloco');o.r(8,b-160,W-16,16,CR,3,2.3);o.fro(20,b-160,W-40,46,CR,(70,100,120),'gente');o.r(26,b-136,W-52,120,(96,84,80),1.4,1.6);o.r(34,b-128,W-68,28,PR,1.6,1.8);r=random.Random(4);x=42
  while x<W-60:c=((130,230,150),(240,110,100))[r.random()<.4];o.l([(x,b-114),(x+10,b-114)],2.4,AM);o.p([(x+14,b-111),(x+18,b-118),(x+22,b-111)] if c[1]>200 else [(x+14,b-118),(x+18,b-111),(x+22,b-118)],c,.4,.4);x+=32
  o.l([(42+i*(W-88)/12,b-104-(3,6,2,8,5,10,7,12,9,14,10,16,18)[i]*.0) for i in range(13)],0.1,PR);[o.sal(q,b-88,52,60,LT,n=2,c=c,mob='') for q,c in((44,(NO,VM)),(W-96,(AZ,OC)))];o.prt(C-22,b-12,44,72,MD2,vid_=1,dup=1,m=LT);o.cols(34,W-34,8,b-12,130,13,CR,1);o.esa(C,b,W-12,4,3,CR,7)
  X=30;o.r(X-18,b-14,36,14,PE,2,1.8);o.p([(X-17,b-14),(X-17,b-26),(X-10,b-34),(X+4,b-32),(X+12,b-36),(X+18,b-30),(X+13,b-24),(X+10,b-14),(X+5,b-14),(X+3,b-22),(X-9,b-21),(X-11,b-14)],LT,2.4,1.7);o.ll([(X+13,b-36),(X+16,b-42)],2,CR,1);o.ll([(X+17,b-33),(X+22,b-38)],2,CR,1);o.gen(C-38,b-3,NO,1.15);o.gen(W-24,b,NO,1.15);o.r(W-19,b-12,10,9,MD,.8,1.1)
@ob('50-correio-central')
def _(o,b,C,W):
  P=(240,206,120);o.par(16,b-152,W-32,152,P,'',soco=PE);o.cor(16,b-152,W-32,CR,1,9);o.par(C-34,b-236,68,236,cla(P,.2),'',soco=PE);o.cor(C-34,b-236,68,CR,1);o.rel(C,b-208,20,LT);o.p([(C-40,b-242),(C-24,b-262),(C+24,b-262),(C+40,b-242)],(70,110,150),3,2.2);o.r(C-1.4,b-280,2.8,18,LT,.5,1);o.ban(C,b-262,24,AM) if 0 else None;y=b-168;o.r(C-22,y-3,44,28,BR,2.2,2);o.l([(C-22,y-3),(C,y+12),(C+22,y-3)],2.2,(70,110,150))
  [o.fil(x0,x1,3,b-136,26,50,m=CR,arco=1,luz=.4) for x0,x1 in((28,C-44),(C+44,W-28))];o.r(12,b-76,W-24,7,(70,110,150),1.6,1.8);[o.vit(q,b-60,40,46,('pacote','carta'),(70,110,150),1,2,gente_=g) for q,g in((26,None),(72,AZ),(W-112,None),(W-66,VM))];o.prt(C-19,b-5,38,66,(70,110,150),1,CR,1,1);o.esa(C,b,70,2,2.6)
  X=W-42;o.r(X-22,b-34,34,28,AM,2.4,1.9);o.p([(X+11,b-6),(X+11,b-28),(X+20,b-26),(X+28,b-16),(X+28,b-6)],AM,2,1.8);o.p([(X+13,b-24),(X+18,b-23),(X+24,b-15),(X+13,b-15)],VZ,.9,1);o.r(X-16,b-28,18,11,BR,.8,1);o.l([(X-16,b-28),(X-7,b-22),(X+2,b-28)],1,PR);[o.e(X+d,b-6,5.6,5.6,PR,1.2,1.3) or o.e(X+d,b-6,2.4,2.4,CO,.5,.7) for d in(-12,16)];o.gen(18,b,(70,110,150),1.15);o.r(8,b-19,9,12,MD,1,1.2);o.r(C+36,b-30,14,28,AM,2,1.8);o.r(C+39,b-25,8,2.4,PR,.4,.7)
@ob('50-torre-de-tv')
def _(o,b,C,W):
  P=(214,210,204);[o.p([(C+s*52,b),(C+s*42,b),(C+s*8,b-120),(C+s*14,b-120)],P,3,2.1) for s in(-1,1)];o.par(C-34,b-34,68,34,BA,'painel',soco=TQ);o.prt(C-13,b,26,26,TQ,vid_=1,dup=1,m=CR);[o.jl(q,b-26,14,16,CR,luz=1,sob=0) for q in(C-30,C+16)];o.p([(C-15,b-110),(C-9,b-238),(C+9,b-238),(C+15,b-110)],P,3.4,2.3);[o.l([(C-14.4+k*.7,b-124-k*15),(C+14.4-k*.7,b-124-k*15)],1,(160,154,146)) for k in range(8)];o.r(C-3,b-230,6,112,VZ,.8,1.1)
  o.p([(C-14,b-236),(C-44,b-252),(C+44,b-252),(C+14,b-236)],CO,2.8,2.1);o.r(C-48,b-272,96,20,VZ,2.4,2.1);[o.l([(C-48+i*12,b-271),(C-48+i*12,b-253)],1.4,CR) for i in range(1,8)];[o.gen(C+d,b-253,c,.72) for d,c in((-30,VM),(-6,OC),(18,AZ),(34,LL))];o.r(C-52,b-254,104,6,VM,1.4,1.7);o.r(C-44,b-290,88,18,BR,2.6,2.1);[o.r(C-38+i*13,b-286,10,9,NO,.6,.9) for i in range(6)];o.e(C,b-291,40,9,CO,2,1.9,180,360)
  y=b-298
  for k,h in enumerate((22,22,22,20,18)):o.r(C-6+k,y-h,12-2*k,h,(VM,BR)[k%2],1.2,1.6);y-=h
  o.e(C,y-3,3.4,3.4,VM,1,1.2);[o.e(C+s*17,b-306,8,8,BR,2,1.6) for s in(-1,1)];[o.l([(C+s*(10+j*7)+0,y-6-j*5),(C+s*(14+j*8),y),(C+s*(10+j*7),y+6+j*5)],2,(255,214,140)) for s in(-1,1) for j in(0,1)];arv(o,24,b,1.4);arv(o,W-24,b,1.5);o.gen(C-40,b,AZ,.95)
@ob('50-edificio-garagem')
def _(o,b,C,W):
  o.par(26,b-236,W-52,236,(214,212,204),'',soco=PE);r=random.Random(6);cs=(VM,AZ,AM,TQ,BR,LJ,VD)
  for k in range(6):
    y=b-228+k*38
    if k<5:o.r(32,y,W-124,25,(66,64,72),1.2,1.4);[o.car(56+i*42,y+25,.72,cs[(i*2+k*3)%7]) for i in range(4) if (i+k*2)%5!=3];[o.r(36+i*42,y,3,25,(190,188,180),.4,.7) for i in range(1,4)];o.r(30,y+17,W-120,5,CR,.8,1.1)
  o.r(W-88,b-228,56,186,(190,186,176),1.6,1.8);[o.p([(W-86,b-42-k*37+0),(W-86,b-52-k*37),(W-34,b-72-k*37),(W-34,b-62-k*37)],CR,1,1.3) if k%2==0 else o.p([(W-34,b-42-k*37),(W-34,b-52-k*37),(W-86,b-72-k*37),(W-86,b-62-k*37)],CR,1,1.3) for k in range(4)];o.car(W-60,b-66,.6,LJ);o.r(20,b-244,W-40,10,CR,2,2);X=60;o.r(X-20,b-284,40,40,AZ,3,2.2);o.r(X-10,b-278,7,28,BR,1,0);o.e(X+1,b-268,10,9.6,BR,1,0);o.e(X,b-268,4,3.8,AZ,0,0);[o.car(110+i*52,b-244,.74,cs[i+3]) for i in range(3)]
  o.r(36,b-34,74,34,(60,58,66),1.6,1.8);o.car(72,b,1.05,VM);o.r(120,b-34,74,34,(60,58,66),1.6,1.8);o.r(118,b-22,78,4,VM,.6,1);[o.r(122+i*20,b-22,9,4,BR,.2,.2) for i in range(4)];o.prt(W-74,b,30,38,TQ,vid_=1,m=CR);o.gen(W-36,b,OC,1.1);o.r(112,b-28,6,28,AM,1,1.3);arb(o,12,b,1.3);o.car(W-10,b,.01) if 0 else None
@ob('50-mercado-central')
def _(o,b,C,W):
  P=(226,130,96);o.par(16,b-86,W-32,86,P,'tij',soco=PE);o.cor(16,b-86,W-32,CR,1)
  for i,q in enumerate((72,C,W-72)):R_=46 if i!=1 else 60;o.p([(q-R_,b-92)]+[(q-R_*math.cos(math.pi*k/16),b-92-R_*.72*math.sin(math.pi*k/16)) for k in range(17)]+[(q+R_,b-92)],(70,120,110),3.6,2.3);o.p([(q-R_+9,b-93)]+[(q-(R_-9)*math.cos(math.pi*k/16),b-93-(R_-9)*.7*math.sin(math.pi*k/16)) for k in range(17)]+[(q+R_-9,b-93)],VZ,1.6,1.6);[o.l([(q,b-93),(q-(R_-9)*math.cos(a),b-93-(R_-9)*.7*math.sin(a))],1.5,CR) for a in[math.pi*k/7 for k in range(1,7)]]
  o.rel(C,b-112,11,LT);o.ban(C,b-134,18,VM)
  for i in range(7):
    X=26+i*(W-52-38)/6;o.arco(X-3,b-70,44,70,CR,1.8,1.8);o.arco(X,b-67,38,67,(96,66,54),1.2,1.2)
    if i==3:o.gen(X+12,b,VM,1.15);o.gen(X+27,b,AZ,1.1)
    else:j=i-(i>3);o.tol(X,b-44,38,9,(VM,VD,AM,TQ,LJ,RX)[j]);o.gen(X+19,b-13,(OC,BR,VD,AZ,VM,TQ)[j],.85);o.r(X+1,b-15,36,15,MD,1.4,1.5);[o.e(X+6+k*6.6,b-16,3.6,3.4,((VM,LJ),(VD2,VD),(AM,LJ),(CE,CO),((190,70,60),RS),((120,70,130),VM))[j][k%2],1,.9) for k in range(5)]
  o.gen(8,b,LL,1.05);o.cxs(W-20,b,((0,0),(0,12)),MD,12)
@ob('50-conjunto-habitacional')
def _(o,b,C,W):
  for x0,w,n,c in((18,96,5,(222,150,96)),(124,100,7,(110,160,176)),(234,96,6,(206,120,110))):
    h=n*36+16;o.par(x0,b-h,w,h,c,'',soco=PE);o.r(x0-4,b-h-8,w+8,10,CR,2,1.9);o.r(x0+w*.5-13,b-h-24,26,16,CO,1.8,1.7);r=random.Random(n)
    for k in range(n):
      y=b-h+8+k*36
      for s in(0,1):q=x0+7+s*(w/2);o.jl(q+2,y,15,20,CR,luz=r.random()<.35,sob=0);o.r(q+20,y-1,w/2-32,24,IN if r.random()<.3 else VI,.8,1.1);o.bal(q+17,y+23,w/2-26,8,FE,CR);[o.p([(q+19+j*5.4,y+16),(q+23.4+j*5.4,y+16),(q+23+j*5.4,y+24),(q+19.6+j*5.4,y+24)],(VM,BR,AM,AZ,RS)[(j+k+s)%5],.5,.7) for j in range(2)] if r.random()<.35 else None
    o.prt(x0+w/2-9,b,18,17,VE,vid_=1,m=CR)
  arv(o,116,b,1.35);arv(o,230,b,1.35);[o.gen(q,b,c,.95) for q,c in((14,VM),(130,OC),(W-14,AZ))];o.e(142,b-3,3.4,3.4,BR,.9,1);o.bic(W-40+12,b,.01) if 0 else None
@ob('50-loft-industrial')
def _(o,b,C,W):
  R_=(178,92,70);x=22;w=W-44;o.par(x,b-250,w,250,R_,'tij',soco=PE);o.cor(x,b-250,w,FE,1,9);X=x+w-60;[o.l([(X+d,b-258),(X+d*.8+4,b-282)],2.4,MD2) for d in(0,34)];o.r(X-2,b-298,42,26,MD,2.4,2);[o.l([(X-2,b-292+k*7),(X+40,b-292+k*7)],1.2,FE) for k in range(3)];o.p([(X-7,b-297),(X+19,b-312),(X+45,b-297)],FE,2.2,2);[o.e(x+16+i*13,b-262,8,7,(VE,VD2)[i%2],2,1.4) for i in range(7)]
  for k in range(3):
    y=b-236+k*68
    for i in range(4):q=x+13+i*(w-26-50)/3;o.arco(q-4,y-3,58,58,CR,1.8,1.8);o.arco(q,y,50,54,IN if (i+k*2)%4==0 else VZ,1,1.2);[o.l([(q+j*12.5,y+(12 if j!=2 else 2)),(q+j*12.5,y+53)],1.5,PR) for j in(1,2,3)];[o.l([(q+1,y+j),(q+49,y+j)],1.5,PR) for j in(20,36)];(o.gen(q+18,y+53,(VM,TQ,OC)[k],1.1),o.it('quadro',q+36,y+36,1)) if (i+k*2)%4==0 else None
  for k in range(2):y=b-180+k*68;o.r(C-16,y,74,4,PR,.8,1.2);grade(o,C-16,y-11,74,11,PR,6);o.ll([(C+52,y),(C-6,y+68)],2.4,PR,1) if k==0 else o.ll([(C-8,y),(C+20,y+40)],2.4,PR,1)
  o.prt(x+30,b,34,26+18,FE,vid_=1,dup=1,m=CR);o.tol(x+22,b-58,50,11,PR);o.vit(x+88,b-40,70,30,('cafe','bolo','livro'),CR,1.1,0,gente_=VD);o.prt(x+w-66,b,42,40,MD,0,CR);o.gen(x+20,b,AZ,1.1);o.bic(W-14-20,b,.01) if 0 else o.vas(W-14,b,1.2)
@ob('50-hotel-de-luxo')
def _(o,b,C,W):
  P=(244,226,190);x=C-104;w=208;o.par(x,b-288,w,288,P,'bloco',soco=PE);o.p([(x-6,b-286),(x+12,b-334),(x+w-12,b-334),(x+w+6,b-286)],(76,110,130),4.6,2.4);[o.l([(x-2+k*4,b-297-k*9),(x+w+2-k*4,b-297-k*9)],1,(46,72,90)) for k in range(4)];o.r(x+10,b-340,w-20,7,LT,1.6,1.7);[o.r(q-13,b-322,26,30,CR,1.8,1.8) or o.p([(q-17,b-320),(q,b-336),(q+17,b-320)],CR,1.8,1.7) or o.jl(q-7,b-316,14,20,CR,arco=1,luz=1,sob=0) for q in(C-72,C-36,C,C+36,C+72)];[o.ban(C+d,b-338,30,c) for d,c in((-88,VM),(88,VM))]
  o.cor(x,b-286,w,CR,1,9)
  for k in range(4):o.fil(x+14,x+w-14,7,b-268+k*46,17,31,m=CR,arco=k==0,luz=.4);o.bal(x+8,b-231+k*46,w-16,9,LT,CR) if k!=1 else [o.bal(x+10+i*(w-20)/3+4,b-231+46,(w-20)/3-8,9,LT,CR) for i in range(3)]
  o.cor(x,b-78,w,CR,1);[o.arco(q-3,b-64,38,64,LT,1.6,1.7) or o.arco(q,b-61,32,61,IN,1,1.2) for q in(x+10,x+50,x+w-82,x+w-42)];[o.gen(q,b,c,1.15) for q,c in((x+26,VM),(x+66,NO),(x+w-66,RS))];[o.l([(q+16,b-61),(q+16,b-50)],1.2,PR) or o.e(q+16,b-46,5,5,AM,1.2,1.2) for q in(x+10,x+50,x+w-82,x+w-42)];o.p([(C-32,b-46),(C-26,b-62),(C+26,b-62),(C+32,b-46)],(130,40,56),2.6,2);[o.p([(C-32+i*8,b-46),(C-28+i*8,b-40),(C-24+i*8,b-46)],LT,.6,.9) for i in range(8)];o.prt(C-17,b,34,42,(110,60,44),vid_=1,dup=1,m=LT);o.p([(C-16,b-1),(C+16,b-1),(C+24,b+2),(C-24,b+2)],VM,.4,.7);o.car(28,b,1.3,PR);palm(o,W-16,b,130,1.3);o.cip(x+w+14,b,60,9);o.gen(C+28,b,VM,1)
@ob('50-estacao-de-metro')
def _(o,b,C,W):
  o.p([(24,b)]+[(C-(C-24)*math.cos(math.pi*i/24),b-34-104*math.sin(math.pi*i/24)) for i in range(25)]+[(W-24,b)],(90,150,176),4.6,2.4);o.p([(42,b-4)]+[(C-(C-42)*math.cos(math.pi*i/24),b-34-88*math.sin(math.pi*i/24)) for i in range(25)]+[(W-42,b-4)],(226,240,244),2,1.8);[o.l([(C,b-34),(C-(C-42)*math.cos(a),b-34-88*math.sin(a))],1.7,(90,150,176)) for a in[math.pi*i/10 for i in range(1,10)]];o.l([(C-(C-90)*math.cos(math.pi*i/24),b-34-58*math.sin(math.pi*i/24)) for i in range(25)],1.7,(90,150,176))
  o.r(52,b-60,W-104,60,(70,72,88),1.6,1.8);X=C-20;o.r(X-84,b-46,150,40,BR,3.6,2.1);o.r(X-84,b-20,150,6,VM,.8,1);[o.r(X-78+i*24,b-41,18,17,IN,1.2,1.2) or o.gen(X-69+i*24,b-24,(VM,AZ,OC,TQ,LL)[i],.68) for i in range(5)];o.p([(X+46,b-41),(X+58,b-41),(X+63,b-24),(X+46,b-24)],VZ,1.4,1.3);o.e(X+60,b-13,3,3.4,AM,.8,1);o.r(52,b-7,W-104,7,CO,1.4,1.6);o.l([(54,b-2),(W-54,b-2)],2,AM)
  [o.gen(q,b-0,c,1.15) for q,c in((C+58,VM),(C+76,OC),(66,LL))];X=W-20;o.r(X-3,b-104,6,104,FE,1.2,1.6);o.e(X,b-114,18,18,AZ,3,2.1);o.l([(X-9,b-106),(X-7,b-121),(X,b-110),(X+7,b-121),(X+9,b-106)],3.6,BR);o.gen(10,b,AZ,1.15);arb(o,24,b,.9)
@ob('50-torre-de-controle')
def _(o,b,C,W):
  P=(232,230,222);o.par(C-54,b-54,108,54,P,'painel',soco=AZ);o.r(C-59,b-63,118,11,AZ,2.2,2);o.p([(C-22,b-54),(C-14,b-238),(C+14,b-238),(C+22,b-54)],P,4,2.4);[o.r(C-23+k*1.7,b-92-k*36,46-3.4*k,8,AZ,1,1.4) for k in range(5)];[o.r(C-4,b-116-k*36,8,13,IN if k%2 else VI,.8,1.1) for k in range(4)]
  o.p([(C-14,b-236),(C-38,b-254),(C+38,b-254),(C+14,b-236)],AZ,2.6,2.1);o.p([(C-38,b-254),(C-46,b-288),(C+46,b-288),(C+38,b-254)],VZ,2.6,2.2);[o.l([(C-38+i*12.7,b-255),(C-46+i*15.3,b-287)],1.8,BR) for i in range(1,6)];[o.gen(C+d,b-257,c,.85) for d,c in((-24,BR),(-4,BR),(20,TQ))];o.r(C-26,b-262,52,5,FE,.8,1.1);o.r(C-50,b-297,100,10,BR,2.4,2);o.r(C-24,b-308,48,11,CO,1.8,1.8);ant(o,C-14,b-308,34);o.ll([(C+12,b-308),(C+12,b-322)],2,CO,1);o.p([(C-2,b-322),(C+2,b-332),(C+24,b-332),(C+27,b-322)],LJ,2,1.7)
  [o.jl(q,b-42,18,24,CR,luz=i) for i,q in enumerate((C-46,C+28))];o.prt(C-14,b,28,40,AZ,vid_=1,dup=1,m=CR);X,Y=34,b-160;o.p([(X-30,Y+5),(X-22,Y-3),(X+18,Y-6),(X+30,Y),(X+20,Y+6),(X-20,Y+8)],BR,2.6,1.8);o.p([(X-28,Y+2),(X-34,Y-13),(X-26,Y-13),(X-15,Y-2)],VM,1.4,1.4);o.p([(X-4,Y+4),(X-16,Y+17),(X-7,Y+17),(X+9,Y+4)],CO,1.4,1.4);[o.e(X-10+i*7,Y-.6,1.4,1.4,VI,.2,.3) for i in range(4)];o.gen(W-18,b,AM,1.05);arb(o,16,b,1.3)
@ob('50-faculdade-de-medicina')
def _(o,b,C,W):
  P=(238,224,196);o.par(16,b-164,W-32,164,P,'bloco',soco=PE);o.cor(16,b-164,W-32,CR,1,9);o.par(C-46,b-222,92,222,cla(P,.25),'bloco',soco=PE);o.fro(C-46,b-222,92,30,CR,(150,60,64));y=b-196;o.e(C,y,18,18,BR,2.8,2.1);o.ll([(C,y-13),(C,y+13)],2.6,(150,60,64),.8);o.l([(C-5,y-8),(C+4,y-5),(C-4,y),(C+4,y+4),(C-2,y+8)],2.2,VD);o.e(C,y-13,2.4,2.4,LT,.6,.9)
  [o.jl(q,b-168,18,38,CR,arco=1,luz=1) for q in(C-32,C-9,C+14)];[o.fil(x0,x1,4,yy,18,h,m=CR,arco=a,luz=.35) for x0,x1 in((26,C-56),(C+56,W-26)) for yy,h,a in((b-148,36,1),(b-94,28,0))];[o.sal(q,b-50,86,38,CR,n=2,c=c,fu=(232,242,240)) for q,c in((28,(BR,TQ)),(W-114,(BR,VD)))];X=W-44;o.e(X,b-38,3.4,3.6,BR,.6,.8);[o.l([(X-4,b-31+k*3),(X+4,b-31+k*3)],1,BR) for k in range(3)];o.l([(X,b-34),(X,b-18)],1.2,BR)
  o.col(C-38,b-8,98,9);o.col(C+38,b-8,98,9);o.prt(C-19,b-8,38,74,(120,64,54),1,CR,1,1);o.esa(C,b,106,3,3);[o.gen(q,b,BR,1.15) for q in(C-52,C+50,W-18)];o.r(C+55,b-20,8,6,AZ,.6,.9);arv(o,12,b,1.3)
@ob('50-biblioteca-central')
def _(o,b,C,W):
  o.par(14,b-138,W-28,138,(236,228,206),'',soco=PE);cs=((178,62,64),(64,112,160),OC,(72,122,96),(130,92,160),TQ,(214,120,70))
  n=13
  for i in range(n):
    q=22+i*(W-44)/n;ww=(W-44)/n-2
    if 5<=i<=7:continue
    h=(96,108,100,112,104)[i%5];c=cs[i%7];o.r(q,b-14-h,ww,h,c,3,2);[o.r(q,b-8-h+k,ww,3.4,LT,.5,.8) for k in(6,h-24)];o.r(q+4,b-h*.66,ww-8,20,CR,.8,1.1);o.l([(q+7,b-h*.66+10),(q+ww-7,b-h*.66+10)],1.4,c)
  o.r(12,b-14,W-24,14,PE,2,2);o.p([(6,b-132),(14,b-150),(W-14,b-150),(W-6,b-132)],(80,60,54),3,2.2);y=b-160;o.p([(C-46,y-6),(C-4,y+2),(C-4,y+16),(C-46,y+8)],BR,2.4,2);o.p([(C+46,y-6),(C+4,y+2),(C+4,y+16),(C+46,y+8)],BR,2.4,2);[o.l([(C+s*40,y-1+k*4.4),(C+s*10,y+5+k*4.4)],1.1,MD2) for s in(-1,1) for k in(0,1)]
  q0=22+5*(W-44)/n;w=3*(W-44)/n-2;o.r(q0,b-122,w,122,CR,2.4,2.1);o.r(q0+5,b-116,w-10,62,IN,1,1.3);[o.it('livro',q0+15+k*17,b-94+j*19,1.05) for j in range(2) for k in range(3)];o.gen(C-14,b-56,VM,1.1);o.gen(C+15,b-56,TQ,1.1);o.r(q0+2,b-55,w-4,5,CR,1,1.3);o.prt(C-19,b,38,46,(80,60,54),vid_=1,dup=1,m=LT);o.gen(C-52,b,AZ,1.15);o.it('livro',C-44,b-14,.7);o.gen(C+54,b,OC,1.15);arb(o,10,b,1.1);arb(o,W-10,b,1.1)
@ob('50-cine-teatro')
def _(o,b,C,W):
  R_=(166,52,70);o.par(20,b-168,W-40,168,R_,'',soco=NO);o.p([(14,b-166),(14,b-180),(C-74,b-180),(C-74,b-196),(C-50,b-196),(C-50,b-212),(C+50,b-212),(C+50,b-196),(C+74,b-196),(C+74,b-180),(W-14,b-180),(W-14,b-166)],LT,3.6,2.3);estr(o,C,b-188,13,BR);[o.r(C-20+0,b-156,40,74,LT,2.4,2)];o.r(C-15,b-151,30,64,NO,1.2,1.2);[o.e(C,b-144+k*12.6,4.4,4.4,AM,1.2,1.1) for k in range(5)]
  for x0 in(32,W-116):[o.jl(x0+k*30,b-152,22,46,LT,arco=1,luz=k%2) for k in range(3)]
  o.p([(8,b-70),(22,b-98),(W-22,b-98),(W-8,b-70)],CR,3.6,2.3);[o.l([(44,b-90+i*8),(W-44-i*40,b-90+i*8)],3,(R_,NO)[i]) for i in range(2)];[o.e(10+i*(W-20)/19,b-68,3.6,3.6,AM,1,1.1) for i in range(20)]
  for i,(q,c) in enumerate(((32,TQ),(72,LJ),(W-106,RX),(W-66,AZ))):o.r(q,b-58,34,46,LT,1.8,1.8);o.r(q+3,b-55,28,40,NO,1,1);(o.e(q+17,b-40,8,8,c,1.4,1),o.p([(q+6,b-17),(q+17,b-32),(q+28,b-17)],esc(c,.7),1,1)) if i%2 else (o.gen(q+17,b-18,c,1.05),estr(o,q+26,b-48,3))
  o.r(C-40,b-60,22,60,CR,1.6,1.8);o.r(C-37,b-52,16,20,IN,.8,1.1);o.gen(C-29,b-33,VM,.78);[o.prt(C-12+i*27,b,23,54,(110,40,54),vid_=1,m=LT) for i in range(2)];[o.gen(q,b,c,1.15) for q,c in((12,AZ),(W-12,OC),(C-50,RS))];o.p([(C-16,b-1),(C+44,b-1),(C+50,b+2),(C-22,b+2)],VM,.3,.6)
@ob('50-predio-de-escritorios')
def _(o,b,C,W):
  x=C-62;w=124;o.r(x,b-322,w,322,(80,150,146),4.4,2.4);r=random.Random(11)
  for k in range(10):
    y=b-314+k*28
    for i in range(6):q=x+6+i*19;l=r.random()<.45;o.r(q,y,17,20,(232,240,236) if l else VZ,.8,1);(o.r(q+3,y+13,11,2,MD,.3,.6),o.gen(q+8,y+20,(VM,OC,AZ,LL,BR)[(i+k)%5],.62)) if l and r.random()<.75 else None
    o.r(x-3,y+21.4,w+6,4.6,CR,.9,1.3)
  o.r(x-6,b-331,w+12,11,CR,2.2,2);cxd(o,x+14,b-331,30,13);cxd(o,x+56,b-331,24,10);ant(o,x+w-16,b-331,26);o.r(x-12,b-34,w+24,7,FE,1.6,1.8);vid(o,x+8,b-26,34,26,3,1);vid(o,x+w-42,b-26,34,26,3,1);o.prt(C-15,b,30,26,(50,90,96),vid_=1,dup=1,m=CR);arv(o,22,b,1.45);arv(o,W-22,b,1.4);o.gen(C+76,b,NO,.95) if 0 else o.gen(C-24,b,NO,.9);o.bic(W-46,b,.8,VM)
@ob('50-edificio-de-tijolos')
def _(o,b,C,W):
  R_=(186,96,72);x=24;w=W-48;o.par(x,b-262,w,262,R_,'tij',soco=PE);o.p([(x-5,b-260),(x-5,b-272),(C-40,b-272),(C-26,b-292),(C+26,b-292),(C+40,b-272),(x+w+5,b-272),(x+w+5,b-260)],CR,3,2.2);o.e(C,b-278,8,8,R_,1.8,1.6);[o.r(q,b-262,13,262,esc(R_,.92),2,1.9) or o.r(q-2,b-262,17,8,CR,1.2,1.4) for q in(x-1,x+w/3-6,x+2*w/3-7,x+w-12)]
  for i in range(3):
    q=x+20+i*(w/3-1);ww=w/3-34
    for k in range(5):y=b-246+k*40;o.r(q-3,y-3,ww+6,33,CR,1.4,1.5);[o.r(q+j*ww/3,y,ww/3-1.6,27,IN if (i*2+k+j)%5==0 else VZ,.7,.9) for j in range(3)];o.l([(q,y+12),(q+ww,y+12)],1.3,CR);o.r(q-3,y+31,ww+6,4,esc(R_,.75),.6,1)
  o.r(x-4,b-46,w+8,7,CR,1.6,1.8);[o.vit(q,b-36,54,28,L,CR,1,0,gente_=g) for q,L,g in((x+18,('pao','cafe'),VM),(x+w-72,('livro','flor'),TQ))];o.prt(C-17,b,34,38,(60,80,80),1,CR,1,1);o.p([(C-28,b-40),(C-20,b-50),(C+20,b-50),(C+28,b-40)],(60,80,80),2,1.8);o.r(x+30,b-300+10,0.1,.1,CR,0,0);cxd(o,x+24,b-272,26,14);poste(o,10,b,74);o.gen(W-12,b,AZ,1.05);o.vas(C+30,b,.9)
@ob('50-edificio-diagrid')
def _(o,b,C,W):
  y0=b-348;P=[(C-50,b),(C-70,b-190),(C-42,y0),(C+42,y0),(C+70,b-190),(C+50,b)];o.p(P,(110,170,204),5,2.5);n=9
  def lim(y):
    t=(b-y);return 50+20*t/190 if t<190 else 70-28*(t-190)/158
  for k in range(n):
    ya=b-k*348/n;yb=b-(k+1)*348/n;a=lim(ya);c=lim(yb);m=5
    for i in range(m):
      xa=C-a+2*a*i/m;xb=C-a+2*a*(i+1)/m;xm=C-c+2*c*(i+.5)/m
      if (i*2+k*3)%7==0:o.p([(xa+3,ya-3),(xm,yb+5),(xb-3,ya-3)],AM,.8,.6)
      elif (i+k)%3==0:o.p([(xa+3,ya-3),(xm,yb+5),(xb-3,ya-3)],(156,206,228),.8,.6)
      o.l([(xa,ya),(xm,yb)],2.6,BR);o.l([(xb,ya),(xm,yb)],2.6,BR)
    o.l([(C-c,yb),(C+c,yb)],1.6,(226,236,240))
  o.l(P+[P[0]],2.4,OUT);o.r(C-46,y0-7,92,8,BR,1.8,1.8);[o.e(C-34+i*14,y0-9,8,6,(VE,VD2)[i%2],1.8,1.3) for i in range(6)];o.p([(C-28,b),(C,b-40),(C+28,b)],BR,2,1.9);o.p([(C-20,b),(C,b-29),(C+20,b)],IN,1,1.2);o.prt(C-9,b,18,18,(50,80,100),vid_=1,m=CR);arv(o,26,b,1.7);arv(o,W-26,b,1.55);o.gen(C+40,b,VM,1);o.gen(C-42,b,AZ,1)
@ob('50-edificio-colmeia')
def _(o,b,C,W):
  x=C-92;w=184;o.par(x,b-296,w,296,(240,214,150),'',soco=MD2);o.r(x-6,b-305,w+12,11,MD,2.4,2.1);H=lambda cx,cy,r:[(cx+r*math.cos(a),cy+r*math.sin(a)) for a in[math.pi/6+j*math.pi/3 for j in range(6)]];r=random.Random(2);R1=19
  for k in range(8):
    y=b-272+k*29.6
    for i in range(5 if k%2==0 else 4):
      cx=x+w/2-(66 if k%2==0 else 49.5)+i*33;o.p(H(cx,y,R1),MD,2,1.8);t=r.random();o.p(H(cx,y,R1-4.4),IN if t<.3 else (232,166,60) if t<.5 else VZ,1.2,1.1);(o.gen(cx,y+11,(VM,TQ,AZ)[(i+k)%3],.72) if t<.3 else (o.e(cx-5,y+9,5,4,VD2,1.2,1),o.e(cx+4,y+9,5,4,VE,1.2,1)) if t>.72 else o.l([(cx-6,y+6),(cx+2,y-8)],1.4,(255,255,255,150)))
  X=C;o.e(X,b-324,15,11,AM,3,1.9);[o.r(X-6+k*7,b-333,3.4,18,PR,.8,.6) for k in range(2)];o.e(X+15,b-326,6,6,PR,1.4,1.4);o.e(X-3,b-338,7,9,(226,240,244),1.8,1.4);o.e(X+6,b-338,6,8,(226,240,244),1.8,1.4);[o.l([(X+17,b-331),(X+21+d,b-338)],1.4,PR) for d in(0,5)]
  o.r(x+8,b-34,46,34,VZ,1.8,1.8);o.r(x+w-54,b-34,46,34,VZ,1.8,1.8);o.prt(C-18,b,36,38,MD2,vid_=1,dup=1,m=CR);o.gen(C+30,b,OC,1);arb(o,22,b,1.5,VE,AM);arb(o,W-22,b,1.5,VE,RO);o.gen(38+4,b,AZ,1)
@ob('50-pavilhao-de-feiras')
def _(o,b,C,W):
  n=6;cs=(VM,AM,TQ,LJ,RX,VD);o.par(16,b-82,W-32,82,BA,'painel',soco=PE)
  for i in range(n):q=16+i*(W-32)/n;ww=(W-32)/n;o.p([(q-3,b-80),(q+ww/2,b-138),(q+ww+3,b-80)],cs[i],4,2.3);o.p([(q+ww*.28,b-81),(q+ww/2,b-134),(q+ww*.42,b-81)],cla(cs[i],.4),0,0);o.p([(q+ww*.62,b-81),(q+ww/2,b-134),(q+ww*.82,b-81)],cla(cs[i],.4),0,0);o.ban(q+ww/2,b-136,20,cs[(i+2)%6])
  o.r(10,b-84,W-20,8,CR,1.8,1.9)
  for i in range(n):
    q=22+i*(W-32)/n;ww=(W-32)/n-12
    if i in(2,3):continue
    o.r(q,b-68,ww,60,CR,1.8,1.8);o.r(q+3,b-65,ww-6,54,IN,.8,1);o.tol(q+4,b-62,ww-8,9,cs[(i+3)%6]);j=(0,1,0,0,2,3)[i];o.r(q+6,b-26,ww-12,16,cs[i],1.4,1.4);[o.it((('robo','tv'),('livro','caderno'),('flor','vaso'),('camera','foto'))[j][k%2],q+14+k*15,b-26,1) for k in range(3)];o.gen(q+ww/2,b-26+0,(OC,AZ,0,0,VM,TQ)[i],.0001) if 0 else None;o.gen(q+ww-10,b-11,(OC,AZ,0,0,VM,TQ)[i],1.1)
  o.r(C-56,b-72,112,20,NO,2,2);o.l([(C-40,b-62),(C+40,b-62)],3,AM);[o.prt(C-46+i*24,b,20,48,(70,90,120),vid_=1,m=CR) for i in range(4)];[o.gen(q,b,c,1.15) for q,c in((C-64,VM),(C-6,OC),(C+62,LL),(10,AZ),(W-10,VD))]
@ob('50-colegio')
def _(o,b,C,W):
  P=(206,118,88);o.par(16,b-150,W-32,150,P,'tij',soco=PE);o.tel(16,W-16,b-150,36,24,SL,ab=6);o.par(C-36,b-228,72,228,CR,'bloco',soco=PE);o.cor(C-36,b-228,72,CR,1);o.rel(C,b-202,19,LT);[o.arco(C-24+k*17,b-256,13,22,NO,1,1.3) for k in range(3)];o.r(C-30,b-260,60,6,CR,1.4,1.6);[o.r(C-30+k*17,b-256,4.4,28,CR,.8,1.2) for k in range(4)];o.p([(C-37,b-258),(C,b-294),(C+37,b-258)],SL,3.4,2.2);o.e(C,b-296,3.4,3.4,LT,1,1.2)
  for x0,x1 in((26,C-46),(C+46,W-26)):o.fil(x0,x1,4,b-136,20,32,m=CR,luz=.4);[o.sal(x0+k*((x1-x0)/2),b-84,(x1-x0)/2-8,34,CR,n=2,c=((VM,AZ),(OC,VD))[k]) for k in(0,1)];o.r(x0-2,b-40,x1-x0+4,4,CR,.8,1.2)
  o.r(C-6-20,b-170,52,26,(150,60,56),2,1.8);[o.p([(C-12,b-164),(C-1,b-161),(C-1,b-151),(C-12,b-154)],BR,.8,.9),o.p([(C+12,b-164),(C+1,b-161),(C+1,b-151),(C+12,b-154)],BR,.8,.9)];[o.jl(q,b-128,18,34,CR,arco=1,luz=1) for q in(C-24,C+6)];o.prt(C-18,b-8,36,64,VE,1,CR,1,1);o.esa(C,b,80,3,3)
  for i,c in enumerate((AZ,VM,OC,TQ,LL)):q=40+i*17 if i<3 else W-70+(i-3)*17;o.gen(q,b,c,.95);o.r(q-6,b-17,4.6,8,(VM,AM,VD,LJ,AZ)[i],.8,1)
  o.ban(W-24,b,78,VD);arv(o,12,b,1.4);arb(o,W-8,b,1)
@ob('50-subprefeitura')
def _(o,b,C,W):
  P=(244,222,166);o.par(18,b-132,W-36,132,P,'',soco=PE);o.tel(18,W-18,b-132,34,24,TE,ab=7);o.par(C-44,b-202,88,202,cla(P,.25),'',soco=PE);o.fro(C-44,b-202,88,32,CR,TE);o.ban(C,b-238,44,VD);o.rel(C,b-176,17,LT);[o.jl(q,b-148,18,36,CR,arco=1,luz=1) for q in(C-32,C-9,C+14)];o.bal(C-38,b-104,76,13,PR,CR);o.l([(C-24,b-124),(C-24+0,b-124)],0.1,CR)
  for x0,x1 in((30,C-54),(C+54,W-30)):o.fil(x0,x1,3,b-118,20,34,m=CR,arco=1,ven=None,luz=.4);o.fil(x0,x1,3,b-62,20,34,m=CR,luz=.3,flor=1);o.r(x0-8,b-74,x1-x0+16,5,CR,1,1.3)
  o.prt(C-18,b-8,36,64,(70,100,90),1,CR,1,1);o.esa(C,b,82,3,3);[o.r(q-1.2,b-58,2.4,6,FE,.4,.9) or o.e(q,b-62,4.6,5.4,IN,1.2,1.3) for q in(C-30,C+30)];o.gen(C-50,b,NO,1.15);o.gen(C+50,b,VM,1.1);o.gen(C+64,b,OC,.8);arb(o,30,b,1.2,VE,AM);arb(o,W-30,b,1.2,VE,RO);o.e(W-60,b-2,0.1,.1,CR,0,0);palm(o,12,b,120,1.2);palm(o,W-10,b,120,1.2)
@ob('50-hospital-infantil')
def _(o,b,C,W):
  cs=((250,206,110),(130,196,190),(240,160,140));[o.par(18+i*(W-36)/3,b-(150,178,150)[i],(W-36)/3,(150,178,150)[i],cs[i],'',soco=(TQ,VM,AZ)[i]) for i in range(3)];w3=(W-36)/3;[o.p([(18+i*w3-4,b-148),(18+(i+.5)*w3,b-188),(18+(i+1)*w3+4,b-148)],(TQ,0,AZ)[i],3.4,2.2) for i in(0,2)];o.r(C-w3/2-5,b-188,w3+10,12,CR,2.2,2);cruz(o,C,b-206,15);X=C
  for k in range(3):
    for i in range(6):
      if 2<=i<=3 and k==2:continue
      q=42+i*(W-84)/5;y=b-(126 if 1 else 0)+k*42;c=(VM,AZ,VD,LJ,RX,TQ)[(i+k)%6];o.e(q,y,16,16,c,2.4,2);o.e(q,y,12,12,(IN,VZ)[(i*2+k)%3==0],1.2,1.1);(o.it(('urso','robo','gato','cubo')[(i+k)%4],q,y+9,.95) if (i+k)%2 else o.gen(q,y+10,(AM,RS,BR,TQ)[(i+k)%4],.7))
  o.e(C,b-150,14,14,BR,2.4,1.9);o.e(C-4.6,b-153,1.6,2,PR,.2,.2);o.e(C+4.6,b-153,1.6,2,PR,.2,.2);o.l([(C+7*math.cos(a),b-148+6*math.sin(a)) for a in[.3+j*.25 for j in range(11)]],1.8,PR);o.p([(C-36,b-44),(C-28,b-58),(C+28,b-58),(C+36,b-44)],AM,2.4,2);[o.e(C-30+i*12,b-44,6,5,(VM,TQ)[i%2],1.4,1.2,0,180) for i in range(6)];o.prt(C-19,b,38,42,AZ,vid_=1,dup=1,m=BR)
  X=W-18;o.ll([(X,b),(X-2,b-34)],1.4,PR,.4) ;[o.l([(X+0,b-26),(X+d,b-54-abs(d))],.9,PR) or o.e(X+d,b-60-abs(d),6.4,7.6,c,1.8,1.4) for d,c in((-8,VM),(1,AM),(9,VD))];o.gen(X-5,b,RS,1.15);o.gen(X-20,b,BR,1.3);o.gen(16,b,TQ,1.2);o.gen(29,b,VM,.8);o.gen(C+44,b,OC,.0001) if 0 else None
@ob('50-centro-de-convencoes-circular')
def _(o,b,C,W):
  o.e(C,b-8,C-10,12,PE,2.4,2.1);o.r(28,b-92,W-56,84,(226,240,244),3,2.2);n=12
  for i in range(n+1):a=-math.pi/2+math.pi*i/n;q=C+(W/2-30)*math.sin(a);o.ll([(q,b-10),(q,b-92)],2.4,(80,150,146),1.3)
  L=[C+(W/2-30)*math.sin(-math.pi/2+math.pi*i/n) for i in range(n+1)];[o.gen((L[i]+L[i+1])/2,b-10,(VM,AZ,OC,TQ,LL,VD)[i%6],1.15) or o.gen((L[i]+L[i+1])/2,b-52,(OC,LL,VM,VD,AZ,RS)[i%6],1) for i in range(2,10) if i not in(5,6)];o.ll([(30,b-51),(W-30,b-51)],3.4,(80,150,146),1.4)
  o.e(C,b-94,C-12,19,BR,3.6,2.3);o.e(C,b-101,C-34,19,(80,150,146),4,2.3);o.e(C,b-111,C-70,15,BR,3.4,2.2);o.e(C,b-119,C-108,12,(80,150,146),3,2.1);[o.l([(C+(C-36)*math.cos(a),b-101+18*math.sin(a)),(C+(C-72)*math.cos(a),b-112+14*math.sin(a))],1.2,(50,104,102)) for a in[math.pi*i/14 for i in range(15)]];o.r(C-24,b-138,48,14,VZ,2,1.8);o.e(C,b-139,25,6,BR,1.8,1.7);[o.ban(C+d,b-128,30,c) for d,c in((-62,VM),(62,AM))]
  o.r(C-40,b-48,80,10,NO,1.8,1.8);o.l([(C-26,b-43),(C+26,b-43)],2.2,AM);o.prt(C-34,b-6,32,32,(50,90,96),vid_=1,dup=1,m=CR);o.prt(C+4,b-6,32,32,(50,90,96),vid_=1,dup=1,m=CR);arv(o,16,b,1.3);arv(o,W-16,b,1.3);o.gen(C-48,b,NO,1.1);o.gen(C+48,b,VM,1.1)
