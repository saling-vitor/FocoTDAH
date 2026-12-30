"""Porto Alegre: obras desenhadas a partir de fotos."""
from kit2 import *
from n90 import bals
MB=(248,248,246)
@ob('90-estadio-beira-rio')
def _(o,b,C,W):                                      # a coroa de folhas brancas, com a arquibancada vermelha no miolo
  R=W/2-8;ys=b-104;e=34;ri=R*.66;yi=b-140;ei=19;n=26
  o.e(C,yi+4,R*.93,e+2,MB,4,2.3)                      # anel de trás
  for k in range(1,26):a=math.pi+math.pi*k/26;o.l([(C+ri*math.cos(a),yi+ei*math.sin(a)),(C+R*.92*math.cos(a),yi+4+(e+1)*math.sin(a))],1.1,(186,192,198))
  o.e(C,yi,ri,ei,(150,40,46),2,2)
  for q,c in((.9,(196,58,58)),(.76,(168,44,48)),(.62,(206,70,66))):o.e(C,yi+2,ri*q,ei*q,c,1,.9)
  o.e(C,yi+4,ri*.46,ei*.44,(96,160,88),1,1.1);o.l([(C,yi+4-ei*.44),(C,yi+4+ei*.44)],1.1,BR);r=random.Random(2)
  for k in range(60):a=r.random()*math.tau;q=.55+r.random()*.36;o.e(C+ri*q*math.cos(a),yi+2+ei*q*math.sin(a),1.5,1.3,(CR,AM,(240,200,190))[k%3],.2,0)
  P=lambda a,t:(C+(ri+(R-ri)*math.sin(t*math.pi/2) if t<=1 else R-(t-1)*16)*math.cos(a),(yi+ei*math.sin(a))+(ys+e*.55*math.sin(a)-yi-ei*math.sin(a))*(1-math.cos(t*math.pi/2)) if t<=1 else ys+e*.55*math.sin(a)+(t-1)*(b-4-ys-8*(1-math.sin(a))-e*.55*math.sin(a)))
  o.p([P(math.pi*k/30,1) for k in range(31)]+[(C-R+18,b),(C+R-18,b)],(70,66,72),1.6,2)
  for yy in(b-52,b-30):o.l([(C-R+12,yy-6)]+[(C+(R-14)*math.cos(math.pi*(1-k/20)),yy-8+10*math.sin(math.pi*k/20)) for k in range(21)],3,(170,160,150))
  for i in range(18):x=C-R+30+i*(2*R-60)/17;o.r(x-5,b-17,10,17,IN if i%3==0 else (110,116,126),.6,.9)
  L=[math.pi*(i+.5)/n for i in range(n)]
  for a in sorted(L,key=lambda a:math.sin(a)):        # das pontas para o meio, para uma folha cobrir a outra
    w=math.pi/n/2*1.02;up=[P(a-w,t/6) for t in range(7)];dn=[P(a+w,t/6) for t in range(6,-1,-1)];m=[P(a-w*q,1+t) for t,q in((.25,.96),(.5,.8),(.75,.5),(.95,.14))];m2=[P(a+w*q,1+t) for t,q in((.95,.14),(.75,.5),(.5,.8),(.25,.96))]
    o.p(up+m+m2+dn,MB if int(a/math.pi*n)%2 else (238,240,242),3.4,1.9);o.l([P(a,t) for t in(.12,.4,.7,1,1.3,1.6)],1,(196,202,208))
  o.l([(C+ri*math.cos(math.pi*k/24),yi+ei*math.sin(math.pi*k/24)) for k in range(25)],3.4,OUT);o.l([(C+ri*math.cos(math.pi*k/24),yi+ei*math.sin(math.pi*k/24)) for k in range(25)],1.8,(222,226,230))
  arv(o,18,b,1.1);arv(o,W-16,b,1.15);o.ban(46,b,64,VM)
  for x,c in((C-88,VM),(C-76,BR),(C+30,VM),(C+94,AZ)):o.gen(x,b,c,.92)
