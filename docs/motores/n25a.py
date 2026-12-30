from kit2 import *
@ob('25-padaria')
def _(o,b,C,W):
  x=46;w=W-92;o.par(x,b-150,w,150,(238,206,150),'',soco=PE);o.cha(x+w-44,b-168,20,42,TJ,1);o.tel(x,x+w,b-150,46,30,TE);o.cor(x,b-86,w,CR,1)
  o.fil(x+18,x+w-18,3,b-138,20,34,ven=VE,flor=1);o.sig(C-62,b-84,124);o.tol(x+4,b-66,w-8,14,TJ);o.vit(x+12,b-46,66,34,['pao','bague','bolo'],pr=1);o.prt(C-13,b,26,46,MD2,vid_=1);o.vit(C+26,b-46,66,34,['bolo','pao','bague'],pr=1)
  y=b-206;o.e(C,y+6,33,19,(204,134,62),6,2.4);[o.ll([(C+d-5,y+17),(C+d+6,y-5)],3,(250,224,170),1) for d in(-17,-3,11)]
  o.mes(26,b,TJ);o.vas(W-30,b,1.3);o.gen(W-52,b,AZ,1.05);o.it('bague',W-47,b-12,.8)
@ob('25-livraria')
def _(o,b,C,W):
  x=32;w=W-64;o.par(x,b-172,w,172,(150,62,66),'tij',soco=PE);o.cor(x,b-172,w,CR,1);o.r(C-46,b-190,92,13,CR,2,2)
  for i in range(7):o.r(C-38+i*11,b-190-14-i%3*3,9,16+i%3*3,(AZ,OC,VD,VM,LL,TQ,CR)[i],1.6,1.7);o.l([(C-36+i*11,b-190-6-i%3*3),(C-32+i*11,b-190-6-i%3*3)],1.2,LT)
  o.fil(x+16,x+w-16,4,b-156,22,38,arco=1,flor=1);o.sig(x+14,b-100,w-28,(44,60,70),LT,17);o.r(x+4,b-80,w-8,80,(52,72,66),3,2)
  o.vit(x+14,b-68,76,58,['livro'],LT,1,2,gente_=RO);o.prt(C-15,b,30,64,(120,70,44),vid_=1,m=LT);o.vit(x+w-90,b-68,76,58,['livro','caderno'],LT,1,2,gente_=OC)
  for q in(16,W-16):o.r(q-12,b-26,24,26,MD,1.6,1.7);[o.it('livro',q,b-y0,.85) for y0 in(3,14)]
@ob('25-cafe')
def _(o,b,C,W):
  x=52;w=W-104;o.par(x,b-150,w,150,(120,78,56),'tabua',soco=(74,52,44));o.cor(x,b-150,w,CR,1);o.fil(x+16,x+w-16,3,b-136,24,34,flor=1,luz=.6)
  X=C;y=b-160;o.p([(X-24,y-24),(X-20,y-4),(X-10,y+2),(X+10,y+2),(X+20,y-4),(X+24,y-24)],BR,4.6,2.3);o.e(X+27,y-14,8,8,BR,1.8,2);o.e(X+27,y-14,4,4,(120,78,56),.6,1);o.e(X,y-23,23,3.6,(92,56,38),1,1.4);[o.ll([(X+d,y-28),(X+d+3,y-32),(X+d-1,y-36),(X+d+2,y-39)],1.6,BR,1.2) for d in(-10,0,10)]
  o.sig(x+12,b-88,w-24,CR,MD2,15);o.tol(x+2,b-70,w-4,13,VD);o.vit(x+12,b-50,w*.52,40,['cafe','bolo','pao'],pr=1,gente_=VM);o.prt(x+w-44,b,28,48,VE,vid_=1)
  o.mes(27,b,VD);o.mes(W-27,b,VD)
@ob('25-mercado')
def _(o,b,C,W):
  o.par(20,b-92,W-40,92,(232,226,206),'painel',soco=VE);o.r(14,b-106,W-28,20,VD,2.6,2.2);o.r(C-70,b-126,140,34,CR,3,2.3);o.l([(C-30,b-108),(C+50,b-108)],4,VE)
  X=C-50;o.ll([(X-14,b-118),(X-8,b-117),(X-5,b-105),(X+9,b-105),(X+12,b-114),(X-7,b-114)],2,VM);o.e(X-3,b-100,2.4,2.4,PR,.6,1);o.e(X+7,b-100,2.4,2.4,PR,.6,1)
  o.vit(32,b-76,98,60,['lata','garrafa','fruta','frasco'],FE,1.05,2,gente_=RO);o.r(C-32,b-76,64,76,FE,2,2);vid(o,C-28,b-72,56,72,2,1);o.vit(W-130,b-76,98,60,['pao','verde','lata','garrafa'],FE,1.05,2,gente_=AZ)
  for q in(44,W-92):
    o.p([(q,b),(q+3,b-12),(q+45,b-12),(q+48,b)],MD,1.8,1.7);[o.e(q+7+i*6.8,b-13,3.8,3.6,(VM,LJ,AM,VD2,VM,LJ)[i],1,1) for i in range(6)]
  o.gen(C+44,b,OC,1.15);o.ll([(C+54,b-14),(C+58,b-4),(C+70,b-4),(C+73,b-13),(C+56,b-13)],1.6,CO);o.e(C+60,b-1.6,1.8,1.8,PR,.4,.8);o.e(C+68,b-1.6,1.8,1.8,PR,.4,.8)
@ob('25-escola')
def _(o,b,C,W):
  o.par(16,b-116,W-32,116,(232,186,116),'tij',soco=PE);o.tel(16,C-34,b-116,26,14,TE);o.tel(C+34,W-16,b-116,26,14,TE);o.par(C-38,b-158,76,158,CR,'',soco=PE);o.agu(C-38,C+38,b-158,26,TE,CR,oit=BC)
  o.r(C-13,b-202,26,22,CR,2,2);o.arco(C-8,b-199,16,18,PT);o.p([(C-5,b-184),(C-3.4,b-193),(C+3.4,b-193),(C+5,b-184)],LT,1.4,1.4);o.p([(C-18,b-201),(C,b-218),(C+18,b-201)],TE,2.4,2)
  o.rel(C,b-136,15);o.sig(C-30,b-114,60)
  for s in(0,1):
    x0=26 if s==0 else C+48;[o.jl(x0+k*24,yy,17,30,BR,luz=(k+q)%2) for q,yy in enumerate((b-102,b-54)) for k in range(3)]
  o.r(C-24,b-92,48,5,CR,1.4,1.6);o.prt(C-18,b-8,36,60,(170,62,56),1,BR,1);o.esa(C,b,84,2);o.ban(28,b-126,42,VD);o.bic(40,b,.85,AZ)
  for i,c in enumerate((AZ,VM,OC)):o.gen(C+46+i*17,b,c,.86);o.r(C+40+i*17,b-15,4,7,(VM,AM,VD)[i],.8,1)
  arv(o,W-16,b,1.05)
