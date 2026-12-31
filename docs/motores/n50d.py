"""Torres e edifícios que ainda estavam no desenho antigo, refeitos no traço do kit novo."""
from kit2 import *
from n50 import cruz,cxd,ant,oni
from n25c import pla,lum
def gb(o,x,b,w,h,c=NO,p=(74,120,196),n=0):                              # térreo de vidro com porta, marquise e gente dentro
  o.r(x,b-h,w,h,CR,2.2,2);o.r(x+4,b-h+4,w-8,h-6,(250,226,176),1,1.2);n=n or max(2,int(w//34));[o.l([(x+4+i*(w-8)/n,b-h+4),(x+4+i*(w-8)/n,b-2)],2,CR) for i in range(1,n)];C=x+w/2
  for i in range(n):
    q=x+4+(i+.5)*(w-8)/n
    if abs(q-C)>20:o.gen_(q-4,b-3,(AZ,VM,OC,LL,TQ,RS)[i%6],.82);o.it('vaso',q+8,b-3,.9)
  o.prt(C-15,b,30,h-9,p,vid_=1,dup=1,m=CR);o.p([(C-26,b-h+1),(C-21,b-h-8),(C+21,b-h-8),(C+26,b-h+1)],c,1.8,1.8)
@ob('50-torres-gemeas')
def _(o,b,C,W):
  for s in(-1,1):
    X=C+s*62-35;o.pis(X,b-326,70,288,5,17,VZ,CR,luz=.3);o.r(X-4,b-333,78,9,CR,2,1.9);o.pis(X+8,b-366,54,34,4,2,VZ,CR,luz=.3);o.r(X+4,b-373,62,8,CR,1.8,1.8);o.r(X+16,b-390,38,18,(56,96,170),2.4,1.9);ant(o,X+35,b-390,22);[o.r(X+q,b-324,3.4,286,CR,.8,1.2) for q in(0,66.6)]
    o.gen_(X+14,b-332,(VM,AZ)[s>0],.6) if 0 else None
  o.r(C-29,b-214,58,24,CR,2,1.9);o.r(C-26,b-210,52,16,(250,226,176),1,1.1);[o.l([(C-26+i*13,b-210),(C-26+i*13,b-194)],1.2,CR) for i in range(1,4)];[o.gen(C+d,b-194,c,.55) for d,c in((-19,VM),(-6,AZ),(8,AM),(19,TQ))];[o.ll([(C+s*27,b-190),(C,b-150)],4,CO,1.6) for s in(-1,1)] if 0 else None;[o.p([(C+s*27,b-190),(C+s*27,b-168),(C+s*18,b-190)],CO,1.4,1.6) for s in(-1,1)]
  gb(o,C-112,b,224,40,(56,96,170),n=7);o.r(C-116,b-46,232,7,CR,1.6,1.7);[arv(o,C+s*128,b,1.05) for s in(-1,1)];o.gen(C-44,b,VM,.95);o.gen(C+46,b,AZ,.95);o.gen(C+57,b,AM,.7)
@ob('50-torre-contemporanea')
def _(o,b,C,W):
  f=lambda u:44+13*math.sin(u*math.pi*.92+.35)-22*u*u;H_=380;y=lambda u:b-36-u*H_;L=[(C-f(i/30),y(i/30)) for i in range(31)];R=[(C+f(i/30),y(i/30)-i*.0) for i in range(30,-1,-1)];o.p(L+[(C-f(1)+2,y(1)-8),(C+f(1)-1,y(1)-30)]+R,VZ,5,2.5);n=30
  for i in range(n):
    u=i/n;v=(i+.72)/n;w,w2=f(u)-3,f(v)-3;o.p([(C-w,y(u)-1.5),(C-w2,y(v)),(C+w2,y(v)),(C+w,y(u)-1.5)],(VZ,cla(VZ,.18),esc(VZ,.86))[(i*7)%3],.6,.8);k=5
    for j in range(k):
      if (i*5+j*3)%11==0:o.r(C-w2+3+j*(2*w2-4)/k,y(v)+1.4,(2*w2-4)/k-3,H_/n*.5,(255,226,150),.4,.4)
  [o.l([(C+f(i/30)*u,y(i/30)) for i in range(31)],1.3,BR+(190,)) for u in(-.6,-.2,.2,.6)];o.ll([(C-f(1)+2,y(1)-8),(C+f(1)-1,y(1)-30)],4,CR,1.6);o.p([(C-f(1)+4,y(1)-1),(C-f(1)+5,y(1)-6),(C+f(1)-4,y(1)-25),(C+f(1)-4,y(1)-1)],(74,120,170),1.4,1.4);ant(o,C+f(1)-7,y(1)-28,24)
  gb(o,C-66,b,132,38,(56,96,170),n=4);o.r(C-70,b-44,140,7,CR,1.6,1.7);arv(o,C-86,b,1.1);arv(o,C+88,b,.95);o.gen(C-34,b,OC,.95);o.gen(C+38,b,RS,.95)
@ob('50-torre-comercial')
def _(o,b,C,W):
  o.pis(C-50,b-332,100,290,7,18,VZ,CR,luz=.32);o.r(C-54,b-339,108,9,CR,2,1.9);[o.r(C+s*46-5,b-332,10,288,(206,112,80),1.6,1.7) for s in(-1,1)]
  for k in range(3):y=b-120-k*84;o.r(C-52,y-7,104,8,CR,1.4,1.6);[o.e(C-44+i*11,y-9,6.4,5,(VE,VD2)[i%2],1.3,1.3) for i in range(9)];o.gen_(C+(18,-22,6)[k],y-7,(AZ,VM,OC)[k],.62)
  o.pis(C-36,b-392,72,54,5,3,VZ,CR,luz=.35);o.r(C-40,b-399,80,8,CR,1.8,1.8);o.r(C-27,b-424,54,22,(56,96,170),2.2,1.9);o.l([(C-17,b-413),(C+17,b-413)],2.6,BR);[o.r(C+d,b-403,3,5,FE,.4,.9) for d in(-20,17)];ant(o,C+30,b-399,34)
  gb(o,C-74,b,148,42,(206,112,80),n=4);o.r(C-78,b-48,156,7,CR,1.6,1.7);[arv(o,C+s*92,b,1.05) for s in(-1,1)];o.gen(C-36,b,VM,.95);o.gen(C+38,b,AZ,.95);o.gen(C+49,b,AM,.7)
@ob('50-edificio-ondulado')
def _(o,b,C,W):
  x=24;w=W-48;n=9;h=25;f=lambda q,k:6*math.sin((q-x)/w*math.pi*3.2+k*.0+.4)
  o.p([(x,b-6)]+[(x+w*i/50,b-46-n*h+f(x+w*i/50,0)) for i in range(51)]+[(x+w,b-6)],VZ,4,2.4)
  for k in range(n):
    y=b-46-k*h
    for i in range(12):
      a,c=x+4+i*(w-8)/12,x+4+(i+1)*(w-8)/12-3;v=(i*7+k*5)%10;o.p([(a,y-h+8+f(a,k)),(c,y-h+8+f(c,k)),(c,y-2+f(c,k)),(a,y-2+f(a,k))],(255,226,150) if v<3 else (VZ,(116,176,208))[v%2],.7,.9)
    if k%2==0:i=(k*3+2)%11;o.gen_(x+(i+.6)*(w/12),y+f(x+(i+.6)*(w/12),k)-1,(AZ,VM,OC,LL,TQ)[k//2],.62)
    P=[(x-5+(w+10)*i/50,y+f(x-5+(w+10)*i/50,k)) for i in range(51)];o.p([(a,c-4.4) for a,c in P]+[(a,c+3.6) for a,c in P[::-1]],BR,1.6,1.8)
    if k%2:[o.e(x+16+i*(w-32)/5,y-7+f(x+16+i*(w-32)/5,k),5.4,4,(VE,VD2)[i%2],1,1.2) for i in range(6) if (i+k)%3]
  P=[(x-7+(w+14)*i/50,b-46-n*h+f(x-7+(w+14)*i/50,0)) for i in range(51)];o.p([(a,c-6) for a,c in P]+[(a,c+4) for a,c in P[::-1]],BR,2,2);[o.e(x+20+i*(w-40)/7,b-55-n*h+f(x+20+i*(w-40)/7,0),9,7,(VE,VD2)[i%2],1.8,1.5) for i in range(8)];gb(o,x-2,b,w+4,42,TQ,n=8);[palm(o,q,b,78,1) for q in(12,W-12)];o.gen(C-34,b,VM,.95);o.gen(C+36,b,AZ,.95);o.gen(C+47,b,AM,.7)
@ob('50-edificio-torcido')
def _(o,b,C,W):
  n=26;h=11.4;w=88
  for k in range(n):
    y=b-40-k*h;a=k/n*math.pi*.92;d=26*math.sin(a*1.9+.3)-6;v=w-10*abs(math.sin(a*1.9+.3))-k*.5;s=math.cos(a*1.9+.3);q=C+d
    o.r(q-v/2,y-h,v,h+.6,VZ,1.6,1.2);m=v*(.5+.34*s);o.r(q-v/2+m,y-h+1,v-m-1,h-1,esc(VZ,.78),.8,.4)
    for i in range(6):
      if (i*5+k*7)%9<2:o.r(q-v/2+4+i*(v-8)/6,y-h+3.4,(v-8)/6-2.4,h-5.4,(255,226,150),.5,.5)
      else:o.l([(q-v/2+4+i*(v-8)/6,y-h+3),(q-v/2+4+i*(v-8)/6,y-1)],.9,BR+(150,))
    o.r(q-v/2-4,y-h-1.6,v+8,3.6,BR,1.1,1.4)
  y=b-40-n*h;q=C+26*math.sin(math.pi*.92*1.9+.3)-6;o.r(q-24,y-13,48,12,CO,2,1.8);[o.e(q-34+i*68,y-6,7,6,VE,1.4,1.4) for i in(0,1)];ant(o,q+8,y-13,24);gb(o,C-60,b,120,38,(196,92,70),n=4);o.r(C-64,b-44,128,7,CR,1.6,1.7);arv(o,C-84,b,1.1);arv(o,C+88,b,.95);o.gen(C-32,b,AZ,.95);o.gen(C+36,b,VM,.95);o.gen(C+47,b,AM,.7)
@ob('50-estacao-de-teleferico')
def _(o,b,C,W):
  M_=[(C+18,b),(C+34,b-38),(C+58,b-74),(C+72,b-112),(C+98,b-142),(C+112,b-162),(W-4,b-166),(W-2,b)];o.p(M_,(104,158,96),5,2.4);[o.p([(C+x,b-y),(C+x+12,b-y-8),(C+x+24,b-y-2),(C+x+20,b-y+7),(C+x+4,b-y+7)],(170,166,158),1.8,1.6) for x,y in((62,46),(96,94),(128,38))];[o.pin(C+x,b-y,h,h*.52) for x,y,h in((52,58,34),(84,118,34),(124,60,40),(150,100,38),(154,22,40),(96,20,36),(40,10,30))]
  X=W-62;o.par(X,b-216,56,56,CR,'bloco',soco=PE);o.agu(X,X+56,b-216,24,TE,CR,ab=7,oit=CR);o.jl(X+18,b-206,22,24,CR,luz=1);o.gen(X+8,b-161,VM,.9);o.r(X-14,b-166,18,6,MD,1.2,1.5);Q=(X+2,b-206)
  P=(74,b-128);o.par(14,b-104,112,104,(246,232,206),'bloco',soco=PE);o.cor(14,b-104,112,CR);o.agu(14,126,b-106,36,TE,CR,ab=8,oit=(246,232,206));pla(o,70,b-120,9,lambda x,y:o.p([(x-6,y+4),(x-1,y-5),(x+2,y),(x+4,y-3),(x+7,y+4)],BR,.4,.6),CR,AZ);o.sal(24,b-92,92,32,CR,n=3);o.r(10,b-56,120,6,TE,1.4,1.6);o.prt(24,b,30,46,VE,1,CR,1);o.jl(68,b-44,20,26,CR,luz=1);o.jl(96,b-44,20,26,CR);o.gen(62,b,AZ,.98);o.gen(136,b,OC,.98);o.gen(147,b,AM,.72)
  T=(C+2,b-172);o.p([(T[0]-5,T[1]),(T[0]+5,T[1]),(T[0]+10,b),(T[0]-10,b)],FE,2,2);[o.l([(T[0]-6-k*.8,b-150+k*24),(T[0]+7+k*.8,b-134+k*24)],1.2,CO) for k in range(6)];o.r(T[0]-15,T[1]-5,30,7,FE,1.4,1.7);A=(114,b-116)
  for u,v in((A,(T[0]-10,T[1]-6)),((T[0]+10,T[1]-6),Q)):o.ll([u,v],2,PR,.6)
  def cab(u,v,t,c,g):
    x,y=u[0]+(v[0]-u[0])*t,u[1]+(v[1]-u[1])*t;o.ll([(x,y),(x,y+13)],2.2,FE,1.2);o.r(x-15,y+13,30,28,c,4,2.1);o.r(x-11,y+17,22,12,(250,226,176),1.4,1.2);[o.e(x+d,y+25,2.8,3,PL,.6,.8) or o.p([(x+d-3,y+24),(x+d-2,y+21),(x+d+2,y+21),(x+d+3,y+24)],(66,44,36),.4,.6) or o.r(x+d-3.4,y+27.4,6.8,2.6,q,.4,.7) for d,q in g];o.r(x-15,y+31,30,3,BR,.4,.8)
  cab(A,(T[0]-10,T[1]-6),.5,VM,((-5,AZ),(5,OC)));cab((T[0]+10,T[1]-6),Q,.52,AM,((-5,LL),(5,VM)))
@ob('50-edificio-em-balanco')
def _(o,b,C,W):
  o.par(C-21,b-338,42,338,PE,'bloco');o.r(C-26,b-347,52,11,FE,2.2,2);cxd(o,C-2,b-347,18,10);ant(o,C-12,b-347,24);[o.r(C-4,b-318+k*62,8,34,(255,226,150) if k%2 else NO,1,1.3) for k in range(4)]
  for i in range(5):
    s=-1 if i%2==0 else 1;y=b-52-i*58;x=C-128 if s<0 else C+4;w=124;o.p([(C+s*20,y+3),(C+s*20,y+22),(C+s*58,y+3)],CO,1.8,1.8);c=((222,130,80),CR,(110,160,150),CR,(222,130,80))[i];o.r(x,y-44,w,48,c,3,2.2);o.r(x+7,y-37,w-14,34,(250,226,176),1.4,1.3);o.r(x+7,y-7,w-14,4,(196,150,104),.3,.4);[o.l([(x+7+k*(w-14)/4,y-37),(x+7+k*(w-14)/4,y-3)],2,CR) for k in range(1,4)]
    q=x+(w-14)/8+7;o.gen_(q,y-4,(AZ,VM,OC,LL,TQ)[i],.86);o.it(('quadro','tv','planta','vaso','quadro')[i] if i not in(2,) else 'vaso',q+(w-14)/4,y-(20 if i in(0,1,4) else 5),1);o.gen_(q+(w-14)/2,y-4,(RS,AM,AZ,VM,OC)[i],.86);o.it('vaso',q+(w-14)*.75,y-5,1.1);o.r(x-4,y-50,w+8,8,CR,1.6,1.8);[o.e(x+12+k*(w-24)/6,y-53,6.6,5,(VE,VD2)[k%2],1.4,1.4) for k in range(7)]
  o.r(C-32,b-38,64,38,CR,2,1.9);o.r(C-28,b-34,56,34,(250,226,176),1,1.1);o.prt(C-14,b,28,33,(56,96,170),vid_=1,dup=1,m=CR);o.p([(C-38,b-36),(C-32,b-46),(C+32,b-46),(C+38,b-36)],FE,1.8,1.8);arv(o,20,b,1);arv(o,W-22,b,1.15);o.gen(C-44,b,VM,.95);o.gen(C+46,b,AZ,.95);o.gen(C+57,b,AM,.7);arb(o,C-78,b,1);arb(o,C+88,b,1)
@ob('50-torre-corporativa-escalonada')
def _(o,b,C,W):
  y=b-42;P_=(236,214,170)
  for i,(w,h,nx,ny) in enumerate(((196,78,11,4),(152,82,9,4),(110,82,7,4),(70,60,5,3))):
    o.pis(C-w/2,y-h,w,h,nx,ny,VZ,P_,luz=.32);[o.r(C-w/2+k*w/(nx//2)-2.6,y-h,5.2,h,P_,1,1.3) for k in range(nx//2+1)];o.cor(C-w/2,y-h,w,CR,1);y-=h+6
    if i<3:v=((152,110,70)[i]);[o.e(C+s*(v/2+4+j*9),y+(-1),7,6,(VE,VD2)[j%2],1.5,1.4) for s in(-1,1) for j in range(2)];o.gen_(C+(v/2+12)*(1,-1,1)[i],y+4,(VM,AZ,OC)[i],.6) if 0 else None
  o.p([(C-30,y+2),(C-22,y-16),(C+22,y-16),(C+30,y+2)],CR,2.4,2);o.r(C-12,y-28,24,13,P_,1.8,1.8);[o.r(C-8+k*7,y-25,4,8,NO,.4,.8) for k in range(3)];o.p([(C-10,y-28),(C,y-62),(C+10,y-28)],(96,166,140),2.4,2);o.e(C,y-64,3,3,LT,.8,1.2);o.rel(C,b-42-78-6-41,13) if 0 else None
  gb(o,C-104,b,208,44,(150,56,54),n=6);o.r(C-108,b-50,216,8,CR,1.6,1.8);[arv(o,C+s*122,b,1.05) for s in(-1,1)];o.gen(C-38,b,VM,.95);o.gen(C+40,b,AZ,.95);o.gen(C+51,b,AM,.7)