@ob('90-arena-do-gremio')
def _(o,b,C,W):                                      # base branca, faixa de vidro azul, treliça em V e a cobertura fina por cima
  R=W/2-10;A=(34,66,134)
  def faixa(y0,y1,r0,r1,c,cur=13,**k):o.p([(C-r0,y0)]+[(C-r0*math.cos(math.pi*q/20),y0+cur*math.sin(math.pi*q/20)) for q in range(21)]+[(C+r1,y1)]+[(C+r1*math.cos(math.pi*q/20),y1+cur*math.sin(math.pi*q/20)) for q in range(21)],c,k.get('b',2.4),2.1)
  y3=b-128
  o.e(C,y3+4,R*.98,17,(178,186,194),2,2);o.e(C,y3+4,R*.74,10,(120,176,214),1,1.3)
  faixa(y3+2,b-76,R*.93,R*.86,(92,156,204));r=random.Random(5)
  for k in range(4):o.l([(C-R*(.9-k*.012)*math.cos(math.pi*q/20),y3+22+k*8+12*math.sin(math.pi*q/20)) for q in range(21)],1.4,(62,118,172))
  for k in range(110):a=r.uniform(.1,3.04);o.e(C-R*.88*math.cos(a),y3+17+r.randrange(4)*8+12*math.sin(a),1.7,1.6,((236,240,246),NO,(150,200,232),AM)[k%4],.2,0)
  n=17
  for i in range(n):                                  # treliça
    a=math.pi*(i+.5)/n;x=C-R*.9*math.cos(a);yb=b-77+13*math.sin(a);yt=y3+8+14*math.sin(a)
    for d in(-1,1):o.ll([(x,yb),(C-R*.97*math.cos(a+d*math.pi/n*.48),yt)],2.6,MB,1.5)
  o.p([(C-R*1.0,y3+2)]+[(C-R*math.cos(math.pi*q/22),y3+2+15*math.sin(math.pi*q/22)) for q in range(23)]+[(C+R*math.cos(math.pi*q/22),y3+1-15*math.sin(math.pi*q/22)) for q in range(23)],MB,2.6,2.2)
  o.e(C,y3-1,R*.7,8,(176,206,226),1.4,1.5);o.l([(C-(R-3)*math.cos(math.pi*q/22),y3+5+14*math.sin(math.pi*q/22)) for q in range(23)],1.6,(196,204,212))
  faixa(b-82,b-74,R*.985,R*.985,MB,b=1.4);faixa(b-73,b-34,R*.98,R*.94,A,b=3)
  for i in range(1,42):a=math.pi*i/42;x=-R*.96*math.cos(a);o.l([(C+x*1.01,b-70+13*math.sin(a)),(C+x*.985,b-36+13*math.sin(a))],1,(84,128,196) if i%3 else (120,196,214))
  for q0,q1 in((.62,.7),(1.9,2.1)):o.p([(C-R*.97*math.cos(q0),b-70+13*math.sin(q0)),(C-R*.97*math.cos(q1),b-70+13*math.sin(q1)),(C-R*.95*math.cos(q1),b-38+13*math.sin(q1)),(C-R*.95*math.cos(q0),b-38+13*math.sin(q0))],(96,156,206),1,0)
  X=C+18;o.r(X-2,b-51,112,24,BR,1.6,1.8);o.r(X+1,b-48,106,18,(54,140,150),1,.8);o.l([(X+9,b-39),(X+66,b-39)],4,BR);[o.l([(X+76+k*7,b-34),(X+83+k*7,b-44)],2,(170,220,226)) for k in range(4)]
  faixa(b-35,b-28,R*.95,R*.95,MB,b=1.4);o.r(C-R*.9,b-19,R*1.8,19,(214,218,220),1.4,1.8)
  o.p([(C-R*.94,b-27)]+[(C-R*.94*math.cos(math.pi*q/20),b-27+12*math.sin(math.pi*q/20)) for q in range(21)]+[(C+R*.9,b-12),(C-R*.9,b-12)],(226,230,232),1.6,1.6)
  [o.r(C-R*.84+i*(R*1.68)/15-6,b-13,12,13,(66,74,90) if i%4 else IN,.8,1.1) for i in range(16)]
  X=20;o.r(X-1.6,b-150,3.2,150,FE,1,1.4);o.p([(X+2,b-148),(X+38,b-144),(X+36,b-122),(X+2,b-126)],(70,150,208),1.6,1.7);o.p([(X+2,b-141),(X+37,b-137),(X+36.6,b-130),(X+2,b-134)],PR,.4,.4);[o.l([(X+3,b-e),(X+37,b-e+4)],1.4,BR) for e in(141.5,133.5)]
  o.car(C-104,b+0,.72,VM);arv(o,W-14,b,1.05)
  for x,c in((C-66,AZ),(C-54,NO),(C+52,AZ),(C+112,VM)):o.gen(x,b,c,.92)