@ob('25-farmacia')
def _(o,b,C,W):
  x=38;w=W-76;o.par(x,b-168,w,168,(240,240,230),'',soco=VE);o.cor(x,b-168,w,VD,1);o.fil(x+18,x+w-18,4,b-150,22,36,m=CR,ven=VD2);o.cor(x,b-98,w,VD);o.sig(x+44,b-92,w-54,BR,VE,17)
  X=x+24;o.e(X,b-84,18,18,VE,2.4,2.2);o.r(X-4,b-96,8,24,BR,1.4,1.4);o.r(X-12,b-88,24,8,BR,1.4,0);o.r(X-4,b-96,8,24,BR,1.4,0)
  o.vit(x+12,b-64,70,52,['frasco','lata'],VE,1,1,fu=(232,246,236));o.prt(C-16,b,32,60,VD,vid_=1,dup=1,m=BR);o.vit(x+w-82,b-64,70,52,['frasco','bala'],VE,1,1,fu=(232,246,236),gente_=BR)
  o.r(W-24,b-112,3,112,FE,.8,1.4);o.r(W-36,b-128,27,27,VE,2.4,2);o.r(W-25.5,b-125,6,21,(180,240,190),1.2,0);o.r(W-33,b-117.5,21,6,(180,240,190),1.2,0);o.vas(20,b,1.3);o.gen(30,b,RO,1.05)
@ob('25-oficina')
def _(o,b,C,W):
  o.par(16,b-104,W-32,104,(196,112,66),'tij',soco=C2);o.r(10,b-114,W-20,13,FE,2.4,2.1);o.sig(24,b-136,120,AM,PR,22)
  X=W-52;o.e(X,b-128,14,14,CO,3,2.2);[o.r(X+17*math.cos(a)-3.4,b-128+17*math.sin(a)-3.4,6.8,6.8,CO,1.2,1.5) for a in[i*math.pi/4 for i in range(8)]];o.e(X,b-128,12,12,CO,2,0);o.e(X,b-128,5,5,PR,1,1.4)
  o.r(24,b-92,140,92,(58,54,60),2.4,2.2);o.r(26,b-90,136,14,CO,1,1.4);[o.l([(27,b-87+i*4),(161,b-87+i*4)],.9,C2) for i in range(3)]
  o.r(60,b-26,5,26,AM,1,1.5);o.r(128,b-26,5,26,AM,1,1.5);o.r(50,b-30,94,5,AM,1.2,1.6);o.car(96,b-30,1.45,VM);o.gen(98,b,AZ,.95);[o.it(k,34+i*13,b-52,.9) for i,k in enumerate(('chave','ferro'))]
  for i in range(3):o.e(40,b-6-i*8,12,5,PR,1.6,1.6);o.e(40,b-7-i*8,5,2,C2,.6,.9)
  o.prt(178,b,22,54,FE,vid_=1);o.jl(212,b-60,26,24,BR);[o.e(214+i*13,b-9,9,9,PR,1.6,1.7) or o.e(214+i*13,b-9,4,4,CO,1,1) for i in range(3)]
@ob('25-restaurante')
def _(o,b,C,W):
  x=54;w=W-108;o.par(x,b-186,w,186,(178,70,66),'tij',soco=PE);o.agu(x,x+w,b-186,34,(120,60,52),CR,oit=(178,70,66));o.dis(C,b-198,14);o.ll([(C-4,b-200),(C-4,b-190)],1.8,FE,1);[o.ll([(C-4+d,b-206),(C-4+d,b-200)],.9,FE,.8) for d in(-2.2,0,2.2)];o.ll([(C+4,b-206),(C+4,b-190)],1.6,FE,1)
  o.cor(x,b-172,w,CR,1);[o.sal(x+16+i*58,b-160,46,44,CR,n=2) for i in range(3)];o.bal(x+8,b-108,w-16,11);[o.e(x+16+i*13,b-119,4,3.4,VD2 if i%2 else VE,1,1.1) for i in range(13)]
  o.sig(x+26,b-96,w-52,(60,40,40),LT,17);o.tol(x+4,b-76,w-8,14,VM);o.sal(x+14,b-54,66,42,LT,n=2,c=(VD,OC));o.prt(C-15,b,30,54,(92,50,42),1,LT,1);o.sal(x+w-80,b-54,66,42,LT,n=2,c=(LL,AZ))
  poste(o,16,b,74);o.mes(W-28,b,VM);o.vas(42,b,1.1);o.vas(x+w-86+94-14+0,b,1.0) if 0 else None
@ob('25-cinema-de-bairro')
def _(o,b,C,W):
  x=24;w=W-48;o.par(x,b-160,w,160,(172,58,74),'',soco=NO);o.p([(x-4,b-158),(x-4,b-172),(C-52,b-172),(C-52,b-190),(C-34,b-190),(C-34,b-204),(C+34,b-204),(C+34,b-190),(C+52,b-190),(C+52,b-172),(x+w+4,b-172),(x+w+4,b-158)],LT,3.4,2.3)
  o.e(C,b-178,17,17,FE,2.4,2.1);[o.e(C+9.5*math.cos(a),b-178+9.5*math.sin(a),3.6,3.6,CR,.8,1) for a in[i*2*math.pi/5 for i in range(5)]];o.e(C,b-178,2.4,2.4,CR,.6,.9)
  [o.r(q,b-150,11,58,LT,1.6,1.7) for q in(x+14,x+34,x+w-45,x+w-25)];o.fil(C-34,C+34,2,b-146,24,42,arco=1,luz=1)
  o.p([(x-8,b-62),(x+4,b-88),(x+w-4,b-88),(x+w+8,b-62)],CR,3.4,2.3);[o.l([(x+18,b-80+i*7),(x+w-18,b-80+i*7)],2.4,VM if i==0 else MD2) for i in range(2)];[o.e(x-2+i*(w+4)/15,b-60,3.2,3.2,AM,.9,1.1) for i in range(16)]
  for q,c in((x+10,AZ),(x+w-46,OC)):o.r(q,b-52,36,44,LT,1.8,1.8);o.r(q+3,b-49,30,38,NO,1,1);o.e(q+18,b-34,8,8,c,1.6,1.1);o.p([(q+6,b-12),(q+18,b-28),(q+30,b-12)],esc(c,.7),1,1)
  o.r(C-34,b-54,20,54,CR,1.6,1.8);o.r(C-31,b-46,14,18,IN,.8,1.1);o.gen(C-24,b-28,VM,.72);[o.prt(C-9+i*22,b,19,50,(110,40,54),0,LT,1) for i in range(2)];o.gen(18,b,AZ,1.05);o.gen(W-16,b,RO,.95)
