"""Peças para repintar as obras antigas no traço novo: paredes com matéria, telhas, cornijas, colunas, vitrines com coisas dentro, gente."""
import sys,random,os,json;sys.path.insert(0,__import__('os').path.dirname(__file__))
from obras_refeitas import *
TQ=(72,150,152);SL=(92,108,128);CE=(158,200,218);RS=(228,152,160);AM=(240,196,92);MT=(170,206,182);MA=(150,100,72);NO=(44,52,84);LJ=(226,134,70);PL=(232,184,140);PQ=(96,70,58);IN=(252,222,160)
esc=lambda c,k=.8:tuple(max(0,min(255,int(v*k))) for v in c)
cla=lambda c,k=.35:tuple(int(v+(255-v)*k) for v in c)
F={}
def ob(n,piso=BG):
  def d(f):F[n]=(f,piso);return f
  return d
def M(f):setattr(O,f.__name__,f);return f
def _l(s,pts,w=1.4,c=OUT+(210,)):
  if len(c)==3:c=c+(255,)
  P=[(x*S,y*S) for x,y in pts];m=int(w*S)+4;x0,y0=max(0,int(min(a for a,_ in P))-m),max(0,int(min(b for _,b in P))-m);x1,y1=min(s.W*S,int(max(a for a,_ in P))+m),min(s.H*S,int(max(b for _,b in P))+m)
  if x1<=x0 or y1<=y0:return
  q=Image.new('RGBA',(x1-x0,y1-y0));ImageDraw.Draw(q).line([(a-x0,b-y0) for a,b in P],fill=c,width=max(1,int(w*S)),joint='curve');s.im.alpha_composite(q,(x0,y0))