@ob('50-mercado-publico-de-porto-alegre')
def _(o,b,C,W):                                      # palacete amarelo de dois pisos, com torreões ornados nos cantos e no meio
  P=(234,196,112);Q=(250,232,186);y=b-56;t=b-112;D=(72,58,52)
  def orn(x,w,yy):
    o.p([(x-w/2,yy)]+[(x-w/2*math.cos(math.pi*k/12),yy-w*.2*math.sin(math.pi*k/12)-3) for k in range(13)]+[(x+w/2,yy)],P,2.4,2);o.p([(x-w*.38,yy-2)]+[(x-w*.38*math.cos(math.pi*k/12),yy-w*.13*math.sin(math.pi*k/12)-3) for k in range(13)]+[(x+w*.38,yy-2)],Q,1.2,1.3)
    o.p([(x-w*.2,yy-w*.17),(x-w*.17,yy-w*.29),(x-w*.08,yy-w*.31),(x,yy-w*.42),(x+w*.08,yy-w*.31),(x+w*.17,yy-w*.29),(x+w*.2,yy-w*.17)],Q,2,1.7);o.e(x,yy-w*.25,w*.055,w*.065,(210,166,90),1.1,1.1);[o.e(x+s*w*.47,yy-7,3.4,4.6,Q,1.1,1.2) for s in(-1,1)]
  o.p([(24,t-6),(54,t-26),(W-54,t-26),(W-24,t-6)],(150,102,84),2.4,1.9)
  o.par(10,t,W-20,112,P,'');o.r(8,t-6,W-16,8,Q,1.8,1.8);[o.r(14+i*(W-28)/34,t-12,(W-28)/34-3.4,6,Q,.7,.9) for i in range(34)];o.r(8,y-2,W-16,6,Q,1.4,1.7)
  T=[(44,68),(C,82),(W-44,68)];oc=lambda x:any(abs(x-q)<w/2+3 for q,w in T);n=19
  for i in range(n):
    x=20+(W-40)*(i+.5)/n
    if oc(x):continue
    o.arco(x-7,t+12,14,38,Q,1.1,1.5);o.arco(x-4.6,t+15,9.2,35,IN if i%4==1 else VI,.7,.9);o.l([(x,t+17),(x,t+49)],.9,BR);o.r(x-8,t+50,16,3,Q,.6,1);o.arco(x-8,b-44,16,44,Q,1.1,1.5);o.arco(x-5.4,b-40,10.8,40,D if i%3 else IN,.8,1)
  for q,w in T:
    o.par(q-w/2,t-12,w,124,cla(P,.14),'');[o.r(q+s*(w/2-4)-4,t-10,8,122,Q,1.4,1.5) for s in(-1,1)];o.r(q-w/2-3,t-17,w+6,8,Q,1.8,1.8);orn(q,w,t-16);o.r(q-w/2-2,y-2,w+4,6,Q,1.3,1.6);m=3
    for k in range(m):
      x=q+(k-1)*(w-14)/m;o.arco(x-8,t+6,16,46,Q,1.2,1.6);o.arco(x-5.4,t+9.6,10.8,42,IN if k==1 else VI,.8,1);o.l([(x,t+12),(x,t+50)],1,BR);o.r(x-9,t+49,18,3,Q,.6,1.1);o.arco(x-9,b-47,18,47,Q,1.3,1.6);o.arco(x-6,b-43,12,43,D,.9,1.1)
  o.ban(C,t-49,30,VD)
  for x in(82,136,W-136,W-84):o.p([(x-13,b-33),(x+13,b-33),(x+17,b-23),(x-17,b-23)],(VM,VD,AM,AZ)[int(x)%4],1.3,1.5);o.r(x-12,b-11,24,11,MD,1.1,1.4);o.it(('fruta','peixe','verde','flor')[int(x)%4],x,b-11,1)
  poste(o,C-52,b,46);poste(o,C+52,b,46)
  for x,c in((C-14,VM),(C+16,AZ),(C+68,OC),(60,TQ),(W-60,RS)):o.gen(x,b,c,.96)