@ob('25-correios')
def _(o,b,C,W):
  x=46;w=W-92;o.par(x,b-138,w,138,(240,202,96),'',soco=AZ);o.cor(x,b-138,w,CR,1);o.fro(C-44,b-138,88,30,CR,AZ);y=b-160;o.r(C-13,y-3,26,16,BR,1.6,1.7);o.l([(C-13,y-3),(C,y+6),(C+13,y-3)],1.5,PR)
  o.fil(x+16,x+w-16,5,b-122,20,32,arco=1);o.cor(x,b-76,w,AZ);o.sig(x+20,b-72,w-40,AZ,AM,15);o.vit(x+12,b-50,74,36,['pacote','carta'],AZ,1,1,gente_=AZ);o.prt(C-15,b,30,52,AZ,vid_=1,dup=1);o.vit(x+w-86,b-50,74,36,['carta','pacote'],AZ,1,1)
  X=22;o.r(X-12,b-46,24,40,AM,2.6,2.1);o.e(X,b-46,12,9,AM,2,2,180,360);o.r(X-7,b-42,14,3.4,PR,.6,1);o.r(X-8,b-34,16,11,AZ,1,1.2);o.r(X-9,b-6,18,6,AZ,1,1.5);o.bic(W-24,b,1.1,AM);o.cxs(W-48,b,((0,0),(0,12)),MD,11)
@ob('25-floricultura')
def _(o,b,C,W):
  x=34;w=W-68;o.par(x,b-88,w,88,(196,220,190),'tabua',soco=VE);o.r(x-6,b-100,w+12,14,VE,2.6,2.1);o.sig(C-58,b-122,116,CR,(200,90,120),18)
  for X in(C-76,C+76):[o.e(X+8*math.cos(a),b-112+8*math.sin(a),5.6,5.6,RS,1.8,1.4) for a in[i*math.pi/3 for i in range(6)]];o.e(X,b-112,4.6,4.6,AM,1.2,1.2)
  o.tol(x-2,b-82,w+4,15,RS);o.vit(x+10,b-60,80,46,['flor','vaso'],BR,1.05,1,fu=(236,246,226),gente_=VD);o.prt(C-14,b,28,56,(200,90,120),vid_=1,m=BR);o.vit(x+w-90,b-60,80,46,['flor','flor','vaso'],BR,1.05,1,fu=(236,246,226))
  for q0 in(8,W-50):
    for r_ in range(2):o.r(q0+r_*4,b-9-r_*11,40-r_*8,10,MD,1.4,1.6);[o.vas(q0+8+r_*4+k*11,b-8-r_*11,.62,(TE,AZ,OC)[k%3],(RO,AM,LL,BR)[(k+r_)%4]) for k in range(3)]
  [o.vas(q,b,.95,TE,c) for q,c in((x+98,LL),(x+w-98,AM))]
@ob('25-armazem')
def _(o,b,C,W):
  x=24;w=W-48;o.par(x,b-112,w,112,(176,92,66),'tij',soco=PE);o.p([(x,b-112),(C,b-172),(x+w,b-112)],(176,92,66),3,2.2);o.agu(x,x+w,b-112,60,FE,CR,8);o.e(C,b-142,13,13,CR,2,2);o.e(C,b-142,9,9,VI,1.4,1.3);o.l([(C-9,b-142),(C+9,b-142)],1.4,CR);o.l([(C,b-151),(C,b-133)],1.4,CR)
  o.r(C-2,b-186,4,20,MD2,1,1.6) if 0 else None;o.sig(C-56,b-116,112,CR,MD2,17);o.r(C-48,b-88,96,88,(60,44,38),2.4,2.2);o.cxs(C-40,b,((0,0),(15,0),(7,14),(30,0)),MD,14);o.gen(C+22,b,AZ,1.25);[o.e(C+40,b-7-i*0,8,9,(206,176,120),2,1.6) for i in range(1)]
  for s in(-1,1):
    X=C+s*50-(38 if s>0 else 0)+(0 if s>0 else 0);X=C-86 if s<0 else C+48
    o.r(X,b-90,38,90,MD,2.4,2);[o.l([(X+3+i*7,b-88),(X+3+i*7,b-2)],.9,MD2) for i in range(5)];o.ll([(X+3,b-86),(X+35,b-46),(X+3,b-6)],3,CR,1.4)
  o.r(C-90,b-94,180,4,FE,1,1.5);[o.jl(q,b-70,18,26,CR) for q in(x+6,x+w-24)] if w>240 else 0;o.r(W-44,b-22,20,22,MD,3,1.8);[o.l([(W-44,b-q),(W-24,b-q)],1.6,FE) for q in(6,16)];o.r(10,b-22,20,22,MD,3,1.8);[o.l([(10,b-q),(30,b-q)],1.6,FE) for q in(6,16)]
@ob('25-papelaria')
def _(o,b,C,W):
  x=40;w=W-80;o.par(x,b-150,w,150,(92,142,190),'',soco=NO);o.cor(x,b-150,w,CR,1);o.fil(x+20,x+w-20,4,b-134,22,34,flor=0,ven=CR);o.sig(x+12,b-86,w-24,CR,AZ,17)
  y=b-168;o.p([(C-78,y-7),(C+44,y-7),(C+44,y+8),(C-78,y+8)],AM,3,2.2);o.l([(C-76,y-1.6),(C+42,y-1.6)],1.2,esc(AM,.7));o.l([(C-76,y+3.6),(C+42,y+3.6)],1.2,esc(AM,.7));o.p([(C+44,y-7),(C+70,y+.5),(C+44,y+8)],CR,2,2.1);o.p([(C+61,y-2.4),(C+70,y+.5),(C+61,y+3.4)],PR,.8,1);o.r(C-90,y-7,10,15,RS,2,2);o.r(C-81,y-8,7,17,CO,1.4,1.8)
  o.tol(x+2,b-66,w-4,13,AZ);o.vit(x+12,b-48,74,36,['caderno','livro'],CR,1,1);o.prt(C-15,b,30,48,NO,vid_=1,m=CR);o.vit(x+w-86,b-48,74,36,['caderno','caderno','livro'],CR,1,1,gente_=OC)
  X=20;[o.r(X-14+i*9,b-52-i%2*7,7,44+i%2*7,(VM,VD,AM)[i],1.4,1.6) or o.p([(X-14+i*9,b-52-i%2*7),(X-10.5+i*9,b-61-i%2*7),(X-7+i*9,b-52-i%2*7)],CR,1,1.4) for i in range(3)];o.r(X-17,b-20,32,20,CO,2.2,2);o.gen(W-22,b,VM,1);o.r(W-31,b-16,5,8,AZ,.8,1.1)
