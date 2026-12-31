"""A Torre Eiffel na proporção real, com a treliça de ferro, e a prefeitura com alas, torreões e torre do relógio."""
from kit2 import *
from n05 import flor
from n90 import bals
FA=(150,100,60);FB=(206,152,98);FD=(92,58,36);FC=(226,180,122)
def viga(o,a,b,w=2.6,c=FB,k=1.3):o.ll([a,b],w,c,k)
def trel(o,E,D,y0,y1,b,passo,w=2.2,fundo=FD):                            # um montante de treliça: fundo escuro, X de ferro e as duas bordas
  n=max(2,int((y1-y0)/passo));Y=[y0+(y1-y0)*i/(n*3) for i in range(n*3+1)]
  if fundo:o.p([(E(y),b-y) for y in Y]+[(D(y),b-y) for y in Y[::-1]],fundo,1.2,1.4)
  for i in range(n):
    p,q=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n;o.l([(E(p),b-p),(D(q),b-q)],w,FB);o.l([(D(p),b-p),(E(q),b-q)],w,FA);o.l([(E(q),b-q),(D(q),b-q)],w,FC)
  for f in(E,D):o.ll([(f(y),b-y) for y in Y],w+1,FB,1.5)
@ob('90-torre-eiffel')
def _(o,b,C,W):
  # meia largura externa em cada altura (57 m, 115 m e 276 m são as três plataformas) e largura de cada pé
  P=[(0,94),(18,78),(40,63),(71,49),(100,38),(143,27),(180,18),(220,12.5),(280,8.6),(343,6)]
  def mx(y):
    for (a,u),(c,v) in zip(P,P[1:]):
      if y<=c:return u+(v-u)*(y-a)/(c-a)
    return P[-1][1]
  pe=lambda y:31-12*min(1,y/143)
  # os dois pés de trás, mais escuros, entre os da frente
  for s in(-1,1):o.p([(C+s*(mx(y)-pe(y)*.62-4),b-y) for y in(4,24,48,68)]+[(C+s*(mx(y)-pe(y)*1.22-4),b-y) for y in(68,48,24,4)],(78,50,34),1.4,1.4)
  # sapatas de pedra
  for s in(-1,1):x=C+s*(94-15);o.p([(x-24,b),(x-19,b-13),(x+19,b-13),(x+24,b)],(214,198,164),2.4,2);o.r(x-21,b-17,42,6,(232,218,186),1.6,1.6);[o.l([(x-20+k*13,b-1),(x-18+k*12,b-11)],1,(168,150,118)) for k in range(4)]
  # pés até a segunda plataforma
  for s in(-1,1):
    e=lambda y,s=s:C+s*mx(y);d=lambda y,s=s:C+s*(mx(y)-pe(y))
    trel(o,e,d,16,66,b,12.5);trel(o,e,d,80,139,b,11.8,2)
  # o grande arco da base: aro duplo com raios, de um pé ao outro
  cy=b-20;R0,R1=41,33;an=[math.pi*(i/26) for i in range(27)]
  o.p([(C+R0*1.22*math.cos(a),cy-R0*math.sin(a)) for a in an]+[(C+R1*1.22*math.cos(a),cy-R1*math.sin(a)) for a in an[::-1]],FD,2,1.8)
  [o.l([(C+R1*1.22*math.cos(a),cy-R1*math.sin(a)),(C+R0*1.22*math.cos(a+.06),cy-R0*math.sin(a+.06))],1.6,FC) for a in an[1:-1]]
  for R in(R0,R1):o.ll([(C+R*1.22*math.cos(a),cy-R*math.sin(a)) for a in an],2.6,FB,1.5)
  # o reticulado entre o arco e a primeira plataforma
  [o.l([(C+k*9,b-68),(C+k*9,cy-R0*math.sqrt(max(0,1-(k*9/(R0*1.22))**2))-1)],1.4,FA) for k in range(-4,5)]
  def plat(y,w,h,n,g=1):                                                 # plataforma: friso com arcadas, laje, guarda-corpo e pavilhões
    o.r(C-w,b-y-h,w*2,h,FB,2.4,2);o.r(C-w+2,b-y-h*.62,w*2-4,h*.5,FD,.6,.9);q=(w*2-6)/n;[o.r(C-w+3+i*q+q*.18,b-y-h*.58,q*.64,h*.42,FC,.4,.7) for i in range(n)];o.r(C-w-3,b-y-h-3,w*2+6,4,FC,1.4,1.6)
    if g:o.l([(C-w-2,b-y-h-9),(C+w+2,b-y-h-9)],1.6,FA);[o.l([(C-w-1+i*(w*2+2)/(n*1.0),b-y-h-3),(C-w-1+i*(w*2+2)/(n*1.0),b-y-h-9)],1.1,FA) for i in range(n+1)]
  plat(66,53,11,16)
  for s in(-1,1):o.r(C+s*17-12,b-94,24,14,(120,74,52),1.8,1.7);[o.r(C+s*17-9+k*6.4,b-91,4.6,8,(255,226,150),.5,.9) for k in range(3)];o.p([(C+s*17-14,b-94),(C+s*17-9,b-99),(C+s*17+9,b-99),(C+s*17+14,b-94)],FA,1.2,1.5)
  plat(138,30,8,9);o.r(C-11,b-157,22,8,(120,74,52),1.4,1.5);[o.r(C-8.5+k*6,b-155,4.4,5,(255,226,150),.4,.8) for k in range(3)]
  # corpo alto: duas faces que se juntam até virar uma só
  for s in(-1,1):trel(o,lambda y,s=s:C+s*mx(y),lambda y,s=s:C+s*max(0,mx(y)-11),150,212,b,10.4,1.8)
  [o.ll([(C-mx(y)+8,b-y),(C+mx(y)-8,b-y)],1.8,FB,1.1) for y in(165,180)]
  trel(o,lambda y:C-mx(y),lambda y:C+mx(y),212,341,b,11.7,1.8);o.r(C-mx(262)-3,b-265,mx(262)*2+6,4,FC,1.2,1.4)
  # topo: terceira plataforma envidraçada, campânula, antena e luz
  o.p([(C-7,b-339),(C-12,b-347),(C+12,b-347),(C+7,b-339)],FA,1.6,1.7);o.r(C-13,b-351,26,5,FC,1.4,1.6);o.r(C-10,b-360,20,9,(120,74,52),1.4,1.5);[o.r(C-8+k*5.6,b-358,4,5.6,(255,226,150),.4,.8) for k in range(3)];o.r(C-12,b-363,24,3.6,FC,1.2,1.4)
  o.e(C,b-364,7.4,8.4,FB,1.8,1.7,180,360);o.r(C-3,b-379,6,8,FC,1.2,1.4);o.ll([(C,b-379),(C,b-404)],2,FA,1.3);[o.l([(C-3.4,b-q),(C+3.4,b-q)],1.4,FC) for q in(385,391)];o.e(C,b-405,2.8,2.8,(255,214,110),.8,1.1)
  # o Campo de Marte: canteiros, árvores aparadas, bilheteria e gente em escala
  for q in(-24,24):o.r(C+q-13,b-5,26,5,VD2,1.2,1.4);[flor(o,C+q-9+k*6,b-7,2.2,(VM,AM,RS,BR)[k]) for k in range(4)]
  [o.gen_(C+d,b,c,.62) for d,c in((-44,AZ),(-38,OC),(-4,VM),(4,TQ),(41,RS))]
