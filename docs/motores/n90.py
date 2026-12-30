from kit2 import *
from n05 import flor
from n50 import estr
P0=(236,224,196);P1=(214,196,160);BA=(248,244,232)
def oculo(o,x,y,r,m=CR,cs=(VM,AZ,AM,VD,LJ,RX)):                         # rosácea de vitral
  o.e(x,y,r,r,m,2.4,2);o.e(x,y,r-3,r-3,NO,.8,1);[o.e(x+(r*.58)*math.cos(k*math.pi/4),y+(r*.58)*math.sin(k*math.pi/4),r*.21,r*.21,cs[k%len(cs)],.7,.8) for k in range(8)];o.e(x,y,r*.27,r*.27,AM,.8,.9)
def bals(o,x0,x1,y,c=CR,h=11):                                            # balaustrada
  n=int((x1-x0)//8);[o.r(x0+2+i*(x1-x0-8)/max(1,n-1),y-h,4,h,c,.7,1) for i in range(n)];o.r(x0-2,y-h-3,x1-x0+4,4,c,1,1.4)
def ameia(o,x0,x1,y,c,w=11,h=9):
  n=max(2,int((x1-x0+w*.6)//(w*1.6)));[o.r(x0+i*(x1-x0-w)/(n-1),y-h,w,h+2,c,1.6,1.6) for i in range(n)]
def cruz(o,x,b,h=18,c=LT):o.ll([(x,b),(x,b-h)],2.4,c,1.2);o.ll([(x-h*.3,b-h*.66),(x+h*.3,b-h*.66)],2.4,c,1.2)
def cone(o,x,b,r,h,c=SL):o.p([(x-r,b),(x,b-h),(x+r,b)],c,3.4,2.2);[o.l([(x+r*u,b-1),(x,b-h+3)],1,esc(c,.62)) for u in(-.5,0,.5)];o.r(x-r-1,b-2,2*r+2,4,cla(c,.4),1,1.4)
def est(o,x,b,s=1,c=(200,190,168)):o.gen(x,b,c,s,c,c,c)
def telo(o,x0,x1,y,h,c,sob=10):                                          # telhado oriental com pontas erguidas
  C=(x0+x1)/2;o.p([(x0-sob*2.2,y-9),(x0-sob,y-3),(x0+sob,y-h*.6),(x0+sob*1.8,y-h),(x1-sob*1.8,y-h),(x1-sob,y-h*.6),(x1+sob,y-3),(x1+sob*2.2,y-9),(x1+sob*.9,y+5),(x0-sob*.9,y+5)],c,4,2.3);n=int((x1-x0)//9);[o.l([(x0-sob*.6+i*(x1-x0+sob*1.2)/n,y+3),(x0+sob*1.9+i*(x1-x0-sob*3.8)/n,y-h+2)],1.1,esc(c,.6)) for i in range(1,n)]
@ob('90-prefeitura')
def _(o,b,C,W):
  P=(244,226,180);o.par(24,b-152,W-48,152,P,'bloco',soco=PE);o.cor(24,b-152,W-48,CR,1,9);bals(o,26,W-26,b-160);o.par(C-40,b-262,80,110,P,'bloco');o.cor(C-40,b-262,80,CR,1);o.rel(C,b-234,20,LT);o.fil(C-28,C+28,2,b-204,18,34,m=CR,arco=1,luz=1);o.r(C-32,b-300,64,34,P,2.4,2.1);[o.arco(C-26+k*19,b-296,14,28,NO,1,1.3) for k in range(3)];o.r(C-37,b-306,74,7,CR,1.6,1.7);o.p([(C-36,b-305),(C-20,b-326),(C-8,b-350),(C+8,b-350),(C+20,b-326),(C+36,b-305)],(80,130,120),4,2.3);o.ban(C,b-348,28,VD)
  for x0,x1 in((38,C-60),(C+60,W-38)):o.fil(x0,x1,4,b-134,20,42,m=CR,arco=1,luz=.4);o.fil(x0,x1,4,b-70,20,36,m=CR,luz=.35,flor=0);o.r(x0-10,b-82,x1-x0+20,5,CR,1,1.4)
  o.r(C-50,b-140,100,130,(204,180,132),1.2,1.4);[o.jl(q,b-132,18,36,LT,arco=1,luz=1) for q in(C-34,C-9,C+16)];o.bal(C-44,b-84,88,12,PR,CR);o.prt(C-18,b-10,36,58,(110,64,46),1,LT,1,1);o.cols(C-46,C+46,4,b-10,132,11,CR,1);o.fro(C-56,b-140,112,32,CR,(90,130,120),'sol');o.esa(C,b,136,4,2.8)
  o.gen(C-62,b,NO,1.15);o.gen(C+64,b,VM,1.1);[poste(o,q,b,64) for q in(C-90,C+90)];[arv(o,q,b,1.5) for q in(18,W-18)];[o.ban(q,b-164,34,c) for q,c in((46,AM),(W-46,AZ))]
@ob('90-museu')
def _(o,b,C,W):
  P=(230,216,184);o.par(24,b-122,W-48,112,P,'bloco');o.r(18,b-132,W-36,12,CR,2.4,2.1)
  for s in(0,1):q=34 if s==0 else W-82;o.r(q,b-110,48,82,((60,96,132),(150,66,60))[s],2,1.9);o.it(('vaso','quadro')[s],q+24,b-58,2.6);[o.l([(q+10,b-48+k*7),(q+38-k*8,b-48+k*7)],1.8,CR) for k in(0,1)]
  o.r(C-104,b-118,208,104,(116,88,72),1.4,1.6);X=C;o.r(C-30,b-88,60,74,IN,1.4,1.5);T=[(X-22,b-17),(X-18,b-30),(X-21,b-17)]
  o.p([(X-24,b-14),(X-20,b-32),(X-24,b-38),(X-14,b-44),(X+4,b-46),(X+10,b-60),(X+22,b-64),(X+24,b-58),(X+14,b-54),(X+14,b-42),(X+10,b-32),(X+12,b-14),(X+7,b-14),(X+4,b-30),(X-12,b-30),(X-16,b-14)],BR,2.4,1.6);[o.l([(X-10+k*5,b-44),(X-10+k*5,b-34)],1,C2) for k in range(4)]
  [o.sal(q,b-92,34,58,LT,n=1,c=(c,),mob='') for q,c in((C-78,VM),(C+44,TQ))];[o.it('vaso',q,b-14,1.5) for q in(C-90,C+90)];o.cols(C-98,C+98,8,b-14,104,12,CR,1);o.r(C-112,b-132,224,15,CR,3,2.3);[o.l([(C-70+i*10,b-124.5),(C-64+i*10,b-124.5)],2.6,MD2) for i in range(15)];o.fro(C-112,b-132,224,40,CR,(170,84,68),'gente');[o.e(q,b-180 if q==C else b-142,4,4,LT,1.2,1.4) for q in(C,C-112,C+112)];o.esa(C,b,W-30,4,3.4,CR,8)
  [o.r(q-13,b-22,26,22,PE,2,1.9) or o.p([(q-12,b-22),(q-13,b-34),(q-5,b-38),(q-1,b-48),(q+8,b-50),(q+13,b-42),(q+11,b-22)],LT,2.4,1.7) for q in(24,W-26)];o.gen(C-40,b-7,AZ,1.25);o.gen(C+44,b-3,OC,1.2);o.gen(C+60,b-3,RS,.9)
@ob('90-teatro-municipal')
def _(o,b,C,W):
  P=(240,220,178);R_=(160,48,62);o.par(20,b-150,W-40,150,P,'bloco',soco=PE);o.cor(20,b-150,W-40,CR,1,9)
  for q in(44,W-44):o.par(q-26,b-176,52,176,cla(P,.2),'bloco',soco=PE);o.cor(q-26,b-176,52,CR);o.cup(q,b-184,24,24,(76,140,124),3);[o.jl(q-11,yy,22,h,CR,arco=1,luz=l) for yy,h,l in((b-162,44,1),(b-96,40,0),(b-44,26,1))]
  o.par(C-92,b-200,184,50,P,'');o.cor(C-92,b-200,184,CR,1);[o.e(C-70+i*28,b-176,9,9,LT,1.6,1.6) or o.e(C-70+i*28,b-176,5.4,5.4,NO,.8,.9) for i in range(6)];o.cup(C,b-206,66,46,(76,140,124),7);estr(o,C,b-272,7)
  [est(o,q,b-206,1.15,LT) for q in(C-84,C+84)]
  o.r(C-104,b-144,208,82,(110,50,54),1.4,1.5)
  for i in range(5):q=C-92+i*38.5;o.arco(q,b-138,30,72,LT,1.4,1.5);o.arco(q+3,b-135,24,69,IN,1,1);o.p([(q+3,b-124),(q+3,b-66),(q+8,b-66),(q+10,b-100),(q+15,b-130)],R_,1,1);o.p([(q+27,b-124),(q+27,b-66),(q+22,b-66),(q+20,b-100),(q+15,b-130)],R_,1,1);o.gen(q+15,b-67,(NO,VM,LL,NO,OC)[i],.9)
  bals(o,C-104,C+104,b-62,CR,10);o.cols(C-100,C+100,6,b-62,84,10,CR,1);o.r(C-110,b-62,220,7,CR,1.6,1.8);[o.arco(C-96+i*39,b-52,36,46,CR,1.6,1.6) or o.prt(C-90+i*39,b-6,24,40,R_,1,LT,vid_=1) for i in range(5)];o.esa(C,b,230,2,3,CR,6);o.p([(C-14,b-6),(C+14,b-6),(C+20,b+1),(C-20,b+1)],VM,.4,.7);[o.gen(q,b,c,1.1) for q,c in((C-58,NO),(C-46,RS),(C+60,NO))];[poste(o,q,b,58) for q in(14,W-14)]
@ob('90-biblioteca-publica')
def _(o,b,C,W):
  P=(234,220,188);o.par(18,b-120,W-36,120,P,'bloco',soco=PE);o.cor(18,b-120,W-36,CR,1,9);bals(o,20,W-20,b-128,CR,9);o.par(C-84,b-150,168,150,cla(P,.2),'bloco',soco=PE);o.cor(C-84,b-150,168,CR,1,10);o.r(C-60,b-176,120,18,CR,2.4,2.1);[o.l([(C-46+i*8,b-167),(C-41+i*8,b-167)],2.4,MD2) for i in range(12)];o.p([(C-30,b-190),(C-3,b-184),(C-3,b-173),(C-30,b-179)],BR,2,1.8);o.p([(C+30,b-190),(C+3,b-184),(C+3,b-173),(C+30,b-179)],BR,2,1.8)
  for i in range(3):q=C-72+i*51;o.arco(q-3,b-140,48,86,CR,1.8,1.8);o.arco(q+1,b-136,40,80,IN,1.2,1.3);[o.it('livro',q+9+k*12,b-106+j*18,1) for j in range(3) for k in range(3)];[o.l([(q+1,b-105+j*18),(q+41,b-105+j*18)],1.4,MD) for j in range(2)];o.gen(q+(12,28,20)[i],b-57,(VM,AZ,OC)[i],1)
  for x0 in(30,C+96):
    for k in range(3):q=x0+k*26;o.jl(q,b-108,18,38,CR,arco=1,luz=(k+x0)%2<1);o.sal(q-1,b-50,20,34,CR,n=1,c=((TQ,LL,VD)[k],),mob='')
  o.prt(C-19,b-8,38,44,MD2,1,LT,1,1);o.esa(C,b,120,3,3);[o.r(q-15,b-20,30,20,PE,2.2,1.9) or o.p([(q-14,b-20),(q-15,b-30),(q-6,b-33),(q-2,b-44),(q+6,b-48),(q+13,b-42),(q+12,b-34),(q+15,b-20)],LT,2.6,1.8) or o.e(q+6,b-42,8,7.4,MD,2,1.4) or o.e(q+7,b-41,5,5,LT,1,1) for q in(C-78,C+78)];o.gen(C-44,b,VM,1.2);o.it('livro',C-36,b-13,.8);o.gen(C+42,b,AZ,1.2);[arv(o,q,b,1.3) for q in(12,W-12)]
@ob('90-tribunal')
def _(o,b,C,W):
  P=(214,212,204);o.par(18,b-142,W-36,130,P,'bloco');o.r(10,b-156,W-20,16,CR,3,2.2);o.fro(18,b-156,W-36,48,CR,(72,96,120));X=C;y=b-172;o.ll([(X,y-18),(X,y+8)],3,LT,1.4);o.ll([(X-26,y-13),(X+26,y-13)],2.6,LT,1.3);[o.l([(X+s*26,y-13),(X+s*26+d,y+1)],1.1,LT) for s in(-1,1) for d in(-8,8)];[o.e(X+s*26,y+1,10,5,LT,1.2,1.3,0,180) for s in(-1,1)];o.e(X,y-20,3.6,3.6,LT,1,1.2);[o.p([(X+s*70-8,y-2),(X+s*70+8,y-6),(X+s*70+8,y+7),(X+s*70-8,y+8)],BR,1,1.1) for s in(-1,1)]
  o.r(30,b-134,W-60,118,(96,90,92),1.4,1.6);[o.jl(q,b-122,24,50,LT,luz=i in(1,3,4),sob=0) for i,q in enumerate((52,104,W-128,W-76))];[o.sal(q,b-58,26,38,LT,n=1,c=(NO,),mob='') for q in(51,103,W-129,W-77)];o.r(C-28,b-112,56,18,NO,1.6,1.6);o.l([(C-18,b-103),(C+18,b-103)],2.4,LT);o.prt(C-23,b-16,46,72,MD2,0,LT,0,1);o.cols(40,W-40,8,b-16,124,14,CR,0);o.r(28,b-142,W-56,6,CR,1.4,1.6);o.esa(C,b,W-10,5,3.4,CR,6)
  X=30;o.r(X-13,b-24,26,24,PE,2.2,1.9);est(o,X,b-24,1.8,(150,164,140));o.r(X-6.4,b-68,12.8,3.6,BR,.6,.9);o.ll([(X+7,b-52),(X+16,b-58)],2,(150,164,140),1);o.l([(X+16,b-58),(X+16,b-44)],1.4,LT);X=W-30;o.r(X-13,b-24,26,24,PE,2.2,1.9);est(o,X,b-24,1.8,(150,164,140));o.p([(X+5,b-50),(X+15,b-52),(X+15,b-38),(X+5,b-36)],BR,1,1.1);o.gen(C-40,b-7,NO,1.3);o.gen(C+44,b-3,NO,1.25);o.r(C+50,b-15,11,9,MD,.9,1.1)
@ob('90-estacao-ferroviaria')
def _(o,b,C,W):
  P=(206,116,84);m=C-44;o.par(18,b-128,W-122,128,P,'tij',soco=PE);o.cor(18,b-128,W-122,CR,1,9);R1=96;o.p([(m-R1,b-134)]+[(m-R1*math.cos(math.pi*i/24),b-134-78*math.sin(math.pi*i/24)) for i in range(25)]+[(m+R1,b-134)],P,4,2.4);o.p([(m-R1+12,b-134)]+[(m-(R1-12)*math.cos(math.pi*i/24),b-134-66*math.sin(math.pi*i/24)) for i in range(25)]+[(m+R1-12,b-134)],VZ,2,1.8);[o.l([(m,b-134),(m-(R1-12)*math.cos(a),b-134-66*math.sin(a))],1.8,CR) for a in[math.pi*i/10 for i in range(1,10)]];o.l([(m-(R1-48)*math.cos(math.pi*i/24),b-134-36*math.sin(math.pi*i/24)) for i in range(25)],1.8,CR);o.e(m,b-216,7,7,LT,1.8,1.7)
  X=W-62;o.par(X-32,b-216,64,216,P,'tij',soco=PE);o.cor(X-32,b-216,64,CR,1);o.rel(X,b-186,20,LT);[o.arco(X-24+k*17,b-248,14,30,CR,1.2,1.4) or o.arco(X-22+k*17,b-245,10,27,NO,.8,.9) for k in range(3)];o.r(X-32,b-254,64,7,CR,1.6,1.7);o.p([(X-35,b-252),(X-12,b-274),(X,b-284),(X+12,b-274),(X+35,b-252)],(76,130,120),3.4,2.2);[o.jl(X-10,yy,20,40,CR,arco=1,luz=k%2) for k,yy in enumerate((b-152,b-96))];o.prt(X-14,b,28,40,(60,90,86),1,CR,1)
  for i in range(5):q=30+i*48;o.arco(q-3,b-104,42,104,CR,1.8,1.8);o.arco(q,b-101,36,101,(74,64,70),1.2,1.3)
  o.r(18,b-6,W-122,6,CO,1.2,1.5);y=b-6;o.p([(30,y-10),(30,y-46),(76,y-46),(76,y-34),(118,y-34),(124,y-24),(124,y-10)],(54,96,84),3.4,2.2);o.r(26,y-52,56,8,CR,1.8,1.8);o.r(38,y-41,20,14,IN,1.2,1.3);o.gen(48,y-26,AZ,.75);o.p([(100,y-34),(97,y-52),(115,y-52),(112,y-34)],PR,1.8,1.7);o.e(84,y-36,6,6,LT,1.4,1.5,180,360);[o.e(108+d,y-64-e,r,r*.86,(238,238,240),2,1.5) for d,e,r in((0,0,7),(9,11,9),(22,20,11))];[o.e(q,y-8,8.6,8.6,VM,1.4,1.6) or o.e(q,y-8,3,3,LT,.6,.9) for q in(44,64,86,108)];o.e(125,y-20,4,4.4,AM,1,1.1);o.p([(124,y-10),(136,y-1),(118,y-1)],FE,1.2,1.3)
  o.r(146,y-44,104,34,VM,3,2.1);o.r(142,y-49,112,7,CR,1.6,1.7);[o.r(152+i*19,y-39,15,15,IN,1,1.2) or o.gen(159+i*19,y-24,(VM,OC,TQ,LL,AZ)[i],.6) for i in range(5)];[o.e(q,y-6,6.4,6.4,PR,1.2,1.4) or o.e(q,y-6,2.6,2.6,CO,.5,.7) for q in(162,178,220,236)];o.ll([(136,y-10),(148,y-10)],2.4,PR,.6);[o.gen(q,b,c,1.2) for q,c in((W-108,OC),(W-14,AZ))];o.r(W-103,b-12,11,12,MD,1,1.2)
@ob('90-parlamento')
def _(o,b,C,W):
  P=(238,228,206);V=(84,140,126);o.par(16,b-132,W-32,132,P,'bloco',soco=PE);o.cor(16,b-132,W-32,CR,1,9);bals(o,18,W-18,b-140);[o.par(q-30,b-154,60,154,cla(P,.2),'bloco',soco=PE) or o.cor(q-30,b-154,60,CR,1) or o.cup(q,b-162,26,22,V,3) for q in(50,W-50)];o.par(C-60,b-176,120,176,cla(P,.2),'bloco',soco=PE);o.cor(C-60,b-176,120,CR,1);o.r(C-46,b-216,92,36,P,2.4,2.1);[o.arco(C-37+k*16,b-212,10,28,NO,1,1.2) for k in range(5)];o.cols(C-42,C+42,6,b-182,34,6,CR);o.r(C-52,b-223,104,8,CR,1.8,1.8);o.cup(C,b-224,44,48,V,7);o.ban(C,b-280,24,VD)
  for x0,x1 in((88,C-68),(C+68,W-88)):o.fil(x0,x1,2,b-114,20,40,m=CR,arco=1,luz=.5);o.fil(x0,x1,2,b-54,20,34,m=CR,luz=.4)
  for q in(50,W-50):o.fil(q-22,q+22,2,b-138,16,38,m=CR,arco=1,luz=.6);o.fil(q-22,q+22,2,b-84,16,30,m=CR);o.jl(q-14,b-42,28,28,CR,luz=1)
  o.r(C-54,b-126,108,112,(200,178,140),1.2,1.4);o.prt(C-19,b-14,38,66,(96,60,46),1,LT,1,1);[o.jl(q,b-114,16,30,LT,arco=1,luz=1) for q in(C-30,C-8,C+14)];o.cols(C-50,C+50,6,b-14,112,10,CR,1);o.fro(C-60,b-126,120,30,CR,V,'gente');o.esa(C,b,150,4,3.6);[o.ban(q,b,92,c) for q,c in((C-86,VD),(C+84,AM))];[o.gen(q,b,c,1.15) for q,c in((C-58,NO),(C+58,VM),(14,AZ))];o.car(W-34,b,1,PR)
@ob('90-catedral')
def _(o,b,C,W):
  P=(228,210,176);S_=(86,120,150);o.par(C-116,b-150,232,150,P,'bloco',soco=PE)
  for s in(-1,1):
    X=C+s*92;o.par(X-32,b-246,64,246,cla(P,.12),'bloco',soco=PE);[o.r(X-36,yy,72,7,CR,1.6,1.7) for yy in(b-250,b-176,b-104)];o.ogiva(X-15,b-238,30,56,CR,1.7);o.ogiva(X-12,b-233,24,51,NO,1.3);o.p([(X-7,b-188),(X-5,b-206),(X+5,b-206),(X+7,b-188)],LT,1.8,1.5);o.ogiva(X-10,b-162,20,48,CR,1.5);o.ogiva(X-7,b-157,14,43,IN,1);o.ogiva(X-12,b-88,24,54,CR,1.5);o.ogiva(X-9,b-83,18,49,((90,140,200)),1);[o.r(X-7,b-72+k*12,14,2,CR,.2,.4) for k in range(3)];cone(o,X,b-250,34,84,S_);cruz(o,X,b-332,16);[o.p([(X+d-6,b-250),(X+d,b-272),(X+d+6,b-250)],P,1.4,1.5) for d in(-30,30)]
  o.p([(C-62,b-148),(C,b-214),(C+62,b-148)],P,3.4,2.2);o.agu(C-58,C+58,b-152,62,S_,CR,5);cruz(o,C,b-220,24);oculo(o,C,b-150,30);o.r(C-58,b-112,116,7,CR,1.6,1.7);[o.arco(C-54+i*12.2,b-104+0,9,14,PE,.8,1) for i in range(9)]
  for q,w,h in((C-54,30,60),(C-21,42,80),(C+24,30,60)):o.ogiva(q-3,b-8-h-4,w+6,h+4,CR,1.8);o.ogiva(q+1,b-8-h,w-2,h,(110,62,48),1.5);o.l([(q+w/2,b-6-h+10),(q+w/2,b-9)],1.3);[o.e(q+w/2+s*3,b-8-h*.4,1.4,1.4,LT,.3,.5) for s in(-1,1)]
  o.esa(C,b,176,3,3);[o.gen(q,b,c,1.1) for q,c in((C-40,VM),(C-28,AZ),(C+42,LL))];o.cip(20,b,92,12);o.cip(W-20,b,92,12);[o.e(q,b-280-e,3,2,PR,.2,0) for q,e in()]
@ob('90-palacio')
def _(o,b,C,W):
  P=(246,222,164);S_=(86,108,134);o.par(18,b-138,W-36,138,P,'',soco=PE);o.p([(12,b-136),(28,b-172),(W-28,b-172),(W-12,b-136)],S_,4,2.3);[o.l([(15+k*4,b-146-k*9),(W-15-k*4,b-146-k*9)],1,esc(S_,.65)) for k in range(3)];o.cor(18,b-138,W-36,CR,1,8);[o.r(q-10,b-164,20,24,CR,1.6,1.7) or o.p([(q-13,b-162),(q,b-174),(q+13,b-162)],CR,1.6,1.6) or o.jl(q-5,b-158,10,15,CR,arco=1,luz=1,sob=0) for q in(56,96,136,W-136,W-96,W-56)]
  for q in(30,W-30):o.par(q-20,b-182,40,182,cla(P,.25),'',soco=PE);o.cor(q-20,b-182,40,CR);o.cup(q,b-188,20,26,S_,3);[o.jl(q-9,yy,18,34,CR,arco=1,luz=k%2) for k,yy in enumerate((b-166,b-108,b-52))]
  for x0,x1 in((60,C-64),(C+64,W-60)):o.fil(x0,x1,4,b-122,18,42,m=CR,arco=1,luz=.4);o.bal(x0-6,b-74,x1-x0+12,9,LT,CR);o.fil(x0,x1,4,b-52,18,34,m=CR,luz=.4)
  o.par(C-54,b-160,108,160,cla(P,.25),'bloco',soco=PE);o.r(C-48,b-152,96,60,(214,184,128),1.2,1.3);[o.jl(q,b-146,20,44,LT,arco=1,luz=1) for q in(C-38,C-10,C+18)];o.cols(C-46,C+46,4,b-92,62,9,CR,1);bals(o,C-52,C+52,b-86,CR,8);o.fro(C-56,b-154,112,40,CR,S_,'sol');o.ban(C,b-198,30,AM);o.arco(C-24,b-76,48,72,CR,1.8,1.8);o.prt(C-18,b-6,36,56,(110,64,46),1,LT,1,1);o.esa(C,b,96,2,3);[o.e(q,b-8,9,8,VE,2.4,1.5) or o.e(q,b-20,6,6,VD2,1.8,1.4) or o.e(q,b-29,3.6,3.6,VE,1.2,1.2) for q in(C-76,C+76,C-110,C+110)]
  X=C;[o.gen(q,b,c,1.15) for q,c in((C-40,VM),(C+42,AZ))];[o.p([(q-3.6,b-28),(q-3,b-37),(q+3,b-37),(q+3.6,b-28)],PR,1,1.1) for q in()]
@ob('90-opera')
def _(o,b,C,W):
  P=(236,212,162);V=(84,146,130);R_=(150,46,60);o.par(20,b-150,W-40,150,P,'bloco',soco=PE);o.cor(20,b-150,W-40,LT,1,9);o.par(C-86,b-214,172,60,cla(P,.15),'bloco');o.cor(C-86,b-214,172,LT,1);o.cols(C-76,C+76,8,b-158,50,8,CR,1);[o.arco(C-62+i*21.4,b-204,12,38,NO,1,1.1) for i in range(6)];o.cup(C,b-222,74,54,V,9);[est(o,C+s*96,b-158,1.7,LT) or o.r(C+s*96-9,b-160,18,6,CR,1,1.3) for s in(-1,1)];o.it('violino',C,b-292,1.1) if 0 else estr(o,C,b-298,8)
  for q in(46,W-46):o.par(q-26,b-170,52,170,cla(P,.2),'bloco',soco=PE);o.cor(q-26,b-170,52,LT);o.e(q,b-172,15,13,LT,2.4,1.9,180,360);o.arco(q-13,b-144,26,60,LT,1.6,1.6);o.arco(q-10,b-141,20,57,NO,1,1);est(o,q,b-85,1.5,(226,214,186));o.jl(q-12,b-62,24,40,LT,arco=1,luz=1)
  o.r(C-112,b-140,224,72,(120,60,56),1.4,1.5)
  for i in range(7):q=C-108+i*31.4;o.arco(q,b-134,25,64,LT,1.3,1.4);o.arco(q+2.6,b-131,19.8,61,IN,.8,.9);o.gen(q+12.5,b-71,(NO,VM,LL,NO,OC,TQ,NO)[i],.9);o.l([(q+12.5,b-131),(q+12.5,b-120)],1,PR);o.e(q+12.5,b-117,3.6,3.6,AM,.8,.9)
  bals(o,C-112,C+112,b-68,LT,9);o.r(C-118,b-68,236,7,CR,1.6,1.8);o.cols(C-111,C+111,8,b-78+10,72,8,CR,1);[o.arco(C-106+i*44,b-58,36,50,CR,1.6,1.7) or o.prt(C-100+i*44,b-8,24,42,R_,1,LT,vid_=1) for i in range(5)];o.esa(C,b,250,3,2.8,CR,6);o.p([(C-14,b-8),(C+14,b-8),(C+22,b+1),(C-22,b+1)],VM,.4,.7);[o.gen(q,b,c,1.15) for q,c in((C-66,NO),(C-54,RS),(C+64,NO),(C+76,LL))];[poste(o,q,b,62) for q in(14,W-14)]
@ob('90-pinacoteca')
def _(o,b,C,W):
  P=(190,96,70);o.par(20,b-134,W-40,134,P,'tij',soco=PE);o.cor(20,b-134,W-40,CR,1,9);bals(o,22,W-22,b-142);o.par(C-62,b-184,124,184,P,'tij',soco=PE);o.cor(C-62,b-184,124,CR,1);o.p([(C-68,b-190),(C-40,b-220),(C+40,b-220),(C+68,b-190)],VZ,3,2.2);[o.l([(C-68+i*17,b-191),(C-40+i*10,b-219)],1.6,CR) for i in range(1,8)];o.r(C-42,b-225,84,7,CR,1.6,1.7)
  X=C;y=b-160;o.p([(X+24*math.cos(a)*(1 if not(.2<a<1.1) else .72),y+17*math.sin(a)*(1 if not(.2<a<1.1) else .6)) for a in[i*math.pi/18 for i in range(37)]],OC,3,2);[o.e(X+a,y+e,4,3.6,c,1,1) for a,e,c in((-13,-4,VM),(-3,-10,AZ),(9,-8,VD),(-12,6,AM),(-1,9,RX))];o.ll([(X+10,y+6),(X+32,y-18)],2.6,MD,1.2);o.p([(X+30,y-16),(X+38,y-28),(X+35,y-13)],CR,.8,1)
  for i,q in enumerate((36,82,128-4,W-160+4,W-118,W-72)):
    if 100<q<W-150 and abs(q+18-C)<80:continue
    o.arco(q-4,b-118,44,104,CR,1.8,1.8);o.arco(q,b-114,36,97,IN,1.2,1.2);o.r(q+6,b-88,24,30,LT,1.4,1.4);o.r(q+9,b-85,18,24,(CE,RS,MT,AM,LL,TQ)[i],.8,.9);[lambda:o.p([(q+9,b-61),(q+16,b-74),(q+21,b-67),(q+27,b-61)],VE,.4,.6),lambda:o.e(q+18,b-73,5,6,VM,.8,.9),lambda:o.p([(q+11,b-63),(q+18,b-82),(q+25,b-63)],AZ,.6,.8),lambda:o.e(q+18,b-73,6,6,LJ,.8,.9),lambda:flor(o,q+18,b-73,4,BR),lambda:o.r(q+12,b-80,12,12,VM,.6,.8)][i]();o.gen(q+18,b-18,(VM,AZ,OC,TQ,LL,VD)[i],1.15)
  for q in(C-52,C+22):o.jl(q,b-132+0,30,52,CR,arco=1,luz=1)
  o.jl(C-15,b-136,30,56,CR,arco=1,luz=1);o.r(C-44,b-74,88,8,CR,1.6,1.7);[o.col(C+s*36,b-8,60,9) for s in(-1,1)];o.prt(C-20,b-8,40,50,(90,60,50),1,CR,1,1);o.esa(C,b,104,3,2.8);X=14;[o.ll([(X,b-34),(X+d,b)],2,MD2,1) for d in(-9,0,9)];o.r(X-13,b-34,26,20,BR,1.2,1.4);o.e(X-3,b-24,5,5,VM,.6,.6);o.p([(X-11,b-15),(X,b-22),(X+11,b-15)],VD2,.5,.6);o.gen(X+22,b,OC,1.2);o.gen(W-14,b,AZ,1.2)
@ob('90-basilica')
def _(o,b,C,W):
  P=(240,226,192);S_=(96,150,160);o.par(28,b-140,W-56,140,P,'bloco',soco=PE);o.cor(28,b-140,W-56,CR,1,9);bals(o,30,W-30,b-148);[est(o,46+i*(W-92)/7,b-158,1.05,(226,212,180)) for i in(0,1,2,5,6,7)]
  for q in(48,W-48):o.par(q-22,b-200,44,60,P,'');o.cor(q-22,b-200,44,CR);o.arco(q-10,b-192,20,42,NO,1.4,1.4);o.p([(q-6,b-154),(q-4,b-168),(q+4,b-168),(q+6,b-154)],LT,1.4,1.3);o.cup(q,b-206,22,26,S_,3)
  o.par(C-66,b-186,132,46,P,'bloco');o.cor(C-66,b-186,132,CR,1);o.r(C-54,b-246,108,56,cla(P,.15),2.6,2.2);[o.arco(C-45+i*16,b-240,11,40,(120,170,200),1,1.2) for i in range(6)];o.cols(C-50,C+50,7,b-192,52,7,CR,1);o.r(C-62,b-254,124,9,CR,2,1.9);o.e(C,b-254,58,66,S_,7,2.5,180,360);[o.l([(C+58*u*math.cos(t*math.pi/16),b-254-66*math.sin(t*math.pi/16)) for t in range(9)],1.5,LT) for u in(-.8,-.5,-.18,.18,.5,.8)];[o.e(C+d,b-276,4,5,CR,1,1.1) for d in(-36,-13,13,36)];o.r(C-13,b-342,26,26,CR,2,1.9);[o.arco(C-9+k*7,b-338,4.6,18,NO,.5,.8) for k in range(3)];o.e(C,b-342,13,12,S_,2.4,1.8,180,360);cruz(o,C,b-354,20)
  o.r(C-108,b-126,216,112,(204,182,140),1.2,1.4);[o.arco(q-13,b-60,26,46,CR,1.4,1.5) or o.prt(q-9,b-14,18,34,MD2,1,LT) or o.jl(q-9,b-114,18,30,LT,arco=1,luz=1) for q in(C-76,C-38,C+38,C+76)];o.arco(C-22,b-84,44,70,CR,1.6,1.7);o.prt(C-16,b-14,32,56,(110,62,46),1,LT,0,1);o.jl(C-10,b-116,20,26,LT,arco=1,luz=1);o.cols(C-98,C+98,6,b-14,112,13,CR,1);o.fro(C-108,b-126,216,42,CR,(210,186,140),'gente');[o.jl(q,b-112,22,44,CR,arco=1,luz=k) for k,q in enumerate((38,W-60))];[o.jl(q,b-52,22,34,CR,arco=1,luz=1-k) for k,q in enumerate((38,W-60))];o.esa(C,b,W-40,4,3.6,CR,8);[o.gen(q,b-3,c,1.1) for q,c in((C-56,VM),(C-10,LL),(C+52,AZ),(C+66,OC))]
@ob('90-capitolio')
def _(o,b,C,W):
  P=(246,242,232);o.par(18,b-124,W-36,124,P,'bloco',soco=PE);o.cor(18,b-124,W-36,CR,1,9);bals(o,20,W-20,b-132,CR,9)
  for q in(66,W-66):o.r(q-42,b-114,84,104,(216,210,196),1.2,1.4);[o.jl(q-32+k*25,b-106,14,34,CR,arco=1,luz=k==1) for k in range(3)];[o.jl(q-32+k*25,b-56,14,32,CR,luz=k!=1) for k in range(3)];o.cols(q-38,q+38,4,b-10,104,8,BR);o.fro(q-44,b-116,88,22,BR,(70,100,140))
  o.par(C-70,b-164,140,42,P,'bloco');o.cor(C-70,b-164,140,CR,1);o.r(C-58,b-222,116,54,(214,210,200),2,2);[o.arco(C-49+i*15,b-214,10,42,(110,150,190),1,1.1) for i in range(7)];o.cols(C-54,C+54,8,b-170,52,8,BR);o.r(C-64,b-231,128,10,BR,2.2,2);o.r(C-46,b-254,92,24,P,2,1.9);[o.arco(C-40+i*14,b-251,9,19,(110,150,190),.8,1) for i in range(6)];o.r(C-50,b-260,100,7,BR,1.4,1.6);o.e(C,b-260,46,62,BR,7,2.5,180,360);[o.l([(C+46*u*math.cos(t*math.pi/16),b-260-62*math.sin(t*math.pi/16)) for t in range(9)],1.2,(190,186,176)) for u in(-.8,-.5,-.18,.18,.5,.8)];o.r(C-13,b-342,26,24,BR,1.8,1.8);[o.arco(C-9+k*7,b-339,4.6,17,NO,.5,.8) for k in range(3)];o.e(C,b-342,13,9,BR,1.8,1.7,180,360);est(o,C,b-350,1.1,LT)
  o.r(C-64,b-122,128,108,(206,200,186),1.2,1.4);o.prt(C-18,b-14,36,62,(90,60,48),0,LT,0,1);[o.jl(q,b-112,14,30,LT,luz=1,sob=0) for q in(C-46,C-7,C+32)];[o.jl(q,b-64,14,34,LT,luz=1,sob=0) for q in(C-46,C+32)];o.cols(C-58,C+58,6,b-14,110,11,BR,1);o.fro(C-68,b-124,136,34,BR,(70,100,140),'gente')
  [o.r(C-90+i*9,b-3.4*(i+1)-0,180-i*18,4,CR,.8,1.2) for i in range(4)];o.esa(C,b,176,4,3.6,CR,9);[o.ban(q,b,86,c) for q,c in((C-104,VM),(C+100,AZ))];[o.gen(q,b,c,1.1) for q,c in((C-80,NO),(C+82,VM))];[arv(o,q,b,1.2) for q in(12,W-12)]
@ob('90-museu-de-arte')
def _(o,b,C,W):
  P=(250,246,238);o.p([(16,b),(16,b-120),(120,b-196),(196,b-128),(296,b-234),(W-50,b-166),(W-50,b)],P,5,2.5);o.p([(36,b-116),(120,b-176),(192,b-112),(192,b-96),(36,b-96)],VZ,2,1.8);o.p([(206,b-120),(294,b-212),(W-64,b-158),(W-64,b-96),(206,b-96)],VZ,2,1.8);[o.l([(q,b-97),(q,y)],1.6,CR) for q,y in((68,b-138),(100,b-160),(132,b-164),(164,b-136),(234,b-148),(264,b-180),(294,b-210),(W-84,b-172))];[o.l([(q0,y),(q1,y)],1.3,CR) for q0,q1,y in((48,186,b-122),(214,W-66,b-128),(246,W-66,b-160))]
  o.ll([(292,b-206),(276,b-98)],1.4,PR,.2);X=270;o.e(X-10,b-138,8,3.4,VM,1,1.2);o.e(X+14,b-128,8,3.4,AM,1,1.2);o.e(X-14,b-118,6,3,AZ,1,1.2);o.l([(X-10,b-142),(X+14,b-132)],1.2,PR);o.l([(X+2,b-166),(X+2,b-137)],1.2,PR)
  o.r(24,b-88,W-86,78,(232,224,206),1.4,1.6)
  for i,(q,w,h) in enumerate(((36,42,50),(90,34,40),(196,50,44),(258,36,52))):o.r(q,b-82,w,h,LT,1.8,1.7);o.r(q+3.4,b-78.6,w-7,h-7,(CE,(250,220,160),(60,60,80),RS)[i],.8,1);[lambda:(o.p([(q+4,b-82+h-4),(q+14,b-62),(q+24,b-50),(q+w-4,b-82+h-4)],VE,.6,.7),o.e(q+30,b-68,5,5,AM,.8,.7)),lambda:(o.e(q+w/2,b-66,8,9,PL,1.4,1.1),o.p([(q+6,b-46),(q+17,b-56),(q+28,b-46)],VM,.8,.8),o.e(q+w/2,b-75,8,4,(80,50,40),1,.8)),lambda:[o.e(q+12+k*13,b-64+(k%2)*6,6-k,6-k,(AM,BR,AM)[k],1,.7) for k in range(3)],lambda:[o.r(q+7+k%2*11,b-74+k//2*13,10,12,(AZ,AM,VM,BR,VD,AZ)[k],.4,.9) for k in range(6)]][i]()
  o.prt(142,b,42,64,(60,60,72),vid_=1,dup=1,m=CR);[o.gen(q,b-10,c,1.35) for q,c in((66,VM),(112,TQ),(222,OC),(284,LL))];X=W-26;o.r(X-20,b-10,40,10,PE,1.8,1.7);o.p([(X-14,b-10),(X-18,b-40),(X-4,b-58),(X-12,b-82),(X+4,b-98),(X+16,b-82),(X+4,b-64),(X+18,b-38),(X+12,b-10),(X+2,b-10),(X+4,b-34),(X-6,b-40),(X-6,b-10)],LJ,4,2.1);o.e(X+3,b-83,5,5,AZ,.8,1.2);o.gen(X-34,b,AZ,1.25);arb(o,10,b,1.2)
@ob('90-palacio-da-justica')
def _(o,b,C,W):
  P=(230,222,204);o.par(18,b-150,W-36,136,P,'bloco');o.r(12,b-164,W-24,16,CR,3,2.2);[o.r(24+i*(W-60)/18,b-160,8,8,LT,1,1.1) for i in range(19)];o.par(C-104,b-214,208,50,P,'bloco');o.cor(C-104,b-214,208,CR,1);o.fil(C-90,C+90,6,b-204,18,30,m=CR,luz=.4);o.fro(C-74,b-222,148,34,CR,(76,100,124));o.e(C,b-234,8,8,LT,1.6,1.5)
  o.r(28,b-140,W-56,122,(104,92,86),1.4,1.6);[o.jl(38+i*(W-76-22)/8,b-128,22,46,LT,luz=i%3==0,sob=0) for i in range(9) if i!=4];[o.sal(38+i*(W-76-22)/8,b-66,22,44,LT,n=1,c=((NO,VM,AZ)[i%3],),mob='') for i in(0,1,2,6,7,8)];o.prt(C-23,b-18,46,72,MD2,0,LT,0,1);o.r(C-26,b-118,52,16,NO,1.4,1.5);o.l([(C-16,b-110),(C+16,b-110)],2.2,LT);o.cols(34,W-34,10,b-18,130,13,CR,1);o.esa(C,b,W-12,5,3.8,CR,7)
  X=C-88;o.r(X-20,b-22,40,22,PE,2.4,2);est(o,X,b-22,2.1,(160,172,150));o.r(X-7.4,b-72.6,14.8,4,BR,.6,1);o.ll([(X+8,b-54),(X+24,b-64)],2.4,(160,172,150),1.1);o.ll([(X+16,b-64),(X+34,b-64)],1.8,LT,.9);[o.l([(X+q,b-64),(X+q,b-54)],1,LT) or o.e(X+q,b-54,5,3,LT,.8,1,0,180) for q in(17,33)];X=C+88;o.r(X-20,b-22,40,22,PE,2.4,2);est(o,X,b-22,2.1,(160,172,150));o.p([(X+6,b-56),(X+20,b-58),(X+20,b-38),(X+6,b-36)],BR,1.2,1.3);[o.gen(q,b-yy,NO,1.3) for q,yy in((C-34,8),(C+40,4))];o.r(C+46,b-18,12,10,MD,1,1.2);[o.ban(q,b-222,30,c) for q,c in((C-96,VD),(C+94,AM))]
@ob('90-academia-nacional')
def _(o,b,C,W):
  P=(236,222,190);V=(80,130,120);o.par(30,b-120,W-60,120,P,'bloco',soco=PE);o.cor(30,b-120,W-60,CR,1,9)
  for q in(48,W-48):o.par(q-30,b-168,60,168,cla(P,.2),'bloco',soco=PE);o.cor(q-30,b-168,60,CR,1);o.r(q-21,b-198,42,26,P,2,1.9);[o.arco(q-15+k*11,b-195,8,22,NO,.8,1) for k in range(3)];o.r(q-25,b-204,50,7,CR,1.4,1.6);o.cup(q,b-205,21,22,V,3);o.jl(q-12,b-154,24,44,CR,arco=1,luz=1);o.jl(q-12,b-88,24,36,CR,luz=0);o.arco(q-14,b-42,28,42,CR,1.4,1.5);est(o,q,b-2,1.3,LT)
  o.r(C-100,b-116,200,102,(206,184,142),1.2,1.4);[o.sal(q,b-100,34,52,LT,n=1,c=(c,),mob='') or o.it('livro',q+24,b-49,.9) for q,c in((C-80,VM),(C-40,NO),(C+6,TQ),(C+46,OC))];[o.jl(q,b-42,24,26,CR,luz=i%2,sob=0) for i,q in enumerate((C-75,C-52+16,C+12,C+51))] if 0 else None;o.prt(C-17,b-14,34,30+0,MD2,vid_=1,dup=1,m=LT) if 0 else None;o.prt(C-18,b-14,36,40,(110,64,46),0,LT,0,1);o.cols(C-94,C+94,7,b-14,102,12,CR,1);o.r(C-108,b-130,216,14,CR,2.8,2.2);[o.l([(C-66+i*9,b-123),(C-61+i*9,b-123)],2.4,MD2) for i in range(15)];o.fro(C-108,b-130,216,40,CR,V,lambda x,y:(o.p([(x-24,y-4),(x-2,y),(x-2,y+13),(x-24,y+8)],BR,1.4,1.5),o.p([(x+24,y-4),(x+2,y),(x+2,y+13),(x+24,y+8)],BR,1.4,1.5),[o.e(x+s*(34+k*7),y+7-k*2,4,2.6,LT,.7,.9) for s in(-1,1) for k in range(3)]))
  o.esa(C,b,W-150,4,3.6,CR,8);[o.gen(q,b-3,c,1.25) for q,c in((C-46,NO),(C+44,NO))];[o.p([(q-7,b-36),(q,b-41),(q+7,b-36),(q,b-32)],PR,.7,1) for q in(C-46,C+44)];[arv(o,q,b,1.4) for q in(14,W-14)]
@ob('90-arco-monumental')
def _(o,b,C,W):
  P=(234,220,186);o.r(C-124,b-14,248,14,PE,2.4,2);y=b-14;o.par(C-112,y-268,224,268,P,'bloco');o.arco(C-50,y-178,100,178,CR,3,2.3);im=(C-42,y-170,84,170);o.arco(C-42,y-170,84,170,(150,200,222),1.4,1.5);o.e(C+16,y-120,10,10,AM,1.4,1.1);o.p([(C-42,y),(C-42,y-30),(C-22,y-46),(C-4,y-32),(C+16,y-52),(C+42,y-28),(C+42,y)],VD2,1,1.1);o.p([(C-9,y-34),(C+5,y-34),(C+26,y),(C-26,y)],BC,.8,1);[arv(o,C+s*32,y-2,.9) for s in(-1,1)];[o.gen(C+d,y-e,c,s) for d,e,c,s in((-8,10,VM,.9),(10,4,AZ,1.05))]
  [o.p([(C+s*48,y-150),(C+s*16,y-186),(C+s*22,y-196),(C+s*54,y-160)],LT,1.4,1.4) for s in()]
  for s in(-1,1):
    X=C+s*82;o.r(X-24,y-34,48,34,cla(P,.3),2.4,2);o.r(X-19,y-29,38,22,(200,180,140),1.2,1.2);[o.gen(X+d,y-8,LT,.72,LT,LT,LT) for d in(-11,0,11)];o.r(X-16,y-126,32,80,(200,180,140),1.6,1.6);[o.gen(X+d,y-48-k*36,(236,222,190),1.05,(236,222,190),(236,222,190),(236,222,190)) for d in(-7,7) for k in(0,1)];[o.col(X+t*22,y-34,140,9,CR,1) for t in(-1,1)];o.e(X,y-152,15,15,CR,2,1.8);o.e(X,y-152,10.4,10.4,LT,1.6,1.3);o.r(X-28,y-182,56,8,CR,1.8,1.8)
  o.r(C-118,y-192,236,10,CR,2.2,2);[o.r(C-108+i*13,y-206,8,12,LT,1,1.1) for i in range(17)];o.r(C-122,y-218,244,11,CR,2.6,2.1);o.r(C-70,y-256,140,32,(200,180,140),1.8,1.7);[o.l([(C-52,y-248+k*8),(C+52-k*14,y-248+k*8)],2.6,MD2) for k in range(3)];[est(o,C+s*92,y-222,1.35,LT) for s in(-1,1)];o.r(C-116,y-276,232,9,CR,2.2,2)
  X=C;Y=y-276;[o.p([(X-22+k*12,Y),(X-24+k*12,Y-12),(X-14+k*12,Y-15),(X-8+k*12,Y-24),(X-3+k*12,Y-21),(X-7+k*12,Y-12),(X-10+k*12,Y)],(110,150,130),1.8,1.5) for k in range(3)];o.p([(X-38,Y),(X-38,Y-11),(X-24,Y-9),(X-24,Y)],(110,150,130),1.6,1.5);est(o,X-32,Y-9,1.05,(110,150,130));o.ban(X-30,Y-26,20,AM);[o.ll([(C+s*122,b),(C+s*122,b-70)],3,FE,1.3) or o.e(C+s*122,b-74,6,7,IN,1.6,1.5) for s in(-1,1)];o.gen(24,b,OC,1.15);o.gen(W-24,b,LL,1.15);o.car(W-52,b,.01) if 0 else None
@ob('90-grande-mercado')
def _(o,b,C,W):
  F_=(70,124,112);o.par(20,b-116,W-40,116,(212,116,88),'tij',soco=PE);o.p([(8,b-114)]+[(C-(C-8)*math.cos(math.pi*i/28),b-116-112*math.sin(math.pi*i/28)) for i in range(29)]+[(W-8,b-114)],F_,5,2.5);o.p([(26,b-116)]+[(C-(C-26)*math.cos(math.pi*i/28),b-118-95*math.sin(math.pi*i/28)) for i in range(29)]+[(W-26,b-116)],VZ,2.4,2);[o.l([(C+(C-26)*u,b-117),(C+(C-26)*u*.86,b-118-95*math.sqrt(max(0,1-(u*.86)**2)))],2,CR) for u in[-.9+.2*i for i in range(10)]];[o.l([(C-(C-26)*math.cos(math.pi*i/28)*r,b-118-95*r*math.sin(math.pi*i/28)) for i in range(29)],1.7,CR) for r in(.45,.74)];o.r(C-40,b-248,80,26,CR,2.4,2.1);[o.r(C-34+i*12,b-244,8,18,NO,.8,1) for i in range(6)];o.p([(C-50,b-246),(C-26,b-262),(C+26,b-262),(C+50,b-246)],F_,2.6,2.1);o.ban(C,b-260,28,VM);o.rel(C,b-136,18,LT);o.r(14,b-124,W-28,12,CR,2.6,2.1);[o.r(22+i*13,b-112,7,5,CR,.6,.9) for i in range(int((W-50)//13))]
  n=7
  for i in range(n):
    X=30+i*(W-60-46)/(n-1);o.arco(X-4,b-94,54,94,CR,2,1.9);o.arco(X,b-90,46,90,(92,64,52),1.4,1.3)
    if i==3:[o.gen(X+d,b,c,s) for d,c,s in((10,VM,1.35),(24,AM,1),(37,AZ,1.35))]
    else:j=i-(i>3);o.l([(X+23,b-88),(X+23,b-74)],1,PR);o.p([(X+16,b-66),(X+20,b-74),(X+26,b-74),(X+30,b-66)],AM,1,1);o.tol(X+1,b-56,44,11,(VM,VD,AM,TQ,LJ,RX)[j]);o.gen(X+23,b-16,(OC,BR,VD,AZ,VM,TQ)[j],1.05);o.r(X+1,b-19,44,19,MD,1.6,1.6);[o.e(X+7+k*8,b-20,4.4,4.2,((VM,LJ),(VD2,VD),(AM,LJ),(CE,CO),((190,70,60),RS),((120,70,130),VM))[j][k%2],1.1,1) for k in range(5)];[o.e(X+11+k*8,b-25.6,4.2,4,((VM,LJ),(VD2,VD),(AM,LJ),(CE,CO),((190,70,60),RS),((120,70,130),VM))[j][(k+1)%2],1.1,1) for k in range(4)]
  o.gen(12,b,LL,1.2);o.gen(W-12,b,OC,1.2)
@ob('90-estacao-central')
def _(o,b,C,W):
  P=(236,218,178);V=(76,120,130);o.par(20,b-150,W-40,150,P,'bloco',soco=PE);o.cor(20,b-150,W-40,CR,1,9)
  for q in(46,W-46):o.par(q-28,b-222,56,222,cla(P,.2),'bloco',soco=PE);o.cor(q-28,b-222,56,CR,1);o.rel(q,b-196,17,LT);[o.arco(q-20+k*14,b-252,11,26,NO,1,1.2) for k in range(3)];o.r(q-28,b-258,56,7,CR,1.6,1.7);o.r(q-28,b-254,5,28,CR,.8,1.2);o.r(q+23,b-254,5,28,CR,.8,1.2);o.cup(q,b-259,26,28,V,4);o.jl(q-12,b-164,24,46,CR,arco=1,luz=1);o.jl(q-12,b-98,24,36,CR);o.prt(q-12,b,24,42,V,1,CR,1)
  R1=112;o.p([(C-R1,b-12)]+[(C-R1*math.cos(math.pi*i/24),b-118-88*math.sin(math.pi*i/24)) for i in range(25)]+[(C+R1,b-12)],cla(P,.25),4,2.4);R2=98;o.p([(C-R2,b-12)]+[(C-R2*math.cos(math.pi*i/24),b-118-74*math.sin(math.pi*i/24)) for i in range(25)]+[(C+R2,b-12)],VZ,2.4,2);[o.l([(C,b-118),(C-R2*math.cos(a),b-118-74*math.sin(a))],2,CR) for a in[math.pi*i/12 for i in range(1,12)]];[o.l([(C-R2*r*math.cos(math.pi*i/24),b-118-74*r*math.sin(math.pi*i/24)) for i in range(25)],1.8,CR) for r in(.42,.72)];o.ll([(C-R2,b-118),(C+R2,b-118)],3.4,CR,1.4);[o.l([(C-R2+i*R2/4,b-117),(C-R2+i*R2/4,b-12)],1.8,CR) for i in range(1,8)];o.rel(C,b-214,22,LT);[est(o,C+s*38,b-200+4,1.3,LT) for s in(-1,1)]
  y=b-12;o.r(C-R2+2,y-2,R2*2-4,4,CO,.8,1)
  for X,c in((C-52,VM),(C+4,(60,110,150))):
    o.p([(X-2,y-6),(X-2,y-52),(X+6,y-64),(X+42,y-64),(X+50,y-52),(X+50,y-6)],c,3.4,2.2);o.r(X+5,y-56,38,20,VZ,1.6,1.6);o.gen(X+16,y-37,AZ,.75);o.r(X-2,y-28,52,5,CR,.8,1);[o.e(X+d,y-16,4.4,4.4,AM,1.2,1.2) for d in(8,40)];o.r(X+17,y-20,14,8,PR,1,1.1);o.r(X+2,y-6,44,5,FE,1,1.3)
  [o.gen(q,b,c,1.3) for q,c in((C-86,OC),(C-70,LL),(C+72,VM),(C+88,TQ))];o.r(C-64,b-13,12,13,MD,1,1.2);o.r(C+94,b-14,10,14,AZ,1,1.2);o.r(20,b-4,W-40,4,CO,.6,1.1)
@ob('90-palacio-legislativo')
def _(o,b,C,W):                                       # Supremo Tribunal Federal: caixa de vidro solta sob a laje, pilares em curva nas laterais, a Justiça na frente
  M=(246,244,238);T=b-168;P=b-20                      # T: laje de cobertura; P: piso elevado
  for x in(C-150,C+150):arv(o,x,P+2,1.7);arv(o,x+(26 if x<C else -26),P+2,1.35)
  x0,w=C-112,224;o.r(x0,T+10,w,P-T-10,(64,74,90),2,2.1)
  for i in range(4):
    q=x0+7+i*(w-6)/4;g=(w-6)/4-8
    for k in range(3):
      for j in range(3):o.r(q+j*g/3+.8,T+15+k*43,g/3-1.6,39,IN if (i*5+k*3+j)%7==2 else ((120,164,188),(98,140,166),(146,190,208))[(i+j+k)%3],.8,.9)
      if k<2:o.r(q,T+53+k*43,g,4,M,.6,1)
  [o.r(x0+i*(w-6)/4-1,T+8,8,P-T-8,(74,80,92),1.6,1.7) for i in range(5)];o.prt(C-17,P,34,40,(88,104,120),vid_=1,dup=1,m=M)
  def pil(x,s,e):                                     # fino em cima, abre em curva no piso, para dentro
    h=P-T-6;o.p([(x-s*3,T+6),(x-s*4,P+3),(x+s*46*e,P+3)]+[(x+s*(4+42*e*(1-math.sin(u*math.pi/20))),P+1-(1-math.cos(u*math.pi/20))*h*.62) for u in range(0,11)]+[(x+s*5,T+6)],M,2.4,2)
  for d,e in((62,.62),(34,.8),(9,1)):
    for s in(-1,1):pil(C-s*(W/2-d),s,e)
  o.r(3,T-6,W-6,14,M,3,2.3);o.r(8,T+7,W-16,3.4,(206,204,196),.8,1.2)
  o.r(4,P,W-8,9,M,2,2);o.r(16,P+8,W-32,b-P-8,(176,172,162),1.4,1.6);o.p([(C-64,b),(C-34,P+1),(C+34,P+1),(C+64,b)],(232,228,216),2,1.9);[o.l([(C-59+k*6,b-4-k*4),(C+59-k*6,b-4-k*4)],1,(180,174,160)) for k in range(4)]
  X=W-104;G=(214,206,190);o.r(X-17,b-13,34,13,(188,182,168),1.6,1.8);o.p([(X-12,b-13),(X-10,b-31),(X-9,b-49),(X+9,b-49),(X+10,b-31),(X+12,b-13)],G,2.6,1.9);o.p([(X-13,b-26),(X-8,b-35),(X+8,b-35),(X+13,b-26),(X+10,b-20),(X-10,b-20)],G,2,1.6);o.r(X-20,b-31,40,3.4,(196,200,204),.8,1.3);o.r(X-3.4,b-55,6.8,7,G,.8,1.2);o.e(X,b-60,6.6,7.4,G,2,1.7);o.r(X-7,b-63,14,4,M,.8,1.2);[o.l([(X+d,b-19),(X+d*1.1,b-14)],1,(150,142,126)) for d in(-6,-2,2,6)]
  for x,c in((58,NO),(92,VM),(C+4,AZ)):o.gen(x,b,c,1.15)
@ob('90-centro-civico')
def _(o,b,C,W):                                       # Palácio do Planalto: laje fina, velas de mármore uma atrás da outra, rampa e canteiro florido
  M=(246,244,238);T=b-158;P=b-46;n=8;xs=[46+i*(W-62)/(n-1) for i in range(n)]
  o.r(40,T+8,W-74,P-T-8,(70,84,98),1.6,2)
  c=26
  for i in range(c):
    for k in range(3):o.r(44+i*(W-82)/c,T+13+k*33,(W-82)/c-2.4,29,IN if (i*7+k*5)%11==3 else ((132,176,198),(104,148,174),(156,198,214))[(i+k)%3],.7,.8)
  o.r(52,P+4,W-100,b-P-4,(52,60,72),1,1.6);[o.r(66+i*(W-140)/11,P+6,(W-140)/11-6,b-P-6,(92,128,150),.8,1) for i in range(12)]
  o.r(10,P-3,W-16,8,M,2,2)
  for x in xs[::-1]:                                  # a vela: aresta reta no ar e curva que se abre até a laje do meio, depois volta ao chão
    a=[(x-6-36*(1-math.sin(u*math.pi/20)),P-(1-math.cos(u*math.pi/20))*(P-T)*.8) for u in range(0,11)];d=[(x-6-36*(1-math.sin(u*math.pi/20)),P+4+(1-math.cos(u*math.pi/20))*(b-P-4)*.96) for u in range(10,-1,-1)]
    o.p([(x+4,T+6),(x+7,P),(x+4,b),(x-5,b)]+d+a+[(x-4,T+6)],M,2.4,2)
  o.r(3,T-5,W-6,12,M,3,2.3);o.r(8,T+6,W-16,3,(206,204,196),.8,1.2)
  X=C+30;o.p([(X-30,P+1),(X+20,P+1),(X+64,b),(X-6,b)],(236,232,222),2.4,2);[o.l([(X-26+k*5.6,P+7+k*9),(X+25+k*9,P+7+k*9)],1,(184,178,164)) for k in range(1,5)]
  for q in(X-36,X+28):o.gen(q,P-3,BR,.86,cab=(210,60,56))
  F=22;o.r(F-1.8,b-206,3.6,206,FE,1.2,1.5);o.e(F,b-207,3,3,LT,.8,1.1);o.p([(F+2,b-202),(F+42,b-199),(F+42,b-174),(F+2,b-177)],VD,1.8,1.8);o.p([(F+7,b-188),(F+22,b-197),(F+37,b-187),(F+22,b-178)],AM,1,1.1);o.e(F+22,b-187.6,5,5,AZ,.8,1)
  r=random.Random(3)
  for x0,x1 in((10,132),(W-120,W-8)):
    o.r(x0,b-7,x1-x0,7,VE,1.8,1.6)
    for i in range(int((x1-x0)//8)):q=x0+5+i*8;o.l([(q,b-5),(q,b-12-i%3*2)],1.4,VD2);o.e(q,b-13-i%3*2,3.6,3.4,(LJ,AM,(232,92,60),LJ)[r.randrange(4)],.9,1);o.e(q,b-13-i%3*2,1.1,1.1,LT,.2,.3)
  for x,c_ in((158,VM),(W-140,NO)):o.gen(x,b,c_,1.1)
@ob('90-museu-historico')
def _(o,b,C,W):
  P=(248,232,196);o.par(20,b-146,W-40,146,P,'',soco=PE);o.tel(20,W-20,b-146,46,34,TE,ab=8);[o.r(q,b-146,10,146,CR,1.6,1.6) for q in(18,W-28)];o.par(C-46,b-244,92,244,cla(P,.25),'',soco=PE);[o.r(q,b-244,8,244,CR,1.4,1.5) for q in(C-47,C+39)];o.cor(C-46,b-244,92,CR,1);o.rel(C,b-214,21,LT);o.r(C-34,b-280,68,32,cla(P,.25),2.2,2);[o.arco(C-27+k*19,b-276,15,28,NO,1,1.3) for k in range(3)];o.p([(C-12+4,b-250),(C-5,b-262),(C+5,b-262),(C+8,b-250)],LT,1.6,1.4);o.p([(C-42,b-278),(C-24,b-296),(C-10,b-306),(C+10,b-306),(C+24,b-296),(C+42,b-278)],TE,3.4,2.2);o.e(C,b-309,5,5,LT,1.4,1.4)
  for x0,x1 in((38,C-60),(C+60,W-38)):o.fil(x0,x1,4,b-130,20,42,m=CR,arco=1,ven=None,luz=.4);[o.bal(x0-5+k*((x1-x0-20)/3),b-84,30,9,PR,CR) for k in range(4)];o.fil(x0,x1,4,b-58,20,38,m=CR,luz=.35)
  o.sal(C-30,b-176,60,44,CR,n=2,c=(OC,VM),mob='');o.it('vaso',C,b-133,1.5);o.sig(C-34,b-122,68,CR,MD2,16);o.arco(C-24,b-94,48,86,CR,1.8,1.8);o.prt(C-18,b-8,36,72,(90,130,110),1,LT,1,1);o.esa(C,b,84,3,2.8)
  X=54;o.ll([(X-14,b-9),(X+26,b-24)],8,(70,86,80),2.4);o.e(X-13,b-9.6,6,6,(70,86,80),1.6,1.5);[o.e(X,b-10,10,10,MD,2,1.8)];[o.l([(X,b-10),(X+8.6*math.cos(a),b-10+8.6*math.sin(a))],1.4,LT) for a in[k*math.pi/4 for k in range(8)]];[o.e(X-34+d,b-5-e,4.6,4.6,PR,1.2,1.1) for d,e in((0,0),(9,0),(4.5,8))];o.gen(C-62,b,AZ,1.3);o.gen(C+60,b,OC,1.3);o.gen(C+76,b,VM,.95);palm(o,W-52,b,120,1.4);arb(o,W-24,b,1.3,VE,RO)
@ob('90-arquivo-nacional')
def _(o,b,C,W):
  P=(206,196,174);o.par(16,b-164,W-32,152,P,'bloco');o.r(10,b-176,W-20,14,CR,2.8,2.2);bals(o,14,W-14,b-175,CR,8)
  for q in(28,74,W-114,W-68):
    o.r(q-4,b-150,46,112,CR,1.8,1.8);o.r(q,b-146,38,104,IN,1,1.2);[o.r(q+2+j*7.2,b-138+k*20-(j%2)*2,6,14+(j%2)*2,((150,60,56),(60,90,120),OC,VE,(120,80,140))[(j+k*2)%5],.6,.8) or o.l([(q+3.4+j*7.2,b-134+k*20),(q+6.6+j*7.2,b-134+k*20)],1,LT) for j in range(5) for k in range(5)];[o.l([(q,b-123+k*20),(q+38,b-123+k*20)],1.8,MD) for k in range(5)]
  o.r(C-74,b-168,148,154,(120,106,92),1.4,1.6);o.prt(C-28,b-14,56,98,(96,78,60),0,LT,0,1);[o.e(C-20+i*8 if i<3 else C+4+(i-3)*8,b-96+k*22,1.8,1.8,LT,.4,.6) for i in range(6) for k in range(4)];o.e(C,b-52,8,8,LT,1.6,1.5);[o.sal(q,b-150,22,40,LT,n=1,c=(c,),mob='') for q,c in((C-62,VM),(C+40,TQ))];o.cols(C-68,C+68,4,b-14,146,16,CR,1);o.r(C-84,b-176,168,16,CR,3,2.2);[o.l([(C-60+i*9,b-168),(C-55+i*9,b-168)],2.6,MD2) for i in range(14)];o.fro(C-84,b-178,168,38,CR,(76,100,124),lambda x,y:(o.p([(x-15,y+10),(x-15,y-5),(x+9,y-5),(x+15,y+1),(x+15,y+10)],BR,1.4,1.5),[o.l([(x-10,y+k*4-1),(x+8,y+k*4-1)],1.2,MD2) for k in range(3)]))
  o.esa(C,b,W-20,4,3.4,CR,8);[o.gen(q,b-e,c,1.35) for q,e,c in((C-42,6,AZ),(C+44,3,OC))];o.cxs(C+56,b-3,((0,0),(0,11)),(206,170,120),11);[o.cip(q,b,72,10) for q in(10,W-10)]
@ob('90-templo',(206,200,186))
def _(o,b,C,W):
  V=(180,54,48);T=(70,96,104);o.esa(C,b,W-70,4,7,CO,12);y=b-28
  for w,h,Y in((210,74,y),(150,58,y-112),(96,46,y-198)):
    x=C-w/2;o.r(x,Y-h,w,h,BA,1.4,1.7);n=int(w//30);[o.r(x+i*(w-9)/n,Y-h,9,h,V,2,1.8) for i in range(n+1)]
    for i in range(n):
      q=x+9+i*(w-9)/n;ww=(w-9)/n-9
      if w>200 and abs(q+ww/2-C)<16:continue
      o.r(q+2,Y-h+10,ww-4,h-24,V,1,1.2);o.r(q+4,Y-h+12,ww-8,h-28,IN,.6,.8);[o.l([(q+4,Y-h+12+k*8),(q+ww-4,Y-h+12+k*8)],1,V) for k in range(1,int((h-28)//8)+1)];o.l([(q+ww/2,Y-h+12),(q+ww/2,Y-17)],1,V)
    o.r(x-4,Y-9,w+8,3.4,V,.8,1.2);[o.r(x-6+i*12,Y-h-2,8,5,(60,130,110),.8,1) for i in range(int((w+12)//12)+1)];telo(o,x-8,x+w+8,Y-h-4,34,T,12);o.r(C-w/2+16,Y-h-44,w-32,8,LT,1.8,1.8)
  o.prt(C-17,y,34,56,(110,46,42),0,LT,0,1);o.r(C-26,y-72,52,13,NO,1.4,1.6);o.l([(C-15,y-65.5),(C+15,y-65.5)],2.4,LT);o.p([(C-6,y-290),(C-3,y-304),(C-5,y-312),(C,y-326),(C+5,y-312),(C+3,y-304),(C+6,y-290)],LT,2,1.7);[o.l([(q,y-72),(q,y-62)],1.2,PR) or o.e(q,y-52,8,8,VM,2.2,1.7) or o.r(q-4,y-61,8,3,LT,.6,.9) or o.l([(q,y-43),(q,y-36)],1.6,AM) for q in(C-112,C+112)]
  o.r(C-10,b-34,20,12,LT,2,1.7);[o.l([(C+d,b-34),(C+d*1.4,b-46)],1.4,MD) for d in(-4,0,4)];[o.e(C+3+d,b-50-e,3+e*.1,2.4+e*.08,(236,236,236,),1,.6) for d,e in((0,0),(5,7),(2,15))]
  for s in(-1,1):X=C+s*(W/2-24);o.r(X-13,b-14,26,14,PE,1.8,1.7);o.p([(X-10,b-14),(X-11,b-30),(X-4,b-40),(X+6,b-40),(X+11,b-30),(X+10,b-14)],CO,3,1.8);o.e(X,b-42,9,8.4,CO,2.6,1.7);[o.e(X+d,b-43,1.4,1.4,PR,.2,.2) for d in(-3.4,3.4)];o.l([(X-3,b-38),(X+3,b-38)],1.2,PR)
  [o.gen(q,b,c,1.25,cab=PR) for q,c in((C-62,(100,90,150)),(C+60,VM))]
@ob('90-biblioteca-nacional')
def _(o,b,C,W):
  P=(238,224,192);V=(76,110,150);o.par(20,b-160,W-40,148,P,'bloco');o.r(14,b-172,W-28,14,CR,2.8,2.2);bals(o,18,W-18,b-171,CR,8);o.par(C-62,b-206,124,40,P,'bloco');o.cor(C-62,b-206,124,CR,1);o.r(C-50,b-250,100,40,cla(P,.2),2.2,2);[o.arco(C-41+i*15,b-245,10,32,(120,170,200),.9,1.1) for i in range(6)];o.cols(C-46,C+46,7,b-212,38,6,CR);o.r(C-57,b-257,114,8,CR,1.8,1.8);o.cup(C,b-258,50,48,V,7)
  for i in range(8):
    if i in(3,4):continue
    q=32+i*(W-64-34)/7;o.arco(q-4,b-150,42,114,CR,1.8,1.8);o.arco(q,b-146,34,107,IN,1.2,1.2);[o.it('livro',q+9+k*15,b-104+j*20,1.15) for j in range(3) for k in range(2)];[o.l([(q,b-103+j*20),(q+34,b-103+j*20)],1.6,MD) for j in range(3)];o.l([(q+17,b-146),(q+17,b-120)],1.6,CR);o.gen(q+17,b-40,(VM,AZ,OC,0,0,TQ,LL,VD)[i],1.05)
  o.r(C-62,b-158,124,142,(206,184,142),1.4,1.5);o.prt(C-20,b-16,40,74,(100,64,48),1,LT,1,1);[o.jl(q,b-144,20,40,LT,arco=1,luz=1) for q in(C-34,C-10,C+14)];o.cols(C-56,C+56,4,b-16,140,14,CR,1);o.r(C-70,b-172,140,15,CR,2.8,2.2);o.fro(C-70,b-172,140,34,CR,V,lambda x,y:(o.p([(x-18,y-4),(x-2,y),(x-2,y+11),(x-18,y+7)],BR,1.2,1.4),o.p([(x+18,y-4),(x+2,y),(x+2,y+11),(x+18,y+7)],BR,1.2,1.4)))
  o.esa(C,b,W-26,4,4,CR,9);[o.r(q-11,b-24,22,24,PE,2.2,1.9) or est(o,q,b-24,1.7,LT) or o.r(q+4,b-48,11,8,BR,.8,1.1) for q in(C-92,C+92)];[o.gen(q,b-3,c,1.3) for q,c in((C-44,AZ),(C+42,VM))];palm(o,14,b,150,1.4);palm(o,W-14,b,150,1.4)
@ob('90-catedral-gotica')
def _(o,b,C,W):
  P=(206,196,176);S_=(78,96,122);o.par(C-108,b-176,216,176,P,'bloco',soco=C2)
  for s in(-1,1):
    X=C+s*78
    for k in(0,1):Y=b-60-k*62;o.p([(X+s*34,Y-34),(X+s*(70-k*10),Y),(X+s*(70-k*10),Y+9),(X+s*34,Y-18)],P,2.4,1.9)
    o.par(X+s*70-9,b-92,18,92,P,'bloco');o.p([(X+s*70-10,b-90),(X+s*70,b-122),(X+s*70+10,b-90)],P,2,1.9);o.par(X-34,b-300,68,300,cla(P,.12),'bloco',soco=C2);[o.r(X-38,Y,76,7,cla(P,.3),1.6,1.7) for Y in(b-302,b-226,b-146,b-90)]
    [o.ogiva(X-27+k*28,b-292,25,58,CR,1.6) or o.ogiva(X-24+k*28,b-286,19,51,NO,1.2) for k in(0,1)];[o.ogiva(X-25+k*18,b-216,14,62,CR,1.4) or o.ogiva(X-23+k*18,b-211,10,56,(90,140,200) if k%2 else IN,.9) for k in range(3)];[o.arco(X-30+k*12.4,b-138,9.4,40,CR,.8,1) or o.gen(X-25.4+k*12.4,b-100,PE,1,PE,PE,PE) for k in range(5)];o.ogiva(X-18,b-82,36,82,CR,1.9);o.ogiva(X-13,b-74,26,74,(104,60,48),1.5);o.l([(X,b-66),(X,b-1)],1.2)
    o.p([(X-31,b-300),(X,b-424),(X+31,b-300)],S_,4.6,2.4);[o.l([(X-31+k*3.8,b-315-k*15),(X+31-k*3.8,b-315-k*15)],1,esc(S_,.66)) for k in range(7)];[o.p([(X+d-7,b-300),(X+d,b-338),(X+d+7,b-300)],P,2,1.8) for d in(-30,30)];cruz(o,X,b-422,24);o.p([(X-11,b-304),(X,b-334),(X+11,b-304)],P,1.8,1.6);o.ogiva(X-5,b-320,10,17,NO,1)
  o.p([(C-44,b-174),(C,b-256),(C+44,b-174)],P,3.4,2.2);o.agu(C-40,C+40,b-180,78,S_,CR,4);cruz(o,C,b-264,20);oculo(o,C,b-168,34);o.r(C-44,b-122,88,8,CR,1.6,1.7);[o.arco(C-41+k*12,b-112,9,22,CR,.8,1) or o.gen(C-36.5+k*12,b-91,PE,.78,PE,PE,PE) for k in range(7)]
  o.p([(C-40,b-84),(C,b-122),(C+40,b-84)],CR,2.4,1.9);o.ogiva(C-34,b-92,68,92,CR,2.1);o.ogiva(C-28,b-84,56,84,P,1.7);o.ogiva(C-22,b-76,44,76,(104,60,48),1.6);o.l([(C,b-68),(C,b-1)],1.4);[o.ll([(C+s*4,b-q),(C+s*18,b-q)],1.6,PR,.6) for s in(-1,1) for q in(18,42)];o.e(C,b-92,5,5,LT,1.2,1.2);[o.gen(q,b,c,1.05) for q,c in((C-52,VM),(C-40,LL),(C+46,AZ),(20,OC))];o.e(0,0,0.1,.1,CR,0,0);[o.l([(q,b-350-e),(q+5,b-354-e),(q+10,b-350-e)],1.6,PR) for q,e in()]
@ob('90-teatro-monumental')
def _(o,b,C,W):
  P=(242,216,170);R_=(168,52,66);o.par(24,b-166,W-48,154,P,'bloco');o.r(18,b-180,W-36,16,CR,3,2.2);bals(o,22,W-22,b-179,CR,9);o.par(C-110,b-240,220,60,cla(P,.2),'bloco');o.cor(C-110,b-240,220,CR,1);[o.arco(C-98+i*34,b-230,26,48,LT,1.3,1.4) or o.arco(C-95+i*34,b-227,20,45,R_ if i%2 else IN,.9,1) for i in range(6)];o.cup(C,b-248,92,50,R_,9,cr=LT);estr(o,C,b-320,10);[est(o,C+s*122,b-190,1.7,LT) or o.p([(C+s*122+s*6,b-222),(C+s*122+s*22,b-234),(C+s*122+s*16,b-216)],LT,1.2,1.2) for s in(-1,1)]
  o.r(36,b-156,W-72,138,(124,60,58),1.4,1.5)
  for i in range(8):q=46+i*(W-92-32)/7;o.arco(q,b-148,32,62,LT,1.4,1.4);o.arco(q+3,b-145,26,59,IN,.8,1);o.p([(q+3,b-134),(q+3,b-86),(q+8,b-86),(q+10,b-116),(q+16,b-142)],R_,.8,.9);o.p([(q+29,b-134),(q+29,b-86),(q+24,b-86),(q+22,b-116),(q+16,b-142)],R_,.8,.9);o.gen(q+16,b-87,(NO,VM,LL,NO,OC,TQ,NO,RS)[i],.85)
  bals(o,38,W-38,b-82,CR,9);[o.arco(48+i*(W-96-30)/7,b-68,30,50,LT,1.4,1.4) or o.prt(52+i*(W-96-30)/7,b-18,22,42,(100,40,48),1,LT,vid_=1) for i in range(8) if i not in(3,4)];o.arco(C-34,b-76,68,58,LT,1.8,1.7);o.prt(C-27,b-18,54,48,(100,40,48),1,CR,1,1);o.cols(40,W-40,9,b-18,146,13,CR,1);o.esa(C,b,W-26,5,3.6,CR,8);o.p([(C-16,b-18),(C+16,b-18),(C+28,b+1),(C-28,b+1)],VM,.4,.7);[o.gen(q,b-3,c,1.3) for q,c in((C-64,NO),(C-50,RS),(C+58,NO),(C+72,LL))]
@ob('90-biblioteca-classica')
def _(o,b,C,W):
  P=(236,222,188);o.par(22,b-132,W-44,118,P,'bloco');o.r(14,b-146,W-28,16,CR,3,2.2);[o.r(20+i*14,b-142,9,8,LT,1,1) for i in range(int((W-46)//14)+1)];o.par(C-120,b-178,240,32,P,'');o.cor(C-120,b-178,240,CR,1);[o.r(C-108+i*31,b-172,24,20,NO,1.2,1.3) or o.it('livro',C-101+i*31,b-154,.95) or o.it('livro',C-90+i*31,b-154,.95) for i in range(7)];o.e(C,b-190,0.1,0.1,CR,0,0);o.p([(C-28,b-198),(C-3,b-190),(C-3,b-178),(C-28,b-186)],BR,2,1.8);o.p([(C+28,b-198),(C+3,b-190),(C+3,b-178),(C+28,b-186)],BR,2,1.8)
  o.r(34,b-126,W-68,108,(118,94,76),1.4,1.6)
  for i in range(8):
    if i in(3,4):continue
    q=46+i*(W-92-32)/7;o.r(q,b-116,32,84,LT,1.6,1.6);o.r(q+3,b-113,26,78,IN,.8,1);[o.it('livro',q+9.4+k*13,b-92+j*18,1) for j in range(2) for k in range(2)];[o.l([(q+3,b-91+j*18),(q+29,b-91+j*18)],1.4,MD) for j in range(2)];o.gen(q+16,b-35,(VM,AZ,OC,0,0,TQ,LL,VD)[i],1)
  o.prt(C-24,b-18,48,76,(100,64,48),0,LT,0,1);o.r(C-34,b-116,68,14,NO,1.4,1.5);o.l([(C-22,b-109),(C+22,b-109)],2.4,LT);o.cols(40,W-40,11,b-18,112,13,CR,1);o.esa(C,b,W-12,5,3.6,CR,7);[est(o,q,b-18,0.01,PE) for q in()];[o.r(q-12,b-26,24,26,PE,2.2,1.9) or est(o,q,b-26,1.7,BR) for q in(C-66,C+66)];[o.gen(q,b-3,c,1.3) for q,c in((C-36,AZ),(C+38,VM))]
@ob('90-observatorio-monumental')
def _(o,b,C,W):
  P=(236,226,204);o.par(20,b-130,W-40,130,P,'bloco',soco=PE);o.cor(20,b-130,W-40,CR,1,9);bals(o,22,W-22,b-138);[o.r(q-26,b-166,52,24,P,2,1.9) or o.r(q-30,b-172,60,7,CR,1.4,1.6) or o.e(q,b-172,24,24,(170,186,196),3.4,2.1,180,360) or o.p([(q-3,b-173),(q,b-196),(q+9,b-193),(q+9,b-173)],NO,1,1.2) for q in(70,W-70)];o.par(C-66,b-196,132,196,cla(P,.2),'bloco',soco=PE);o.cor(C-66,b-196,132,CR,1,9);[o.arco(C-55+i*19,b-186,14,34,NO,1,1.2) for i in range(6)];R1,R2=74,82;Y=b-204;o.e(C,Y,R1,R2,(180,194,204),7,2.5,180,360);[o.l([(C+R1*u*math.cos(t*math.pi/16),Y-R2*math.sin(t*math.pi/16)) for t in range(9)],1.2,(124,138,150)) for u in(-.85,-.6,-.32,.6,.85)];o.p([(C-4,Y),(C+4,Y-81),(C+38,Y-68),(C+44,Y)],NO,1.8,1.9)
  a=-.92;Q=lambda u,v:(C+16+math.cos(a)*u-math.sin(a)*v,Y-18+math.sin(a)*u+math.cos(a)*v);o.p([Q(-6,-13),Q(84,-12),Q(84,12),Q(-6,13)],LT,4,2.3);o.p([Q(84,-17),Q(106,-18),Q(106,18),Q(84,17)],BR,3,2.2);o.p([Q(106,-13),Q(110,-13),Q(110,13),Q(106,13)],CE,1,1.2);[o.p([Q(u,-15),Q(u+8,-15),Q(u+8,15),Q(u,15)],MD2,1.2,1.3) for u in(14,54)];o.r(C-79,Y-3,158,7,CR,1.6,1.7)
  for x0,x1 in((34,C-78),(C+78,W-34)):o.fil(x0,x1,4,b-114,18,38,m=CR,arco=1,luz=.4);o.fil(x0,x1,4,b-54,18,34,m=CR,luz=.4)
  X=C;y=b-116;o.e(X,y,26,26,NO,3,2.1);[o.l([(X+r*math.cos(i*.314),y+r*math.sin(i*.314)) for i in range(21)],.9,(140,150,180)) for r in(11,17,22)];o.e(X,y,5,5,AM,1.4,1.2);[o.e(X+r*math.cos(t),y+r*math.sin(t),q,q,c,.7,.8) for r,t,q,c in((11,.6,2.2,RS),(17,2.4,2.8,CE),(22,4.4,3.4,LJ))];o.prt(C-20,b-8,40,62,(70,90,130),1,LT,1,1);o.esa(C,b,110,3,3);X=W-24;[o.l([(X,b-32),(X+d,b)],2.2,PR) for d in(-9,0,9)];o.p([(X-14,b-29),(X-15,b-37),(X+13,b-49),(X+15,b-40)],AZ,1.8,1.7);o.gen(X-24,b,OC,1.3);o.gen(22,b,VM,1.3);o.gen(36,b,AM,.95)
@ob('90-castelo',VD2)
def _(o,b,C,W):
  P=(170,170,176);T=(178,62,66);o.par(56,b-150,W-112,150,P,'pedra');ameia(o,56,W-56,b-150,P,14,12)
  for q,w,h,t in((C-82,46,236,64),(C+82,46,236,64),(C,72,286,86)):o.par(q-w/2,b-h,w,h,cla(P,.1),'bloco');o.r(q-w/2-5,b-h-8,w+10,11,P,2.2,2);ameia(o,q-w/2-5,q+w/2+5,b-h-8,P,10,8);cone(o,q,b-h-14,w/2+4,t,T);o.ban(q,b-h-14-t+2,20,AM)
  for q in(38,W-38):o.p([(q-34,b),(q-30,b-190),(q+30,b-190),(q+34,b)],cla(P,.06),5,2.4);[o.l([(q-31+k*.3,b-20-k*22),(q+31-k*.3,b-20-k*22)],.9,(120,120,128)) for k in range(8)];o.r(q-35,b-200,70,12,P,2.4,2);ameia(o,q-35,q+35,b-200,P,12,10);cone(o,q,b-206,34,70,T);o.ban(q,b-274,22,VM);[o.arco(q-7,yy,14,28,IN if k else VI,1,1.4) for k,yy in enumerate((b-172,b-104))]
  [o.arco(q-8,yy,16,32,IN,1,1.5) for q,yy in((C-82,b-218),(C+82,b-218),(C-16,b-262),(C+16,b-262))];o.r(C-26,b-222,52,66,VM,2,1.8);o.p([(C-26,b-157),(C-26,b-146),(C,b-160),(C+26,b-146),(C+26,b-157)],VM,1.2,1.5);o.p([(C-13,b-206),(C+13,b-206),(C+13,b-190),(C,b-176),(C-13,b-190)],AM,1.8,1.6);o.p([(C-7,b-200),(C+7,b-200),(C+7,b-191),(C,b-183),(C-7,b-191)],(150,40,50),.8,.9)
  o.arco(C-36,b-96,72,96,cla(P,.25),2.4,2.1);o.arco(C-28,b-88,56,88,(70,56,52),1.6,1.6);[o.l([(C-24+i*8,b-(60+24*math.sin((i+.5)/6*math.pi))),(C-24+i*8,b-32)],2.4,MD) for i in range(7)];[o.l([(C-27,b-q),(C+27,b-q)],2,MD) for q in(42,58)];o.gen(C-12,b-2,NO,1.2);o.gen(C+10,b-2,(150,40,50),1.2);agua(o,6,b-8,W-12,9);o.p([(C-24,b-10),(C+24,b-10),(C+34,b+3),(C-34,b+3)],MD,1.6,1.7);[o.l([(C-25+k*0,b-6+k*4),(C+26,b-6+k*4)],1,MD2) for k in range(2)];[o.ll([(C+s*24,b-10),(C+s*30,b-62)],1.4,FE,.8) for s in(-1,1)];[o.gen(q,b-150,(200,190,150),.95) for q in(C-130+20,C+110)];[arb(o,q,b-7,1.1) for q in(90,W-90)]
@ob('90-mosteiro',VD2)
def _(o,b,C,W):
  P=(244,226,186);o.par(16,b-124,214,124,P,'',soco=PE);o.tel(16,230,b-124,36,20,TE,ab=8);o.par(W-150,b-168,132,168,P,'bloco',soco=PE);o.agu(W-150,W-18,b-168,54,TE,CR,10,oit=P);o.par(C+10,b-222,50,222,cla(P,.2),'bloco',soco=PE);[o.r(C+6,yy,58,7,CR,1.4,1.6) for yy in(b-226,b-168)];o.arco(C+22,b-214,26,38,NO,1.4,1.5);o.p([(C+29,b-180),(C+32,b-196),(C+38,b-196),(C+41,b-180)],LT,1.8,1.5);cone(o,C+35,b-226,30,66,TE);cruz(o,C+35,b-290,20)
  [o.jl(28+i*28,b-112,14,24,CR,arco=1,luz=i%3==1) for i in range(7)];[o.arco(26+i*33,b-70,28,70,CR,1.4,1.5) or o.arco(29+i*33,b-67,22,67,(130,96,74),1,1.1) for i in range(6)];[o.col(23.6+i*33,b,52,6,CR) for i in range(7)];o.gen(40,b,(120,84,62),1.3);o.gen(56,b,(120,84,62),1.3);o.gen(140,b,(120,84,62),1.3);o.it('livro',148,b-14,.8)
  oculo(o,W-84,b-140,24);o.arco(W-106,b-86,44,78,CR,1.8,1.8);o.prt(W-100,b-6,32,64,(120,70,50),1,PE,0,1);[o.jl(q,b-104,16,44,CR,arco=1,v=(90,140,200)) for q in(W-140,W-46)];o.esa(W-84,b,72,2,3);cruz(o,W-84,b-230,20);[o.jl(C+27,yy,16,34,CR,arco=1,luz=1) for yy in(b-150,b-92)];o.cip(8,b,0.01,.1) if 0 else None
  X=C+34;o.r(X-20,b-16,40,16,PE,2,1.8);o.e(X,b-16,20,4.4,AG,1.2,1.4);[o.r(X+s*17-1.6,b-42,3.2,26,MD2,.6,1.2) for s in(-1,1)];o.p([(X-24,b-41),(X,b-54),(X+24,b-41)],TE,1.8,1.7);[o.vas(q,b,.9,TE,LL) for q in(100,200)];o.cip(W-8,b,100,11);o.flo(60,92,b,4)
@ob('90-fortaleza')
def _(o,b,C,W):
  P=(206,172,124);o.par(58,b-126,W-116,126,P,'pedra');ameia(o,60,W-60,b-126,P,18,13)
  for q in(46,W-46):o.p([(q-44,b),(q-36,b-162),(q+36,b-162),(q+44,b)],cla(P,.08),5,2.4);[o.l([(q-42+k*1.1,b-18-k*20),(q+42-k*1.1,b-18-k*20)],1,(150,116,76)) for k in range(7)];o.r(q-41,b-172,82,12,P,2.6,2.1);ameia(o,q-41,q+41,b-172,P,14,11);o.arco(q-8,b-128,16,30,PR,1,1.5);o.r(q-10,b-70,20,14,PR,1,1.4);o.ll([(q,b-63),(q+(1 if q>C else -1)*20,b-63)],6,FE,1.8);o.gen(q-16,b-172,VM,1.05);o.ban(q+18,b-172,46,(VD,AM)[q>C])
  o.par(C-56,b-186,112,186,cla(P,.16),'pedra');o.r(C-62,b-196,124,12,P,2.6,2.1);ameia(o,C-62,C+62,b-196,P,14,11);o.ban(C,b-200,48,VM);[o.arco(q,b-172,16,32,IN if q==C-8 else PR,1,1.5) for q in(C-38,C-8,C+22)];o.arco(C-38,b-104,76,104,cla(P,.4),2.4,2.1);o.arco(C-29,b-95,58,95,(70,54,48),1.6,1.6);o.p([(C-29,b),(C-29,b-66),(C-9,b-54),(C-9,b)],MD,1.6,1.7);o.p([(C+29,b),(C+29,b-66),(C+9,b-54),(C+9,b)],MD,1.6,1.7);[o.l([(C+s*28,b-q),(C+s*10,b-q+4)],2,PR) for s in(-1,1) for q in(18,42)];o.gen(C,b,AZ,1.3)
  for q in(104,150,W-150,W-104):o.r(q-9,b-92,18,13,PR,1,1.5);o.ll([(q,b-86),(q+(1 if q>C else -1)*16,b-85)],5,FE,1.7)
  [o.gen(q,b-126,c,1) for q,c in((120,VM),(W-128,VM))];X=112;o.ll([(X-12,b-11),(X+30,b-24)],9,(70,80,80),2.6);[o.e(X,b-11,11,11,MD,2.2,1.9)];[o.l([(X,b-11),(X+9*math.cos(a),b-11+9*math.sin(a))],1.4,LT) for a in[k*math.pi/4 for k in range(8)]];[o.e(X-36+d,b-5-e,5,5,PR,1.2,1.1) for d,e in((0,0),(10,0),(5,8.6))];o.gen(X-16+0-6,b,VM,.0001) if 0 else None;palm(o,W-112,b,110,1.4);o.gen(W-84,b,OC,1.25)
@ob('90-torre-campanario')
def _(o,b,C,W):
  P=(232,206,160);x=C-38;w=76;o.esa(C,b,132,3,5,PE,9);y=b-15;o.par(x,y-330,w,330,P,'tij');[o.r(q,y-330,9,330,cla(P,.35),2,1.7) for q in(x-2,x+w-7)];[o.r(x-5,y-e,w+10,8,CR,1.8,1.8) for e in(332,254,176,98)];o.rel(C,y-216,25,LT);[o.arco(C-12,yy,24,46,CR,1.6,1.7) or o.arco(C-8,yy+4,16,41,IN if k else VI,1,1.2) for k,yy in enumerate((y-158,y-314))];[o.r(q,yy,6,13,PR,.6,1) for q in(C-26,C+20) for yy in(y-286,y-136)];o.prt(C-17,y,34,68,(120,70,50),1,CR,1,1);o.par(x-3,y-398,w+6,66,cla(P,.2),'')
  for k in(0,1):q=C-30+k*33;o.arco(q-2,y-390,31,56,CR,1.4,1.6);o.arco(q+1,y-387,25,53,NO,1.2,1.2);o.p([(q+3,y-338),(q+7,y-362),(q+20,y-362),(q+24,y-338)],LT,2.4,1.7);o.e(q+13.5,y-336,2.6,2.6,MD2,.7,.9)
  o.r(x-9,y-406,w+18,10,CR,2.2,2);bals(o,x-7,x+w+7,y-405,CR,8);o.p([(x-2,y-416),(C,y-486),(x+w+2,y-416)],TE,4.4,2.4);[o.l([(x-2+k*7,y-426-k*12),(x+w+2-k*7,y-426-k*12)],1,esc(TE,.62)) for k in range(5)];cruz(o,C,y-484,22);o.gen(30,b,VM,1.3);o.gen(44,b,OC,1);o.cip(W-34,b,110,13)
@ob('90-palacio-oriental',(206,200,186))
def _(o,b,C,W):
  V=(184,56,48);T=(222,170,70);o.esa(C,b,W-26,3,8,CR,12);bals(o,24,C-46,b-24,CR,12);bals(o,C+46,W-24,b-24,CR,12);y=b-24;w=W-110;x=C-w/2;o.r(x,y-76,w,76,(120,46,44),1.4,1.6);n=8
  for i in range(n):
    q=x+i*w/n+10;ww=w/n-10
    if i in(3,4):continue
    o.r(q,y-66,ww,52,V,1,1.3);o.r(q+3,y-63,ww-6,40,IN,.7,.9);[o.l([(q+3,y-63+k*8),(q+ww-3,y-63+k*8)],1,V) for k in range(1,5)];[o.l([(q+3+k*(ww-6)/3,y-63),(q+3+k*(ww-6)/3,y-23)],1,V) for k in(1,2)]
  o.r(C-34,y-66,68,66,IN,1,1.3);o.gen(C-14,y-1,AM,1.5,cab=PR);o.gen(C+14,y-1,(100,90,150),1.4,cab=PR);[o.r(x+i*w/n-4.5,y-76,9,76,V,2.2,1.8) or o.r(x+i*w/n-7,y-5,14,5,PE,1,1.3) for i in range(n+1)];[o.r(x-12+i*13,y-84,9,8,((60,130,110),(70,110,170))[i%2],1,1.1) for i in range(int((w+24)//13)+1)];telo(o,x-16,x+w+16,y-86,42,T,14);w2=w*.62;x2=C-w2/2;o.r(x2,y-174,w2,46,V,2,1.9);[o.r(x2+8+i*(w2-10)/7,y-166,(w2-10)/7-7,30,IN,.9,1.1) or [o.l([(x2+8+i*(w2-10)/7,y-166+k*8),(x2+1+(i+1)*(w2-10)/7,y-166+k*8)],1,V) for k in(1,2,3)] for i in range(7)];[o.r(x2-8+i*13,y-181,9,8,((60,130,110),(70,110,170))[i%2],1,1.1) for i in range(int((w2+16)//13)+1)];telo(o,x2-14,x2+w2+14,y-183,46,T,14);o.r(x2+18,y-240,w2-36,10,(200,140,50),2,1.9);[o.p([(q,y-238),(q+s*4,y-256),(q+s*14,y-260),(q+s*9,y-250),(q+s*13,y-238)],(70,140,120),1.4,1.5) for q,s in((x2+24,-1),(x2+w2-24,1))];o.e(C,y-245,6,6,(70,110,170),1.6,1.5)
  o.r(C-32,y-122+14,64,18,NO,1.6,1.7);o.l([(C-20,y-99),(C+20,y-99)],2.6,LT);[o.l([(q,y-78),(q,y-68)],1.2,PR) or o.e(q,y-58,8.4,8.4,VM,2.4,1.7) or o.r(q-4,y-67.6,8,3,LT,.6,.9) or o.l([(q,y-48),(q,y-40)],1.8,AM) for q in(x-14,x+w+14)];[o.r(q-12,b-30,24,16,PE,1.8,1.7) or o.p([(q-9,b-30),(q-10,b-44),(q-3,b-53),(q+5,b-53),(q+10,b-44),(q+9,b-30)],LT,2.6,1.7) or o.e(q,b-54,8,7.6,LT,2.4,1.6) for q in(C-62,C+62)];[o.gen(q,b,c,1.3,cab=PR) for q,c in((C-22,VM),(C+24,TQ))];o.e(26,b-0,0.1,.1,CR,0,0)
@ob('90-aqueduto',VD2)
def _(o,b,C,W):
  P=(222,190,140);n=7;ww=(W-20)/n;o.r(10,b-150,W-20,16,cla(P,.2),2.6,2.2);o.r(14,b-157,W-28,8,AG,1.4,1.6);[o.l([(24+i*38,b-154),(38+i*38,b-154)],1.5,(230,244,250)) for i in range(int((W-60)//38)+1)]
  def arc(x,yb,w,h,p):
    m=x+w/2;r=w/2-p;o.p([(x,yb-h),(x+w,yb-h),(x+w,yb),(x+w-p,yb),(x+w-p,yb-h+p*.8+r*.9)]+[(m+r*math.cos(math.pi*i/14),yb-h+p*.8+r*.9-r*.9*math.sin(math.pi*i/14)) for i in range(1,14)]+[(x+p,yb-h+p*.8+r*.9),(x+p,yb),(x,yb)],P,3,2.2);[o.l([(m+r*math.cos(a),yb-h+p*.8+r*.9-r*.9*math.sin(a)),(m+(r+p*.7)*math.cos(a),yb-h+p*.8+r*.9-(r*.9+p*.7)*math.sin(a))],1,(160,124,80)) for a in[math.pi*k/7 for k in range(1,7)]];[o.l([(x+.5,yb-k*13),(x+p-.5,yb-k*13)],.9,(160,124,80)) or o.l([(x+w-p+.5,yb-k*13),(x+w-.5,yb-k*13)],.9,(160,124,80)) for k in range(1,int((h-p-r*.9)//13)+1)]
  [arc(10+i*ww,b,ww,86,8) for i in range(n)];o.r(8,b-93,W-16,8,cla(P,.25),1.8,1.9);[arc(10+i*ww/2,b-92,ww/2,43,5) for i in range(n*2)];[o.e(q,b-e,8,6,VE,2,1.3) for q,e in((14,150),(W-16,146))]
  agua(o,10+ww*3+6,b-6,ww-12,8);o.bar(10+ww*3.5,b-4,.62,VM);[arv(o,q,b,1.2) for q in(10+ww*.5,W-10-ww*.5)];o.gen(10+ww*1.5,b,VM,1.25);o.gen(10+ww*1.5+14,b,AZ,1.2);[o.e(10+ww*5.4+k*13,b-7,7,5.4,BR,2,1.4) or o.e(10+ww*5.4+k*13-7,b-10,3.4,3,PR,.9,1) or [o.l([(10+ww*5.4+k*13+d,b-3),(10+ww*5.4+k*13+d,b)],1.4,PR) for d in(-3,3)] for k in(0,1)];o.p([(10+ww*2.3,b),(10+ww*2.5,b-13),(10+ww*2.7,b)],0 or MD,0,0) if 0 else None
@ob('90-museu-piramidal')
def _(o,b,C,W):
  o.r(10,b-14,W-20,14,PE,2.4,2);y=b-14;H0=226;R1=142;o.p([(C-R1,y),(C,y-H0),(C+R1,y)],(150,206,228),5,2.5);o.p([(C,y-H0),(C+R1,y),(C+26,y)],(110,172,206),0,0);n=11
  for k in range(1,n):
    u=k/n;a=R1*(1-u);o.l([(C-a,y-H0*u),(C+a,y-H0*u)],1.6,BR);o.l([(C-R1+2*R1*u,y),(C+R1*u,y-H0*(1-u))],1.5,BR);o.l([(C-R1+2*R1*u,y),(C-R1*(u) if 0 else C-R1+R1*u,y-H0*u)],1.5,BR)
  o.l([(C-R1,y),(C,y-H0),(C+R1,y)],3,BR);[o.p([(C-R1*(1-k/n)+2*R1*j/n+3,y-H0*k/n-2),(C-R1*(1-k/n)+2*R1*(j+.5)/n,y-H0*(k+1)/n+3),(C-R1*(1-k/n)+2*R1*(j+1)/n-3,y-H0*k/n-2)],AM,.8,.6) for k,j in((1,2),(2,6),(4,3),(5,1),(3,1),(6,2),(1,7),(8,1))]
  o.r(C-24,y-50,48,50,BR,2,1.9);o.r(C-20,y-46,40,46,IN,1,1.2);o.prt(C-13,y,26,38,(60,80,100),vid_=1,dup=1,m=BR)
  for q in(40,W-40):o.p([(q-28,y),(q,y-44),(q+28,y)],(150,206,228),2.6,2);o.p([(q,y-44),(q+28,y),(q+6,y)],(110,172,206),0,0);[o.l([(q-28*(1-u),y-44*u),(q+28*(1-u),y-44*u)],1.2,BR) for u in(.33,.66)];o.l([(q-28,y),(q,y-44),(q+28,y)],1.8,BR)
  agua(o,18,b-11,C-60,9);agua(o,C+42,b-11,W-C-60,9);[o.ll([(q,b-10),(q+s*8,b-28),(q+s*18,b-11)],1.6,(224,242,250),.5) for q in(104,W-104) for s in(-1,1)];o.p([(C-30,b-13),(C+30,b-13),(C+40,b+1),(C-40,b+1)],BC,.8,1.1);[o.gen(q,b,c,1.3) for q,c in((C-32,VM),(C-18,AZ),(C+30,OC))];o.it('camera',C-9,b-20,.7)
@ob('90-catedral-romanica')
def _(o,b,C,W):
  P=(230,196,148);A=(196,120,86);m=C-46;o.par(m-104,b-138,208,138,P,'bloco',soco=PE);[o.r(m-103,b-128+k*24,206,8,A,.8,0) for k in range(5)];o.p([(m-104,b-136),(m-60,b-168),(m-60,b-196),(m,b-240),(m+60,b-196),(m+60,b-168),(m+104,b-136)],P,3.4,2.3);o.p([(m-112,b-132),(m-60,b-170),(m-60,b-180),(m-116,b-140)],TE,2,2);o.p([(m+112,b-132),(m+60,b-170),(m+60,b-180),(m+116,b-140)],TE,2,2);o.agu(m-60,m+60,b-196,44,TE,CR,8);cruz(o,m,b-246,22);oculo(o,m,b-176,26)
  [o.arco(m-97+i*18,b-128,13,24,CR,1,1.2) or o.arco(m-95+i*18,b-126,9,22,PR,.6,.8) for i in range(11)];o.r(m-106,b-101,212,6,CR,1.4,1.6)
  for q,w,h in((m-70,46,66),(m,60,82),(m+70,46,66)):o.arco(q-w/2,b-6-h,w,h,CR,2,1.9);o.arco(q-w/2+5,b-6-h+5,w-10,h-5,A,1.6,1.5);o.arco(q-w/2+10,b-6-h+10,w-20,h-10,(110,62,48),1.4,1.4);o.l([(q,b-6-h+16),(q,b-7)],1.3);[o.col(q+s*(w/2-1),b-6,h*.62,6,CR) for s in(-1,1)]
  o.esa(m,b,226,2,3,CR,6);X=W-66;o.par(X-32,b-262,64,262,P,'bloco',soco=PE);[o.r(X-31,b-250+k*26,62,8,A,.8,0) for k in range(9)];[o.r(X-36,yy,72,7,CR,1.6,1.7) for yy in(b-266,b-210,b-154,b-98)];[[o.arco(X-(n*13)/2+k*13+1,yy,11,36,CR,.9,1.1) or o.arco(X-(n*13)/2+k*13+3,yy+2,7,34,NO,.6,.8) for k in range(n)] for n,yy in((4,b-256),(3,b-200),(2,b-144))];cone(o,X,b-266,38,50,TE);cruz(o,X,b-314,18);o.prt(X-12,b,24,46,(110,62,48),1,CR,1);o.cip(14,b,98,12);[o.gen(q,b,c,1.2) for q,c in((m-38,VM),(m+38,AZ),(m+118-0,LL))]
@ob('90-palacio-renascentista')
def _(o,b,C,W):
  P=(228,186,132);o.par(20,b-212,W-40,70,cla(P,.2),'');o.par(20,b-144,W-40,64,cla(P,.08),'bloco');o.par(20,b-82,W-40,82,P,'pedra',soco=PE);o.p([(8,b-208),(8,b-218),(W-8,b-218),(W-8,b-208)],CR,2.4,2.2);[o.r(18+i*13,b-210,8,8,CR,1,1.2) for i in range(int((W-44)//13)+1)];o.p([(12,b-218),(34,b-232),(W-34,b-232),(W-12,b-218)],TE,3,2.2);[o.r(16,yy,W-32,7,CR,1.6,1.8) for yy in(b-146,b-84)]
  n=9
  for i in range(n):
    q=36+i*(W-72-28)/(n-1);o.arco(q-3,b-198,34,48,CR,1.4,1.5);[o.arco(q+k*14.6,b-194,13.4,43,IN if (i*2+k)%5==0 else VI,.9,1) for k in(0,1)];o.e(q+14,b-189,3,3,CR,.6,.9)
    o.r(q-3,b-134,34,46,CR,1.4,1.5);[o.r(q+k*14.6,b-131,13.4,40,IN if (i*3+k)%4==0 else VI,.8,1) for k in(0,1)];(o.p([(q-6,b-134),(q+14,b-143),(q+34,b-134)],CR,1.2,1.4) if i%2 else o.e(q+14,b-134,19,8,CR,1.2,1.4,180,360))
    if i in(4,):continue
    o.arco(q-4,b-68,36,68,cla(P,.35),1.6,1.6);o.arco(q,b-64,28,64,(100,74,60),1.2,1.2) if i%2==0 else o.jl(q+4,b-56,20,34,CR,arco=1,luz=1);(o.gen(q+14,b,(VM,0,AZ,0,0,0,OC,0,TQ)[i],1.3) if i%2==0 else None)
  o.arco(C-28,b-80,56,80,CR,2,1.9);o.prt(C-20,b,40,66,(110,66,48),1,PE,0,1);o.bal(C-40,b-88,80,11,PR,CR);o.p([(C-13,b-162+4),(C+13,b-162+4),(C+13,b-150),(C,b-140),(C-13,b-150)],LT,1.8,1.6);[o.ban(C+s*28,b-90,38,c) for s,c in((-1,VM),(1,AM))];[o.cip(q,b,112,11) for q in(8,W-8)];o.r(C-52,b-9,20,9,PE,1.4,1.5);o.r(C+32,b-9,20,9,PE,1.4,1.5)
@ob('90-templo-escalonado',(196,190,120))
def _(o,b,C,W):
  P=(206,190,150);n=7
  for i in range(n):
    w=W-40-i*42;y=b-i*28;o.r(C-w/2,y-28,w,28,(P,cla(P,.12))[i%2],3.4,2.2);[o.r(C-w/2+7+k*24,y-22,16,14,esc(P,.88),1.4,1.2) for k in range(int((w-8)//24)) if abs(C-w/2+15+k*24-C)>34];[o.e(C-w/2+s,y-29,6,4,VE,1.6,1.1) for s in(5,w-12) if i%2]
  T=b-n*28;o.p([(C-32,b),(C-20,T),(C+20,T),(C+32,b)],CR,2.6,2);[o.l([(C-31+k*.47,b-5-k*7.6),(C+31-k*.47,b-5-k*7.6)],1.1,(150,134,100)) for k in range(25)];[o.p([(C+s*32,b),(C+s*20,T),(C+s*27,T),(C+s*42,b)],P,2.2,1.9) for s in(-1,1)];o.r(C-46,T-44,92,44,P,3,2.2);o.r(C-13,T-32,26,32,PR,1.4,1.7);[o.r(q,T-34,18,18,TJ,1.4,1.4) or o.e(q+9,T-25,5,5,AM,1.2,1.1) for q in(C-39,C+21)];o.r(C-52,T-52,104,10,cla(P,.2),2.2,2);[o.r(C-44+i*19,T-64,13,13,TJ,1.6,1.6) for i in range(5)]
  [o.r(C+s*56-9,b-20,18,20,P,2,1.8) or o.e(C+s*56,b-27,13,10,(70,140,100),2.6,1.8) or o.e(C+s*56+s*3,b-30,1.6,1.6,PR,.2,.3) or o.l([(C+s*56-7,b-22.6),(C+s*56+7,b-22.6)],1.4,CR) for s in(-1,1)];o.gen(C-7,b-66,VM,1.05);o.gen(C+9,b-112,AZ,1);palm(o,20,b,120,1.5);palm(o,W-20,b,130,1.6);[arb(o,q,b,1.1) for q in(48,W-48)];o.gen(W-80+12,b,OC,1.2);[o.e(C+d,T-72-e,3+e*.12,2.6+e*.1,(236,232,226),1,.8) for d,e in((0,0),(6,9),(2,20))]
@ob('90-biblioteca-circular')
def _(o,b,C,W):
  P=(240,224,186);V=(96,130,170);o.e(C,b-10,C-8,14,PE,2.8,2.2);o.p([(34,b-12),(34,b-166),(W-34,b-166),(W-34,b-12)],P,5,2.4);o.e(C,b-168,C-28,16,CR,3,2.2);o.e(C,b-174,C-36,14,P,2.4,2);n=9
  for i in range(n):
    a=-1.36+2.72*i/(n-1);x=C+(W/2-40)*math.sin(a);w=34*math.cos(a)+4
    if i==4:continue
    o.arco(x-w/2-2,b-150,w+4,116,CR,1.6,1.6);o.arco(x-w/2+1,b-146,w-2,110,IN,1,1.1);[o.r(x-w/2+3+k*(w-6)/5,b-122+j*20-(k%2)*2,(w-6)/5-.8,14+(k%2)*2,((150,60,56),(60,90,120),OC,VE,(120,80,140))[(k+j)%5],.5,.6) for k in range(5) for j in range(3)] if w>14 else None;[o.l([(x-w/2+1,b-107+j*20),(x+w/2-1,b-107+j*20)],1.4,MD) for j in range(3)];o.gen(x,b-38,(VM,AZ,OC,TQ,0,LL,VD,RS,AM)[i],min(1,w/26)) if w>18 else None
  [o.col(C+(W/2-40)*math.sin(-1.53+3.06*i/n),b-18,138,5+7*math.cos(-1.53+3.06*i/n),CR,1) for i in range(n+1)]
  o.r(C-74,b-232,148,54,cla(P,.15),3,2.2);[o.arco(C-66+i*19,b-226,13,42,(120,170,200),1,1.1) for i in range(7)];[o.col(C-70+i*20,b-182,46,6,CR) for i in range(8)];o.r(C-82,b-241,164,10,CR,2.2,2);o.cup(C,b-242,72,64,V,9);[o.e(C+d,b-262,5,6,IN,1.1,1.2) for d in(-44,-16,16,44)]
  o.arco(C-34,b-136,68,122,CR,2.4,2.1);o.prt(C-24,b-14,48,92,(100,64,48),1,LT,1,1);o.p([(C-18,b-132),(C-2,b-128),(C-2,b-119),(C-18,b-123)],BR,1.2,1.3);o.p([(C+18,b-132),(C+2,b-128),(C+2,b-119),(C+18,b-123)],BR,1.2,1.3);o.esa(C,b,116,4,3.4);[o.gen(q,b,c,1.3) for q,c in((C-66,AZ),(C+64,VM))];o.it('livro',C-56,b-15,.8);[arv(o,q,b,1.6) for q in(18,W-18)]
@ob('90-coliseu')
def _(o,b,C,W):
  P=(226,190,132);L=lambda u:C+(W/2-16)*math.sin(u)
  o.p([(16,b),(16,b-206)]+[(16+i*(W-32)/20,b-214-10*math.sin(i/20*math.pi)) for i in range(21)]+[(W-16,b-206),(W-16,b)],P,5.4,2.5);top=[(16,b-150),(W-16,b-150)]
  for k,h in enumerate((58,56,56)):
    y=b-4-k*62;n=11;o.r(12,y-h-6,W-24,6,cla(P,.35),1.8,1.8)
    for i in range(n):
      u0=-1.45+2.9*(i+.5)/n;x=L(u0);w=30*math.cos(u0)+3;o.arco(x-w/2-2.4,y-h+5,w+4.8,h-5,cla(P,.3),1.4,1.4);o.arco(x-w/2,y-h+8,w,h-8,(84,62,52),1.4,1.2)
      if k and w>12:est(o,x,y,1.15 if w>20 else .9,(236,220,186))
      elif w>16 and i in(2,4,6,9):o.gen(x,y,(VM,VM,VM,AZ,AZ)[i] if i<5 else (OC,0,0,TQ)[i-6],1.2)
    for i in range(n+1):u0=-1.45+2.9*i/n;x=L(u0);o.col(x,y,h-2,3+4.6*math.cos(u0),cla(P,.4),k)
  for i in range(11):u0=-1.4+2.8*i/10;x=L(u0);w=9*math.cos(u0)+2;o.r(x-w/2,b-208,w,10,(84,62,52),1,1.1);o.r(x-1.6,b-222-6*math.cos(u0),3.2,9,cla(P,.4),.6,1)
  [o.ban(C+d,b-224,28,c) for d,c in((-70,VM),(0,AM),(70,VM))];o.arco(C-26,b-66,52,66,CR,2.2,2);o.arco(C-20,b-60,40,60,(84,62,52),1.6,1.4);o.gen(C-7,b,VM,1.3);o.gen(C+9,b,LL,1.25);[o.cip(q,b,92,11) for q in(8,W-8)]
@ob('90-torre-do-relogio')
def _(o,b,C,W):
  P=(222,186,126);V=(70,84,100);o.par(28,b-82,W-56,82,P,'bloco',soco=PE);o.cor(28,b-82,W-56,CR,1);[o.p([(q-8,b-88),(q,b-112),(q+8,b-88)],P,1.8,1.7) for q in(36,W-36)];[o.ogiva(q-10,b-68,20,46,CR,1.5) or o.ogiva(q-7,b-63,14,41,IN if k%2 else VI,1) for k,q in enumerate((48,76,W-76,W-48))];o.par(C-32,b-312,64,312,cla(P,.1),'bloco',soco=PE);[o.r(q,b-312,7,312,cla(P,.35),1.8,1.6) for q in(C-34,C+27)];[o.r(C-38,yy,76,7,CR,1.6,1.7) for yy in(b-316,b-240,b-164,b-88)]
  for yy in(b-300,b-226,b-150):[o.ogiva(C-24+k*17,yy,13,52,CR,1.3) or o.ogiva(C-22+k*17,yy+4,9,48,IN if (k+int(yy))%3==0 else VI,.8) for k in range(3)]
  o.ogiva(C-18,b-76,36,72,CR,1.9);o.prt(C-13,b-4,26,54,(100,64,48),1,LT,0,1);o.r(C-41,b-392,82,76,cla(P,.18),3.6,2.3);o.r(C-35,b-387,70,66,LT,2,1.8);o.rel(C,b-354,30,CR);o.r(C-46,b-401,92,10,CR,2.2,2);[o.p([(C+s*42-5,b-400),(C+s*42,b-424),(C+s*42+5,b-400)],LT,1.4,1.5) for s in(-1,1)];o.p([(C-40,b-400),(C-26,b-428),(C+26,b-428),(C+40,b-400)],V,3.4,2.2);[o.arco(C-22+k*12,b-448,9,20,CR,.8,1.1) or o.arco(C-20.6+k*12,b-446,6,18,NO,.5,.7) for k in range(4)];o.r(C-28,b-453,56,6,LT,1.2,1.4);o.p([(C-26,b-452),(C,b-508),(C+26,b-452)],V,3.4,2.2);[o.l([(C-26+k*5,b-462-k*10),(C+26-k*5,b-462-k*10)],1,LT) for k in range(4)];o.ll([(C,b-506),(C,b-524)],2,LT,1.1)
  o.gen(20,b,AZ,1.2);X=W-32;o.r(X-28,b-44,50,38,VM,2.8,2);[o.r(X-24+i*15,b-40,12,11,IN,.9,1) or o.r(X-24+i*15,b-24,12,10,IN,.9,1) for i in range(3)];[o.e(X+d,b-5.6,5.6,5.6,PR,1.2,1.3) or o.e(X+d,b-5.6,2.3,2.3,CO,.5,.7) for d in(-16,11)]
@ob('90-torre-de-ferro')
def _(o,b,C,W):
  F_=(150,104,70);w=lambda t:92*(1-t)**2.1+5;H0=440;N=30;y=lambda t:b-8-H0*t
  L=[(C-w(i/N),y(i/N)) for i in range(N+1)];R=[(C+w(i/N),y(i/N)) for i in range(N+1)]
  for s,Q in((-1,L),(1,R)):o.p(Q[:20]+[(C+s*(w(i/N)*.62-6),y(i/N)) for i in range(19,-1,-1)],F_,3,2.2)
  for i in range(19):
    a,c=i/N,(i+1)/N
    for s in(-1,1):xo0,xo1=C+s*w(a),C+s*w(c);xi0,xi1=C+s*(w(a)*.62-6),C+s*(w(c)*.62-6);o.l([(xo0,y(a)),(xi1,y(c))],1.1,(86,54,36));o.l([(xi0,y(a)),(xo1,y(c))],1.1,(86,54,36));o.l([(xo1,y(c)),(xi1,y(c))],1,(86,54,36))
  o.p([(C-w(.63),y(.63)),(C-w(.95),y(.95)),(C+w(.95),y(.95)),(C+w(.63),y(.63))],F_,3,2.2);[o.l([(C-w(t),y(t)),(C+w(t+.03),y(t+.03))],1.1,(86,54,36)) or o.l([(C+w(t),y(t)),(C-w(t+.03),y(t+.03))],1.1,(86,54,36)) for t in[.63+.032*i for i in range(10)]]
  o.l([(C-48*math.cos(math.pi*i/20),y(.02)-66*math.sin(math.pi*i/20)) for i in range(21)],9,OUT);o.l([(C-48*math.cos(math.pi*i/20),y(.02)-66*math.sin(math.pi*i/20)) for i in range(21)],6,cla(F_,.2));[o.l([(C-46*math.cos(a),y(.02)-63*math.sin(a)),(C-52*math.cos(a),y(.02)-70*math.sin(a))],1,(86,54,36)) for a in[math.pi*i/14 for i in range(1,14)]]
  for t,e,h in((.215,8,14),(.42,6,11),(.93,7,9)):o.r(C-w(t)-e,y(t)-h/2,2*w(t)+2*e,h,cla(F_,.2),2,2);n=int((2*w(t)+2*e-4)//9);[o.r(C-w(t)-e+4+k*9,y(t)-h/2+3,5.4,h-6,IN,.6,.7) for k in range(n)]
  [o.gen(C+d,y(.215)-7,c,.72) for d,c in((-34,VM),(-8,AZ),(14,OC),(38,LL))];o.r(C-7,y(.985),14,16,F_,1.6,1.7);o.ll([(C,y(.985)),(C,y(1.06))],2.4,FE,1.2);o.p([(C+1,y(1.05)),(C+15,y(1.05)+3),(C+1,y(1.05)+8)],VM,.8,1.1)
  [o.r(C+s*72-26,b-10,52,10,PE,2.2,2) for s in(-1,1)];o.r(C-32,b-4,64,4,VD2,.8,1.2);[arv(o,q,b,1.3) for q in(20,W-20)];[o.gen(q,b,c,1.15) for q,c in((C-14,VM),(C+4,AZ),(C+20,OC))]
@ob('90-ponte-estaiada')
def _(o,b,C,W):
  agua(o,3,b-6,W-6,18);y=b-92;o.p([(C-30,b-4),(C-9,y-216),(C+9,y-216),(C+30,b-4),(C+17,b-4),(C+9,y-10),(C-9,y-10),(C-17,b-4)],BA,4,2.4);o.r(C-13,y-50,26,9,BA,1.6,1.7);o.r(C-15,y-226,30,13,VM,2.4,2);o.e(C,y-229,4,4,AM,1.2,1.3);[o.l([(C+s*3,y-206+k*13),(C+s*(W/2-18-k*17),y-3)],1.7,(236,232,220)) for s in(-1,1) for k in range(10)]
  o.r(6,y-4,W-12,12,CO,2.6,2.2);o.r(6,y+7,W-12,5,VM,1.2,1.5);[o.r(q-8,y+11,16,82,BA,2.4,2) or o.r(q-13,y+11,26,8,BA,1.4,1.6) for q in(46,W-46)];grade(o,8,y-13,W-16,9,FE,10);[o.car(q,y-4,.78,c) for q,c in((74,AM),(150,AZ),(W-130,BR))];o.r(W-96,y-31,48,23,TQ,2.4,1.9);[o.r(W-92+i*11,y-27,9,9,IN,.8,1) for i in range(4)];[o.e(W-88+d,y-7.4,4,4,PR,.8,1.2) for d in(0,32)];o.e(C-28,b-7,14,5,C2,1.6,1.4);o.e(C+28,b-7,14,5,C2,1.6,1.4);o.bar(C-110+16,b+2,.95,VM);o.bar(C+104,b+4,.75,AZ)
@ob('90-ponte-pensil')
def _(o,b,C,W):
  V=(204,84,64);agua(o,3,b-6,W-6,18);y=b-86;T=(C-108,C+108)
  cab=lambda x:(y-172+ (150*((x-C)/108)**2*0)) if 0 else 0
  def f(x):
    if abs(x-C)<=108:return y-20-150*((x-C)/108)**2
    d=(abs(x-C)-108)/(W/2-108-6);return y-170+166*(1-(1-d)**1.35) if 0 else y-170+166*d**.92
  xs=[8+i*(W-16)/80 for i in range(81)];[o.l([(x,f(x)),(x,y)],1.3,V) for x in[14+i*11 for i in range(int((W-24)//11))] if min(abs(x-t) for t in T)>9]
  for q in T:
    [o.r(q-15+s*0+(0 if s<0 else 20),y-178,10,258,V,2.6,2.1) for s in(-1,1)];[o.r(q-15,yy,30,11,V,2,1.9) for yy in(y-178,y-126,y-74,y-24)];o.r(q-19,y-186,38,10,V,2,1.9);o.e(q,y-190,3.4,3.4,AM,1,1.2);[o.ll([(q-5,yy),(q+5,yy+38)],1.6,V,.7) or o.ll([(q+5,yy),(q-5,yy+38)],1.6,V,.7) for yy in(y-166,y-114)];o.r(q-24,b-18,48,16,CO,2.4,2)
  P=[(x,f(x)) for x in xs];o.l(P,6,OUT);o.l(P,3.6,V);o.r(5,y-3,W-10,10,V,2.4,2.1);o.r(5,y+7,W-10,9,cla(V,.1),1.4,1.6);[o.l([(9+i*14,y+15),(16+i*14,y+8),(23+i*14,y+15)],1.3,(120,40,34)) for i in range(int((W-24)//14))];[o.car(q,y-3,.72,c) for q,c in((40,AZ),(C-52,AM),(C+30,BR),(W-52,TQ))];o.bar(C-8,b+2,1,AZ);o.p([(C+46,b+1),(C+50,b-10),(C+92,b-10),(C+98,b+1)],NO,2,1.7);o.r(C+56,b-19,24,10,BR,1.6,1.5);[o.r(C+59+i*7,b-16,4,4,AZ,.4,.6) for i in range(3)];o.r(C+62,b-26,7,8,VM,1,1.2);[o.p([(q0,b),(q0+s*4,y+18),(q0+s*22,y+18),(q0+s*30,b)],(120,150,96),3,1.9) for q0,s in((4,1),(W-4,-1))]
@ob('90-mesquita')
def _(o,b,C,W):
  P=(244,234,210);V=(66,146,146);o.par(62,b-140,W-124,140,P,'bloco',soco=PE);o.r(58,b-150,W-116,12,V,2.4,2);[o.p([(64+i*15,b-150),(71.5+i*15,b-161),(79+i*15,b-150)],P,1.2,1.4) for i in range(int((W-134)//15)+1)]
  for q in(34,W-34):
    o.par(q-15,b-70,30,70,P,'bloco',soco=PE);o.r(q-19,b-77,38,8,V,1.6,1.7);o.p([(q-11,b-77),(q-9,b-226),(q+9,b-226),(q+11,b-77)],P,3.4,2.2);[o.l([(q-10,b-90-k*17),(q+10,b-98-k*17)],2,V) for k in range(7)];o.p([(q-9,b-222),(q-18,b-234),(q+18,b-234),(q+9,b-222)],P,1.8,1.8);bals(o,q-18,q+18,b-234,V,8);o.r(q-8,b-282,16,46,P,2.4,2);[o.arco(q-5+k*6,b-272,4,20,NO,.4,.7) for k in(0,1)];o.p([(q-13,b-280),(q,b-334),(q+13,b-280)],V,3,2.1);o.ll([(q,b-332),(q,b-344)],1.6,LT,1);o.e(q,b-347,3.4,3.4,LT,1,1.2)
  o.par(C-74,b-196,148,46,P,'');o.r(C-79,b-204,158,10,V,2.2,2);[o.arco(C-66+i*17,b-190,12,32,(80,150,190) if i%2 else IN,1,1.2) for i in range(8)];o.bulbo(C,b-203,140,112,V);[o.l([(C+66*u,b-214),(C+72*u,b-240),(C+44*u,b-272),(C+6*u,b-302)],1.6,LT) for u in(-.8,-.45,0,.45,.8)];o.ll([(C,b-314),(C,b-336)],2.4,LT,1.2);o.p([(C+8*math.cos(a),b-344+8*math.sin(a)) for a in[-.9+i*.3 for i in range(17)]]+[(C+2+5.4*math.cos(a),b-345+5.4*math.sin(a)) for a in[-.9+i*.3 for i in range(16,-1,-1)]],LT,.8,1.2);[o.bulbo(q,b-158,46,40,V) or o.e(q,b-201,2.6,2.6,LT,.7,1) for q in(C-116,C+116)]
  o.par(C-46,b-160,92,160,cla(P,.3),'');o.r(C-46,b-160,92,9,V,1.6,1.7);o.ogiva(C-36,b-142,72,142,V,2.1);o.ogiva(C-29,b-132,58,132,(236,224,190),1.7);[o.p([(C-20+k*13.4,b-104),(C-13.3+k*13.4,b-112),(C-6.6+k*13.4,b-104),(C-13.3+k*13.4,b-96)],(V,AZ,V,AZ)[k],.6,.9) for k in range(4) if k<4];o.ogiva(C-19,b-84,38,84,(110,68,48),1.8);o.l([(C,b-72),(C,b-1)],1.3);[o.e(C+s*8,b-q,1.6,1.6,LT,.4,.6) for s in(-1,1) for q in(16,32,48)]
  for q in(80,112,W-136,W-104):o.ogiva(q-3,b-122,30,76,CR,1.7);o.ogiva(q+1,b-116,22,70,(80,150,190),1.3);[o.l([(q+1,b-100+k*13),(q+23,b-100+k*13)],1.2,CR) for k in range(4)];o.l([(q+12,b-112),(q+12,b-47)],1.2,CR);o.r(q,b-34,24,20,V,1.4,1.4);o.p([(q+12,b-31),(q+20,b-24),(q+12,b-17),(q+4,b-24)],AM,.8,.9)
  o.esa(C,b,96,2,3);[o.gen(q,b,c,1.2) for q,c in((C-54,BR),(C+52,(90,120,150)))];[palm(o,q,b,96,1.2) for q in(66-10,W-56)]
@ob('90-pagode',VD2)
def _(o,b,C,W):
  V=(184,58,50);T=(72,88,102);o.esa(C,b,150,3,7,CO,10);y=b-21
  for k in range(5):
    w=92-k*13;h=26 if k else 40;o.r(C-w/2,y-h,w,h,BA,1.4,1.7);n=3;[o.r(C-w/2+i*(w-6)/n,y-h,6,h,V,1.4,1.5) for i in range(n+1)]
    for i in range(n):
      q=C-w/2+6+i*(w-6)/n;ww=(w-6)/n-6
      if k==0 and i==1:o.prt(q+1,y,ww-2,30,(110,50,44),0,LT);continue
      o.r(q+1.4,y-h+6,ww-2.8,h-13,IN if (k+i)%2 else (206,120,80),.8,1);o.l([(q+ww/2,y-h+6),(q+ww/2,y-7)],1,V)
    o.r(C-w/2-7,y-5,w+14,4,V,.8,1.3) if k else None;[o.l([(C-w/2-6+i*(w+12)/6,y-9),(C-w/2-6+i*(w+12)/6,y-4)],1.4,V) for i in range(7)] if k else None;o.l([(C-w/2-7,y-10),(C+w/2+7,y-10)],1.4,V) if k else None;telo(o,C-w/2-10,C+w/2+10,y-h-2,20,T,11);[o.e(C+s*(w/2+30),y-h-6,2.4,3,LT,.6,.9) for s in(-1,1)];y-=h+20
  o.r(C-14,y-5,28,7,T,1.4,1.6);o.ll([(C,y-4),(C,y-52)],3,LT,1.4);[o.e(C,y-12-j*7,10-j*1.5,2.6,LT,.8,1.2) for j in range(5)];o.e(C,y-54,3.4,4.4,LT,1,1.2)
  o.ll([(38,b),(36,b-36),(50,b-62)],5.4,MD2,1.8);[o.e(a,b-e,r,r*.74,c,3,1.7) for a,e,r,c in((22,62,16,RS),(44,76,20,(244,180,194)),(64,64,16,RS),(34,88,14,RS))];X=W-46;o.r(X-13,b-7,26,7,CO,1.4,1.5);o.r(X-4.6,b-30,9.2,23,CO,1.4,1.5);o.r(X-10,b-46,20,15,IN,1.2,1.5);o.p([(X-22,b-44),(X-8,b-57),(X+8,b-57),(X+22,b-44)],C2,2.2,1.8);o.gen(C-64+4,b,(100,90,150),1.25,cab=PR);o.pin(W-18,b,92,30)
@ob('90-santuario-xintoista',(214,204,180))
def _(o,b,C,W):
  V=(206,66,48);T=(104,84,66)
  for q in(56,W-56):o.ll([(q-26,b),(q-22,b-104)],8,V,2.4);o.ll([(q+26,b),(q+22,b-104)],8,V,2.4);o.r(q-38,b-92,76,8,V,1.8,1.8);o.p([(q-50,b-120),(q-44,b-110),(q+44,b-110),(q+50,b-120),(q+46,b-104),(q-46,b-104)],V,2.6,2.1);o.p([(q-54,b-128),(q-46,b-117),(q+46,b-117),(q+54,b-128),(q+50,b-113),(q-50,b-113)],PR,2,1.9);o.r(q-6,b-108,12,18,LT,1.4,1.5);[o.r(q+s*26-6,b-9,12,9,PR,1.2,1.4) for s in(-1,1)];o.l([(q-22,b-80),(q,b-74),(q+22,b-80)],3.4,(226,206,150));[o.p([(q+d-3,b-76),(q+d+3,b-76),(q+d,b-66)],BR,.4,.8) for d in(-12,0,12)]
  o.r(C-104,b-20,208,20,(196,160,116),2.4,2);[o.r(C-100+i*18.4,b-15,12,13,(120,88,64),1,1.1) for i in range(11)];y=b-20;o.r(C-84,y-60,168,60,BA,1.4,1.7);[o.r(C-88+i*28,y-64,7,64,V,1.6,1.6) for i in range(7)];[o.r(C-79+i*28,y-52,18,38,MD,1,1.2) or [o.l([(C-79+i*28,y-52+k*7),(C-61+i*28,y-52+k*7)],1,MD2) for k in range(1,5)] for i in(0,1,4,5)];o.r(C-23,y-56,46,56,IN,1.2,1.4);o.e(C,y-32,12,12,LT,2.2,1.6);o.e(C,y-32,8,8,(206,226,232),1.2,.9);o.r(C-18,y-12,36,12,MD,1.4,1.5);grade(o,C-104,y-12,80,12,V,9);grade(o,C+24,y-12,80,12,V,9)
  o.p([(C-128,y-70),(C-108,y-66),(C-74,y-112),(C-60,y-126),(C+60,y-126),(C+74,y-112),(C+108,y-66),(C+128,y-70),(C+112,y-56),(C-112,y-56)],T,4.6,2.4);[o.l([(C-106+i*11.8,y-60),(C-62+i*6.9,y-123)],1,(70,54,42)) for i in range(1,18)];o.r(C-66,y-133,132,9,PR,2,1.9);[o.r(C-56+i*22,y-141,12,9,MD,1.6,1.5) for i in range(6)];[o.ll([(C+s*56,y-126),(C+s*76,y-150)],4,LT,1.6) or o.ll([(C+s*72,y-126),(C+s*56,y-150)],4,LT,1.6) for s in(-1,1)];o.p([(C-40,y-62),(C,y-92),(C+40,y-62),(C+28,y-58),(C,y-78),(C-28,y-58)],T,2.4,2);o.l([(C-24,y-56),(C,y-48),(C+24,y-56)],4.4,(226,206,150));o.ll([(C,y-48),(C,y-20)],2.4,VM,1);o.e(C,y-48,4.4,4.4,LT,1.2,1.2);o.esa(C,b,58,4,5,CR,4)
  for q in(C-128,C+128):o.r(q-9,b-7,18,7,CO,1.2,1.4);o.r(q-3.4,b-26,6.8,19,CO,1,1.3);o.r(q-8,b-39,16,12,IN,1,1.4);o.p([(q-16,b-38),(q-6,b-48),(q+6,b-48),(q+16,b-38)],C2,1.8,1.6)
  o.gen(C-42,b,BR,1.35,calca=VM,cab=PR);o.gen(C+40,b,(90,110,160),1.35,cab=PR);o.gen(56,b,OC,1.2);o.gen(W-58,b,LL,1.2,cab=PR);[o.pin(q,b,70,24) for q in(8,W-8)]
@ob('90-mausoleu')
def _(o,b,C,W):
  P=(244,226,186);o.r(16,b-20,W-32,20,PE,2.8,2.2);[o.arco(26+i*21,b-15,13,15,esc(PE,.8),.9,1.1) for i in range(int((W-60)//21)+1) if abs(26+i*21+6-C)>40];y=b-20
  for q in(38,W-38):o.p([(q-13,y),(q-9,y-196),(q+9,y-196),(q+13,y)],P,3.4,2.2);[o.r(q-14+k*.8,y-60-k*62,28-1.6*k,8,CR,1.4,1.6) for k in range(3)];o.r(q-14,y-202,28,8,CR,1.6,1.7);[o.r(q-9+k*7,y-224,4,22,CR,.6,1.1) for k in range(3)];o.r(q-12,y-229,24,6,CR,1.2,1.4);o.bulbo(q,y-228,24,26,P);o.e(q,y-256,2.6,2.6,LT,.7,1)
  o.par(C-118,y-126,236,126,P,'');o.r(C-122,y-133,244,9,CR,2,1.9);[o.r(C-122,y-124,12,124,CR,1.4,1.5),o.r(C+110,y-124,12,124,CR,1.4,1.5)];[o.bulbo(q,y-150,42,42,P) or o.r(q-20,y-152,40,20,CR,1.8,1.7) or [o.arco(q-15+k*11,y-149,8,16,PR,.7,.9) for k in range(3)] or o.e(q,y-195,2.6,2.6,LT,.7,1) for q in(C-86,C+86)];o.r(C-50,y-178,100,40,CR,2.4,2);[o.arco(C-43+i*15,y-172,10,30,(150,120,90),.8,1) for i in range(6)];o.r(C-56,y-186,112,9,LT,1.8,1.8);o.bulbo(C,y-185,118,124,P);[o.l([(C+50*u,y-196),(C+59*u,y-226),(C+36*u,y-262),(C+5*u,y-294)],1.1,(206,184,140)) for u in(-.75,-.35,.35,.75)];o.ll([(C,y-306),(C,y-328)],2.6,LT,1.3);o.e(C,y-314,5,4,LT,1.2,1.3)
  o.r(C-46,y-146,92,146,cla(P,.3),2.8,2.1);o.r(C-40,y-140,80,6,TQ,.8,1);o.ogiva(C-34,y-126,68,126,CR,2);o.ogiva(C-27,y-117,54,117,(120,92,72),1.8);o.ogiva(C-17,y-68,34,68,(80,56,48),1.6);[o.l([(C-14+k*7,y-52+abs(k-2)*4),(C-14+k*7,y-1)],1.1,LT) for k in range(5)]
  for q in(C-100,C-72,C+48+4,C+80):[o.ogiva(q,yy,20,h,CR,1.4) or o.ogiva(q+3,yy+4,14,h-4,(120,92,72),1) for yy,h in((y-116,46),(y-58,50))]
  o.p([(C-34,b),(C-24,y),(C+24,y),(C+34,b)],CR,1.4,1.6);[o.l([(C-26-k*2.4,y+4+k*4),(C+26+k*2.4,y+4+k*4)],1,(170,150,116)) for k in range(4)];[o.gen(q,b,c,1.2) for q,c in((C-46,(214,110,90)),(C+44,TQ),(C+58,AM))];[o.cip(q,b,78,10) for q in(70,W-70)]
@ob('90-universidade-historica')
def _(o,b,C,W):
  P=(196,150,110);S_=(84,98,116);o.par(18,b-152,W-36,152,P,'pedra',soco=C2);o.tel(18,W-18,b-152,42,24,S_,ab=6);[o.r(q-13,b-186,26,30,CR,1.8,1.7) or o.p([(q-18,b-184),(q,b-204),(q+18,b-184)],S_,2,1.9) or o.ogiva(q-6,b-182,12,24,IN,1.2) for q in(60,108,W-108,W-60)];o.par(C-42,b-262,84,262,cla(P,.12),'bloco',soco=C2);[o.r(q,b-262,9,262,CR,1.8,1.6) for q in(C-44,C+35)];o.r(C-49,b-271,98,11,CR,2.2,2);ameia(o,C-48,C+48,b-271,CR,12,10);[o.p([(q-6,b-270),(q,b-298),(q+6,b-270)],CR,1.6,1.6) for q in(C-44,C+44)];o.rel(C,b-228,24,LT);o.ban(C,b-274,34,(130,50,60));[o.ogiva(C-26+k*19,b-190,15,54,CR,1.4) or o.ogiva(C-24+k*19,b-186,11,49,(IN,(90,140,200),IN)[k],1) for k in range(3)];o.p([(C-15,b-130),(C+15,b-130),(C+15,b-114),(C,b-101),(C-15,b-114)],(130,50,60),2,1.7);o.p([(C-9,b-124),(C-1,b-121),(C-1,b-112),(C-9,b-115)],BR,.7,.9);o.p([(C+9,b-124),(C+1,b-121),(C+1,b-112),(C+9,b-115)],BR,.7,.9)
  for x0,x1 in((32,C-56),(C+56,W-32)):
    n=5
    for i in range(n):q=x0+i*(x1-x0-20)/(n-1);o.r(q-3,b-138,26,44,CR,1.4,1.4);[o.ogiva(q+k*10.6,b-134,9.4,38,IN if (i+k)%3==0 else VI,.9) for k in(0,1)];o.ogiva(q-3,b-74,26,56,CR,1.6);o.ogiva(q,b-69,20,51,(IN if i%2 else VI),1.1);o.l([(q+10,b-62),(q+10,b-18)],1.3,CR)
    o.r(x0-8,b-86,x1-x0+16,5,CR,1.2,1.5)
  o.ogiva(C-27,b-92,54,86,CR,2);o.ogiva(C-20,b-82,40,76,(100,62,46),1.7);o.l([(C,b-72),(C,b-7)],1.4);[o.ll([(C+s*3,b-q),(C+s*15,b-q)],1.5,PR,.5) for s in(-1,1) for q in(24,46)];o.esa(C,b,88,2,3);[o.e(q+k%3*6-6,b-8-k*8,6,5,VE if k%2 else VD2,1.6,1) for q in(30,W-30) for k in range(10)];[o.gen(q,b,NO,1.3) or o.p([(q-8,b-35),(q,b-40),(q+8,b-35),(q,b-31)],PR,.7,1.1) or o.l([(q+7,b-35),(q+8,b-29)],1.2,AM) for q in(C-46,C+48,C+64)];o.bic(74,b,1.2,VM);arv(o,W-74+10,b,1.4)
@ob('90-stupa')
def _(o,b,C,W):
  P=(248,242,224);[o.r(C-w/2,b-(i+1)*13,w,13,(PE,cla(PE,.25))[i%2],2.4,2) for i,w in enumerate((W-30,W-70,W-110))];y=b-39;[o.arco(C-(W-34)/2+6+i*19,b-10,11,10,LT if i%2 else (196,120,80),.7,.9) for i in range(int((W-46)//19)+1) if abs(C-(W-34)/2+11+i*19-C)>32];R1,R2=112,96;o.p([(C-R1*1.02,y)]+[(C-R1*math.cos(math.pi*i/26),y-8-R2*math.sin(math.pi*i/26)) for i in range(27)]+[(C+R1*1.02,y)],P,7,2.5);o.r(C-R1-4,y-14,2*R1+8,10,LT,2,1.9);[o.p([(C-R1+4+i*15,y-22),(C-R1+11.5+i*15,y-34),(C-R1+19+i*15,y-22)],LT,.9,1.1) for i in range(int((2*R1-8)//15)) if 1<i<13];[o.l([(C-R1*.9*math.cos(math.pi*i/20),y-62-20*math.sin(math.pi*i/20)) for i in range(4,17)],2.6,LT)]
  Y=y-R2-4;o.r(C-30,Y-34,60,36,LT,2.8,2.1);[o.p([(C+s*12-7,Y-19),(C+s*12,Y-24),(C+s*12+7,Y-19),(C+s*12,Y-15)],BR,.8,1.1) or o.e(C+s*12,Y-19.4,2.4,2.6,AZ,.6,.6) for s in(-1,1)];[o.l([(C+s*6,Y-27),(C+s*19,Y-28)],2,PR) for s in(-1,1)];o.l([(C-2,Y-12),(C+2,Y-10),(C-2,Y-8),(C+2,Y-6)],1.4,VM);o.r(C-37,Y-42,74,9,VM,1.8,1.8);[o.r(C-23+k*2.4,Y-50-k*8.4,46-k*4.8,8.4,(LT,(226,150,70))[k%2],1.6,1.5) for k in range(8)];o.p([(C-9,Y-117),(C-6,Y-128),(C+6,Y-128),(C+9,Y-117)],LT,1.4,1.5);o.ll([(C,Y-128),(C,Y-148)],2.6,LT,1.3);o.e(C,Y-138,5,3.4,LT,1,1.2)
  cs=(AZ,BR,VM,VD,AM)
  for s in(-1,1):
    P0_,P1_=(C+s*6,Y-120),(C+s*(W/2-10),b-48);Q=[(P0_[0]+(P1_[0]-P0_[0])*t,P0_[1]+(P1_[1]-P0_[1])*t+26*math.sin(math.pi*t)) for t in[i/14 for i in range(15)]];o.l(Q,1.2,PR);[o.p([Q[i],Q[i+1],(Q[i+1][0]-s*1,Q[i+1][1]+10),(Q[i][0]-s*1,Q[i][1]+10)],cs[i%5],.6,.8) for i in range(1,14)];o.ll([(C+s*(W/2-10),b),(C+s*(W/2-10),b-50)],2.4,MD,1.2)
  o.p([(C-30,b),(C-20,y),(C+20,y),(C+30,b)],CR,1.6,1.7);[o.l([(C-21-k*1.7,y+5+k*6),(C+21+k*1.7,y+5+k*6)],1.1,(170,150,116)) for k in range(6)];o.ogiva(C-18,y-52,36,52,LT,1.9);o.ogiva(C-12,y-45,24,45,(120,70,50),1.4);o.gen(C-1,y,(220,120,50),1.35,(196,140,100),(220,120,50),(196,140,100));[o.gen(q,b,c,1.25,*a) for q,c,a in((C-52,(200,70,50),((196,140,100),(200,70,50),(196,140,100))),(C+50,TQ,()),(C+66,VM,()))]
@ob('90-catedral-ortodoxa')
def _(o,b,C,W):
  P=(246,240,226);o.par(C-116,b-140,232,140,P,'',soco=PE);[o.p([(C-116+i*58-1,b-138)]+[(C-116+(i+.5)*58-29*math.cos(math.pi*k/12),b-140-24*math.sin(math.pi*k/12)) for k in range(13)]+[(C-116+(i+1)*58+1,b-138)],P,2.4,2.1) for i in range(4)];[o.e(C-116+(i+.5)*58,b-140,17,14,(190,60,60) if i%2 else (70,110,170),1.4,1.4,180,360) for i in range(4)]
  def cupu(X,yb,w,h,ht,c,li=LT):
    o.par(X-w/2,yb-ht,w,ht,P,'');n=max(2,int(w//13));[o.arco(X-w/2+4+i*(w-8)/n,yb-ht+6,(w-8)/n-3,ht-14,NO,.7,1) for i in range(n)];o.r(X-w/2-4,yb-ht-5,w+8,7,li,1.4,1.6);o.bulbo(X,yb-ht-4,w*1.5,h,c);[o.l([(X+w*.62*u,yb-ht-10),(X+w*.75*u,yb-ht-h*.3),(X+w*.42*u,yb-ht-h*.66),(X,yb-ht-h*.95)],1.4,li) for u in(-.7,-.25,.25,.7)];cruz(o,X,yb-ht-h-2,h*.42,LT)
  cupu(C-86,b-160,26,34,34,(80,150,110));cupu(C+86,b-160,26,34,34,(80,150,110));cupu(C-48,b-162,30,42,58,(200,70,66));cupu(C+48,b-162,30,42,58,(226,170,70),VM);cupu(C,b-158,50,68,84,(64,104,176));[o.e(C+d,b-262-e,2,2,AM,.4,.6) for d,e in((-16,6),(0,14),(16,6),(-8,26),(9,26),(-24,22),(24,22))]
  for i in range(4):X=C-116+(i+.5)*58;o.r(X+29-3 if i<3 else X+26,b-138,7,130,CR,1.4,1.5);(o.arco(X-11,b-116,22,48,CR,1.4,1.5),o.arco(X-8,b-113,16,44,IN if i%3 else (90,140,200),.9,1.1));(o.jl(X-9,b-52,18,34,CR,arco=1,luz=1) if i in(0,3) else None)
  o.r(C-122,b-138,7,130,CR,1.4,1.5);o.p([(C-40,b-60),(C-40,b-70),(C,b-100),(C+40,b-70),(C+40,b-60)],(200,70,66),2.8,2.1);o.p([(C-28,b-66),(C,b-88),(C+28,b-66)],LT,1.4,1.3);[o.col(C+s*32,b-8,54,9) for s in(-1,1)];o.prt(C-17,b-8,34,48,(110,62,48),1,LT,0,1);o.esa(C,b,98,3,2.8);[o.gen(q,b,c,1.15) for q,c in((C-54,(180,70,80)),(C+54,AZ),(20,OC))];[o.pin(q,b,92,32) for q in(24+14,W-30)]
@ob('90-torre-medieval',VD2)
def _(o,b,C,W):
  P=(168,166,166);o.p([(C-52,b),(C-40,b-24),(C-36,b-300),(C+36,b-300),(C+40,b-24),(C+52,b)],P,5.4,2.5);r=random.Random(7)
  for k in range(26):
    yy=b-20-k*10.6;xx=C-34+r.random()*8
    while xx<C+26:
      q=8+r.random()*8
      if r.random()<.42:o.r(xx,yy,q,6.4,cla(P,.18) if r.random()<.5 else esc(P,.88),1.5,.9)
      xx+=q+4
  [o.p([(C-44+i*13,b-298),(C-41+i*13,b-284),(C-35+i*13,b-284),(C-32+i*13,b-298)],P,1.4,1.4) for i in range(7)];o.r(C-48,b-328,96,32,cla(P,.12),3.4,2.2);[o.arco(q,b-322,9,20,PR,.8,1.3) for q in(C-32,C-5,C+22)];ameia(o,C-48,C+48,b-328,cla(P,.12),15,13);o.gen(C-20,b-328,VM,1.1);o.r(C+8,b-352,30,24,P,2,1.9);cone(o,C+23,b-352,20,34,(170,60,60));o.ban(C+23,b-384,24,AM)
  [o.arco(C-8+d,yy,16,34,cla(P,.35),1.4,1.6) or o.arco(C-5+d,yy+3,10,30,IN if k%2 else PR,.8,1.1) for k,(d,yy) in enumerate(((-14,b-268),(12,b-204),(-12,b-140)))];o.r(C-15,b-226+0,0.1,.1,CR,0,0);o.r(C+0-13,b-196+90,0.1,.1,CR,0,0);o.r(C-38,b-196,18,46,VM,1.6,1.6);o.p([(C-38,b-151),(C-38,b-142),(C-29,b-152),(C-20,b-142),(C-20,b-151)],VM,.9,1.3);estr(o,C-29,b-176,6);o.arco(C-24,b-74,48,74,cla(P,.35),2.2,2);o.prt(C-17,b,34,62,MD2,1,P,0,1);[o.e(C+30-k%3*5+ (4),b-14-k*12,7,6,VE if k%2 else VD2,1.8,1.1) for k in range(12)]
  [o.ll([(C+s*25,b-56),(C+s*30,b-50)],2,PR,.6) or o.p([(C+s*30-4,b-50),(C+s*30,b-64),(C+s*30+4,b-50)],(LJ),1,1) for s in(-1,1)];o.gen(C-60,b,(120,120,130),1.35);o.ll([(C-53,b),(C-53,b-52)],1.8,MD,1);o.p([(C-56,b-50),(C-53,b-60),(C-50,b-50)],CO,.7,1);o.pin(26,b,96,34);arb(o,W-26,b,1.4)
@ob('90-muralha-com-portao',VD2)
def _(o,b,C,W):
  P=(214,178,122);[o.par(x0,b-104,C-60,104,P,'pedra') or ameia(o,x0,x0+C-60,b-104,P,16,12) for x0 in(14,C+46)]
  for q in(34,W-34):o.par(q-30,b-146,60,146,cla(P,.1),'pedra');o.r(q-35,b-156,70,12,cla(P,.3),2.4,2);ameia(o,q-35,q+35,b-156,P,14,11);o.arco(q-9,b-124,18,34,PR,1,1.6);o.gen(q,b-156,VM,1.1);o.ban(q+18,b-156,42,(AM,VD)[q>C])
  o.par(C-72,b-196,144,196,cla(P,.14),'pedra');o.r(C-78,b-206,156,12,cla(P,.35),2.6,2.1);ameia(o,C-78,C+78,b-206,P,16,12);[o.arco(q,b-180,18,34,IN if k==1 else PR,1.1,1.6) for k,q in enumerate((C-46,C-9,C+28))];o.ban(C,b-212,46,VM);o.arco(C-46,b-128,92,128,cla(P,.42),2.6,2.2);[o.l([(C-46*math.cos(a),b-82-46*math.sin(a)),(C-37*math.cos(a),b-82-37*math.sin(a))],1.2,(150,112,66)) for a in[math.pi*i/11 for i in range(1,11)]];o.arco(C-36,b-118,72,118,(150,196,216),1.6,1.7);o.p([(C-36,b),(C-36,b-26),(C-14,b-38),(C+10,b-28),(C+36,b-40),(C+36,b)],VD2,1,1);[o.p([(C-28+k*19,b-22),(C-28+k*19,b-40),(C-20+k*19,b-50),(C-12+k*19,b-40),(C-12+k*19,b-22)],(BR,CR,BR)[k],1.2,1.2) or o.p([(C-31+k*19,b-39),(C-20+k*19,b-52),(C-9+k*19,b-39)],TE,1.2,1.2) for k in range(3)];o.p([(C-9,b-24),(C+7,b-24),(C+26,b),(C-26,b)],BC,.8,1)
  [o.l([(C-30+i*10,b-(74+28*math.sin((i+.5)/7*math.pi))-10),(C-30+i*10,b-78)],2.6,MD2) for i in range(7)];o.l([(C-35,b-84),(C+35,b-84)],2.6,MD2);[o.p([(C-30+i*10-2.4,b-79),(C-30+i*10,b-71),(C-30+i*10+2.4,b-79)],FE,.4,.9) for i in range(7)];[o.r(C+s*58-9,b-120,18,48,VM,1.6,1.6) or o.p([(C+s*58-9,b-73),(C+s*58-9,b-64),(C+s*58,b-74),(C+s*58+9,b-64),(C+s*58+9,b-73)],VM,.9,1.3) or o.e(C+s*58,b-98,5,5,AM,1.2,1.1) for s in(-1,1)]
  [o.gen(C+s*58,b,(120,120,130),1.3) or o.ll([(C+s*66,b),(C+s*66,b-50)],1.8,MD,1) or o.p([(C+s*66-3,b-48),(C+s*66,b-58),(C+s*66+3,b-48)],CO,.7,1) for s in(-1,1)];o.gen(C-9,b,AZ,1.2);X=104;o.r(X-24,b-20,40,10,MD,1.6,1.7);[o.e(X-19+k*8,b-22,4.4,4,(LJ,VD2,VM,AM)[k],1.1,1) for k in range(4)];[o.e(X+d,b-6.4,6.4,6.4,MD2,1.2,1.5) for d in(-15,7)];o.ll([(X+16,b-14),(X+30,b-20)],2.4,MD,1.2);o.gen(X+34,b,OC,1.25);[arb(o,q,b,1.2) for q in(86,W-86)];o.gen(W-112,b,LL,1.2)
@ob('90-paco-municipal')
def _(o,b,C,W):
  P=(222,170,116);A=(246,230,190);o.par(24,b-134,W-48,134,P,'bloco',soco=PE);[o.r(25,b-124+k*26,W-50,9,A,.8,0) for k in range(5)];o.p([(16,b-132),(48,b-178),(W-48,b-178),(W-16,b-132)],SL,4.4,2.4);[o.l([(20+k*8,b-142-k*10),(W-20-k*8,b-142-k*10)],1,esc(SL,.62)) for k in range(4)];ameia(o,22,W-22,b-134,A,11,9);o.par(C-36,b-344,72,344,cla(P,.12),'bloco',soco=PE);[o.r(q,b-344,8,344,A,1.8,1.6) for q in(C-38,C+30)];[o.r(C-43,yy,86,8,CR,1.8,1.8) for yy in(b-348,b-262,b-188)];o.rel(C,b-304,26,LT);[o.arco(C-25+k*18,b-250,14,52,CR,1.2,1.3) or o.arco(C-23+k*18,b-247,10,48,NO,.7,1) for k in range(3)];o.r(C-46,b-358,92,12,A,2.4,2);ameia(o,C-46,C+46,b-358,A,12,10);o.par(C-22,b-392,44,34,cla(P,.2),'');[o.arco(C-16+k*12,b-388,9,28,NO,.8,1) for k in range(3)];cone(o,C,b-392,28,46,SL);o.ban(C,b-436,24,VD)
  for x0,x1 in((38,C-52),(C+52,W-38)):
    n=4
    for i in range(n):q=x0+i*(x1-x0-24)/(n-1);o.arco(q-3,b-122,30,52,CR,1.4,1.5);[o.ogiva(q+k*12.4,b-116,11,45,IN if (i+k)%3==0 else VI,1) for k in(0,1)];o.arco(q-4,b-58,32,58,CR,1.6,1.6);o.arco(q,b-54,24,54,(110,78,60),1.1,1.1)
    o.bal(x0-8,b-68,x1-x0+16,9,PR,CR);o.gen(x0+12,b,(VM,AZ)[x0>99],1.2);o.gen(x1-12,b,(OC,LL)[x0>99],1.2)
  o.ogiva(C-26,b-172,52,60,CR,1.8);o.ogiva(C-20,b-164,40,52,IN,1.3);o.gen(C-6,b-113,NO,1.05);o.gen(C+8,b-113,VM,1);o.bal(C-34,b-112,68,12,LT,CR);[o.ban(C+s*26,b-114,42,c) for s,c in((-1,VD),(1,AM))];o.arco(C-24,b-84,48,78,CR,2,1.9);o.prt(C-17,b-6,34,62,(110,62,46),1,LT,1,1);o.esa(C,b,82,2,3);[poste(o,q,b,70) for q in(12,W-12)]
@ob('90-casa-da-moeda')
def _(o,b,C,W):
  P=(210,202,184);o.par(18,b-124,W-36,124,P,'bloco',soco=C2);o.cor(18,b-124,W-36,CR,1,9);bals(o,20,W-20,b-132,CR,8)
  for x0 in(32,W-114):[o.jl(x0+k*30,b-108,20,34,CR,luz=k==1) for k in range(3)];o.r(x0-4,b-62,90,46,CR,1.8,1.8);o.r(x0-1,b-59,84,40,IN,.8,1);o.r(x0+6,b-32,70,12,FE,1.6,1.6);o.e(x0+20,b-42,10,10,(110,120,130),1.8,1.5);o.r(x0+16,b-56,8,12,CO,1,1.2);[o.e(x0+40+j*8,b-34-(j%2)*0,4,2.4,LT,.8,.9) for j in range(4)];[o.e(x0+44+j*8,b-37.6,4,2.4,LT,.8,.9) for j in range(3)];o.gen(x0+72,b-20,(VM,AZ)[x0>99],1.15)
  o.r(C-68,b-120,136,106,(120,104,86),1.4,1.5);X=C;y=b-54;o.e(X,y,36,36,(150,156,162),4,2.3);o.e(X,y,28,28,(186,192,198),3,1.8);[o.e(X+32*math.cos(a),y+32*math.sin(a),2.4,2.4,FE,.6,.9) for a in[i*math.pi/6 for i in range(12)]];o.e(X,y,12,12,FE,2,1.6);[o.ll([(X,y),(X+20*math.cos(a),y+20*math.sin(a))],3.4,LT,1.4) or o.e(X+21*math.cos(a),y+21*math.sin(a),3,3,LT,.8,1.1) for a in[.3+i*math.pi*2/5 for i in range(5)]];o.e(X,y,5,5,LT,1.2,1.3);o.cols(C-62,C+62,4,b-14,104,13,CR,1);o.r(C-76,b-132,152,15,CR,2.8,2.2);o.fro(C-76,b-132,152,38,CR,(80,116,100),lambda x,y:[o.e(x+d,y-e,r_,r_,LT,1.4,1.4) for d,e,r_ in((-16,-6,7),(16,-6,7),(0,-2,10))]);o.esa(C,b,176,4,3.4,CR,8)
  [o.p([(q-13,b),(q-15,b-12),(q-6,b-22),(q-8,b-27),(q+8,b-27),(q+6,b-22),(q+15,b-12),(q+13,b)],(206,170,116),2.8,1.8) or o.e(q,b-11,5,5,LT,1.1,1.1) for q in(C-108,C+110)];[o.e(C+84+d,b-3-e,5,2.8,LT,.9,1.1) for d,e in((0,0),(10,0),(5,5))];o.gen(C-86,b,NO,1.3);[arb(o,q,b,1.2) for q in(8,W-8)]
@ob('90-banco-central')
def _(o,b,C,W):
  P=(222,214,196);n=6;x=C-84;w=168;o.r(x,b-358,w,240,(64,88,110),4.6,2.4)
  for k in range(10):
    for i in range(n):q=x+7+i*(w-10)/n;l=(i*3+k*5)%8==0;o.r(q,b-350+k*22.6,(w-10)/n-4,18,AM if l else ((130,176,200) if (i+k)%4 else (166,206,222)),.8,.9)
  [o.r(x-3+i*(w-2)/n,b-358,6,240,LT,1.4,1.5) for i in range(n+1)];o.r(x-9,b-370,w+18,14,CR,2.6,2.2);o.r(C-34,b-384,68,15,CR,2,1.9);o.ban(C-22,b-384,0.1,VM) if 0 else None;o.e(C,b-398,17,17,LT,3,2.1);o.e(C,b-398,12,12,AM,1.6,1.3);o.l([(C-5,b-403),(C-5,b-393),(C-1,b-393)],0.1,MD2);o.l([(C+4,b-403),(C-3,b-404),(C-4,b-400),(C+4,b-396),(C+3,b-392),(C-4,b-393)],2,MD2);o.l([(C,b-407),(C,b-389)],1.4,MD2)
  o.par(22,b-122,W-44,110,P,'bloco');o.r(14,b-136,W-28,16,CR,3,2.2);[o.r(22+i*15,b-131,9,7,LT,.9,1) for i in range(int((W-50)//15)+1)];o.r(34,b-114,W-68,96,(110,96,84),1.4,1.6);[o.sal(q,b-100,40,72,LT,n=1,c=(c,),mob='') for q,c in((48,NO),(98,VM),(W-138,AZ),(W-88,OC))];o.prt(C-25,b-18,50,72,(110,80,50),0,LT,0,1);o.r(C-32,b-108,64,13,NO,1.3,1.4);o.l([(C-20,b-101.5),(C+20,b-101.5)],2.2,LT);o.cols(42,W-42,9,b-18,98,13,CR,1);o.esa(C,b,W-16,5,3.6,CR,7);[o.r(q-14,b-26,28,26,PE,2.2,1.9) or o.p([(q-13,b-26),(q-14,b-38),(q-6,b-43),(q-2,b-54),(q+8,b-57),(q+14,b-49),(q+12,b-26)],LT,2.6,1.8) for q in(C-62,C+64)];[o.gen(q,b-3,NO,1.25) for q in(C-38,C+40)];[o.ban(q,b-140,38,c) for q,c in((36,VD),(W-40,AM))]
@ob('90-teatro-grego',(206,186,130))
def _(o,b,C,W):
  P=(232,214,174);n=6
  for i in range(n):
    rx=C-10-i*24;ry=98-i*13;o.p([(C-rx,b)]+[(C-rx*math.cos(math.pi*k/28),b-ry*math.sin(math.pi*k/28)) for k in range(29)]+[(C+rx,b)],(P,cla(P,.25))[i%2],3,2.1)
    if i<5:
      m=22-i*3
      for k in range(m):
        a=math.pi*(k+.5)/m
        if (k*5+i*3)%6!=1 and .1<a<3.04:o.gen(C-(rx-10)*math.cos(a),b-(ry-9)*math.sin(a)+7,(BR,VM,AZ,OC,LL,TQ,BR)[(k+i*2)%7],.62)
  [o.l([(C-(C-14)*math.cos(a),b-94*math.sin(a)),(C-80*math.cos(a),b-26*math.sin(a))],3.4,(190,166,120)) for a in(.62,1.05,2.09,2.52)];o.e(C,b-3,64,9,(222,196,146),2,1.8);y=b-4;o.r(C-58,y-6,116,6,CR,1.4,1.6);[o.col(C+d,y-6,48,8,BR,1) for d in(-50,-30,30,50)];o.r(C-58,y-62,34,9,BR,1.8,1.7);o.r(C+24,y-62,34,9,BR,1.8,1.7);o.fro(C-58,y-60,34,12,BR,(180,96,70));o.fro(C+24,y-60,34,12,BR,(180,96,70))
  o.gen(C-10,y-6,BR,1.35,calca=BR);o.e(C-10,y-35,6,7,LT,1.4,1.2);o.e(C-12,y-36,1,1.4,PR,0,0);o.e(C-8,y-36,1,1.4,PR,0,0);o.gen(C+10,y-6,VM,1.35,calca=VM);o.e(C+10,y-35,6,7,CO,1.4,1.2);o.e(C+8,y-36,1,1.4,PR,0,0);o.e(C+12,y-36,1,1.4,PR,0,0);[o.cip(q,b,66,10) for q in(8,W-8)];[o.e(q,b-7,9,7,(130,150,96),2,1.4) for q in(26,W-26)]
@ob('90-termas-romanas')
def _(o,b,C,W):
  P=(236,206,154);o.par(18,b-118,W-36,102,P,'bloco');o.r(10,b-130,W-20,14,CR,2.8,2.2);[o.e(q,b-130,r,r*.76,(206,120,86),4.4,2.3,180,360) or [o.l([(q+r*u*math.cos(t*math.pi/12),b-130-r*.76*math.sin(t*math.pi/12)) for t in range(7)],1,(150,76,54)) for u in(-.7,-.3,.3,.7)] or o.e(q,b-130-r*.76,7,4,CR,1.2,1.4) for q,r in((82,48),(W-82,48),(C,64))];o.e(C,b-150,10,9,IN,1.4,1.5);n=7
  for i in range(n):
    q=26+i*(W-52-44)/(n-1);o.arco(q-3,b-106,50,94,CR,1.8,1.8);o.arco(q+1,b-102,42,90,(70,130,150),1.4,1.3);o.r(q+3,b-56,38,8,(120,176,190),0,0)
    if i%2==0:est(o,q+22,b-24,1.6,(240,230,206));o.r(q+13,b-26,18,8,CR,1,1.2)
  o.cols(22,W-22,8,b-16,90,10,CR,1);o.r(8,b-18,W-16,18,CR,2.6,2.1);o.p([(26,b-3),(38,b-15),(W-38,b-15),(W-26,b-3)],(110,196,206),2,1.8);[o.l([(56+i*46,b-11+(i%2)*4),(74+i*46,b-11+(i%2)*4)],1.6,(226,246,248)) for i in range(int((W-110)//46)+1)]
  for q,c in((78,PL),(130,(150,100,70)),(C+4,PL),(W-120,(176,122,86)),(W-70,PL)):o.e(q,b-12,4.4,4.8,c,1.2,1.1);o.e(q,b-16,4.6,2.6,(66,44,36),.8,.8);o.p([(q-6,b-3),(q-5,b-8),(q+5,b-8),(q+6,b-3)],c,1,1)
  [o.e(q+d,b-32-e,5+e*.12,4+e*.1,(240,244,244),1.8,.9) for q in(104,C-30,W-92) for d,e in((0,0),(6,11))];o.gen(18,b,BR,1.3,calca=BR);o.gen(W-18,b,(200,90,80),1.3,calca=(200,90,80));[o.vas(q,b-18,.0001) for q in()];o.ban(C,b-184,26,VM)
@ob('90-palacio-arabe')
def _(o,b,C,W):
  P=(222,158,108);V=(60,130,120);o.par(16,b-150,W-32,150,P,'bloco',soco=PE);[o.p([(18+i*20,b-148),(18+i*20,b-158),(23+i*20,b-158),(23+i*20,b-166),(31+i*20,b-166),(31+i*20,b-158),(36+i*20,b-158),(36+i*20,b-148)],P,1.6,1.6) for i in range(int((W-40)//20)+1)];o.r(14,b-150,W-28,8,V,1.8,1.8)
  for q in(C-86,C+86):o.par(q-26,b-216,52,66,cla(P,.12),'');[o.arco(q-19+k*21,b-206,16,40,CR,1.2,1.4) or o.arco(q-16+k*21,b-203,10,36,IN if k else NO,.8,1) for k in(0,1)];o.r(q-31,b-224,62,10,V,2,1.9);[o.r(q-29+k*16,b-233,10,10,P,1.4,1.5) for k in range(4)];o.ban(q,b-230,30,(VM,AM)[q>C])
  o.par(C-52,b-196,104,46,cla(P,.2),'');o.r(C-57,b-203,114,9,V,1.8,1.8);[o.arco(C-44+k*22.4,b-190,17,36,CR,1.2,1.3) or o.arco(C-41.4+k*22.4,b-187,11.8,32,(90,150,190),.8,.9) for k in range(4)];o.cup(C,b-204,38,34,(226,176,80),5)
  def fer(X,Y,w,h,c,l=1.7):o.p([(X+w*.12,Y+h),(X+w*.12,Y+w*.62),(X+w*.02,Y+w*.44)]+[(X+w/2-w*.48*math.cos(math.pi*k/12),Y+w*.4-w*.4*math.sin(math.pi*k/12)) for k in range(13)]+[(X+w*.98,Y+w*.44),(X+w*.88,Y+w*.62),(X+w*.88,Y+h)],c,1.6,l)
  for i in range(8):
    if i in(3,4):continue
    q=30+i*(W-60-36)/7;o.r(q-5,b-132,46,8,BR,.8,1.1);[o.p([(q-3+k*10,b-125),(q+2+k*10,b-131),(q+7+k*10,b-125)],V,.4,.7) for k in range(4)];fer(q-4,b-118,44,112,BR);fer(q+1,b-112,34,106,(110,72,56),1.4);[o.p([(q+18-17*math.cos(a),b-98-15*math.sin(a)),(q+18-22*math.cos(a),b-98-20*math.sin(a)),(q+18-22*math.cos(a+.2),b-98-20*math.sin(a+.2)),(q+18-17*math.cos(a+.2),b-98-15*math.sin(a+.2))],(200,80,66),.4,.5) for a in(.3,.75,1.2,1.65,2.1,2.55)];(o.gen(q+18,b-4,(BR,VM,TQ,0,0,OC,BR,LL)[i],1.35) if i%2==0 else (o.l([(q+18,b-108),(q+18,b-92)],1,PR),o.p([(q+12,b-80),(q+18,b-92),(q+24,b-80),(q+18,b-68)],AM,1.4,1.4)))
  o.par(C-46,b-146,92,146,cla(P,.3),'');o.r(C-46,b-146,92,7,V,1.2,1.4);fer(C-38,b-132,76,132,BR,2);fer(C-30,b-122,60,122,V,1.7);[o.p([(C-18+(k%4)*12,b-86-(k//4)*10),(C-12+(k%4)*12,b-92-(k//4)*10),(C-6+(k%4)*12,b-86-(k//4)*10),(C-12+(k%4)*12,b-80-(k//4)*10)],(AM,BR)[(k+k//4)%2],.4,.6) for k in range(7) if (k%4)<4];o.r(C-17,b-68,34,68,(110,66,46),1.6,1.6);o.l([(C,b-67),(C,b-1)],1.3);[o.e(C+s*(4+j*8),b-q,1.5,1.5,LT,.4,.6) for s in(-1,1) for j in(0,1) for q in(12,28,44,58)]
  o.e(C,b-3,52,6,CR,1.8,1.7);o.e(C,b-5,45,4,AG,1,1.1);o.ll([(C,b-5),(C,b-16)],2.4,CR,1.2);[o.ll([(C,b-16),(C+s*8,b-24),(C+s*16,b-6)],1.4,(226,244,250),.5) for s in(-1,1)];[palm(o,q,b,132,1.5) for q in(10,W-10)]
@ob('90-ponte-em-arcos')
def _(o,b,C,W):
  P=(226,200,152);agua(o,3,b-6,W-6,18);y=b-118;n=4;ww=(W-12)/n
  o.r(6,y-4,W-12,16,cla(P,.2),2.4,2.1)
  for i in range(n):
    x=6+i*ww;p=13;m=x+ww/2;r=ww/2-p;o.p([(x,y+10),(x+ww,y+10),(x+ww,b-2),(x+ww-p,b-2),(x+ww-p,y+20+r*.96)]+[(m+r*math.cos(math.pi*k/16),y+20+r*.96-r*.96*math.sin(math.pi*k/16)) for k in range(1,16)]+[(x+p,y+20+r*.96),(x+p,b-2),(x,b-2)],P,3.6,2.3);[o.l([(m+r*math.cos(a),y+20+r*.96-r*.96*math.sin(a)),(m+(r+9)*math.cos(a),y+20+r*.96-(r*.96+9)*math.sin(a))],1.1,(166,134,88)) for a in[math.pi*k/11 for k in range(1,11)]]
  for i in range(1,n):x=6+i*ww;o.p([(x-17,b-2),(x-10,b-46),(x,b-52),(x+10,b-46),(x+17,b-2)],cla(P,.25),3,2);o.r(x-15,y+16,30,24,CR,1.8,1.7);o.e(x,y+28,8,8,LT,1.8,1.5);o.r(x-19,y-18,38,30,cla(P,.3),2.4,2);poste(o,x,y-18,40)
  bals(o,10,W-10,y-3,CR,11);[o.gen(q,y-1,c,1.0) for q,c in()];[o.gen(q,y-3-0,c,1.35) for q,c in((40,VM),(56,AZ),(150,OC),(C+46,LL),(W-60,TQ))];o.bic(C-52,y-4,1.1,VM);bals(o,10,W-10,y+4,CR,0) if 0 else None;o.r(8,y-2,W-16,7,CR,1.8,1.8);o.bar(6+ww*.5,b+2,.7,VM);X=6+ww*2.5;o.p([(X-34,b-9),(X+34,b-9),(X+26,b+3),(X-26,b+3)],(70,110,150),2.2,1.8);[o.gen(X+d,b-8,c,.95) for d,c in((-14,AM),(2,VM),(17,VD))];o.l([(X-29,b-4),(X+29,b-4)],1.6,CR);[o.e(6+ww*1.5+d,b-4,6,3.6,BR,1.4,1.2) or o.e(6+ww*1.5+d-5,b-9,2.8,2.8,VE,.8,1) for d in(-14,10)];[o.e(q,b-3,14,7,VE,2.4,1.5) for q in(12,W-12)]
@ob('90-palacio-itamaraty')
def _(o,b,C,W):                                       # Palácio Itamaraty: arcada alta de concreto solta em volta da caixa de vidro, no meio do espelho d'água
  K=(206,190,160);T=b-168;P=b-12;n=12;w=(W-24)/n
  o.r(12,T+6,W-24,P-T-6,(48,58,74),1,1.8);o.r(38,T+34,W-76,P-T-34,(66,84,104),1.6,1.8);m=20
  for i in range(m):
    for k in range(3):o.r(41+i*(W-82)/m,T+38+k*39,(W-82)/m-2.2,35,IN if (i*5+k*3)%9==4 else ((108,150,176),(84,124,152),(134,176,196))[(i+k)%3],.7,.8)
  o.r(12,T+8,W-24,20,(150,136,112),.8,0)
  A=[(12-4.6,T+4),(12-4.6,P+2)];h=3.8                 # a arcada é uma peça só: arcos plenos que descem em pilares finos até a água
  for i in range(n):
    x=12+i*w;r=w/2-h;cx=x+w/2;y=T+15+r;A+=[(x+h+.8,P+2),(x+h,y+10)]+[(cx-r*math.cos(math.pi*k/14),y-r*math.sin(math.pi*k/14)) for k in range(15)]+[(x+w-h,y+10),(x+w-h-.8,P+2)]
  o.p(A+[(12+n*w+4.6,P+2),(12+n*w+4.6,T+4)],K,2.4,1.9)
  o.r(6,T-6,W-12,15,cla(K,.12),3,2.3);o.l([(12,T+3),(W-12,T+3)],1,esc(K,.7))
  agua(o,3,b-13,W-6,14);[o.l([(12+i*w-3,b-9),(12+i*w+3,b-9)],1.2,(214,196,160,150)) for i in range(n+1)]
  o.p([(C-20,b),(C-13,b-13),(C+13,b-13),(C+20,b)],(232,224,206),1.8,1.7)
  for x,s in((62,1),(W-58,1.1)):                      # ilhas de jardim
    o.e(x,b-9,30*s,6,(96,128,88),1.6,1.6);[o.e(x+d*s,b-15-e*s,7*s,6*s,c,1.6,1.3) for d,e,c in((-16,0,VE),(-5,4,VD2),(7,2,VE),(17,0,VD2))];[o.l([(x+d*s,b-16),(x+d*s*1.4,b-34*s)],2,VE) for d in(-9,-3,3,9)]
  X=C+82;o.e(X,b-20,12,12,(240,240,236),3,1.9);[o.l([(X+12*math.cos(a)*q,b-20+12*math.sin(a)*q) for q in(.15,.95)],2.4,(110,120,130)) for a in(-2.3,-.8,.5,1.7,2.9)];o.e(X-2,b-21,4,4,(110,120,130),1,.8)
  for x,c in((C-6,NO),(C+7,VM)):o.gen(x,b-2,c,1.1)
@ob('90-panteao-da-patria')
def _(o,b,C,W):                                       # Panteão da Pátria: a pomba de mármore, duas asas que se cruzam, com a rampa e a Pira da Liberdade
  M=(246,246,242);h=178;x0,w=62,268;q=lambda u,v:(x0+u*w,b-14-h+v*h)
  for x,s in((30,1.3),(356,1.5)):arv(o,x,b,s)
  o.p([(16,b),(14,b-60),(18,b-104),(28,b-138),(38,b-150),(36,b-110),(38,b-60),(42,b)],cla(CO,.55),3,2);o.p([(28,b-150),(24,b-162),(32,b-160),(34,b-178),(43,b-162),(41,b-150)],LJ,2,1.6);o.e(34,b-154,4,5,AM,1,.8)
  def asa(P,c,f):
    o.p([q(*a) for a in P],c,4,2.4);L=Image.new('L',o.im.size);D=ImageDraw.Draw(L);ox=getattr(o,'ox',0);D.polygon([((x+ox)*S,y*S) for x,y in[q(*a) for a in P]],fill=255);k=o.im.copy()
    for i in range(1,11):y=b-14-h+i*h/11;o.l([(x0-10,y),(x0+w+10,y)],.9,(176,180,182,190))
    for i in range(-2,24):x=x0+i*13;o.l([(x,b-14-h),(x+f*h*.18,b-14)],.8,(186,190,192,150))
    k.paste(o.im,(0,0),L);o.im=k
  asa([(0,.05),(.1,.055),(.2,.1),(.3,.18),(.42,.32),(.72,1),(.55,1)],cla(CO,.6),1)
  asa([(.375,0),(.46,.02),(.58,.09),(.7,.16),(.82,.2),(.92,.2),(1,.17),(.8,1),(.655,1)],M,-1)
  for y,a in((b-14-h*.05,0),):o.p([q(.375,0),q(.655,1),q(.63,1),q(.372,.05)],esc(CO,.86),.8,1)
  X=q(.72,1)[0];o.r(X-15,b-48,30,34,(60,74,90),1.4,1.8);o.r(X-12,b-45,11,31,(214,92,72),1,1);o.r(X+1,b-45,11,31,(110,150,190),1,1)
  o.r(70,b-14,W-92,14,(226,222,212),2,2);o.p([(X-22,b-14),(X+22,b-14),(X+78,b),(X-4,b)],(240,236,226),2,1.9);[o.l([(X-20+k*4,b-11+k*4),(X+34+k*14,b-11+k*4)],1,(184,178,164)) for k in range(3)]
  for x,s,f in((92,1.15,None),(128,.95,AM),(166,.9,None)):arb(o,x,b,s,VE,f)
  for x,c in((X-34,NO),(X+34,VM),(X-52,AZ)):o.gen(x,b,c,1.1)