@ob('25-biblioteca-de-bairro')
def _(o,b,C,W):
  x=22;w=W-44;o.par(x,b-126,w,126,(236,216,172),'bloco',soco=PE);o.fro(x+6,b-126,w-12,42,CR,VE);y=b-146;o.p([(C-20,y-8),(C-3,y-3),(C-3,y+11),(C-20,y+6)],BR,1.6,1.7);o.p([(C+20,y-8),(C+3,y-3),(C+3,y+11),(C+20,y+6)],BR,1.6,1.7);[o.l([(C+s*17,y-2+k*4),(C+s*6,y+1+k*4)],.9,MD2) for s in(-1,1) for k in range(3)]
  o.cor(x,b-122,w,CR,1)
  for i in range(4):
    X=x+15+i*(w-30-30)/3
    o.arco(X-3,b-106,36,48,CR,1.6,1.8);o.arco(X,b-103,30,45,IN,1,1.2);[o.it('livro',X+8+k*13,b-59-j*14,.9) for j in range(2) for k in range(2)];o.l([(X+15,b-102),(X+15,b-59)],1.6,CR);o.r(X-4,b-58,38,4,CR,1,1.4)
  [o.sal(q,b-46,48,32,CR,n=2,c=(VM,AZ)) for q in(x+16,x+w-64)];o.prt(C-17,b-6,34,46,VE,1,CR,1);o.esa(C,b,80,2,3);o.gen(C+44,b,RO,1);arb(o,16,b,1.1);arb(o,W-16,b,1.1,VE,RO)
@ob('25-centro-comunitario')
def _(o,b,C,W):
  o.par(20,b-92,W-40,92,(226,150,92),'tabua',soco=PE);o.p([(8,b-92),(8,b-104),(C,b-122),(W-8,b-140),(W-8,b-126),(C,b-106)],TQ,3,2.3);o.p([(30,b-92),(C,b-106),(W-30,b-122),(W-30,b-92)],VZ,1.6,1.8);[o.l([(q,b-93),(q,b-97-(q-30)*.1)],1.6,CR) for q in range(56,W-36,26)]
  X=32
  for i,c in enumerate((VM,AM,VD,AZ,RX)):o.e(X+8+i*22,b-74,6,6,c,1.4,1.4);o.p([(X-1+i*22,b-54),(X+3+i*22,b-66),(X+13+i*22,b-66),(X+17+i*22,b-54)],c,1.4,1.4)
  o.l([(X+i*22-3,b-60) for i in range(6)],1.6,CR);o.sal(30,b-46,124,42,CR,n=5,c=(VD,OC,RS,AZ,LL),mob='');o.prt(168,b,34,58,(60,110,112),vid_=1,dup=1,m=CR);o.vit(214,b-58,42,34,['quadro','flor'],CR,1.1,0);arv(o,W-10,b,1);o.ban_(214,b,36);o.gen(12,b,RO,1.05)
@ob('25-loja-de-esquina')
def _(o,b,C,W):
  x=16;w=W-32;o.par(x,b-152,w,152,(84,158,160),'',soco=PE);o.p([(C-24,b-166),(C-18,b-176),(C+18,b-176),(C+24,b-166),(C+24,b),(C-24,b)],(236,214,166),4.4,2.3);o.cor(x,b-152,C-24-x,CR,1);o.cor(C+24,b-152,x+w-C-24,CR,1);o.cup(C,b-172,25,0.1,TE,0,0) if 0 else None
  o.rel(C,b-154,13);o.jl(C-10,b-132,20,34,CR,arco=1);o.bal(C-17,b-94,34,10)
  for x0 in(x+10,C+32):[o.jl(x0+k*26,b-134,18,34,CR,ven=None,flor=1,luz=k==1) for k in range(3)]
  o.sig(x+4,b-84,C-32-x,CR,TQ,14);o.sig(C+28,b-84,x+w-C-32,CR,TQ,14);o.tol(x,b-68,C-24-x,13,VM);o.tol(C+24,b-68,x+w-C-24,13,VM)
  o.vit(x+8,b-50,72,38,['roupa','vestido'],CR,1.15,0,gente_=OC);o.vit(C+32,b-50,72,38,['vaso','flor','quadro'],CR,1.15,0);o.r(C-22,b-88,44,5,CR,1.2,1.5);o.prt(C-15,b-5,30,68,(120,64,44),1,CR,1);o.esa(C,b,52,2,2.6);o.gen(C+40,b,LL,1)
@ob('25-confeitaria')
def _(o,b,C,W):
  x=38;w=W-76;P=(242,186,196);o.par(x,b-150,w,150,P,'',soco=(150,86,110));o.p([(x-6,b-148),(x+16,b-178),(x+w-16,b-178),(x+w+6,b-148)],(150,86,110),4.4,2.3)
  for i in range(12):o.e(x-2+i*(w+4)/11,b-148,10,8,BR,2.4,1.8,0,180)
  y=b-178;o.r(C-28,y-14,56,14,BR,2.4,2);o.r(C-20,y-26,40,13,RS,2.2,2);o.r(C-12,y-36,24,11,BR,2,1.9);[o.e(C-24+i*8,y-13,4.4,3.4,(150,86,110),1,1.1,0,180) for i in range(7)];o.e(C,y-39,4.4,4.4,VM,1.2,1.4)
  o.fil(x+20,x+w-20,3,b-132,24,36,arco=1,m=BR,flor=1,luz=.4);o.sig(x+16,b-84,w-32,BR,(150,86,110),16);o.tol(x+2,b-66,w-4,13,(150,86,110),BR);o.vit(x+10,b-48,70,36,['bolo','sorvete','bala'],BR,1,1,fu=(255,238,226));o.prt(C-14,b,28,48,(150,86,110),1,BR);o.vit(x+w-80,b-48,70,36,['bolo','bolo','bala'],BR,1,1,fu=(255,238,226),gente_=BR)
  o.mes(20,b,RS);o.vas(W-20,b,1.25,TE,BR)
@ob('25-mercearia')
def _(o,b,C,W):
  x=40;w=W-80;o.par(x,b-104,w,104,(150,176,96),'tabua',soco=PE);o.tel(x,x+w,b-104,46,34,TE);o.r(C-22,b-146,44,24,CR,2,2);o.p([(C-28,b-146),(C,b-164),(C+28,b-146)],TE,2.4,2);[o.it('garrafa',C-9+i*18,b-124,1.1) for i in range(2)];o.sig(x+14,b-98,w-28,CR,VE,17);o.tol(x-4,b-78,w+8,14,VD)
  o.vit(x+12,b-58,72,46,['lata','garrafa','frasco'],CR,1,1,gente_=OC);o.prt(C-14,b,28,56,VE,vid_=1);o.vit(x+w-84,b-58,72,46,['bala','lata','garrafa'],CR,1,1)
  for q,cs in((4,(VM,LJ,AM)),(W-44,(VD2,VM,VD))):
    for j,c in enumerate(cs):o.p([(q+j*2,b-j*12),(q+j*2,b-9-j*12),(q+40-j*2,b-9-j*12),(q+40-j*2,b-j*12)],MD,1.4,1.5);[o.e(q+7+j*2+i*8.6-j*.6*i,b-10-j*12,3.8,3.4,c,1,1) for i in range(4)]