@ob('90-prefeitura')
def _(o,b,C,W):
  P=(244,226,180);R=(226,204,156);T=(78,96,124);TV=(80,130,120)
  # torre do relógio, em três corpos
  o.par(C-33,b-262,66,112,P,'bloco');[o.r(C+s*31-5,b-262,10,112,CR,1.6,1.6) for s in(-1,1)];o.fil(C-22,C+22,2,b-204,15,30,m=CR,arco=1,luz=1);o.cor(C-35,b-216,70,CR,1);o.rel(C,b-239,18,LT);[flor(o,C+s*24,b-256,3,LT) for s in(-1,1)];o.cor(C-37,b-262,74,CR,1,8)
  bals(o,C-38,C+38,b-270,CR,9);[(o.r(C+s*36-4,b-286,8,8,CR,1.2,1.5),o.p([(C+s*36-4,b-286),(C+s*36,b-298),(C+s*36+4,b-286)],TV,1.2,1.5)) for s in(-1,1)]
  o.r(C-25,b-306,50,37,P,2.4,2);[(o.arco(C-20+k*14.6,b-302,11,28,NO,1,1.3),o.e(C-14.5+k*14.6,b-287,4,5,LT,1,1.2),o.l([(C-14.5+k*14.6,b-300),(C-14.5+k*14.6,b-292)],1.1,FE)) for k in range(3)];o.cor(C-26,b-306,52,CR,1,6)
  o.p([(C-28,b-311),(C-22,b-322),(C-11,b-334),(C-7,b-344),(C+7,b-344),(C+11,b-334),(C+22,b-322),(C+28,b-311)],TV,4,2.2);[o.l([(C+u*24,b-313),(C+u*7,b-342)],1.2,esc(TV,.66)) for u in(-.6,-.2,.2,.6)];o.r(C-7,b-352,14,9,CR,1.4,1.6);[o.r(C-4.4+k*5,b-350,3.4,6,NO,.4,.8) for k in(0,1)];o.p([(C-8,b-352),(C,b-364),(C+8,b-352)],TV,1.6,1.7);o.ban(C,b-362,20,VD,.8)
  # alas: térreo de pedra com arcos, andar nobre com pilastras e frontões, balaustrada com estátuas
  for s in(-1,1):
    x0,x1=(74,C-52) if s<0 else (C+52,W-74);L=x1-x0
    o.p([(x0-6,b-150),(x0+4,b-172),(x1+2,b-172),(x1+8,b-150)],T,2.4,2);[o.l([(x0-4+k*9,b-152),(x0+3+k*8.4,b-170)],1,esc(T,.7)) for k in range(1,int(L//9)+1)]
    o.par(x0,b-142,L,84,P,'bloco');o.par(x0,b-60,L,60,R,'pedra');o.cor(x0,b-60,L,CR,0,6)
    for k in range(3):
      q=x0+L*(k+.5)/3;o.jl(q-8,b-122,16,40,CR,arco=0,luz=k%2);o.p([(q-13,b-126),(q,b-134),(q+13,b-126)],CR,1.6,1.7) if k%2==0 else o.e(q,b-126,12,7,CR,1.4,1.6,180,360);o.r(q-12,b-80,24,4,CR,1,1.4);o.arco(q-9,b-48,18,38,CR,1.6,1.6);o.arco(q-6.6,b-45.6,13.2,35,(255,232,160) if k!=1 else VI,.8,1.1);o.l([(q,b-45),(q,b-11)],1.2,CR);o.l([(q-6,b-28),(q+6,b-28)],1.2,CR)
    [o.r(x0+L*k/3-2.4,b-136,4.8,72,CR,1,1.4) for k in range(1,3)];o.cor(x0,b-142,L,CR,1,8);bals(o,x0+4,x1-4,b-150)
  # torreões das pontas, um pouco à frente, com mansarda, óculo e cresta
  for s in(-1,1):
    x=20 if s<0 else W-78;w=58;q=x+w/2
    o.p([(x-3,b-164),(x+5,b-184),(x+10,b-206),(x+w-10,b-206),(x+w-5,b-184),(x+w+3,b-164)],T,3.6,2.2);[o.l([(x+8+k*8.4,b-166),(x+13+k*6.4,b-204)],1,esc(T,.7)) for k in range(6)];o.r(x+8,b-210,w-16,5,CR,1.4,1.6);[o.p([(x+11+k*7,b-210),(x+13+k*7,b-217),(x+15+k*7,b-210)],LT,.6,1) for k in range(6)]
    o.r(q-11,b-190,22,24,CR,1.8,1.8);o.p([(q-14,b-189),(q,b-200),(q+14,b-189)],CR,1.6,1.7);o.e(q,b-178,7.4,7.4,(255,232,160),1.4,1.4);o.l([(q,b-185),(q,b-171)],1.1,CR);o.l([(q-7,b-178),(q+7,b-178)],1.1,CR)
    o.par(x,b-156,w,98,P,'bloco');o.par(x,b-60,w,60,R,'pedra');o.cor(x,b-60,w,CR,0,6);[o.r(x+d,b-154,7,94,CR,1.4,1.6) for d in(0,w-7)]
    o.jl(q-11,b-130,22,48,CR,arco=1,luz=s<0);o.bal(q-17,b-80,34,10,PR,CR);o.p([(q-16,b-134),(q,b-145),(q+16,b-134)],CR,1.8,1.7);o.jl(q-10,b-46,20,34,CR,arco=1,luz=s>0);o.cor(x,b-156,w,CR,1,9)
  # corpo central: arcada, colunata de dois andares e frontão com o brasão
  o.par(C-56,b-146,112,146,(236,214,166),'bloco');o.r(C-48,b-138,96,92,(204,180,132),1.2,1.4);[o.jl(q-9,b-130,18,38,LT,arco=1,luz=1) for q in(C-29,C,C+29)];o.bal(C-46,b-84,92,11,PR,CR);[o.r(q-8,b-72,16,16,LT,1,1.3) or o.l([(q-6,b-64),(q+6,b-64)],1.4,MD2) for q in(C-29,C+29)]
  [o.arco(q-10,b-50,20,42,CR,1.6,1.6) or o.arco(q-7.6,b-47.6,15.2,39,(150,96,66),1,1.2) for q in(C-32,C+32)];o.prt(C-15,b-8,30,50,(110,64,46),1,LT,1,1)
  o.cols(C-50,C+50,4,b-8,132,11,CR,1);o.r(C-60,b-148,120,9,CR,2,1.9);[o.l([(C-40+i*10,b-143.5),(C-34+i*10,b-143.5)],2.2,MD2) for i in range(9)]
  def bra(x,y):[o.ll([(x+s*11,y+7),(x+s*19,y-1),(x+s*13,y-6)],2.4,VE,1) for s in(-1,1)];o.p([(x-8,y-9),(x+8,y-9),(x+8,y+1),(x,y+9),(x-8,y+1)],(70,130,170),1.8,1.7);o.p([(x-8,y-9),(x+8,y-9),(x+8,y-4),(x-8,y-4)],LT,.8,1);o.e(x,y+1,2.6,2.6,AM,.6,.9)
  o.fro(C-60,b-147,120,32,CR,(196,150,104),bra)
  # estátuas e vasos no alto, bandeiras nos torreões
  for q in(C-60,C+60):o.r(q-4,b-161,8,6,CR,1,1.4);o.gen_(q,b-161,(226,214,188),.72,(226,214,188),(210,196,168),(204,190,160))
  [o.ban(q,b-208,30,c) for q,c in((49,AM),(W-49,AZ))]
  # escadaria, leões, postes, canteiros e gente
  o.esa(C,b,132,3,3,CR,6)
  for s in(-1,1):
    q=C+s*72;o.r(q-9,b-16,18,16,PE,1.8,1.8);o.vas(q,b-16,1.5,LT,(VM,RS)[s>0])
    poste(o,C+s*94,b,56);x=20 if s<0 else W-78;o.r(x+2,b-6,54,6,VD2,1.4,1.5);[flor(o,x+8+k*8.4,b-9,3,(VM,AM,RS,BR,LL,VM)[k]) for k in range(6)];arb(o,(10,W-10)[s>0],b,.9,VE)
  o.gen(C-52,b-1,AZ,1);o.gen(C+50,b-1,VM,1);o.gen(C+110,b,TQ,1);o.gen(C-112,b,OC,1);o.gen(C-122,b,RS,.7)
