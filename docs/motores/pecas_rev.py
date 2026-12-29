"""Peças novas da revisão: rede, deque e escada."""
from kit2 import *
def rede(o,x0,x1,y,f=16,c=LJ):                                           # rede de dormir pendurada em dois pontos
  P=[(x0+(x1-x0)*i/12,y+f*4*(i/12)*(1-i/12)) for i in range(13)];a,b_=P[2],P[10];o.ll(P,1.2,CR,1.2)
  o.p(P[2:11]+[(p[0],p[1]-6*math.sin(math.pi*(i)/8)) for i,p in list(enumerate(P[2:11]))[::-1]],c,1.6,1.6);[o.l([P[k],(P[k][0],P[k][1]-4)],1.2,CR) for k in(4,6,8)]
def deck(o,x,y,w,h=7,c=MD):o.r(x,y,w,h,c,1.8,1.9);[o.l([(x+6+i*10,y+1),(x+6+i*10,y+h-1)],.8,esc(c,.6)+(170,)) for i in range(int((w-6)//10))]
def esc_(o,x,y,x2,b,n=7,c=MD,m=MD2):                                      # escada de verdade, vista de lado: banzo, degraus e corrimão
  for i in range(n):
    u=(i+.5)/n;X=x+(x2-x)*i/n;Y=y+(b-y)*(i+1)/n;o.r(min(X,X+(x2-x)/n)-.5,Y-3,abs(x2-x)/n+1.5,b-Y+3 if m is None else 3.4,c,.6,1.1)
  if m:o.ll([(x,y+3),(x2,b)],2.6,m,1.4);o.ll([(x,y-15),(x2,b-16)],1.8,m,1.3);[o.ll([(x+(x2-x)*u,y+(b-y)*u),(x+(x2-x)*u,y-16+(b-y)*u)],1.4,m,1.1) for u in(0,.5,1)]