@ob('25-monumento-aos-acorianos',VD2)
def _(o,b,C,W):                                      # aço avermelhado: figuras coladas que viram um barco, com a figura alada na proa
  A=(132,72,50);D=(104,54,40);E=(156,90,62);r=random.Random(11);b1=b-5
  o.r(4,b-6,W-8,6,(112,160,92),2,1.7)
  def fig(x,h,inc,c,w=10):                            # figura alongada, com as pernas abertas em cunha
    X=x+inc*h;o.p([(X-w*.55,b1-h),(X+w*.5,b1-h-r.random()*5),(X+w*.62,b1-h*.5),(x+w*.95,b1),(x+w*.45,b1),(x+w*.08+inc*h*.3,b1-h*.36),(x-w*.32,b1),(x-w*.85,b1),(X*.5+x*.5-w*.62,b1-h*.52)],c,1.8,1.7);o.l([(X,b1-h+4),(X*.45+x*.55,b1-h*.45)],1,esc(c,.7));o.p([(X-w*.24,b1-h),(X-w*.14,b1-h-8),(X+w*.24,b1-h-9),(X+w*.28,b1-h)],esc(c,.92),1,1.3)
  for i in range(15):fig(112+i*11.4,(98+math.sin(i*.9)*5)*(1 if i<9 else 1-.028*(i-8)),(.02,-.05,.05,-.02)[i%4]+(.05 if i>12 else 0),(D,A)[i%2],10)
  for i in range(11):fig(118+i*14.4,(86+math.cos(i*1.3)*6)*(1 if i<7 else 1-.034*(i-6)),(-.06,.05,-.02,.07)[i%4],(E,A,D)[i%3],11)
  # a proa: corpo arqueado que se lança para a frente, com a grande asa de lâminas
  T=(38,b1-158);o.p([(112,b1),(98,b1),(82,b1-36),(64,b1-84),(48,b1-122),(T[0]-6,T[1]+16),(T[0]-10,T[1]),(T[0]+8,T[1]-4),(T[0]+14,T[1]+14),(66,b1-112),(82,b1-78),(98,b1-36)],A,2.6,2)
  o.p([(88,b1),(78,b1),(70,b1-40),(62,b1-62),(56,b1-78),(68,b1-82),(76,b1-60),(82,b1-34)],D,2,1.8);o.p([(66,b1-116),(80,b1-108),(112,b1-92),(132,b1-88),(132,b1-80),(106,b1-82),(74,b1-98),(60,b1-106)],E,2,1.8)
  for k in range(7):o.p([(T[0]+8+k*1.6,T[1]+1+k*6.4),(T[0]+100-k*2.4,T[1]-9+k*7),(T[0]+99-k*2.4,T[1]-4+k*7),(T[0]+9+k*1.6,T[1]+5+k*6.4)],(A,D,E)[k%3],1.2,1.4)
  o.ll([(T[0]+98,T[1]-9),(T[0]+84,T[1]+38)],2.4,D,1.2);o.ll([(T[0]+12,T[1]+20),(T[0]+58,T[1]+62)],2.4,D,1.2)
  for x,s in((152,1.1),(214,.9)):o.p([(x-9*s,b),(x-7*s,b-10*s),(x+4*s,b-13*s),(x+10*s,b-6*s),(x+10*s,b)],(186,176,160),2,1.6)
  for x,c in((24,VM),(W-24,AZ),(W-38,OC)):o.gen(x,b,c,1)
  arv(o,W-10,b-3,.8)