O.l=_l
@M
def ll(o,pts,w,c,k=1.6):o.l(pts,w+k,OUT+(255,));o.l(pts,w,c)          # traço com contorno
@M
def par(o,x,y,w,h,c,tx='',b=3.6,soco=None):                             # parede com matéria
  o.r(x,y,w,h,c,b,2.3);r=random.Random(int(x*7+y*3+w));d=esc(c,.62)
  if tx=='tij':
    for k in range(int(h//6)):
      yy=y+3+k*6;o.l([(x+2,yy),(x+w-2,yy)],.7,d+(110,))
      for i in range(int(w//12)):
        xx=x+4+i*12+(k%2)*6
        if xx<x+w-3:o.l([(xx,yy),(xx,yy+6)],.7,d+(100,))
  elif tx=='pedra':
    for k in range(int(h//11)):
      xx=x+4+r.random()*8;yy=y+5+k*11
      while xx<x+w-13:
        q=9+r.random()*8;o.r(xx,yy,q,7,cla(c,.16) if r.random()<.5 else esc(c,.9),1.6,.9);xx+=q+3+r.random()*5
  elif tx=='ripa':[o.l([(x+4+i*7,y+3),(x+4+i*7,y+h-2)],.8,d+(130,)) for i in range(int((w-4)//7)+1)]
  elif tx=='tabua':[o.l([(x+2,y+6+i*7),(x+w-2,y+6+i*7)],.9,d+(130,)) for i in range(int((h-4)//7))]
  elif tx=='bloco':
    for k in range(1,int(h//15)+1):
      yy=y+k*15
      if yy<y+h-3:o.l([(x+2,yy),(x+w-2,yy)],.8,d+(90,))
      for i in range(int(w//26)):
        xx=x+13+i*26+(k%2)*13
        if xx<x+w-3 and yy<y+h:o.l([(xx,yy-15+1),(xx,yy)],.8,d+(80,))
  elif tx=='az':[o.e(x+7+i*10,y+7+k*10,2.6,2.6,AZ if (i+k)%2 else CE,.4,.5) for k in range(int((h-6)//10)) for i in range(int((w-6)//10))]
  elif tx=='painel':
    for i in range(1,int(w//34)+1):o.l([(x+i*34,y+3),(x+i*34,y+h-2)],.9,d+(110,)) if x+i*34<x+w-4 else 0
    for k in range(1,int(h//24)+1):o.l([(x+3,y+k*24),(x+w-3,y+k*24)],.9,d+(110,)) if y+k*24<y+h-4 else 0
  if soco:o.r(x-3,y+h-9,w+6,9,soco,1.8,1.9)
@M
def tel(o,x0,x1,y,h,q=18,c=TE,n=0,ab=5):                                # telhado visto de frente, com telhas
  A=[(x0-ab,y),(x0+q,y-h),(x1-q,y-h),(x1+ab,y)];o.p(A,c,4.2,2.3);n=n or max(5,int((x1-x0)//11));d=esc(c,.58)
  for k in range(1,max(2,int(h//9))):
    u=k/max(2,int(h//9));o.l([(x0-ab+(q+ab)*u+2,y-h*u),(x1+ab-(q+ab)*u-2,y-h*u)],.8,d+(110,))
  for i in range(1,n):u=i/n;o.l([(x0-ab+(x1-x0+2*ab)*u,y-1),(x0+q+(x1-x0-2*q)*u,y-h+1)],1,d+(150,))
  if x1-x0-2*q>4:o.r(x0+q-3,y-h-3,x1-x0-2*q+6,5,esc(c,.86),1.6,1.7)
  o.r(x0-ab-1,y-2,x1-x0+2*ab+2,5,cla(c,.4),1.4,1.7)
@M
def agu(o,x0,x1,y,h,c=TE,m=CR,ab=6,oit=None,tx=1):                      # telhado de duas águas de frente: tímpano e beiral
  C=(x0+x1)/2
  if oit:o.p([(x0,y),(C,y-h),(x1,y)],oit,3,2.1)
  for s in(-1,1):
    e=x0-ab if s<0 else x1+ab;o.p([(e,y+4),(C,y-h-7),(C,y-h+3),(e+s*-9,y+7)],c,2.2,2.1)
    if tx:[o.l([(e+(C-e)*u,y+4-(h+11)*u),(e+(C-e)*u+s*-3,y+11-(h+11)*u)],.8,esc(c,.6)+(150,)) for u in[i/9 for i in range(1,9)]]
@M
def cor(o,x,y,w,c=CR,d=0,h=7):                                          # cornija em dois ressaltos, com dentículos
  o.r(x-4,y-h,w+8,h,c,1.8,1.9);o.r(x-1.5,y,w+3,3.4,esc(c,.9),1,1.4)
  if d:[o.r(x+3+i*8,y+3.6,4,3.6,cla(c,.2),.6,.9) for i in range(int((w-4)//8))]
@M
def col(o,x,b,h,w=9,c=CR,jon=0):                                        # coluna com base, caneluras e capitel
  o.r(x-w*.78,b-4.5,w*1.56,4.5,c,1.2,1.5);o.p([(x-w/2,b-4.5),(x-w*.42,b-h+6),(x+w*.42,b-h+6),(x+w/2,b-4.5)],c,2.6,1.8)
  for d in(-.2,.12):o.l([(x+w*d,b-6),(x+w*d*.9,b-h+7)],.9,esc(c,.6)+(130,))
  o.r(x-w*.8,b-h,w*1.6,3.6,c,1,1.4);o.r(x-w*.6,b-h+3.6,w*1.2,3.4,c,1,1.3)
  if jon:[o.e(x+s*w*.72,b-h+5,2.8,2.8,c,.8,1.2) for s in(-1,1)]
@M
def cols(o,x0,x1,n,b,h,w=9,c=CR,jon=0):[o.col(x0+(x1-x0)*i/(n-1),b,h,w,c,jon) for i in range(n)]
@M
def fro(o,x,y,w,h,c=CR,ci=None,rel=None):                               # frontão com tímpano e relevo
  o.r(x-3,y-6,w+6,7,c,1.8,1.9);o.p([(x-6,y-6),(x+w/2,y-h-6),(x+w+6,y-6)],c,2.8,2.2);o.p([(x+10,y-9),(x+w/2,y-h+1),(x+w-10,y-9)],ci or esc(c,.82),1.6,1.4)
  if rel=='sol':o.e(x+w/2,y-h*.42-5,h*.2,h*.2,LT,1.4,1.4)
  elif rel=='gente':[o.gen_(x+w/2+k*w*.09,y-9,esc(c,.96),(h*.62-abs(k)*h*.15)/25,esc(c,.9),esc(c,.86),esc(c,.8)) for k in range(-3,4)]
  elif rel:rel(x+w/2,y-h*.36-6)
DE_FRENTE={'senta','le','balcao','barista','frente'};ATUAL=['']      # quem olha para quem vê a cena
try:FRENTE={k:{tuple(q) for q in v} for k,v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'frente.json'))).items()}
except OSError:FRENTE={}
@M
def gen_fr(o,x,b,c,s,pele,calca,cab,q,dy,st,at):                         # DE FRENTE: sentado em banco visto de frente, atrás do balcão, na barraca, na vitrine
  f=.5625*s;X=lambda u:x+u*f;Y=lambda v:b+(v+dy)*f;lw=lambda l:max(.55,l*min(1,s));P=lambda L,k,w=1,l=.9:o.p([(X(u),Y(v)) for u,v in L],k,w*s,lw(l));a0=at[0] if at else ''
  def cv(*N):
    R=[N[0]]
    for n in N[1:]:
      if len(n)==2:R.append(n);continue
      a=R[-1];R+=[((1-t)**2*a[0]+2*(1-t)*t*n[0]+t*t*n[2],(1-t)**2*a[1]+2*(1-t)*t*n[1]+t*t*n[3]) for t in(.25,.5,.75,1)]
    return R
  M=lambda A,k,w:o.ll([(X(u),Y(v)) for u,v in A],w*f,k,min(2.4*f,2));SP=(51,36,31);saia=q>>9&3==0 and not st;h=6.2;Hy=-41.6;cp=(q>>13)%3==0;cc=((200,83,63),(63,127,148),(217,154,62),(95,138,84))[(q>>5)%4]
  PO=(q>>10)%3;JX=2.9 if PO else 4.5                                      # joelhos abertos, juntos ou perna cruzada
  if st:
    for k in((-1,) if PO==2 else(-1,1)):z=k*2.4 if PO else k*5.3;P([(k*JX-2,-17),(k*JX+2,-17),(z+2,-9.4),(z-2,-9.4)],esc(calca,.86) if k>0 else calca,.3);P(cv((z-2.4,-7.2),(z-2.5,-10.8,z,-10.8),(z+2.5,-10.8,z+2.4,-7.2)),SP,.2,.7)
  else:
    for k in(-1,1):P([(k*2.2-2.1,-20),(k*2.2+2.1,-20),(k*2.6+2,-2),(k*2.6-2,-2)],pele if saia else esc(calca,.86) if k>0 else calca,.3);P(cv((k*3-2.4,0),(k*3-2.5,-3.6,k*3,-3.6),(k*3+2.5,-3.6,k*3+2.4,0)),SP,.2,.7)
  if cp:P(cv((-h*1.08,Hy-1.8),(-h*1.34,Hy+5.6,-h,Hy+h*1.4),(h,Hy+h*1.4),(h*1.34,Hy+5.6,h*1.08,Hy-1.8)),cab,.3,.8)
  hb=-12 if saia else -19;la=7.2 if saia else 5.2;ro=(q>>7)%4
  P(cv((-5.6,-32.4),(-4.8,-36,-2.2,-36.2),(2.2,-36.2),(4.8,-36,5.6,-32.4),(5.9,-26,la,hb),(0,hb+1.4,-la,hb),(-5.9,-26,-5.6,-32.4)),c,1.8,1.1)
  if a0 in('balcao','barista'):P([(-2.8,-32.4),(2.8,-32.4),(3.4,-28),(4.4,-27),(4.6,hb+2),(-4.6,hb+2),(-4.4,-27),(-3.4,-28)],(63,127,88) if a0=='barista' else cla(cc,.12),.6,.8)
  elif ro==1:
    for k in range(3):o.l([(X(-4.9),Y(-31.4+k*4)),(X(4.9),Y(-31.4+k*4))],1.3*f,cla(c,.6)+(255,))
  elif ro==2:P([(-1.9,-35.8),(1.9,-35.8),(2.1,hb),(-2.1,hb)],(243,230,204),.2,.6)
  if ro in(0,3):P(cv((-2.4,-36.2),(0,-32.4,2.4,-36.2)),pele,.1,.6)
  if a0=='balcao' or a0=='barista':B=((5,-32.6),(8.6,-28),(3.4,-24.6))
  elif a0=='mesa' or a0=='frente' and q&1:B=((5,-32.6),(8.8,-28.4),(4,-28))
  elif a0=='le':B=((5,-32.6),(8.6,-28),(3.4,-23.6))
  elif st:B=((5,-32.6),(7.4,-26.4),(1.8 if PO else 4,-20.6))
  else:B=((5,-32.6),(6.8,-26.6),(6.9,-20.4))
  for k in(-1,1):
    C_=B if k>0 or a0 not in('mesa','frente') else ((5,-32.6),(6.8,-26.6),(6.9,-20.4)) if not st else ((5,-32.6),(7.4,-26.4),(3.6,-20.4))
    M([(k*u,v) for u,v in C_],esc(c,.86) if k>0 else c,3.2);o.e(X(k*C_[2][0]),Y(C_[2][1]+.6),1.8*f,1.8*f,pele,.2,.6)
  if st:
    for k in((-1,) if PO==2 else(-1,1)):P(cv((k*JX-3,-17.4),(k*JX-3,-20.4,k*JX,-20.4),(k*JX+3,-20.4,k*JX+3,-17.4),(k*JX+3,-14.4,k*JX,-14.4),(k*JX-3,-14.4,k*JX-3,-17.4)),calca,.6,.9)
    if PO==2:P([(4.6,-20.6),(-3,-21.8),(-8.2,-18.2),(-6.6,-14.9),(-2.6,-17.6),(4.6,-15.8)],calca,.6,.9);P([(-8.4,-18.4),(-10.2,-16),(-7.6,-13.4),(-6,-15.4)],SP,.2,.7)
    if B[2][1]>-21:[o.e(X(k*B[2][0]),Y(B[2][1]+.6),1.8*f,1.8*f,pele,.2,.6) for k in(-1,1)]
  if a0=='mesa':P([(2.4,-32),(6,-32),(5.4,-27.6),(3,-27.6)],(255,243,220),.2,.7)
  if a0=='le':P([(-6,-28.4),(0,-27),(6,-28.4),(6,-22),(0,-20.6),(-6,-22)],(63,127,148),.3,.8);P([(-5,-29),(0,-27.6),(5,-29),(5,-27.4),(0,-26),(-5,-27.4)],(255,243,220),.1,.6)
  for k in(-1,1):o.e(X(k*h*.9),Y(Hy+.8),1.3*f,1.7*f,pele,.1,.7)
  P(cv((-h*.88,Hy-.6),(-h*.92,Hy-h,0,Hy-h),(h*.92,Hy-h,h*.88,Hy-.6),(h*.86,Hy+h*.98,0,Hy+h),(-h*.86,Hy+h*.98,-h*.88,Hy-.6)),pele,.5,.95)
  P(cv((-h*.98,Hy+.8),(-h*1.1,Hy-h*1.14,0,Hy-h*1.14),(h*1.1,Hy-h*1.14,h*.98,Hy+.8),(h*.8,Hy-1.2,h*.6,Hy-2.6),(0,Hy-h*.5,-h*.5,Hy-2.8),(-h*.8,Hy-1.2,-h*.98,Hy+.8)),cab,.3,.8)
  for u in(-2.2,2.2):o.e(X(u),Y(Hy+.4),.85*f,1.15*f,(29,17,16),0,0)
  o.l([(X(-1.5),Y(Hy+3.1)),(X(0),Y(Hy+3.8)),(X(1.5),Y(Hy+3.1))],.9*f,esc(pele,.5)+(255,))
  ch=(q>>10)%7
  if a0=='barista':ch=0;cc=(63,127,88)
  if ch==0:P(cv((-h*1.02,Hy-2.2),(-h*1.02,Hy-h*1.42,0,Hy-h*1.42),(h*1.02,Hy-h*1.42,h*1.02,Hy-2.2)),cc,.5,.9);P(cv((-h*.92,Hy-2.4),(0,Hy-4.8,h*.92,Hy-2.4),(0,Hy-.2,-h*.92,Hy-2.4)),esc(cc,.8),0,.7)
  if ch==1:P(cv((-h*.8,Hy-3),(-h*.7,Hy-h*1.5,0,Hy-h*1.42),(h*.74,Hy-h*1.5,h*.8,Hy-3)),(224,184,100),.5,.9);P(cv((-h*1.6,Hy-3),(0,Hy-5.2,h*1.6,Hy-3),(0,Hy-.8,-h*1.6,Hy-3)),(224,184,100),.2,.8)
@M
def gen_(o,x,b,c=AZ,s=1,pele=PL,calca=PR,cab=(66,44,36)):               # a figura no Traço da obra: três quartos, contorno marrom, cor fosca, luz de cima à esquerda
  q=(int(abs(x)*13.7)*7919+int(abs(b)*3.1)*104729+sum(c)*31)&0xffff;pd=pele==PL;f=.5625*s;d=1 if q>>3&1 else -1
  if pd:                                                               # gente de verdade varia pele, cabelo, roupa e chapéu; estátua e relevo ficam na cor da pedra
    pele=((232,184,140),(176,113,63),(241,204,166),(125,74,44),(203,145,99),(100,60,38))[q%6];cab=((43,26,18),(91,53,32),(28,20,17),(185,180,172),(168,108,52),(124,50,24))[(q>>4)%6]
    calca=((59,74,99),(91,72,60),(70,80,62),(106,85,112),(47,52,64))[(q>>6)%5] if calca==PR else calca
  at=getattr(o,'ato',None);d=at[1] if at else d;st=getattr(o,'sit',0);dy=7.2 if st else 0
  if pd and s>=.5 and not(at and at[0] in('mesa','joga')) and (st or getattr(o,'fr',0) or at and at[0] in DE_FRENTE or (round(x),round(b)) in FRENTE.get(getattr(o,'nome',None) or ATUAL[0],())):return o.gen_fr(x,b,c,s,pele,calca,cab,q,dy,st,at)
  X=lambda u:x+d*u*f;Y=lambda v:b+(v+dy)*f;P=lambda L,k,w=1,l=.9:o.p([(X(u),Y(v)) for u,v in L],k,w*s,max(.55,l*min(1,s)))
  def curva(*N):                                                       # pontos de controle: (x,y) ou (cx,cy,x,y)
    R=[N[0]]
    for n in N[1:]:
      if len(n)==2:R.append(n);continue
      a=R[-1];R+=[((1-t)**2*a[0]+2*(1-t)*t*n[0]+t*t*n[2],(1-t)**2*a[1]+2*(1-t)*t*n[1]+t*t*n[3]) for t in(.25,.5,.75,1)]
    return R
  saia=pd and q>>9&3==0 and not st;an=(q>>11)%3;pas=(2.2,0,3.4)[an];SP=esc(calca,.5) if not pd else (51,36,31)
  for k,u in((esc(calca,.76),1.6),(calca,-.4)) if st else ():             # sentado: coxa na frente, pé no chão
    if saia:k=pele
    P([(-3,-19.6),(10.4+u,-19.4),(11.6+u,-15),(11+u,-9.2),(7.4+u,-9.2),(7+u,-14.6),(-3,-14.4)],k,.3,.9);P(curva((7+u,-7.2),(7+u,-10),(10.6+u,-10.6,14+u,-8.1),(14+u,-7.2)),SP,.2,.7)
  for k,u in() if st else ((esc(calca,.76),-pas-1.2),(calca,pas+1)):                  # pernas e sapatos
    if saia:k=pele
    P([(-2.4 if u<0 else -.6,-20),(u-1.9,-2),(u+2,-2),(2.2 if u>0 else 1.4,-20)],k,.3,.9);P(curva((u-2.2,0),(u-2.2,-2.8),(u+1.5,-3.4,u+5,-.9),(u+5,0)),SP,.2,.7)
  M=lambda A,k,w:o.ll([(X(u),Y(v)) for u,v in A],w*f,k,min(2.4*f,2))
  M([(-3.4,-33),(-5.8,-27),(-5,-21)],esc(c,.76),3.2)
  if getattr(o,'sit',0):pass
  hb=-12 if saia else -19;la=7.4 if saia else 5.2
  P(curva((-4,-32.5),(-3.6,-36,.4,-36.2),(4.4,-36,5,-32.6),(5.9,-26,la,hb),(0,hb+1.6,-la,hb),(-5.4,-26,-4,-32.5)),c,1.8,1.1)
  P([(1.8,-34.6),(4.6,-32),(la-.7,hb+.4),(la*.45,hb+.8)],esc(c,.86),0,0)
  if pd and (q>>7)%4==1:                                               # camiseta listrada
    for k in range(3):o.l([(X(-3.9),Y(-31.6+k*4)),(X(4.4),Y(-31.6+k*4))],1.3*f,cla(c,.6)+(255,))
  A=(((2.6,-33),(5.2,-27),(8,-22)),((2.6,-33),(6.4,-28),(4.4,-24)),((2.6,-33),(5,-26.6),(5,-20.6)))[(q>>12)%3];M(A,c,3.2);o.e(X(A[2][0]),Y(A[2][1]+.8),1.8*f,1.8*f,pele,.2,.6)
  Hx,Hy,h=.8,-41.6,6.2;cp=pd and (q>>13)%3==0
  if cp:P(curva((Hx-1.2,Hy-h),(Hx-h*1.35,Hy-h*.8,Hx-h*1.1,Hy+h*1.15),(Hx-2,Hy+h*1.5,Hx,Hy+4)),cab,.3,.8)
  P(curva((Hx-h*.88,Hy),(Hx-h*.9,Hy-h,Hx,Hy-h),(Hx+h*.84,Hy-h,Hx+h*.86,Hy-1.2),(Hx+h*1.08,Hy+1.4),(Hx+h*.86,Hy+2.3),(Hx+h*.7,Hy+h,Hx,Hy+h),(Hx-h*.8,Hy+h*.9,Hx-h*.88,Hy)),pele,.5,.95)
  P(curva((Hx-h*.92,Hy+1.1),(Hx-h*1.16,Hy-h*1.14,Hx,Hy-h*1.14),(Hx+h*.94,Hy-h*1.1,Hx+h*.9,Hy-h*.34),(Hx+h*.4,Hy-h*.3,Hx+h*.1,Hy-h*.6),(Hx-h*.3,Hy-h*.1,Hx-h*.5,Hy+.6),(Hx-h*.92,Hy+1.1)),cab,.3,.8)
  if s>.5 and pd:
    for u in(1.2,4.2):o.e(X(Hx+u),Y(Hy+.2),.85*f,1.15*f,(29,17,16),0,0)
  ch=(q>>10)%7 if pd else 9;cc=((200,83,63),(63,127,148),(217,154,62),(95,138,84))[(q>>5)%4]
  if ch==0:P(curva((Hx-h,Hy-1.8),(Hx-h,Hy-h*1.45,Hx,Hy-h*1.45),(Hx+h,Hy-h*1.45,Hx+h*.98,Hy-2.4)),cc,.5,.9);P([(Hx+2,Hy-3.2),(Hx+h*1.7,Hy-2.2),(Hx+h*1.6,Hy-.8),(Hx+2,Hy-1.6)],esc(cc,.8),0,.7)
  if ch==1:P(curva((Hx-h*.8,Hy-3),(Hx-h*.7,Hy-h*1.5,Hx,Hy-h*1.42),(Hx+h*.74,Hy-h*1.5,Hx+h*.8,Hy-3)),(224,184,100),.5,.9);P([(Hx-h*1.55,Hy-3.4),(Hx,Hy-4.6),(Hx+h*1.6,Hy-3),(Hx+h*1.5,Hy-1.9),(Hx,Hy-2.2),(Hx-h*1.5,Hy-2.2)],(224,184,100),.2,.8)
@M
def meia(o,x,pe,c,n,*a,**k):                                             # da cintura para cima, atrás do peitoril em y=pe
  y=int(round(pe*S));bx=o.im.crop((0,y,o.im.width,o.im.height));fr=getattr(o,'fr',0);o.fr=1;o.gen_(x,pe+8.4*n,c,n,*a,**k);o.fr=fr;o.im.paste(bx,(0,y))
def lugar_(o,bx,by,bw,x,K):                                              # cada um no seu lugar do banco, sem sobrepor
  q=4.6*K;x=min(max(x,bx+q),bx+bw-q);L=[v for v,w in o.__dict__.setdefault('sent',[]) if w==(bx,by)]
  for d in(0,4,-4,7,-7,10,-10,13,-13,17,-17,22,-22,30,-30):
    v=x+d*K
    if bx+q-1<=v<=bx+bw-q+1 and all(abs(v-u)>=9.4*K for u in L):o.sent.append((v,(bx,by)));return v
@M
def gen(o,x,b,c=AZ,s=1,pele=PL,calca=PR,cab=(66,44,36)):                # gente do dia a dia, na proporção da porta da obra
  K=getattr(o,'kg',1);bs=getattr(o,'bs',0)
  for bx,by,bw in o.__dict__.get('bcs',[]) if pele==PL and s>=.4 and not getattr(o,'sit',0) and not getattr(o,'ato',None) else():
    if bx-3<=x<=bx+bw+3 and -16<=b-by<=6 and bw>12:                      # no banco, senta de frente
      x=lugar_(o,bx,by,bw,x,K)
      if x is None:return                                                # banco cheio
      o.sit=1;o.ato=('senta',1)
      try:o.gen_(x,by,c,K,pele,calca,cab)
      finally:o.sit=0;o.ato=None
      return
  if pele==PL and bs and b>bs-34 and s<.6:s=.95                          # quem pisa perto do chão da obra tem o tamanho de todo mundo
  if s<.62 or not bs or pele!=PL and max(pele)-min(pele)<60:return o.gen_(x,b,c,s,pele,calca,cab)   # relevo, estátua e gente ao longe
  L=[q for q in o.__dict__.get('jw',[]) if q[0]-1<=x<=q[0]+q[2]+1 and q[1]<b-12 and -3<=q[1]+q[3]-b<=12]
  if L and bs-(L[-1][1]+L[-1][3])>=9:                                    # dentro de janela com peitoril: só o busto
    q=min(L,key=lambda q:q[2]*q[3]);n=min(K*max(.8,min(1,s)),q[3]*.72/18.6);o.__dict__['meios']=o.__dict__.get('meios',0)+1;return o.meia(x,q[1]+q[3]-.4,c,n,pele,calca,cab)
  n=K*(s if s<.92 else 1)
  if L:n=min(n,(L[-1][3]-3)/27.4);b=min(b,L[-1][1]+L[-1][3]-.6)
  for g in o.__dict__.get('gr',[]):                                      # os pés ficam no piso, nunca por cima da travessa
    if g[0]-3<=x<=g[0]+g[2]+3 and -3<=g[1]+g[3]-b<=6 and bs-b>12:b=min(b,g[1]+g[3]-1);break
  o.gen_(x,b,c,n,pele,calca,cab)
  for g in o.__dict__.get('gr',[]):                                      # quem está no terraço fica atrás do guarda-corpo
    if g[0]-3<=x<=g[0]+g[2]+3 and -3<=g[1]+g[3]-b<=6 and bs-b>12:
      h=o.gr[:];grade(o,*g);o.gr=h;break
@M
def jl(o,x,y,w,h,m=CR,v=VI,arco=0,ven=None,flor=0,luz=0,sob=1):          # janela com moldura, peitoril, venezianas e flores
  v=IN if luz else v
  if ven:
    for q in(x-w*.55-2,x+w+2):
      o.r(q,y-1,w*.55,h+2,ven,1,1.4);[o.l([(q+1.4,y+3+k*3.6),(q+w*.55-1.4,y+3+k*3.6)],.7,esc(ven,.6)+(200,)) for k in range(int((h-3)//3.6))]
  jan(o,x,y,w,h,m,v,arco)
  if w>9 and h>12:o.l([(x+w*.12,y+h*.44),(x+w*.38,y+h*.12)],1.1,(236,248,252,150))
  if sob and arco:o.r(x-4,y+h+1,w+8,3,m,.8,1.2)
  if sob and not arco:o.r(x-4,y-5,w+8,3,m,.8,1.2)
  if flor:
    o.r(x-3,y+h+2,w+6,5,MD2,1,1.3);[o.e(x-1+k*(w+2)/4,y+h+1,2.6,2.4,VD2,.6,.8) for k in range(5)];[o.e(x+k*(w)/3,y+h-1,1.7,1.7,(RO,AM,BR,LL)[k%4],.4,.6) for k in range(4)]
@M
def fil(o,x0,x1,n,y,w,h,luz=.2,**k):                                     # fileira de janelas; algumas acesas
  r=random.Random(int(x0*3+y*5+n))
  for i in range(n):o.jl((x0+x1)/2-w/2 if n==1 else x0+(x1-x0-w)*i/(n-1),y,w,h,luz=r.random()<luz,**k)
@M
def bal(o,x,y,w,h=9,c=FE,l=CR):                                          # sacada: laje, guarda-corpo e mãos-francesas
  o.r(x-2,y,w+4,4,l,1.2,1.5);grade(o,x,y-h,w,h,c,4.6);[o.p([(q,y+4),(q+4,y+4),(q+(4 if q<x+w/2 else 0),y+10)],l,.8,1.1) for q in(x+2,x+w-6)]
@M
def prt(o,x,b,w,h,c=MD2,arco=0,m=CR,vid_=0,dup=0):                       # porta com almofadas, bandeira e soleira
  o.__dict__.setdefault('pt',[]).append((x,b,w,h));porta(o,x,b,w,h,c,arco,m);n=2 if dup or w>17 else 1;q=w/n
  for i in range(n):
    if vid_:o.r(x+i*q+2.4,b-h+(h*.24 if arco else 4),q-4.8,h*(.5 if arco else .62),VZ,.8,1)
    else:[o.r(x+i*q+2.4,b-h*(.42+j*.36)+(0),q-4.8,h*.26,esc(c,1.16),.9,.8) for j in(0,1)]
  o.r(x-5,b-2.6,w+10,3,CO,.8,1.2)
@M
def sig(o,x,y,w,c=CR,t=MD2,h=14,n=1):                                    # letreiro
  o.r(x,y,w,h,c,2,1.9);o.r(x+2.6,y+2.6,w-5.2,h-5.2,esc(c,.94),.6,.7);o.l([(x+w*.2,y+h*.5),(x+w*.8,y+h*.5)],2.2,t)
@M
def tol(o,x,y,w,h=13,a=VM,b=CR):toldo(o,x,y,w,h,a,b,max(4,int(w//11)))
@M
def dis(o,x,y,r,c=CR,b=MD2):o.e(x,y,r,r,b,2,2);o.e(x,y,r-3,r-3,c,1.4,1.2)
FUMO=0;BOCAS={}                                                        # FUMO=1 só na medida, para a obra ficar do mesmo tamanho
@M
def cha(o,x,b,w=12,h=30,c=TJ,fum=0):                                     # chaminé: a base sempre entra no telhado (ver fecha_)
  if hasattr(o,'chs') and b<getattr(o,'bs',b)-18:o.chs.append((x,b,w,h,c,fum));return
  _cha(o,x,b,w,h,c,fum)
def _cha(o,x,b,w,h,c,fum):
  o.r(x,b-h,w,h,c,2.2,1.9);d=esc(c,.7)
  for k in range(1,int(h//7)):o.l([(x+1.5,b-h+k*7),(x+w-1.5,b-h+k*7)],.8,d+(130,))
  o.r(x-3,b-h-5,w+6,6,cla(c,.3),1.4,1.6)
  if fum:o.__dict__.setdefault('fums',[]).append((x+w/2,b-h-5))       # a fumaça é efeito vivo do app: aqui só fica anotado de onde ela sai
  if fum and FUMO:[o.e(x+w/2+d,b-h-k,q,q*.86,(236,236,238),1.6,1.3) for d,k,q in((1,11,4),(5,18,5.4),(1,27,6.4))]
def fecha_(o):                                                           # cada chaminé nasce de trás da água do telhado, na altura certa
  D=getattr(o,'ox',0);L=o.__dict__.pop('chs',[]);al=np.asarray(o.im)[...,3]>150
  def topo(x):
    X=int((x+D)*S);
    if not 0<=X<al.shape[1]:return None
    y=np.where(al[:,X])[0];return y[0]/S if len(y) else None
  for x,b,w,h,c,fum in L:
    T=[t for t in(topo(x+w*q) for q in(.08,.35,.65,.92)) if t is not None]
    if not T:_cha(o,x,b,w,h,c,fum);continue
    alto,baixo=min(T),max(T)
    if b>=baixo+3 and alto<b-h*.2 and al[int((b-2)*S),int((x+w/2+D)*S)] and baixo-alto<w*.8 and b-h<alto-8 and baixo-alto<3:
      _cha(o,x,b,w,h,c,fum);continue                                     # já assenta na água de frente
    vis=max(15,min(h*.8,26));ty=min(b-h,alto-vis*.62,baixo-vis);ty=max(ty,baixo-max(34,vis+baixo-alto));pe=baixo+5
    f=o.im;o.im=Image.new('RGBA',f.size);_cha(o,x,pe,w,pe-ty,c,fum);o.im.alpha_composite(f)
@M
def ban(o,x,b,h=30,c=VM,s=1):o.r(x-1.1,b-h,2.2,h,FE,.6,1.2);o.p([(x+s,b-h+1),(x+s*17,b-h+3),(x+s*13,b-h+7),(x+s*17,b-h+12),(x+s,b-h+11)],c,1.2,1.4);o.e(x,b-h-1.6,2,2,LT,.5,.9)
@M
def cup(o,cx,b,rx,ry,c=AZ,n=5,lan=1,cr=None):                            # cúpula com nervuras e lanternim
  o.e(cx,b,rx,ry,c,5,2.3,180,360)
  for i in range(1,n+1):
    u=-1+2*i/(n+1);o.l([(cx+u*rx*math.cos(t*math.pi/16),b-ry*math.sin(t*math.pi/16)) for t in range(0,9)],1.1,(cr or cla(c,.45))+(190,))
  o.r(cx-rx-2,b-2.6,2*rx+4,5,CR,1.4,1.7)
  if lan:o.r(cx-rx*.13-2,b-ry-7,rx*.26+4,9,CR,1.2,1.5);o.e(cx,b-ry-6,rx*.13+2.6,rx*.13+3,c,1.2,1.5,180,360);o.e(cx,b-ry-12-rx*.1,2.2,2.2,LT,.6,1)
@M
def rel(o,x,y,r=11,m=CR):
  o.e(x,y,r,r,m,2,1.9);o.e(x,y,r-2.8,r-2.8,(250,246,232),1,1.1)
  for i in range(12):a=i*math.pi/6;o.l([(x+math.cos(a)*(r-4),y+math.sin(a)*(r-4)),(x+math.cos(a)*(r-5.6),y+math.sin(a)*(r-5.6))],.9,PR)
  o.l([(x,y),(x,y-r*.5)],1.5,PR);o.l([(x,y),(x+r*.36,y+r*.18)],1.5,PR)
@M
def esa(o,cx,b,w,n=4,h=4,c=CO,d=6):[o.r(cx-w/2+i*d,b-(i+1)*h,w-i*2*d,h+.6,c,.9,1.3) for i in range(n)]
@M
def mes(o,x,b,c=VM,g=1):                                                 # mesinha com guarda-sol e gente
  o.r(x-1,b-40,2.2,40,CR,.5,1.1);[o.p([(x,b-50),(x-20+i*8,b-37+abs(i-2)*1.4),(x-12+i*8,b-37+abs(i-1.6)*1.4)],c if i%2==0 else CR,1.1,1.2) for i in range(5)];o.r(x-9,b-14,18,3,MD,1,1.3)
  if g:                                                                  # à mesa, um de frente para o outro, cada um no seu banquinho
    for k,c_ in((-1,AZ),(1,OC)):o.r(x+k*18-4,b-8.6,8,1.8,MD,.4,.8);[o.r(x+k*18+u,b-7,1.3,7,MD2,.3,.6) for u in(-3.2,1.9)];o.ato=('mesa',-k);o.sit=1;o.gen(x+k*18,b,c_,.93);o.ato=None;o.sit=0
@M
def car(o,x,b,s=1,c=VM):                                                 # o mesmo carro da rua, 108 x 42 para uma pessoa de 48
  bs=getattr(o,'bs',0);f=52*s/108
  if abs(b-bs)<9 and not getattr(o,'fixo',0):f=max(f*.85,min(f*1.5,27*getattr(o,'kg',1)/48))
  P=lambda L,k,w=1.4,l=1.5:o.p([(x+u*f,b+v*f) for u,v in L],k,w,l)
  P([(-54,-9),(-54,-21),(-51,-26),(-44,-28),(-37,-38),(-30,-41.5),(-24,-42),(6,-42),(14,-40.5),(21,-34),(27,-28.5),(42,-25.5),(51,-21),(54,-16),(54,-8),(50,-6),(-50,-6)],c,2,1.7);P([(-53,-15),(53,-15),(53,-8),(-53,-8)],esc(c,.86),0,0);P([(-36,-27.5),(-30,-36),(-23,-38.5),(-12,-38.5),(-12,-27.5)],IN,.6,1.1);P([(-8,-27.5),(-8,-38.5),(5,-38.5),(12,-36),(19.5,-27.5)],IN,.6,1.1)
  for u,k in((-22,(91,53,32)),(3,(43,26,18))):o.e(x+u*f,b-32*f,3.6*f,4*f,((203,145,99),(125,74,44))[u>0],.3,.6);o.e(x+u*f,b-34.4*f,3.8*f,2.4*f,k,.2,.4)
  P([(-56,-11.4),(56,-11.4),(56,-6.6),(-56,-6.6)],(239,224,192),.6,1.1);o.e(x+53*f,b-19*f,2*f,3*f,(255,240,184),.2,.7);o.e(x-53.500*f,b-20*f,1.8*f,3*f,(200,67,47),.2,.7)
  for d in(-32,34):o.e(x+d*f,b-9*f,9*f,9*f,(44,34,38),.8,1.1);o.e(x+d*f,b-9*f,5.2*f,5.2*f,(216,200,168),.4,.6)
@M
def bic(o,x,b,s=1,c=VM):
  for d in(-10,10):o.l([(x+d*s+7*s*math.cos(a*.3142),b-7*s+7*s*math.sin(a*.3142)) for a in range(21)],2.6*s,OUT);o.l([(x+d*s+7*s*math.cos(a*.3142),b-7*s+7*s*math.sin(a*.3142)) for a in range(21)],1.1*s,CO)
  o.ll([(x-10*s,b-7*s),(x-4*s,b-17*s),(x+6*s,b-17*s),(x+10*s,b-7*s),(x+6*s,b-19*s),(x+10*s,b-20*s)],1.6*s,c,1.3);o.ll([(x-4*s,b-17*s),(x,b-7*s),(x+6*s,b-17*s)],1.4*s,c,1.2);o.ll([(x-10*s,b-7*s),(x,b-7*s)],1.2*s,c,1.1);o.ll([(x-7*s,b-20*s),(x-1*s,b-20*s)],2.2*s,PR,.6)
@M
def bar(o,x,b,s=1,c=VM,vela=1):
  o.p([(x-22*s,b-9*s),(x+24*s,b-9*s),(x+16*s,b),(x-16*s,b)],c,2,1.8);o.l([(x-19*s,b-6*s),(x+20*s,b-6*s)],1.4,CR)
  if vela:o.r(x-1.2,b-52*s,2.4,44*s,MD2,.6,1.2);o.p([(x+3*s,b-50*s),(x+20*s,b-14*s),(x+3*s,b-14*s)],BR,1.6,1.6);o.p([(x-4*s,b-44*s),(x-15*s,b-14*s),(x-4*s,b-14*s)],CE,1.4,1.4)
@M
def cip(o,x,b,h=60,w=11,c=VE):                                           # cipreste
  o.r(x-1.6,b-9,3.2,9,MD2,.6,1.2);P=[(-.5,.1),(-.46,.3),(-.3,.6),(0,1),(.3,.6),(.46,.3),(.5,.1)];o.p([(x+a*w*2*.55,b-h*q-2) for a,q in P],c,3,1.8);[o.l([(x+d*w,b-h*.14),(x+d*w*.4,b-h*.66)],1,cla(c,.3)+(150,)) for d in(-.28,.1)]
@M
def pin(o,x,b,h=60,w=30,c=VE):
  o.r(x-2.4,b-10,4.8,10,MD2,.8,1.4)
  for k in range(3):q=1-k*.26;y=b-8-h*.27*k;o.p([(x-w/2*q,y),(x-w*.2*q,y-h*.2),(x,y-h*.44),(x+w*.2*q,y-h*.2),(x+w/2*q,y)],c if k%2 else VD2,2.4,1.7)
@M
def flo(o,x0,x1,y,n=8):
  for i in range(n):x=x0+(x1-x0)*i/max(1,n-1);h=5+(i*7%5);o.l([(x,y),(x,y-h)],1.2,VE);o.e(x,y-h-1,2.4,2.4,(RO,AM,LL,BR,LJ)[i%5],.6,.8);o.e(x,y-h-1,.9,.9,LT,.2,.3)
@M
def cer(o,x0,x1,b,h=16,c=BR):                                            # cerquinha
  for y in(b-h*.35,b-h*.75):o.r(x0,y,x1-x0,2.4,c,.6,1.1)
  for i in range(int((x1-x0)//7)+1):x=x0+i*7;o.p([(x-1.9,b),(x-1.9,b-h),(x,b-h-3),(x+1.9,b-h),(x+1.9,b)],c,.7,1.1)
@M
def vas(o,x,b,s=1,c=TE,f=RO):o.p([(x-5*s,b),(x-7*s,b-10*s),(x+7*s,b-10*s),(x+5*s,b)],c,1.6,1.5);o.e(x-4*s,b-14*s,5*s,5*s,VE,1.4,1.3);o.e(x+4*s,b-14*s,5*s,5*s,VD2,1.4,1.3);o.e(x,b-18*s,6*s,5.4*s,VD2,1.4,1.3);[o.e(x+d*s,b-e*s,1.7*s,1.7*s,f,.4,.6) for d,e in((-5,15),(1,20),(5,14))]
@M
def cxs(o,x,b,L=((0,0),(14,0),(7,13)),c=MD,s=12):
  for d,e in L:o.r(x+d,b-e-s,s,s,c,1.6,1.6);o.l([(x+d+2,b-e-2),(x+d+s-2,b-e-s+2)],1,esc(c,.6))
@M
def ban_(o,x,b,w=34):                                                   # banco de praça na régua: assento a 45 cm, encosto a 85 cm
  k=max(1,min(2.6,getattr(o,'kg',1)));w=max(w,min(w*1.5,22*k)) if w>5 else w
  for y,h in((14.4,2),(11.2,2),(7.9,2.6)):o.r(x,b-y*k,w,h*k,MD,.8,1.2)
  [o.r(q,b-(15.2 if q else 0)*k,2*k,15.2*k,FE,.6,1.2) for q in(x+2*k,x+w-4*k)];o.__dict__.setdefault('bcs',[]).append((x,b,w))
# ---- coisas de vitrine: x é o centro, b a base
def _it(o,k,x,b,s=1):
  E=lambda dx,dy,rx,ry,c,l=.9:o.e(x+dx*s,b-dy*s,rx*s,ry*s,c,1,l);R=lambda dx,dy,w,h,c,l=.9:o.r(x+dx*s,b-dy*s,w*s,h*s,c,.8,l);P=lambda q,c,l=.9:o.p([(x+a*s,b-e*s) for a,e in q],c,1,l);L=lambda q,w,c:o.l([(x+a*s,b-e*s) for a,e in q],w*s,c)
  if k=='pao':E(0,3.4,6,3.4,(214,146,72));[L([(d,2),(d+1.4,5.4)],.9,CR) for d in(-3,0,3)]
  elif k=='bague':E(0,2.4,9,2.4,(222,160,84));[L([(d,1.4),(d+1.4,3.6)],.8,CR) for d in(-6,-2,2,6)]
  elif k=='bolo':R(-6,4,12,4,BR);R(-6,8,12,4,RS);R(-4,12,8,4,BR);E(0,13.4,1.6,1.6,VM)
  elif k=='livro':[R(-6+i*2.6,9+i%3,2.4,9+i%3,(VM,AZ,OC,VD,RX)[i],.7) for i in range(5)]
  elif k=='cafe':R(-4,7,8,7,CR);E(5,4,2,2.4,CR);L([(-1.6,8.6),(-.6,11),(-1.6,13)],.9,BR);L([(1.4,8.6),(2.4,11),(1.4,13)],.9,BR)
  elif k=='fruta':[E(dx,dy,2.6,2.6,c) for dx,dy,c in((-5,2.4,VM),(0,2.4,LJ),(5,2.4,AM),(-2.6,6.4,VD2),(2.6,6.4,VM))]
  elif k=='verde':E(-4,3,3.6,3,VD2);E(3,3,4,3.4,VD);E(0,6.6,3,2.6,LJ)
  elif k=='frasco':[R(-6+i*4.4,8-i%2*2,3.6,8-i%2*2,(BR,VD2,AZ)[i]) for i in range(3)];[R(-5.4+i*4.4,9.6-i%2*2,2.4,1.8,VM) for i in range(3)]
  elif k=='flor':P([(-3.4,0),(-4.4,6),(4.4,6),(3.4,0)],TE);[E(dx,dy,2.4,2.4,c) for dx,dy,c in((-3.6,9,RO),(0,11.4,AM),(3.6,9,LL))]
  elif k=='sapato':P([(-6,0),(-6,6),(-2.6,6),(1,3.2),(6,2.6),(6.6,0)],VM);R(-6,1.2,12.6,1.4,PR)
  elif k=='bota':P([(-4,0),(-4,11),(1.4,11),(1.4,4.4),(6,3.4),(6.4,0)],MD);R(-4,1.4,10.4,1.6,PR)
  elif k=='oculos':E(-4,4,3.4,3.4,PR);E(4,4,3.4,3.4,PR);E(-4,4,2.1,2.1,VZ,.4);E(4,4,2.1,2.1,VZ,.4);L([(-1,4.6),(1,4.6)],1,PR)
  elif k=='anel':E(0,3.4,3.6,3.6,LT);E(0,3.4,2,2,NO,.5);P([(-2.4,8.6),(0,6.2),(2.4,8.6),(1.4,10.4),(-1.4,10.4)],CE)
  elif k=='colar':P([(-5,0),(-4,9),(-1.6,12),(1.6,12),(4,9),(5,0)],(92,60,96));L([(-3,9),(0,3.6),(3,9)],1,LT);E(0,3,1.5,1.7,CE,.6)
  elif k=='relogio':E(0,5,5,5,LT);E(0,5,3.6,3.6,BR,.5);L([(0,5),(0,8)],.8,PR);L([(0,5),(2,4)],.8,PR)
  elif k=='disco':E(0,5,5.4,5.4,PR);E(0,5,1.9,1.9,VM,.5)
  elif k=='urso':E(-2.6,10.6,1.6,1.6,MD);E(2.6,10.6,1.6,1.6,MD);E(0,3.4,4,3.8,MD);E(0,8.6,3.4,3.2,MD);E(0,8,1.4,1.1,CR,.4)
  elif k=='cubo':R(-6,6,6,6,AZ);R(1,6,6,6,VM);R(-2.4,12,6,6,AM)
  elif k=='robo':R(-4,8,8,7,CE);R(-3,13,6,5,CO);E(-1.3,11,.9,.9,VM,.3);E(1.3,11,.9,.9,VM,.3)
  elif k=='peixe':E(0,3.4,5.4,2.8,CE);P([(4,3.4),(8,6),(8,.8)],CE);E(-3,4,.7,.7,PR,.2)
  elif k=='carne':P([(-5,1),(-6,6),(-1,9),(5,7),(6,2),(1,0)],(206,82,80));E(1,4.6,1.7,1.5,BR,.6)
  elif k=='linguica':[E(-5+i*5,4+(i%2)*1.4,3,1.8,(186,70,62)) for i in range(3)]
  elif k=='sorvete':P([(-3,6),(0,-0),(3,6)],OC);E(0,8,3.6,3.2,RS);E(0,11.6,2.8,2.6,MT)
  elif k=='pizza':P([(-6,9),(6,9),(0,0)],AM);R(-6.4,10.6,12.8,2.4,OC);[E(a,e,1.2,1.2,VM,.4) for a,e in((-2,7),(2,6.4),(0,3.6))]
  elif k=='roupa':P([(-3,0),(-3.4,7),(-6,5.6),(-4,10.6),(4,10.6),(6,5.6),(3.4,7),(3,0)],(AZ,VM,VD,OC,RX)[int(x)%5]);L([(-1.6,10.6),(0,12.6),(1.6,10.6)],.9,FE)
  elif k=='vestido':P([(-6,0),(-2.4,8),(-3,12.6),(3,12.6),(2.4,8),(6,0)],(RS,LL,MT,VM)[int(x)%4])
  elif k=='violao':E(0,3.4,3.8,3.4,MD);E(0,7.6,2.8,2.6,MD);E(0,5,1.3,1.3,PR,.3);R(-.9,16,1.8,8,MD2,.7)
  elif k=='violino':E(0,3,3,3,(166,72,40));E(0,7,2.4,2.2,(166,72,40));R(-.7,14,1.4,8,PR,.6)
  elif k=='camera':R(-6,7.6,12,7.6,PR);R(-3,9.6,5,2.4,PR);E(0,3.8,3,3,CE);E(0,3.8,1.4,1.4,NO,.3)
  elif k=='foto':R(-4.6,12,9.2,12,BR);R(-3.2,10.6,6.4,7,CE,.6)
  elif k=='vaso':P([(-2.4,0),(-5,5),(-2,9),(-2.8,11.6),(2.8,11.6),(2,9),(5,5),(2.4,0)],(TE,AZ,OC)[int(x)%3])
  elif k=='ferro':L([(0,0),(0,10)],2,MD2);R(-4,13,8,4,FE)
  elif k=='chave':L([(-3,1),(2,8)],2.4,CO);E(3,9.4,2.8,2.8,CO);E(3.8,10.4,1.3,1.3,NO,.3)
  elif k=='lata':[R(-6+i*6,5.4,5,5.4,(VM,AZ,AM)[i]) for i in range(2)];R(-3,11,5,5.4,VD)
  elif k=='osso':R(-4,4.4,8,2.4,BR);[E(a,e,1.7,1.7,BR,.6) for a in(-4.4,4.4) for e in(2,4.6)]
  elif k=='ca':E(0,3.4,4.6,3.2,MD);E(4.4,7,2.8,2.6,MD);P([(2.4,8.6),(1.6,5),(3.4,6.4)],MD2,.6);E(5.4,7.4,.6,.6,PR,.2);L([(-4,4.6),(-6.6,8)],1.4,MD)
  elif k=='gato':E(0,3.4,3.4,3.6,(110,110,118));E(0,8.4,2.7,2.5,(110,110,118));P([(-2.6,9),(-2.4,12.4),(-.4,10.6)],(110,110,118),.6);P([(2.6,9),(2.4,12.4),(.4,10.6)],(110,110,118),.6)
  elif k=='suco':P([(-3,0),(-4,9),(4,9),(3,0)],(LJ,VM,VD2)[int(x)%3]);L([(1,9),(3.6,13.4)],1,BR)
  elif k=='bala':P([(-4,0),(-4.4,8),(4.4,8),(4,0)],CE);[E(a,e,1.2,1.2,c,.3) for a,e,c in((-2,2,VM),(1.4,2.4,AM),(-.4,4.6,VD),(2.2,5.4,RX),(-2.4,6,LJ))];R(-3.6,10,7.2,2,VM)
  elif k=='carretel':[ (R(-6+i*6,8,5,1.6,MD),R(-5.4+i*6,6.6,3.8,5,(VM,AZ,AM)[i]),R(-6+i*6,1.6,5,1.6,MD)) for i in range(3)]
  elif k=='caderno':R(-5,10,8,10,AZ);R(-1,8,7,8,OC);L([(4.4,1),(6.6,13)],1.6,AM)
  elif k=='pacote':R(-6,8,12,8,MD);L([(0,0),(0,8)],1.4,VM);L([(-6,4),(6,4)],1.4,VM)
  elif k=='carta':R(-6,8,12,8,BR);L([(-6,8),(0,3.4),(6,8)],1,MD2)
  elif k=='taca':P([(-3.4,11),(3.4,11),(2,6),(.6,5),(.6,1.6),(-.6,1.6),(-.6,5),(-2,6)],LT);R(-2.4,1.6,4.8,1.6,LT)
  elif k=='quadro':R(-6,12,12,12,LT);R(-4.4,10.4,8.8,8.8,(CE,RS,MT)[int(x)%3],.6)
  elif k=='maq':R(-6,13,12,13,BR);E(0,6,4,4,CE);E(0,6,2.4,2.4,AZ,.5);R(-4.4,12,3,1.4,AZ,.4)
  elif k=='tv':R(-6,10,12,8,PR);R(-4.8,9,9.6,6,CE,.4)
  elif k=='halter':R(-5,4,10,1.6,CO);[R(a,6.6,2.6,6.6,PR) for a in(-6.6,4)]
  elif k=='garrafa':[ (R(-5+i*5,7,3.6,7,(VE,VM,AM)[i]),R(-4+i*5,11,1.6,4,(VE,VM,AM)[i],.7)) for i in range(3)]
  elif k=='prato':E(0,1.6,6,1.6,BR);E(0,3.4,3.6,2.2,LJ)
O.it=lambda o,k,x,b,s=1:_it(o,k,x,b,s)
@M
def vit(o,x,y,w,h,L,m=MD2,s=1,pr=0,fu=IN,gente_=None,vz=1):              # vitrine: interior aceso, prateleiras cheias, vidro e reflexo
  for px,pb,pw,ph in o.__dict__.get('portas',[]):                        # respiro de parede entre a vitrine e a porta
    if pb-ph<y+h and pb>y:
      if x<px and x+w>px-11:w=px-11-x
      elif x+w>px+pw and x<px+pw+11:w=x+w-(px+pw+11);x=px+pw+11
  if w<12:return
  o.r(x-3,y-3,w+6,h+6,m,1.8,1.9);o.r(x,y,w,h,fu,.6,1);n=max(1,int(w//(15*s)));alt=h/(pr+1)
  o.r(x+1,y+1,w-2,h*.2,esc(fu,.86),.2,0)
  for k in range(pr+1):
    yb=y+alt*(k+1)-2;o.r(x+1,yb,w-2,2.4,MD,.4,.8)
    for i in range(n):
      if gente_ is not None and k==pr and i==n//2:o.ato=('balcao',1);o.gen(x+w*(i+.5)/n,yb,gente_,min(1,(h-4)/28));o.ato=None;continue
      o.it(L[(i+k*2)%len(L)],x+w*(i+.5)/n,yb,s)
  if vz:[o.l([(x+w*a,y+h*.55),(x+w*(a+.13),y+h*.08)],1.5,(255,255,255,90)) for a in(.08,.56)]
@M
def sal(o,x,y,w,h,m=CR,fu=IN,c=(AZ,VM,OC),n=2,mob='mesa'):                # sala vista pela janela
  bs=getattr(o,'bs',y+h);chao=bs-(y+h)<13;r=random.Random(int(x*3+y*7+w))
  o.r(x-3,y-3,w+6,h+6,m,1.8,1.9);o.r(x,y,w,h,fu,.6,1);J=o.__dict__.pop('jw',None);K=getattr(o,'kg',1)
  if h>20:                                                               # parede do fundo: quadros entre as pessoas
    for i in range(max(1,n-1)):
      q=x+w*(i+1)/n if n>1 else x+w*.24;a=min(8,w/n*.3);o.r(q-a/2,y+h*.26,a,a*.8,(CE,RS,MT,AM)[(i+int(x))%4],.5,.9)
  if chao:o.r(x+1,y+h-h*.13,w-2,h*.13-1,esc(fu,.72),.2,0)
  if chao and mob=='mesa':                                               # antes duas pessoas na mesma mesa do que cada uma sozinha na sua
    while n>1 and w/n<=40*min(K,(h-5)/28):n-=1
  for i in range(n):
    X=x+w*(i+.5)/n;k=c[i%len(c)]
    if chao:
      s=min(K,(h-5)/28);B_=y+h-1.4
      if mob=='mesa' and s>=.5:                                          # sentados à mesa, um de frente para o outro
        z=min(15.5*s,w/n/2-6*s) if w/n>40*s else 13*s;dois=w/n>40*s;mx=X if dois else X+6*s;q=mx-8*s
        for e_,c_ in(((-1,k),(1,c[(i+1)%len(c)])) if dois else((-1,k),)):
          o.r(mx+e_*z-4*s,B_-8.6*s,8*s,1.8*s,MD,.3,.6);[o.r(mx+e_*z+u*s,B_-7*s,1.2,7*s,MD2,.2,.5) for u in(-3.2,2)];o.ato=('joga',-e_);o.sit=1;o.gen_(mx+e_*z,B_,c_,s);o.ato=None;o.sit=0
        o.r(q,B_-11.4*s,16*s,2.2*s,MD,.6,1);o.r(mx-.9*s,B_-9.4*s,1.8*s,9.4*s,MD2,.3,.6);o.it(('flor','cafe','livro','fruta')[(i+int(x))%4],mx,B_-11.4*s,.6);continue
      o.ato=('frente',1);o.gen_(X-(6 if mob=='mesa' else 0),B_,k,s);o.ato=None
      if mob=='mesa':q=X+1;o.r(q,y+h-11.5*s,13,2.4,MD,.6,1);[o.r(q+e,y+h-9.4*s,1.8,8.2*s,MD2,.4,.7) for e in(1.4,9.8)];o.it(('flor','cafe','livro','fruta')[(i+int(x))%4],q+6.5,y+h-11.5*s,.62)
    else:                                                                # janela com peitoril: gente da cintura para cima, móvel atrás do vidro
      s=min(K,h*.74/18.6);o.meia(X-(5 if mob=='mesa' else 0),y+h-.4,k,s)
      if mob=='mesa' and w/n>20:o.it(('flor','cafe','livro','fruta')[(i+int(x))%4],X+9,y+h-.8,min(.8,h/42))
  [o.l([(x+w*q,y),(x+w*q,y+h*.1)],1,PR) or o.p([(x+w*q-4.6,y+h*.2),(x+w*q-1.8,y+h*.1),(x+w*q+1.8,y+h*.1),(x+w*q+4.6,y+h*.2)],AM,.8,1) for q in(.5,) for _ in(0,)] if h>30 else 0
  [o.l([(x+w*a,y+h*.5),(x+w*(a+.12),y+h*.1)],1.4,(255,255,255,80)) for a in(.1,.6)]
  if J is not None:o.jw=J
@M
def sol(o,x,y,n,dx=30,w=26,inc=0,q=11):                                  # placas solares com pés sobre o telhado; inc = subida por unidade
  for i in range(n):
    a=x+i*dx;f=lambda e:y-(a+e-x)*inc
    for e in(5,w-3):o.l([(a+e,f(e)+1),(a+e+(3 if e>9 else 0),f(e)-(q if e>9 else 3))],3,OUT+(255,));o.l([(a+e,f(e)+1),(a+e+(3 if e>9 else 0),f(e)-(q if e>9 else 3))],1.5,CO+(255,))
    P=[(a,f(0)-1.6),(a+w,f(w)-1.6),(a+w+4,f(w)-q-1),(a+4,f(0)-q-1)];o.p(P,(58,86,140),1.4,1.7);o.l([((P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2),((P[2][0]+P[3][0])/2,(P[2][1]+P[3][1])/2)],1,CE+(220,));o.l([((P[0][0]+P[3][0])/2,(P[0][1]+P[3][1])/2),((P[1][0]+P[2][0])/2,(P[1][1]+P[2][1])/2)],1,CE+(220,))
@M
def pis(o,x,y,w,h,nx,ny,c=VZ,m=CR,la=None,luz=.12,gap=2.6):              # torre: andares com laje, vidros e algumas luzes
  r=random.Random(int(w*7+h));o.r(x,y,w,h,m,3.6,2.2);ah=h/ny;aw=w/nx
  for k in range(ny):
    for i in range(nx):
      l=r.random()<luz;o.r(x+i*aw+gap/2,y+k*ah+gap,aw-gap,ah-gap-1.6,AM if l else (c if (i+k)%4 else cla(c,.22)),.7,.8)
    if la:o.r(x-2,y+(k+1)*ah-1.6,w+4,3,la,.8,1.2)
  o.l([(x+w*.12,y+h*.3),(x+w*.4,y+h*.06)],1.8,(255,255,255,80))
_p0=O.p;_l0=O.l
JAN={tuple(IN),tuple(VZ),tuple(VI),(232,166,60)}
def vidro(c):c=tuple(c)[:3];return c in JAN or (min(c)>150 and c[2]>=c[0] and max(c)-min(c)<90) or (c[0]>235 and c[1]>215 and c[2]<205)
def _pj(s,pts,cor,bev=3,lw=2.4):
  _p0(s,[(x+getattr(s,'ox',0),y) for x,y in pts],cor,bev,lw)
  if hasattr(s,'jw') and (len(pts)<8 or len(pts)==49) and vidro(cor):
    X=[a for a,_ in pts];Y=[b for _,b in pts];w,h=max(X)-min(X),max(Y)-min(Y)
    if w>9 and h>14:s.jw.append((min(X),min(Y),w,h))
O.p=_pj
O.l=lambda s,pts,w=1.4,c=OUT+(210,):_l0(s,[(x+getattr(s,'ox',0),y) for x,y in pts],w,c)
def piso_(o,b,W,D,piso):                             # a calçada vai até onde há gente, árvore ou pilar: nada fica pendurado na beira
  if not piso:return
  c=np.where((np.asarray(o.im)[int((b-7)*S):int((b-1)*S),:,3]>140).any(0))[0];lo,hi=(c[0]/S-D-4,c[-1]/S-D+4) if len(c) else (3,W-3);lo,hi=max(-D+4,min(3,lo)),min(W+D-4,max(W-3,hi))
  a=o.im;o.im=Image.new('RGBA',a.size);o.r(lo,b,hi-lo,13,piso);[o.l([(lo+9+i*19,b+1),(lo+9+i*19,b+12)],.8,esc(piso,.72)+(150,)) for i in range(int((hi-lo-8)//19)+1)];o.im.alpha_composite(a)
def faz(n,pasta='novas'):                          # desenha com folga e encaixa na medida da obra, sem cortar nada
  W,H=TAM[n];f,piso=F[n];k0=piso=='K0' and not any(a in n for a in getattr(sys.modules.get('nres'),'AG_',()))
  if k0:o_=O.chao;O.chao=lambda s,m=3:None
  try:return _faz(n,pasta,W,H,f,piso,k0)
  finally:
    if k0:O.chao=o_
# obras que tinham uma tira de chão embaixo: a tira não é desenhada e a obra desce até o chão da cena
TIRA=set('05-parada-de-onibus 05-praca-de-bolso 05-jardim-urbano 05-pergolado 05-banco-publico 05-abrigo-de-bonde 05-paraciclo 05-floreira 05-portal-de-parque 05-mirante 05-horta-comunitaria 05-passarela 05-alameda 05-jardim-japones 05-mesa-de-xadrez 05-estacao-de-recarga 05-anfiteatro-aberto 05-portal-de-praca 05-lago-com-ponte 05-cascata 05-caramanchao 05-bosque-de-pinheiros 05-lago-de-carpas 05-estacao-de-bicicletas 05-moinho-de-vento 05-cerca-viva-com-portao 05-food-truck 05-muro-de-arte 05-palco-ao-ar-livre 05-rampa-acessivel 05-bambuzal 25-posto-de-gasolina 50-estacao-rodoviaria 50-centro-esportivo 90-estacao-ferroviaria 90-estacao-central 15-casario-de-goias 25-monumento-aos-acorianos'.split())
def semtira(f):
  def g(o,b,C,W):
    r0=o.r;o.tira=0
    def r(x,y,w,h,*a,**k):
      if not o.tira and x<=26 and w>W*.6 and h<=10.5 and b-10<y and y+h>=b-1:o.tira=h-1;return
      return r0(x,y,w,h,*a,**k)
    o.r=r
    try:f(o,b,C,W)
    finally:del o.r
  return g
FORCA=BB_=TR_=None                                   # viva.py usa: a mesma medida nas três voltas, e a conta que leva o desenho à imagem
def _faz(n,pasta,W,H,f,piso,k0,bb0=None):
  global FUMO
  if n in TIRA and not hasattr(f,'st'):f=semtira(f);f.st=1
  PI_=piso
  K,D=(0,0) if piso=='K0' else (90,70);piso=None if piso=='K0' else piso;o=O(W+2*D,H+K);o.ox=D;Y=H+K
  FUMO=0 if bb0 else 1
  a=O(8,8);a.r=a.p=a.l=a.e=lambda *q,**k:None;a.pt=[];a.bs=Y-15        # ensaio sem desenhar: mede as portas
  try:f(a,Y-15,W/2,W)
  except Exception:pass
  P=[h for x,b,w,h in a.pt if abs(b-(Y-15))<16 and h>18] or [h for x,b,w,h in a.pt if h>18];o.kg=max(1,min(2.6,.8*sorted(P)[len(P)//2]/27)) if P else 1.12
  o.portas=list(a.pt);o.bs=Y-15;o.jw=[];o.gr=[];o.chs=[];f(o,Y-15,W/2,W);fecha_(o);agua=piso and piso[2]>piso[0]+40;piso_(o,Y-15,W,D,piso) if agua else 0;L_=13 if piso and not agua or k0 else 0;L_+=2*(k0 and any(a in n for a in('forte-','fortaleza-de','gasometro','amsterda','palafita')));Y-=L_                                       # sem laje: a obra apoia direto no chão da cena
  if L_:
    m=Image.new('RGBA',o.im.size);m.paste(o.im.crop((0,0,o.im.width,Y*S)),(0,0));o.im=m
  if getattr(o,'tira',0):                                               # corta o que sobrou abaixo do pé da obra
    c=int(round(o.tira*S));m=Image.new('RGBA',o.im.size);m.paste(o.im.crop((0,0,o.im.width,Y*S-c)),(0,c));o.im=m
  global BB_,TR_;bb=FORCA or bb0 or o.im.getbbox();BB_=bb;alto=Y-bb[1]/S+2;alto=max([alto]+[Y-y0-(getattr(o,'tira',0) or 0)+1 for _,y0,_ in o.__dict__.get('folga',())]);meia=max((W/2+D)-bb[0]/S,bb[2]/S-(W/2+D))+1;meia=max([meia]+[max(W/2-x0,x1-W/2)+1 for x0,_,x1 in o.__dict__.get('folga',())]);im=o.im;e=min(1,H/alto,W/2/meia)
  if e<.995:q=im.resize((int(im.width*e),int(im.height*e)),Image.LANCZOS);im=Image.new('RGBA',im.size);im.alpha_composite(q,((im.width-q.width)//2,int(Y*S)-int(Y*S*e)))
  TR_=(D,e,Y,getattr(o,'tira',0) or 0,K-L_)
  if o.__dict__.get('fums') and not bb0:                                # tem chaminé: mede com a fumaça e desenha sem ela
    BOCAS[n]=[(round((((x+D-(W/2+D))*e)+W/2)/W,3),round((Y+(y-Y)*e-(K-L_))/H,3)) for x,y in o.fums]
    FUMO=0;return _faz(n,pasta,W,H,f,PI_,k0,bb)
  o.im=im.crop((D*S,(K-L_)*S,(D+W)*S,Y*S));o.W=W;salva(o,n,W,H,pasta);return n,round(alto/H,2)
import json
TAM={x[0]:(int(x[2]),int(x[3])) for x in json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'obras.json')))}