@ob('25-bistro')
def _(o,b,C,W):
  x=60;w=W-120;o.par(x,b-164,w,164,(58,116,100),'',soco=NO);o.p([(x-4,b-162),(x+12,b-182),(x+w-12,b-182),(x+w+4,b-162)],SL,3.4,2.2);[o.r(q-9,b-180,18,16,CR,1.6,1.7) or o.jl(q-5,b-177,10,11,CR,luz=1,sob=0) for q in(C-34,C+34)]
  o.fil(x+18,x+w-18,3,b-148,20,38,arco=1,flor=0,luz=.6);o.bal(x+8,b-104,w-16,11);[o.e(x+14+i*12,b-115,4,3.4,(VE,VD2,RO)[i%3],1,1) for i in range(12)];o.sig(x+14,b-92,w-28,(30,44,44),LT,16)
  [o.tol(q,b-74,(w-8)/2,13,(170,56,60)) for q in(x+2,C+2)];o.sal(x+12,b-54,54,42,LT,n=2,c=(VM,CR));o.prt(C-13,b,26,54,(40,70,64),vid_=1,m=LT);o.sal(x+w-66+0,b-54,54,42,LT,n=2,c=(LL,OC));o.mes(28,b,(170,56,60));o.mes(W-28,b,(170,56,60))
@ob('25-creche')
def _(o,b,C,W):
  o.par(24,b-92,W-48,92,(250,222,130),'',soco=TQ);o.tel(24,C,b-92,30,34,VM);o.tel(C,W-24,b-92,30,34,AZ);o.sig(C-46,b-114,92,CR,VM,18)
  [o.e(C-30+i*15,b-119,6,6,c,1.6,1.5) for i,c in enumerate((VM,AM,VD,AZ,RX))]
  for i,(q,c) in enumerate(((46,VM),(84,VD),(W-84,AZ),(W-46,RX))):o.e(q,b-58,15,15,c,2.2,2);o.e(q,b-58,11,11,IN,1.2,1.2);o.it(('urso','cubo','robo','urso')[i],q,b-51,1)
  o.r(C-18,b-52,36,52,AZ,2.4,2);[o.e(C-18+i*9,b-52,4.6,4.6,(VM,AM,VD,RX,LJ)[i],1.2,1.2) for i in range(5)];o.prt(C-12,b,24,44,(224,120,70),1,BR);[o.p([(q+s_*4,b-20),(q+s_*7,b-26),(q+s_*4,b-28)],BR,.5,.7) for q,s_ in((40,1),(74,-1))]
  [o.r(34+i*13,b-34+i%2*3,10,10,(VM,AM,VD,AZ)[i],1.4,1.4) for i in range(4)];[o.gen(q,b,c,.72) for q,c in((36,VM),(56,AZ),(74,VD))]
  X=W-50;o.ll([(X-22,b),(X-10,b-36),(X+16,b-36),(X+28,b)],2.6,TQ);o.l([(X-4,b-36),(X-4,b-14)],1,PR);o.l([(X+10,b-36),(X+10,b-14)],1,PR);o.r(X-7,b-15,20,3,VM,.8,1.2);o.gen(X+3,b-12,OC,.7);o.cer(4,22,b,14);o.cer(W-20,W-4,b,14)
@ob('25-academia')
def _(o,b,C,W):
  o.par(16,b-146,W-32,146,(74,84,100),'painel',soco=PR);o.r(10,b-156,W-20,13,LJ,2.4,2.1);y=b-166
  o.r(C-34,y-3,68,6,CO,1.6,1.8);[o.r(C+s*38-(6 if s>0 else 4),y-13,10,26,PR,2.2,1.9) or o.r(C+s*49-(6 if s>0 else 2),y-9,8,18,VM,1.8,1.7) for s in(-1,1)]
  o.r(26,b-134,W-52,54,CR,2,2);o.r(29,b-131,W-58,48,(226,240,246),.8,1);[o.gen(56+i*44,b-84,(VM,VD,AZ,OC)[i],1.5) for i in range(4)];[o.ll([(56+i*44+s*5,b-96),(56+i*44+s*9,b-104),(56+i*44+s*7,b-114)],2,PL,1) for i in(0,2) for s in(-1,1)];[(o.ll([(48+i*44,b-116),(64+i*44,b-116)],2.4,FE,1),o.r(44+i*44,b-121,5,10,PR,1,1.1),o.r(63+i*44,b-121,5,10,PR,1,1.1)) for i in(0,2)];[(o.r(90+i*88,b-86,30,3.6,PR,1,1.1),o.ll([(117+i*88,b-86),(121+i*88,b-108),(112+i*88,b-108)],2.4,FE,1)) for i in(0,1)]
  [o.l([(q,b-130),(q,b-84)],1.8,CR) for q in(80,C,W-80)];o.sig(26,b-72,W-52,LJ,PR,16);o.vit(28,b-48,86,38,['halter','garrafa'],CR,1.2,1);o.prt(C-12,b,38,50,PR,vid_=1,dup=1,m=LJ);o.sal(W-106,b-48,76,38,CR,n=2,c=(LJ,TQ),mob='');o.gen(12,b,VM,1.15)
@ob('25-centro-esportivo')
def _(o,b,C,W):
  o.par(20,b-78,W-40,78,(70,140,120),'painel',soco=PE);o.p([(8,b-78)]+[(C-(C-8)*math.cos(math.pi*i/24),b-78-66*math.sin(math.pi*i/24)) for i in range(25)]+[(W-8,b-78)],CE,4.6,2.4);[o.l([(C+(C-14)*u,b-80),(C+(C-14)*u*.86,b-78-64*math.sqrt(max(0,1-(u*.86)**2)))],2.2,BR) for u in[-.9+.2*i for i in range(10)]]
  o.l([(C-(C-22)*math.cos(math.pi*i/24),b-78-36*math.sin(math.pi*i/24)) for i in range(25)],1.6,BR);o.sig(C-72,b-96,144,BR,VE,20)
  o.r(32,b-68,100,52,CR,2,2);o.r(35,b-65,94,46,(214,150,92),1,1);o.l([(38,b-25),(126,b-25)],1.4,BR);[o.l([(82,b-62+k*5),(82,b-59+k*5)],1.4,BR) for k in range(7)];o.gen(58,b-22,VM,1.15);o.gen(106,b-22,AZ,1.15);o.e(86,b-52,5,5,LJ,1.4,1.3)
  o.prt(C-20,b,40,62,(40,96,84),vid_=1,dup=1,m=BR)
  o.r(W-132,b-68,100,52,CR,2,2);o.r(W-129,b-65,94,46,(226,240,246),1,1);o.r(W-129,b-35,94,16,AG,1.4,1.1);[o.l([(W-127,b-30+k*5),(W-37,b-30+k*5)],1,VM if k%2 else BR) for k in range(3)];[o.e(W-110+i*30,b-34,3.4,3.6,PL,1,1.1) or o.p([(W-114+i*30,b-34),(W-113+i*30,b-39),(W-107+i*30,b-39),(W-106+i*30,b-34)],(VM,AZ,AM)[i],.8,1) for i in range(3)]
  arb(o,16,b,1.1);arb(o,W-14,b,1.1);o.bic(W-46,b,.8,VM)