@ob('90-palacio-piratini')
def _(o,b,C,W):                                      # fachada de colunas gigantes, balaustrada e a cúpula da catedral espiando atrás
  P=(228,214,182);Q=(244,234,208);D=(56,56,64);t=b-142
  X=62;o.r(X-34,t-26,68,24,Q,1.8,1.9);[o.arco(X-29+i*12,t-23,8,18,(120,116,112),.8,1.1) for i in range(5)];o.cup(X,t-26,33,40,(150,154,156),6,1,(196,200,204));o.l([(X,t-82),(X,t-92)],2,LT)
  o.par(12,t,W-24,142,P,'bloco',soco=PE);o.r(6,t-9,W-12,12,Q,2.2,2);[o.r(12+i*7.6,t+3,4,4,Q,.5,.8) for i in range(int((W-24)//7.6))];bals(o,12,W-12,t-9,Q,12);[o.r(q-4,t-22,8,14,Q,1.1,1.4) for q in(14,C-90,C-30,C+30,C+90,W-14)]
  [o.l([(q,t-22),(q,t-40)],1.4,FE) for q in(C-44,C+44)];o.ban(C,t-20,38,VD)
  xs=[C+(i-3)*49 for i in range(7)]
  for i,x in enumerate(xs):
    c=2<=i<=4;o.r(x-12,t+20,24,50,Q,1.4,1.6);o.r(x-9,t+23,18,46,IN if i in(1,5) else (76,92,116),1,1.1);[o.l([(x+d,t+24),(x+d,t+68)],1,(200,196,186)) for d in(-3,3)];[o.l([(x-8,t+24+k*15),(x+8,t+24+k*15)],1,(200,196,186)) for k in(1,2)]
    o.r(x-16,t+72,32,4.6,Q,1.2,1.5);bals(o,x-14,x+14,t+72,Q,9);[o.p([(x+s*13-2,t+77),(x+s*13+2,t+77),(x+s*13,t+85)],Q,.8,1.1) for s in(-1,1)]
    if c:o.r(x-13,b-50,26,50,Q,1.4,1.7);o.r(x-9.4,b-46,18.8,46,D,1,1.2);[o.l([(x+d,b-44),(x+d,b-1)],1,(120,118,120)) for d in(-4,0,4)];o.e(x,b-49,5,4,LT,1,1.2)
    else:o.e(x,b-47,8,5.4,Q,1.4,1.4);o.r(x-11,b-34,22,22,Q,1.2,1.5);o.r(x-8,b-31,16,17,VI,.8,1);[o.l([(x+d,b-30),(x+d,b-15)],1,(210,204,190)) for d in(-3,3)]
  for i in range(6):
    x=(xs[i]+xs[i+1])/2;o.r(x-9,b-14,18,14,Q,1.6,1.7);o.col(x,b-13,125,12,Q)
  for s in(-1,1):o.r(C+s*(W/2-24)-8,t+6,16,134,cla(P,.2),2,1.7)
  o.p([(C-22,t-2),(C-20,t-15),(C-9,t-19),(C,t-30),(C+9,t-19),(C+20,t-15),(C+22,t-2),(C+10,t+12),(C-10,t+12)],Q,2.6,2);o.e(C,t-5,9,11,(206,188,146),1.8,1.5);o.l([(C-5,t-5),(C+5,t-5)],1.4,D)
  G=(214,206,188)
  for s in(-1,1):X=C+s*24.5;o.r(X-12,b-24,24,24,(200,190,168),2,1.9);o.p([(X-9,b-24),(X-10,b-36),(X-5,b-48),(X+4,b-49),(X+9,b-38),(X+10,b-24)],G,2.6,1.8);o.e(X-1,b-53,4.6,5.2,G,1.4,1.4);o.e(X+s*7,b-38,3.6,4,G,1.1,1.2);o.p([(X+s*4,b-24),(X+s*4,b-34),(X+s*11,b-34),(X+s*11,b-24)],G,1.2,1.3)
  o.r(C-88,b-4,176,4,CO,.8,1.4);poste(o,30,b,50);poste(o,W-30,b,50)
  for x,c in((C-62,NO),(C+4,VM),(C+66,AZ),(C+132,OC)):o.gen(x,b,c,1)
@ob('50-centro-administrativo-fernando-ferrari')
def _(o,b,C,W):                                      # duas lâminas que se abrem em curva até o chão
  M=(236,240,242);D=(66,76,90);L=(202,208,212);b1=b-14;H=296;t=b1-H;n=21
  f=lambda u:(1-u)**2.5                                # u: 0 no chão, 1 no topo; quanto a empena se abre
  cE=lambda y,x,k:x-k*f((b1-y)/H)
  cD=lambda y,x,k:x+k*f((b1-y)/H)
  def anda(yt,xa,xb,m):                                # andares: brise claro, janela escura
    k=int((b1-yt)//13.4)
    for i in range(k):
      y=yt+5+i*(b1-yt-6)/k;h=(b1-yt-6)/k;l,r=xa(y+h*.5)+1,xb(y+h*.5)-1;o.r(l,y,r-l,h*.56,D,.4,.7);q=int((r-l)//9);[o.r(l+2+j*(r-l-3)/q,y+1.2,(r-l-3)/q-2,h*.36,IN if (i*7+j*5)%13==2 else (124,152,176),.4,.4) for j in range(q)];o.r(l-1.5,y+h*.56,r-l+3,h*.4,L if i%2 else M,.8,.9)
  Y=lambda yt:[yt+(b1-yt)*i/18 for i in range(19)]
  # lâmina de trás, à esquerda
  t2=t+34;xl=lambda y:cE(y,96,78);xm=lambda y:cE(y,120,52)
  o.p([(xm(y),y) for y in Y(t2)]+[(160,b1),(160,t2+6)],D,1.6,1.9);anda(t2+4,xm,lambda y:150,1);o.p([(xl(y),y) for y in Y(t2)]+[(xm(y),y) for y in Y(t2)[::-1]],M,3.4,2.2);[o.l([(cE(y,102,72),y),(cE(y,114,58),y)],.8,(206,212,216)) for y in Y(t2)[1:-1]]
  o.r(146,t-6,16,H+6,(86,94,106),1.6,1.9);[o.r(150,t+6+k*20,8,8,(150,170,188),.5,.8) for k in range(14)]
  # lâmina da frente
  xr=lambda y:cD(y,238,48);o.p([(196,t)]+[(xr(y),y+ (y-t)*0) for y in Y(t)]+[(196,b1)],D,1.6,1.9);anda(t+6,lambda y:197,xr,1);o.l([(xr(y),y) for y in Y(t)],6,OUT);o.l([(xr(y),y) for y in Y(t)],3.4,M)
  o.p([(158,t+4),(196,t-10),(198,t-10),(198,b1),(158,b1)],M,4,2.3);[o.l([(161,t+14+k*14),(195,t+14+k*14)],.8,(208,214,218)) for k in range(int(H//14)-1)];o.l([(177,t+6),(177,b1-2)],.8,(208,214,218))
  o.p([(196,t-10),(240,t+1),(238,t+7),(196,t-2)],L,1.4,1.7);o.r(150,t-14,26,9,(96,104,116),1.4,1.6);[o.l([(q,t-13),(q,t-26)],1.4,FE) for q in(156,166)]
  o.r(10,b1-2,W-20,16,(196,198,196),2,1.9);o.r(152,b-34,52,34,(92,120,146),1.4,1.8);[o.l([(152+k*10.4,b-33),(152+k*10.4,b)],1.2,M) for k in range(1,5)];o.r(142,b-39,72,7,M,1.6,1.8)
  for x,s in((18,1.5),(48,1.15),(84,1.3),(118,1),(236,1.05),(266,1.4),(W-12,1.2)):arv(o,x,b,s)
  o.car(104,b,.8,VM);o.car(W-64,b,.8,BR)
  for x,c in((166,AZ),(190,VM),(222,OC)):o.gen(x,b,c,.95)