@ob('25-mercado-coberto')
def _(o,b,C,W):
  o.par(20,b-88,W-40,88,(222,172,108),'tij',soco=PE);o.p([(10,b-88)]+[(C-(C-10)*math.cos(math.pi*i/24),b-88-52*math.sin(math.pi*i/24)) for i in range(25)]+[(W-10,b-88)],(84,120,108),4.6,2.4);o.p([(56,b-90)]+[(C-(C-56)*math.cos(math.pi*i/24),b-90-34*math.sin(math.pi*i/24)) for i in range(25)]+[(W-56,b-90)],VZ,1.6,1.7)
  [o.l([(C,b-90),(C+(C-58)*math.cos(math.pi*u/9),b-90-33*math.sin(math.pi*u/9))],1.6,CR) for u in range(1,9)];o.r(C-22,b-156,44,17,CR,2,2);[o.l([(C-16+i*8,b-153),(C-16+i*8,b-142)],2,MD2) for i in range(5)];o.p([(C-28,b-155),(C,b-167),(C+28,b-155)],(84,120,108),2,2);o.cor(20,b-88,W-40,CR,1)
  for i in range(5):
    X=30+i*(W-60-44)/4;o.arco(X-3,b-73,50,73,CR,2,1.9);o.arco(X,b-70,44,70,(90,62,50),1.4,1.3)
    if i==2:o.gen(X+14,b,RO,1.2);o.gen(X+30,b,AZ,1.2)
    else:
      o.tol(X+1,b-46,42,9,(VM,VD,0,AZ,LJ)[i]);o.r(X+2,b-16,40,16,MD,1.6,1.5);o.gen(X+22,b-13,(OC,LL,0,VD2,VM)[i],.85);[o.e(X+7+k*7.6,b-17,3.6,3.4,((VM,LJ),(VD2,VD),0,(CE,CO),(AM,LJ))[i][k%2],1,1) for k in range(5)]
@ob('25-hotel-pequeno')
def _(o,b,C,W):
  x=60;w=W-120;o.par(x,b-222,w,222,(122,160,200),'',soco=NO);o.p([(x-5,b-220),(x+13,b-244),(x+w-13,b-244),(x+w+5,b-220)],SL,3.6,2.2);o.r(C-32,b-240,64,16,CR,2,2);[o.p([(C-20+i*20+6*math.cos(a-1.57)*(1 if k%2==0 else .45),b-232+6*math.sin(a-1.57)*(1 if k%2==0 else .45)) for k,a in enumerate([j*math.pi/5 for j in range(10)])],AM,.8,1.1) for i in range(3)]
  for y in(b-208,b-152):o.fil(x+20,x+w-20,4,y,18,34,flor=0,luz=.35,m=CR);o.bal(x+10,y+40,w-20,10)
  o.cor(x,b-94,w,CR,1);o.r(x-13,b-206,16,86,NO,2.2,2);[o.r(x-9,b-201+i*15,8,10,AM,1,1) for i in range(5)];o.tol(C-34,b-74,68,14,VM);o.prt(C-17,b,34,58,(110,60,44),0,LT,1,1);o.sal(x+10,b-62,42,46,CR,n=1,c=(VM,));o.sal(x+w-52,b-62,42,46,CR,n=1,c=(VD,))
  o.p([(C-22,b),(C-17,b-3),(C+17,b-3),(C+22,b)],VM,.8,1.2);cip(o,38,b,48,8) if 0 else o.cip(34,b,54,8);o.cip(W-34,b,54,8);o.gen(W-58+4,b,OC,1);o.r(W-46,b-11,9,11,MD,1.2,1.3)
@ob('25-edificio-misto')
def _(o,b,C,W):
  x=46;w=W-92;o.par(x,b-266,w,266,(218,160,112),'tij',soco=PE);o.cor(x,b-266,w,CR,1);o.r(x+18,b-286,30,18,CO,1.8,1.8);[o.e(q,b-276,6,6,VE,1.6,1.4) for q in range(int(x+66),int(x+w-20),12)];o.r(x+60,b-275,w-76,5,MD,1,1.4)
  for k in range(4):
    y=b-252+k*44;o.fil(x+16,x+w-16,4,y,18,27,luz=.3,m=CR)
    for i in range(2):o.bal(x+12+i*(w-24)/2+2,y+32,(w-24)/2-6,9);[o.e(x+18+i*(w-24)/2+j*9,y+22,3.4,3,(VE,VD2,RO)[(j+k)%3],.9,1) for j in range(3 if (i+k)%2 else 0)]
  o.cor(x,b-74,w,CR);o.tol(x+2,b-66,w/2-16,12,TQ);o.tol(C+14,b-66,w/2-16,12,LJ);o.vit(x+8,b-48,56,38,['pao','cafe'],CR,.95,1);o.prt(C-13,b,26,60,(60,90,92),1,CR);o.vit(C+20,b-48,56,38,['livro','flor'],CR,.95,1);arv(o,22,b,1.3);o.gen(W-26,b,VM,1.05);o.bic(W-22,b,.8,AZ) if 0 else o.vas(W-14,b,1)
@ob('25-shopping-de-rua')
def _(o,b,C,W):
  n=5;w=(W-24)/n;r_=((226,120,110),(120,170,176),(230,190,110),(150,176,120),(176,140,190))
  for i in range(n):
    x=12+i*w;h=(88,98,84,100,90)[i];o.par(x,b-h,w,h,r_[i],('tij','','tabua','','tij')[i],soco=PE)
    if i%2:o.cor(x+2,b-h,w-4,CR)
    else:o.p([(x-1,b-h+2),(x-1,b-h-6),(x+w*.25,b-h-6),(x+w/2,b-h-17),(x+w*.75,b-h-6),(x+w+1,b-h-6),(x+w+1,b-h+2)],CR,2,2)
    o.sig(x+6,b-h+9,w-12,CR,esc(r_[i],.6),13);o.tol(x+2,b-58,w-4,12,(VM,TQ,LJ,VD,RX)[i]);o.vit(x+7,b-41,w-34,33,[('roupa','vestido'),('sapato','bota'),('bala','bolo'),('flor','vaso'),('disco','violao')][i],CR,1,0 if i in(0,) else 1);o.prt(x+w-22,b,16,40,esc(r_[i],.55),vid_=1,m=CR)
  o.gen(66,b,AZ,.95);o.gen(W-72,b,OC,.95);o.gen(C+6,b,VM,.9);o.vas(12,b,.8);o.vas(W-10,b,.8)
@ob('25-estacao-de-bairro')
def _(o,b,C,W):
  o.r(4,b-10,W-8,10,CO,2,2);y=b-10;x=C-62;o.par(x,y-86,124,86,(234,206,150),'',soco=(90,130,110));o.agu(x,x+124,y-86,42,(70,120,104),CR,10,oit=(234,206,150));o.rel(C,y-100,13);o.r(C-8,y-150,16,16,CR,1.6,1.7) if 0 else None
  o.fil(x+10,x+34,1,y-72,22,40,arco=1);o.fil(x+90,x+114,1,y-72,22,40,arco=1);o.prt(C-15,y,30,58,(60,100,84),1,CR,1);o.sig(C-30,y-80,60,(60,100,84),CR,12)
  for x0,x1 in((8,x-8),(x+132,W-8)):
    o.r(x0,y-72,x1-x0,7,(70,120,104),2,2)
    for i in range(int((x1-x0)//9)):o.p([(x0+i*9,y-65),(x0+4.5+i*9,y-59),(x0+9+i*9,y-65)],CR,.8,1.1)
    [o.r(q,y-65,5,65,(70,120,104),1.4,1.6) for q in(x0+8,x1-13)];[o.p([(q+2.5,y-50),(q+d,y-65),(q+d*.5,y-65)],LT,.6,.9) for q in(x0+8,x1-13) for d in(12,-9)]
  o.ban_(22,y,38);o.gen(30,y,VM,1.05);o.gen(50,y,AZ,1.05);o.r(W-62,y-40,28,18,(60,100,84),1.6,1.6);o.l([(W-56,y-31),(W-40,y-31)],2,CR);o.gen(W-48,y,OC,1.1);o.r(W-38,y-9,9,9,MD,1.2,1.3);o.l([(4,b-1),(W-4,b-1)],2,AM)
@ob('25-delegacia')
def _(o,b,C,W):
  x=18;w=W-36;o.par(x,b-126,w,126,(226,222,208),'',soco=NO);o.cor(x,b-126,w,NO,0);o.par(C-46,b-142,92,142,(64,96,146),'',soco=NO);o.cor(C-46,b-142,92,CR);o.p([(C+13*math.cos(a-1.57)*(1 if k%2==0 else .5),b-116+13*math.sin(a-1.57)*(1 if k%2==0 else .5)) for k,a in enumerate([j*math.pi/6 for j in range(10)])],LT,2,1.9);o.e(C,b-116,3.4,4.4,NO,1,1.2)
  o.sig(C-38,b-96,76,BR,NO,15)
  for x0 in(x+10,C+54):[o.jl(x0+k*28,yy,19,30,BR,luz=(k*2+q)%3==0) for q,yy in enumerate((b-110,b-58)) for k in range(3)]
  for q in(C-34,C+34):o.r(q-1,b-62,2,8,FE,.4,1);o.e(q,b-66,5,5.6,(150,200,250),1.4,1.4)
  o.prt(C-19,b-6,38,62,NO,0,CR,1,1);o.esa(C,b,78,2,3);o.car(50,b,1.2,BR);o.r(40,b-13,24,4,NO,.6,.8);o.r(44,b-32.6,8,3.6,VM,.8,1);o.r(52,b-32.6,8,3.6,AZ,.8,1);o.gen(W-50,b,(64,96,146),1.15);o.ban(W-22,b,86,AM)
@ob('25-banca-de-jornais')
def _(o,b,C,W):
  x=38;w=W-76;o.par(x,b-86,w,86,(54,110,96),'',soco=PR);o.p([(x-16,b-84),(x+10,b-112),(x+w-10,b-112),(x+w+16,b-84)],(54,110,96),4,2.3);[o.p([(x-16+i*(w+32)/9,b-84),(x-16+(i+1)*(w+32)/9,b-84),(x-16+(i+.5)*(w+32)/9,b-77)],LT,.8,1.1) for i in range(9)];o.sig(C-46,b-130,92,CR,(54,110,96),18);o.r(C-40,b-112,4,2,PR,0,0)
  o.r(x+8,b-74,w-16,44,(40,60,58),1.6,1.8);[o.r(x+12+i*17.4,b-71+k*21,14,18,((VM,AM,CE,RS,OC,TQ,LL),(BR,AZ,LJ,VD2,CR,VM,MT))[k][i%7],.9,1.1) or o.l([(x+14+i*17.4,b-67+k*21),(x+24+i*17.4,b-67+k*21)],1.4,PR) for k in range(2) for i in range(int((w-22)//17.4))]
  o.gen(C,b-27,OC,1.2);o.r(x-4,b-32,w+8,7,LT,1.8,1.8);[o.r(x+4+i*20,b-36-i%2*2,16,5+i%2*2,BR if i%2 else CR,.8,1.1) for i in range(int((w-6)//20))]
  o.r(8,b-50,24,48,FE,1.4,1.6);[o.r(11,b-47+k*15,18,12,(VM,AM,TQ)[k],.8,1) for k in range(3)];o.gen(W-22,b,AZ,1.1);o.r(W-19,b-17,8,6,BR,.6,1);o.r(W-42,b-22,14,22,(54,110,96),1.6,1.6) if 0 else None
@ob('25-pousada')
def _(o,b,C,W):
  x=30;w=W-60;o.par(x,b-138,w,138,(244,232,204),'',soco=(94,140,176));o.cha(x+30,b-160,14,38,TJ,1);o.tel(x,x+w,b-138,58,46,TE)
  for q in(C-46,C+46):o.r(q-14,b-178,28,24,(244,232,204),2,1.9);o.p([(q-20,b-176),(q,b-192),(q+20,b-176)],TE,2.2,2);o.jl(q-7,b-173,14,16,CR,luz=1,sob=0)
  o.fil(x+18,x+w-18,5,b-124,20,34,ven=(94,140,176),luz=.3);o.r(x-6,b-80,w+12,6,MD,1.6,1.8);grade(o,x-2,b-94,w+4,13,CR,6);[o.r(q,b-74,6,74,CR,1.6,1.7) for q in(x-2,x+52,x+w-58,x+w-4)]
  o.sal(x+12,b-62,38,46,CR,n=1,c=(VM,));o.sal(x+w-50,b-62,38,46,CR,n=1,c=(OC,));o.jl(x+68,b-60,18,36,CR,ven=(94,140,176));o.jl(x+w-86,b-60,18,36,CR,ven=(94,140,176));o.prt(C-16,b-4,32,58,(94,140,176),1,CR,1);o.esa(C,b,60,2,2.4);o.r(C-34,b-90,68,13,MD,1.6,1.7);o.l([(C-22,b-83.5),(C+22,b-83.5)],2,CR)
  o.flo(6,28,b,4);o.flo(W-28,W-6,b,4);arb(o,x+60,b,.8,VE,RO);arb(o,x+w-60,b,.8,VE,AM)
@ob('25-peixaria')
def _(o,b,C,W):
  x=34;w=W-68;o.par(x,b-86,w,86,(232,240,240),'az',soco=AZ);o.r(x-6,b-98,w+12,14,AZ,2.6,2.1);y=b-112;o.p([(C-44,y),(C-26,y-11),(C,y-14),(C+24,y-9),(C+36,y),(C+52,y-12),(C+50,y),(C+52,y+12),(C+36,y+1),(C+22,y+10),(C-4,y+13),(C-28,y+10)],(120,176,206),4.4,2.3);o.e(C-28,y-2,3,3,BR,1,1.2);o.e(C-28,y-2,1.3,1.3,PR,.2,.2);[o.l([(C-10+k*13,y-7),(C-5+k*13,y),(C-10+k*13,y+7)],1.3,AZ) for k in range(3)]
  o.tol(x-2,b-80,w+4,13,AZ);o.r(x+10,b-60,130,60,CR,2,2);o.r(x+13,b-57,124,34,(214,232,238),.8,1);o.gen(x+48,b-24,BR,1.15);o.gen(x+100,b-24,AZ,1.1);[o.it('peixe',x+72+i*0,b-48,1) for i in range(1)]
  o.p([(x+8,b-26),(x+4,b-8),(x+146,b-8),(x+142,b-26)],CE,2,1.9);[o.it('peixe',x+18+i*18,b-15,1.05) for i in range(7)];[o.e(x+14+i*14,b-23,3,2,BR,.6,.6) for i in range(9)];o.r(x+4,b-8,142,8,AZ,1.4,1.6)
  o.prt(x+w-66,b,28,58,AZ,vid_=1,m=CR);o.vit(x+w-30,b-54,20,34,['peixe','garrafa'],CR,1,1);o.cxs(4,b,((0,0),(3,14)),CE,14);o.gen(W-18,b,VM,1.1)
@ob('25-teatro-de-bairro')
def _(o,b,C,W):
  x=22;w=W-44;R_=(170,52,66);o.par(x,b-146,w,146,(238,214,170),'',soco=PE);o.fro(x+8,b-146,w-16,36,CR,R_)
  for s,c in((-1,CR),(1,LT)):X=C+s*13;o.e(X,b-164,9,10,c,1.8,1.7);o.e(X-3,b-166,1.4,1.8,PR,.3,.3);o.e(X+3,b-166,1.4,1.8,PR,.3,.3);o.l([(X-4,b-160+(2 if s>0 else 0)),(X,b-158-(2 if s>0 else 0)),(X+4,b-160+(2 if s>0 else 0))],1.4,PR)
  o.cor(x,b-140,w,CR,1);o.r(C-66,b-126,132,90,LT,2.6,2.2);o.r(C-61,b-121,122,85,(70,34,46),1.4,1.4);o.e(C,b-52,42,16,(250,222,150),0,0);[o.p([(C-61,b-121),(C-61+0,b-37),(C-61+20-i*6,b-37),(C-61+34-i*8,b-90),(C-61+50-i*12,b-121)],esc(R_,1-.12*i),1.4,1.3) for i in range(2)];[o.p([(C+61,b-121),(C+61,b-37),(C+41+i*6,b-37),(C+27+i*8,b-90),(C+11+i*12,b-121)],esc(R_,1-.12*i),1.4,1.3) for i in range(2)]
  [o.e(C-51+i*20.4,b-119,10.6,9,R_,1.6,1.4,0,180) for i in range(6)];o.gen(C-14,b-37,AZ,1.6);o.gen(C+16,b-37,OC,1.6)
  o.col(x+18,b,122,12);o.col(x+w-18,b,122,12);o.r(C-70,b-37,140,7,MD,1.6,1.8);[o.prt(C-50+i*36,b,28,26,(110,40,50),0,CR,1) for i in range(3)];[o.e(C-58+i*16.6,b-32,2.4,2.4,AM,.6,.8) for i in range(8)];o.gen(12,b,VD,1.05);o.gen(W-12,b,RO,1.05)
@ob('25-casa-de-cha',VD2)
def _(o,b,C,W):
  x=42;w=W-84;R_=(168,58,62);o.r(x-10,b-9,w+20,9,PE,2,2);y=b-9;o.par(x,y-62,w,62,(244,232,204),'',soco=MD2);o.p([(x-34,y-64),(x-16,y-70),(x+18,y-98),(x+w-18,y-98),(x+w+16,y-70),(x+w+34,y-64),(x+w+14,y-58),(x-14,y-58)],R_,4.2,2.3);[o.l([(x-10+i*(w+20)/12,y-60),(x+18+i*(w-36)/12,y-96)],1,esc(R_,.6)) for i in range(1,12)];o.r(x+10,y-104,w-20,7,(110,40,46),1.8,1.8)
  [o.r(q,y-60,5,60,(140,48,50),1.2,1.5) for q in(x,x+38,x+w-43,x+w-5)]
  for q in(x+8,x+w-36):o.r(q,y-54,28,42,(255,244,214),.8,1.4);[o.l([(q+k*7,y-54),(q+k*7,y-12)],1.2,MD2) for k in range(1,4)];[o.l([(q,y-54+k*10.5),(q+28,y-54+k*10.5)],1.2,MD2) for k in range(1,4)]
  o.r(x+44,y-54,w-88,54,IN,1.4,1.6);o.gen(x+56,y-1,VD,1.15,cab=PR);o.gen(x+w-56,y-1,LL,1.15,cab=PR);o.r(C-13,y-16,26,3.4,MD2,.8,1.2);o.r(C-10,y-13,3,12,MD2,.5,1);o.r(C+7,y-13,3,12,MD2,.5,1);o.it('cafe',C,y-16,.7)
  for q in(x+22,x+w-22):o.l([(q,y-62),(q,y-56)],1.2,PR)
  for q in(x-14,x+w+14):o.l([(q,y-60),(q,y-50)],1.2,PR);o.e(q,y-43,5.4,7,VM,1.6,1.4);o.r(q-3,y-51,6,2,LT,.4,.7)
  o.e(18,b-22,11,10,RS,3,1.7);o.e(27,b-31,9,8,(240,180,190),2.4,1.6);o.ll([(20,b),(21,b-14),(25,b-22)],2.6,MD2,1.4);o.r(W-26,b-9,14,9,CO,1.4,1.5);o.r(W-22,b-20,6,12,CO,1,1.4);o.r(W-26,b-30,14,10,IN,1,1.5);o.p([(W-31,b-29),(W-19,b-39),(W-7,b-29)],C2,1.6,1.7)
