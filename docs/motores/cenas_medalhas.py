"""Fundos e chãos das medalhas de conceito: 23 famílias. Cada família devolve (longe, perto, chão).
Chão sempre com ponto de fuga: câmera a 1 unidade do chão, horizonte em y=430, 530 px por unidade na frente."""
import math,random
K='#26160c';VX,VY,F=310,430,530;YB,YF=700,985          # fundo e frente do chão
hs=lambda h,s,l,a=1:f'hsl({h%360:.0f} {s:.0f}% {l:.0f}% / {a})'
P=lambda x,z:(VX+x*F/z,VY+F/z)                            # ponto do chão (x para o lado, z para longe)
ZB,ZF=F/(YB-VY),F/(YF-VY)
def q(x0,z0,x1,z1,c,e=''):
 p=[P(x0,z0),P(x1,z0),P(x1,z1),P(x0,z1)];return '<path d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in p)+f'Z" fill="{c}" {e}/>'
def pol(pts,c,e=''):return '<path d="M'+'L'.join('{:.1f} {:.1f}'.format(*P(*p)) for p in pts)+f'Z" fill="{c}" {e}/>'
def elipse(x,z,rx,rz,c,e=''):
 a,b=P(x,z);return f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="{rx*F/z:.1f}" ry="{(P(0,z-rz)[1]-P(0,z+rz)[1])/2:.1f}" fill="{c}" {e}/>'
TR=f'stroke="{K}" stroke-opacity=".62" stroke-width="1.8" stroke-linejoin="round"'
def faixas(d):                                            # linhas de profundidade, de trás para a frente
 z=ZB+.02;L=[]
 while z>ZF-d:L.append((z,z-d));z-=d
 return L
def tijolo(cs,w=.3,d=.13,junta='#2b1713',r=3,extra=None):
 R=random.Random(r);o=f'<rect x="40" y="{YB}" width="540" height="330" fill="{junta}"/>'
 for i,(a,b) in enumerate(faixas(d)):
  x=-1.2-(i%2)*w/2
  while x<1.2:
   g=.012;o+=q(x+g,a-g*.7,x+w-g,b+g*.7,R.choice(cs),TR)
   o+=q(x+g,a-g*.7,x+w-g,a-d*.26,'rgba(255,246,222,.16)')
   if extra and R.random()<extra[0]:o+=extra[1](x+w/2,(a+b)/2)
   x+=w
 return o
def tabuas(cs,w=.17,junta=K,pregos=None,r=5):
 R=random.Random(r);o='';x=-1.25;i=0
 while x<1.25:
  o+=q(x,ZB+.02,x+w,ZF-.1,cs[i%len(cs)],TR)+q(x,ZB+.02,x+w*.16,ZF-.1,'rgba(255,246,222,.13)')
  z=ZB-R.uniform(.1,.5)
  while z>ZF-.1:
   a=P(x,z);b=P(x+w,z);o+=f'<path d="M{a[0]:.1f} {a[1]:.1f}H{b[0]:.1f}" {TR}/>'
   if pregos:
    for m in(.25,.75):o+=elipse(x+w*m,z-.03,.012,.012,pregos)
   z-=R.uniform(.45,.8)
  for _ in range(2):
   xx=x+w*R.uniform(.3,.8);z0=R.uniform(ZF,ZB-.2);a=P(xx,z0+.25);b=P(xx,z0);o+=f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="{K}" stroke-opacity=".24" stroke-width="1.5"/>'
  x+=w;i+=1
 return o
def xadrez(c1,c2,w=.2,extra=None,tri=None):
 o=f'<rect x="40" y="{YB}" width="540" height="330" fill="{K}"/>'
 for i,(a,b) in enumerate(faixas(w)):
  n=-7
  while n<7:
   x=n*w;c=c1 if (i+n)%2 else c2;o+=q(x+.006,a-.005,x+w-.006,b+.005,c,TR)
   if tri:o+=pol([(x+.006,a-.005),(x+w-.006,a-.005),(x+.006,b+.005)],tri,TR)
   if extra:o+=extra(x+w/2,(a+b)/2,(i+n)%2,i,n)
   n+=1
 return o
def chao_terra(grama,terra,r=8,coisa=None,campo=None,sulco=None):
 R=random.Random(r);o=f'<rect x="40" y="{YB}" width="540" height="330" fill="{campo or terra}"/>'
 if sulco:                                                # terra arada: os sulcos correm para o ponto de fuga
  x=-1.26;i=0
  while x<1.26:o+=q(x,ZB+.02,x+.14,ZF-.1,sulco[i%2],TR)+q(x+.02,ZB+.02,x+.05,ZF-.1,'rgba(255,246,222,.1)');x+=.14;i+=1
 elif campo:                                              # gramado em faixas que fogem para o fundo, com a trilha no meio
  for i in range(-9,9):o+=q(i*.14,ZB+.02,(i+1)*.14,ZF-.1,'rgba(255,246,222,.07)' if i%2 else 'rgba(34,14,16,.07)')
  e=[(.27+.035*math.sin(k*1.9),ZB+.02-k*(ZB-ZF+.12)/14) for k in range(15)];o+=pol([(a,z) for a,z in e]+[(-a*.97,z) for a,z in e[::-1]],terra,TR)
  for x in(-.13,.13):o+=q(x-.035,ZB+.02,x+.035,ZF-.1,'rgba(34,14,16,.14)')
  for k in range(7):z=ZB-.06-k*.14;o+=q(-.24,z+.008,.24,z-.008,'rgba(255,246,222,.1)')
 cl='rgba(255,246,222,.09)'
 for i in range(0 if campo or sulco else 9):o+=elipse(R.uniform(-.7,.7),R.uniform(ZF,ZB),R.uniform(.16,.4),R.uniform(.02,.05),cl if i%2 else 'rgba(34,14,16,.16)')
 # trilha de grama: tufos maiores na frente, menores ao fundo
 T=sorted([(R.uniform(ZF,ZB),R.uniform(-.95,.95)) for _ in range(120)],reverse=True)
 for z,x in T:
  a,b=P(x,z);s=34/z
  if abs(x)>(.33 if campo else .17+.12*z) or z>1.72 and abs(x)>.3:
   o+=''.join(f'<path d="M{a+s*(u-.1):.1f} {b:.1f}Q{a+s*(u*1.1-.07):.1f} {b-s*t*.6:.1f} {a+s*u*2.1:.1f} {b-s*t:.1f}Q{a+s*(u*1.3+.09):.1f} {b-s*t*.5:.1f} {a+s*(u+.1):.1f} {b:.1f}Z" fill="{R.choice(grama)}" {TR}/>' for u,t in((-.26,.62),(.26,.58),(0,.92)))
  elif R.random()<.45:o+=elipse(x,z,.03,.018,R.choice(['#8d8379','#a2968a','#6f665f']),TR)
  elif coisa and R.random()<.6:o+=coisa(x,z,R)
 return o
def areia(c,sb,r=4):
 R=random.Random(r);o=f'<rect x="40" y="{YB}" width="540" height="330" fill="{c}"/>'
 for z in [ZB-.06-i*.13 for i in range(13)]:
  a=P(0,z)[1];s=1/z;o+=f'<path d="M40 {a:.1f}'+''.join(f'q{32*s:.1f} {-9*s:.1f} {64*s:.1f} 0t{64*s:.1f} 0' for _ in range(6))+f'" fill="none" stroke="{sb}" stroke-width="{3.4*s:.1f}" opacity=".5"/>'
 for _ in range(16):
  x,z=R.uniform(-.8,.8),R.uniform(ZF,ZB);a,b=P(x,z);s=15/z
  if R.random()<.5:o+=elipse(x,z,.03,.02,R.choice(['#f3e2c8','#d9a58e','#b9c6c4']),TR)
  else:o+=f'<g transform="translate({a:.1f} {b:.1f}) scale(1 .5)"><path d="M'+'L'.join(f'{math.cos(k*math.pi/5-1.57)*(s if k%2==0 else s*.45):.1f} {math.sin(k*math.pi/5-1.57)*(s if k%2==0 else s*.45):.1f}' for k in range(10))+f'Z" fill="#d9744f" {TR}/></g>'
 return o
def pedrinhas():                                           # calçada de ondas, pedra a pedra
 o=f'<rect x="40" y="{YB}" width="540" height="330" fill="#201a1c"/>';w=.062;R=random.Random(2)
 for i,(a,b) in enumerate(faixas(w)):
  for n in range(-20,20):
   x=n*w+(i%2)*w/2;on=math.sin(x*7.2)*.16;f=((a+on)%.5)<.25;c=R.choice(['#efe4cd','#e2d5bb']) if f else R.choice(['#4a4247','#3c353a']);o+=q(x+.004,a-.003,x+w-.004,b+.003,c)
 return o
def lona():
 o='';n=15
 for i in range(-n,n):o+=q(i*.15,ZB+.02,(i+1)*.15,ZF-.1,'#c8473f' if i%2 else '#f2e5c9',TR)
 # roda do picadeiro, com estrela
 o+=elipse(0,1.62,.62,.34,'#d99a3e',TR)+elipse(0,1.62,.55,.29,'#d9bd86',TR);o+=elipse(0,1.62,.47,.24,'#e4cb98')
 return o
def laje_irreg(cs,junta,r,extra=''):
 R=random.Random(r);o=f'<rect x="40" y="{YB}" width="540" height="330" fill="{junta}"/>'
 for i,(a,b) in enumerate(faixas(.2)):
  x=-1.2-(i%2)*.1
  while x<1.2:
   w=R.uniform(.2,.38);j=lambda:R.uniform(-.018,.018);o+=pol([(x+.012,a-.012+j()),(x+w*.5,a-.008+j()),(x+w-.012,a-.012+j()),(x+w-.006+j(),(a+b)/2),(x+w-.016,b+.012+j()),(x+w*.45,b+.008+j()),(x+.014,b+.012+j())],R.choice(cs),TR);x+=w
 return o+extra
# ---------- peças do fundo
def reto(x,y,w,h,c,e=''):return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {e}/>'
def pt(d,c,e=''):return f'<path d="{d}" fill="{c}" {e}/>'
TF=f'stroke="{K}" stroke-opacity=".7" stroke-width="2.4" stroke-linejoin="round"'
L2=lambda d,w,c,e='':f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w+3}" stroke-linecap="round" stroke-linejoin="round" {e}/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def esp(f):return f(1)+f'<g transform="translate(620 0) scale(-1 1)">{f(-1)}</g>'
def parede(h,s,l,rod=1,y=200):return reto(40,y,540,YB-y+2,hs(h,s,l))+(reto(40,YB-26,540,28,hs(h,s,l-7),TF)+reto(40,YB-26,540,5,'rgba(255,246,222,.2)') if rod else '')
def sombra_lado(x,y,w,h):return reto(x,y,w,h,'rgba(34,14,16,.2)')
def vaso(x,y,s,c,t=0):
 d=[f'M{-10} 0C-22 -12 -20 -30 -7 -36V-46H7V-36C20 -30 22 -12 10 0Z','M-9 0L-17 -26H17L9 0Z','M-7 0C-16 -14 -10 -26 -5 -34V-54H5V-34C10 -26 16 -14 7 0Z'][t%3]
 return f'<g transform="translate({x} {y}) scale({s})">{pt(d,c,TF)}<path d="M8 -3C15 -14 14 -26 6 -33" fill="none" stroke="rgba(34,14,16,.28)" stroke-width="5"/></g>'
def prat(x,y,w,c):return reto(x,y,w,9,c,TF)+reto(x+w*.1,y+9,6,12,c,TF)+reto(x+w*.84,y+9,6,12,c,TF)
def arauc(x,b,a,c1,c2,tr,e=TF):
 o=pt(f'M{x-a*.022} {b}L{x-a*.014} {b-a*.84}H{x+a*.014}L{x+a*.022} {b}Z',tr,e)
 for i,(r,y) in enumerate(((.3,.80),(.25,.9),(.15,.99))):
  for s in(-1,1):o+=f'<path d="M{x} {b-a*(y-.06)}Q{x+s*a*r*.6} {b-a*(y-.07)} {x+s*a*r} {b-a*y}" fill="none" stroke="{tr}" stroke-width="{a*.014}"/>'
  for k in range(-2,3):o+=f'<ellipse cx="{x+k*a*r/2:.1f}" cy="{b-a*(y+.008*abs(k)):.1f}" rx="{a*.07:.1f}" ry="{a*.032:.1f}" fill="{c1 if k%2 else c2}" {e}/>'
 return o
def engr(x,y,r,c,n=14,e=TF,furo=.3):
 d='';
 for k in range(n*4):
  a=k*math.pi/(2*n);R_=r*1.16 if k%4 in(0,1) else r*.96;d+=('M' if not k else 'L')+f'{x+math.cos(a)*R_:.1f} {y+math.sin(a)*R_:.1f}'
 o=pt(d+'Z',c,e)+f'<circle cx="{x}" cy="{y}" r="{r*.74:.1f}" fill="rgba(34,14,16,.3)" {e}/>'
 for k in range(5):
  a=k*1.2566+.3;o+=f'<path d="M{x} {y}L{x+math.cos(a)*r*.78:.1f} {y+math.sin(a)*r*.78:.1f}" stroke="{c}" stroke-width="{r*.15:.1f}"/>'
 return o+f'<circle cx="{x}" cy="{y}" r="{r*furo:.1f}" fill="{c}" {e}/><circle cx="{x}" cy="{y}" r="{r*.1:.1f}" fill="{K}"/>'
def cristal(x,b,w,a,c,s,l):return pt(f'M{x-w/2} {b}L{x-w*.56} {b-a*.72}L{x-w*.05} {b-a}L{x+w*.5} {b-a*.76}L{x+w/2} {b}Z',c,TF)+pt(f'M{x+w*.12} {b}V{b-a*.66}L{x-w*.05} {b-a}L{x+w*.5} {b-a*.76}L{x+w/2} {b}Z',s)+pt(f'M{x-w*.56} {b-a*.72}L{x+w*.12} {b-a*.66}L{x-w*.05} {b-a}Z',l)
def morro(y,a,c,r,e=''):
 R=random.Random(r);p=[(40+i*60,y-a*R.uniform(.35,1)) for i in range(10)];d=f'M40 {YB+2}L40 {p[0][1]:.0f}'
 for i in range(9):(x0,y0),(x1,y1)=p[i],p[i+1];d+=f'C{x0+30} {y0:.0f} {x1-30} {y1:.0f} {x1} {y1:.0f}'
 return pt(d+f'V{YB+2}Z',c,e)
def livros(x,y,w,a,cs,r):
 R=random.Random(r);o='';e=x
 while e<x+w-5:
  k=R.uniform(7,13);h=a*R.uniform(.68,.94);k=min(k,x+w-e);o+=reto(e,y-h,k,h,R.choice(cs),f'stroke="{K}" stroke-opacity=".7" stroke-width="1.5"')+reto(e+1.5,y-h*.78,k-3,3,'rgba(255,240,208,.5)');e+=k
 return o
def relogio(x,y,r,c,h,m):
 o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {TF}/><circle cx="{x}" cy="{y}" r="{r*.76:.1f}" fill="#f0dfba" {TF}/>'
 for k in range(12):a=k*math.pi/6;o+=f'<path d="M{x+math.cos(a)*r*.56:.1f} {y+math.sin(a)*r*.56:.1f}L{x+math.cos(a)*r*.66:.1f} {y+math.sin(a)*r*.66:.1f}" stroke="{K}" stroke-width="2"/>'
 for a,t,w in((h*math.pi/6,.36,3.4),(m*math.pi/30,.54,2.4)):o+=f'<path d="M{x} {y}L{x+math.sin(a)*r*t:.1f} {y-math.cos(a)*r*t:.1f}" stroke="{K}" stroke-width="{w}" stroke-linecap="round"/>'
 return o
def cortina(h,s,l,y=196,b=YB-4,w=70):
 f=lambda m:pt(f'M84 {y}H{98+w}C{98+w-4} {y+150} {98+w*.9} {y+250} {98+w*.45} {y+330}C{98+w*.62} {y+400} {98+w*.66} {b-40} {98+w*.7} {b}H84Z',hs(h,s,l),TF)+''.join(f'<path d="M{98+w*k} {y+4}C{98+w*k} {y+160} {98+w*k*.9} {y+250} {98+w*k*.5} {y+330}C{98+w*k*.6} {y+400} {98+w*k*.7} {b-30} {98+w*k*.72} {b}" fill="none" stroke="rgba(34,14,16,.34)" stroke-width="5"/>' for k in(.3,.6,.85))+reto(90,y+322,w*.45+14,12,'#d9a548',TF)
 return esp(f)
def arbusto(x,b,r,c,c2):return ''.join(f'<circle cx="{x+a*r}" cy="{b-h*r}" r="{r*k}" fill="{z}" {TF}/>' for a,h,k,z in((-.7,.35,.55,c2),(.7,.3,.5,c2),(0,.6,.72,c)))+reto(x-r*1.3,b-2,r*2.6,4,c2)
def casa(x,b,w,a,c,t):return reto(x,b-a,w,a+2,c,TF)+sombra_lado(x+w*.68,b-a,w*.32,a)+pt(f'M{x-6} {b-a}L{x+w/2} {b-a-w*.5}L{x+w+6} {b-a}Z',t,TF)+reto(x+w*.16,b-a*.72,w*.24,w*.26,'#f8dc9c',TF)+reto(x+w*.58,b-a*.46,w*.26,a*.46+1,'#5b3a2a',TF)
# ---------- as famílias: matiz, dados
def C(n):return CENA[n]
def c0(h):
 R=random.Random(3);f=reto(40,200,540,502,hs(70,14,24))
 for i in range(13):
  x=40-(i%2)*34
  while x<580:w=R.uniform(52,84);f+=reto(x+2,222+i*37,w-4,33,hs(66+R.uniform(-9,9),R.uniform(12,20),R.uniform(25,32)),'rx="6"');x+=w
 f+=pt('M196 702V470A114 114 0 0 1 424 470V702Z',hs(70,16,17),TF)+pt('M214 702V474A96 96 0 0 1 406 474V702Z',hs(34,58,34))
 v=reto(40,352,540,16,'#6e4427',TF)+reto(40,352,540,4,'rgba(255,246,222,.25)')
 def lado(m):
  o=''
  for x,t in((118,0),(150,1),(182,2)):
   o+=f'<path d="M{x} 368V{384}" stroke="{K}" stroke-width="3"/>'
   if t==0:o+=L2(f'M{x-6} 388C{x-16} 420 {x-4} 430 {x-8} 476M{x+6} 388C{x+16} 420 {x+4} 430 {x+8} 476',6,'#6a7079')
   if t==1:o+=reto(x-4,388,8,86,'#9a6236',TF)+reto(x-16,468,32,22,'#6a7079',TF)
   if t==2:o+=L2(f'M{x-14} 436V408A14 14 0 0 1 {x+14} 408V436',7,'#7d848d')
  return o
 b=esp(lado)+esp(lambda m:reto(98,604,58,98,'#7a4c2c',TF)+reto(98,604,58,8,'#a06a3e',TF)+sombra_lado(98,640,58,62)+reto(104,566,36,38,'#4b5059',TF)+reto(104,566,36,6,'#7d848d'))
 return f,v+b,tijolo(['#a8513a','#984632','#b65f42','#8a3e2e'])
def c1(h):return morro(640,150,hs(30,24,20),5)+morro(690,110,hs(28,28,16),9),'',None
def c2(h):
 f=morro(560,120,hs(214,28,28),4)+morro(640,110,hs(206,28,23),6)+''.join(arauc(x,662,a,hs(170,20,33),hs(176,20,29),hs(210,18,26),'') for x,a in((196,230),(262,190),(360,200),(430,240)))
 return f,esp(lambda m:arauc(128 if m>0 else 120,704,360 if m>0 else 300,'#39694f','#2f5a45','#6b4630'))+esp(lambda m:arbusto(176,704,22,'#4c7d50','#3b6845')),chao_terra(['#5c9a4e','#4a8444','#6fac58'],'#a0704a',campo='#3f7443')
def c3(h):
 f=parede(264,20,30)+reto(132,330,356,300,hs(38,34,62),TF)+reto(142,340,336,280,hs(40,38,70),TF)
 for cx,cy,r in((220,430,64),(390,410,58),(400,545,60),(225,560,52)):
  for k in range(5):
   z=r*(1-k*.19);d=''.join(('M' if not i else 'L')+f'{cx+math.cos(i*.2618)*z*(1+.12*math.sin(i*.78+cx)):.1f} {cy+math.sin(i*.2618)*z*.72*(1+.1*math.cos(i*.52+cy)):.1f}' for i in range(24));f+=pt(d+'Z',hs(90-k*16,24,58+k*3),f'stroke="{hs(30,30,40)}" stroke-width="1.8"')
 def lado(m):
  o=reto(90,420,84,284,'#6e4a30',TF)+reto(90,420,84,8,'#9a6c46',TF)
  for i in range(3):
   o+=reto(98,440+i*88,68,74,'#3b2719',TF)
   for a in range(3):
    for b in range(2):o+=f'<circle cx="{110+a*22}" cy="{458+i*88+b*32}" r="10" fill="{["#ecdcb4","#d9c08c","#c9a56a"][(a+b+i)%3]}" {TF}/><circle cx="{110+a*22}" cy="{458+i*88+b*32}" r="4" fill="#7c5a36"/>'
  return o+sombra_lado(150,428,24,274)+f'<circle cx="126" cy="392" r="27" fill="#4f8aa0" {TF}/><path d="M112 384q10 -12 20 -4q8 8 -2 14q-14 6 -18 -10Z" fill="#7fae6a"/><path d="M126 419V428M100 402A32 32 0 0 0 150 406" fill="none" stroke="#d9a548" stroke-width="4"/>'
 return f,esp(lado),laje_irreg(['#d8c49c','#c9b386','#e2d1ad'],'#6a5636',4)
def c4(h):
 f=reto(40,200,540,502,hs(350,26,15))+pt('M40 702V300C140 210 480 210 580 300V702Z',hs(348,26,21))+pt('M130 702C130 420 200 340 310 340S490 420 490 702Z',hs(350,30,28))+pt('M196 702C200 520 240 450 310 450S420 520 424 702Z',hs(352,34,36))
 def lado(m):
  o=pt('M84 702V250C120 300 104 380 132 440C116 520 150 600 190 702Z',hs(346,24,20),TF)+pt('M84 702V250C104 300 96 380 112 440C104 520 120 600 140 702Z',hs(346,24,26))
  return o+cristal(122,704,30,150,'#6f7fc4','#55609f','#9fb0e6')+cristal(156,704,26,96,'#8a6bb8','#6b4f96','#b99be0')+cristal(184,704,20,60,'#6f9fc4','#527da0','#a4cbe6')
 cr=''.join((lambda a,b,s:cristal(a,b,16*s,40*s,'#6fb0c4','#4f8aa0','#aee0ea'))(*P(x,z),1/z) for x,z in((-.58,1.55),(.62,1.5),(-.5,1.12),(.52,1.06)))
 return f,esp(lado),laje_irreg(['#5b4a86','#4f4078','#685695','#473a6c'],'#1f1733',6,cr)
def c5(h):
 f=morro(560,120,hs(300,24,24),8)+morro(650,90,hs(296,26,19),3)
 return f,esp(lambda m:pt('M84 704C96 600 130 590 140 640C160 620 176 660 186 704Z',hs(290,20,24),TF)+''.join(L2(f'M{x} 704C{x-14} {704-a*.3} {x+14} {704-a*.6} {x} {704-a}',7,c) for x,a,c in((110,190,'#3f7d62'),(128,130,'#56996f'),(104,90,'#2f6a5a')))+L2('M160 704V660M160 684C146 676 146 660 146 648M160 676C174 670 176 656 176 642',8,'#c8655a')),areia('#d9bd86','#a88752')
def c6(h):
 f=parede(208,26,27)+''.join(pt(f'M{x} 702V470A42 42 0 0 1 {x+84} 470V702Z',hs(206,30,20),TF)+pt(f'M{x+10} 702V474A32 32 0 0 1 {x+74} 474V702Z',hs(44,44,56)) for x in(160,268,376))+reto(40,388,540,12,hs(208,24,36),TF)
 def ros(x,y,r):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{hs(208,28,34)}" {TF}/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r*.82}" ry="{r*.34}" transform="rotate({a*22.5} {x} {y})" fill="none" stroke="#d9b56a" stroke-width="1.5"/>' for a in range(8))
 f+=ros(210,340,30)+ros(310,340,30)+ros(410,340,30)
 col=lambda m:reto(104,300,44,404,'#d8cdb8',TF)+reto(136,300,12,404,'rgba(34,14,16,.2)')+''.join(f'<path d="M{x} 322V676" stroke="{K}" stroke-opacity=".3" stroke-width="2"/>' for x in(115,126,137))+reto(94,286,64,18,'#e6dcc8',TF)+reto(88,274,76,14,'#d9b56a',TF)+reto(94,680,64,24,'#e6dcc8',TF)
 los=lambda x,z,k,i,n:pol([(x,z+.06),(x+.06,z),(x,z-.06),(x-.06,z)],'#c69a4a',TF) if k else ''
 return f,esp(col),xadrez('#ead9cf','#cdb2ab',.27,los)
def c7(h):
 f=parede(22,30,30)+''.join(reto(x,330,92,300,hs(36,40,58),TF)+''.join(reto(x+4+a*29,334+b*59,26,56,hs(40,44,66 if (a+b)%2 else 70)) for a in range(3) for b in range(5)) for x in(166,264,362))
 def lado(m):
  o=reto(92,300,90,404,'#5f3d28',TF)
  for i,y in enumerate((392,484,576,668)):
   o+=reto(100,y-80,74,80,'#3d2618',TF)+vaso(120,y,.95,['#5f9a8a','#c8744a','#d9b56a','#4f86a0'][(i+(m<0))%4],i)+vaso(154,y,.85,['#b9605a','#8fa56a','#a07ab0','#d99a5a'][(i+2*(m<0))%4],i+1)
  return o+sombra_lado(160,308,22,394)
 flor=lambda x,z,k,i,n:''.join(elipse(x+math.cos(a)*.03,z+math.sin(a)*.03,.019,.019,'#f2dfc0') for a in(.8,2.36,3.93,5.5))+elipse(x,z,.014,.014,'#d9603f') if k else ''
 return f,esp(lado),xadrez('#4f8f78','#3f7c68',.2,flor)
def c8(h):
 f=parede(190,28,28)+reto(140,300,340,330,hs(210,46,30),TF)+''.join(f'<path d="M{140+i*17} 300V630" stroke="{hs(200,40,62)}" stroke-opacity=".3" stroke-width="1.4"/>' for i in range(1,20))+''.join(f'<path d="M140 {300+i*17}H480" stroke="{hs(200,40,62)}" stroke-opacity=".3" stroke-width="1.4"/>' for i in range(1,20))
 f+=f'<path d="M180 590V470L236 424L292 470V590ZM220 590V530H252V590M330 590V400H440V590ZM330 463H440M330 526H440M385 400V590" fill="none" stroke="{hs(200,50,78)}" stroke-width="3" opacity=".8"/>'
 def lado(m):
  o=reto(96,330,70,92,'#8a5f3c',TF)+reto(103,337,56,78,'#f0e2c2',TF)+(f'<circle cx="131" cy="376" r="22" fill="none" stroke="#3f7f94" stroke-width="3"/><path d="M109 376H153M131 354V398" stroke="#c8533f" stroke-width="2"/>' if m>0 else '<path d="M112 402V362L131 348L150 362V402Z" fill="#dff0ea" stroke="#3f7f94" stroke-width="3"/>')
  return o+L2('M112 704L120 500M152 704L144 500M108 620H156',7,'#9a6b42')+reto(96,486,76,14,'#c48a54',TF)+L2('M130 486V452L104 436',5,'#c8533f')+pt('M92 446L106 424L122 440L108 458Z','#c8533f',TF)
 return f,esp(lado),xadrez('#3f6f9a','#345f88',.2,None,'#ecdcb4')
def c9(h):
 f=parede(156,22,26)+reto(214,300,192,260,hs(200,28,20),TF)+''.join(reto(x,y,84,116,hs(206,34,34),TF) for x in(222,314) for y in(308,432))+'<circle cx="352" cy="352" r="17" fill="#f2e2b0"/>'
 lv=['#b9503f','#3f7f94','#d99a3e','#5f8a54','#8a5f94','#e6d3a8']
 return f,esp(lambda m:reto(88,268,100,436,'#6e472c',TF)+reto(88,268,100,10,'#9a6a42',TF)+''.join(reto(96,290+i*82,84,74,'#3b2517',TF)+livros(99,364+i*82,78,70,lv,i*3+(m<0)*7+1) for i in range(5))+sombra_lado(168,278,20,424)),tabuas(['#a8703f','#9a6438','#b47a48','#8f5c34'],.17)
def c10(h):
 f=morro(540,90,hs(150,24,30),3)+morro(620,70,hs(146,26,25),7)+f'<path d="M224 640A150 150 0 1 1 396 640" fill="none" stroke="{hs(150,16,36)}" stroke-width="30"/>'
 def b(x,t,w,c):
  o=reto(x-w/2,t,w,704-t,c,TF)+reto(x+w*.16,t,w*.34,704-t,'rgba(34,14,16,.2)')
  for y in range(int(t)+40,700,62):o+=f'<path d="M{x-w/2-1.5} {y}H{x+w/2+1.5}" stroke="{K}" stroke-width="3"/><path d="M{x-w/2} {y+4}H{x+w/2}" stroke="rgba(255,246,222,.35)" stroke-width="2"/>'
  return o
 fo=lambda x,y,s:''.join(pt(f'M{x} {y}q{s*a} {c_} {s*b_} {d}q{-s*a*.3} {-c_*.1+6} {-s*b_} {-d}Z',z,TF) for a,c_,b_,d,z in((16,-14,44,-10,'#5f9a54'),(20,-2,48,8,'#4a8444')))
 return f,esp(lambda m:b(110,190,18,'#6f9a4e')+b(140,240,16,'#5c8744')+b(166,330,13,'#7fa858')+fo(118,330,1)+fo(146,420,1)+fo(104,520,1)+fo(170,500,.8)+arbusto(132,704,20,'#4f8a50','#3e7444')),laje_irreg(['#9aa093','#8a9184','#a8ada0'],'#3f6a42',9,''.join(elipse(x,z,.06,.03,'#5c9a4e',TF) for x,z in((-.5,1.5),(.44,1.3),(-.3,1.1),(.55,1.68),(.2,1.0))))
def c11(h):
 f=parede(232,24,24,0)+engr(310,480,150,hs(232,20,33),22,'')+engr(150,620,90,hs(236,20,29),16,'')+engr(480,610,96,hs(230,20,30),16,'')
 def lado(m):
  o=reto(88,190,30,514,'#57607c',TF)+reto(108,190,10,514,'rgba(34,14,16,.25)')+''.join(reto(82,y,42,14,'#c69a4a',TF) for y in(260,420,580))
  return o+(engr(142,370,38,'#b9783f',12)+engr(150,520,50,'#8d96a8',15)+engr(128,636,34,'#c69a4a',11) if m>0 else engr(146,350,46,'#8d96a8',14)+engr(140,498,38,'#c69a4a',12)+engr(150,620,46,'#b9783f',14))
 reb=lambda x,z:''.join(elipse(x+a,z+b,.011,.011,'#d9b56a',TR) for a in(-.14,.14) for b in(-.07,.07))
 return f,esp(lado),tijolo(['#4f5f86','#465578','#586a92'],.36,.22,'#1d2338',2,(1,reb))
# ---------- Vida
def v0(h):
 f=parede(84,18,30);R=random.Random(4)
 for i in range(11):
  for j in range(9):
   x=70+i*50+(j%2)*25;y=232+j*48;f+=pt(f'M{x-25} {y+44}L{x} {y}L{x+25} {y+44}Z',hs(80+R.uniform(-16,16),R.uniform(16,26),R.uniform(31,39)))
 av=lambda x,y,c,c2,s:f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0L-26 30L-2 22L24 32Z" fill="{c}" {TF}/><path d="M0 0L-2 22L24 32Z" fill="{c2}" {TF}/></g>'
 fio=lambda x,y:f'<path d="M{x} 150V{y+3}" stroke="#e6d3a8" stroke-width="2"/>'
 return f,esp(lambda m:''.join(fio(x,y)+av(x,y,c,d,s) for x,y,c,d,s in (((124,330,'#e0674f','#b94c3a',1.1),(164,430,'#e9b64a','#c4912f',1),(122,520,'#4f9ab0','#3a7b90',1.1)) if m>0 else ((130,300,'#4f9ab0','#3a7b90',1),(166,390,'#e0674f','#b94c3a',1),(124,490,'#8fb35a','#6f9442',1.2)))))+esp(lambda m:reto(92,606,66,98,'#8a5f3c',TF)+reto(98,614,54,26,'#6e4a30',TF)+reto(98,646,54,50,'#6e4a30',TF)+reto(100,592,50,14,'#f0e2c2',TF)+reto(104,580,44,12,'#e0674f',TF)),tabuas(['#6f9a5c','#628c52','#7ba868','#578049'],.18,pregos='#3a5a32')
def v1(h):
 f=parede(30,32,34)+''.join(reto(40+i*40,200,18,474,hs(30,34,38)) for i in range(14))
 return f,relogio(146,330,38,'#a8623a',10,10)+relogio(474,350,44,'#4f8a86',2,38)+relogio(140,470,30,'#d9a548',7,0)+relogio(482,490,30,'#b9503f',5,25)+esp(lambda m:reto(88,560,78,144,'#7a4a2c',TF)+reto(82,552,90,12,'#a8703f',TF)+reto(96,576,62,52,'#5f3820',TF)+reto(96,638,62,52,'#5f3820',TF)+'<circle cx="127" cy="602" r="5" fill="#d9a548"/><circle cx="127" cy="664" r="5" fill="#d9a548"/>'+vaso(120,552,.9,'#4f8a86' if m>0 else '#c8744a',0)),tijolo(['#b9603f','#a85438','#c46c48'],.34,.17,'#3a1c14',7,(1,lambda x,z:elipse(x,z,.036,.036,'#e9c56a',TR)+pol([(x-.004,z),(x+.004,z),(x+.004,z+.026),(x-.004,z+.026)],K)))
def v2(h):
 f=morro(530,120,hs(206,30,32),4)+morro(610,110,hs(170,26,28),8)
 cerca=''.join(pt(f'M{x} 704V606L{x+13} 590L{x+26} 606V704Z','#d9cbb0' if i%2 else '#cdbd9f',TF) for i,x in enumerate(range(84,540,33)))
 return f,reto(80,628,460,12,'#b9a888',TF)+reto(80,674,460,12,'#b9a888',TF)+cerca+esp(lambda m:arbusto(118,706,34,'#4f8a50','#3e7444')+(''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#e0674f" {TF}/>' for x,y in((104,690),(126,676),(140,694)))))+reto(40,696,540,8,'#4a8444'),chao_terra(['#5c9a4e','#4a8444','#6fac58'],'#b0804f',12,campo='#4b8047')
def v3(h):
 f=''.join(casa(x,690,w,a,hs(40+i*9,26,42),hs(20,26,32)) for i,(x,w,a) in enumerate(((170,70,130),(244,60,170),(308,74,140),(386,60,160))))+reto(40,688,540,14,hs(44,24,30))
 return f,esp(lambda m:casa(66,704,96,230 if m>0 else 190,'#d9744f' if m>0 else '#4f93a6','#8a3e2e' if m>0 else '#35607a')+reto(96,520 if m>0 else 560,30,34,'#f8dc9c',TF)+(L2('M178 704V560',5,'#7a5a42')+f'<circle cx="178" cy="552" r="11" fill="#ffe3a0" {TF}/>'))+L2('M160 492Q310 590 460 532',2,'#5b3a2a')+''.join(pt(f'M{x} {y}l14 3l-8 18Z',c,TF) for x,y,c in((178,503,'#e0674f'),(208,519,'#e9b64a'),(240,533,'#4f9ab0'),(366,550,'#8fb35a'),(398,546,'#e0674f'),(430,538,'#e9b64a'))),pedrinhas()
def v4(h):
 f=parede(18,30,36)+''.join(f'<path d="M{x} 204V674" stroke="{hs(30,40,62)}" stroke-opacity=".45" stroke-width="2.4" stroke-dasharray="12 9"/>' for x in range(70,580,48))+''.join(f'<path d="M40 {y}H580" stroke="{hs(30,40,62)}" stroke-opacity=".45" stroke-width="2.4" stroke-dasharray="12 9"/>' for y in range(236,670,48))
 def man(m):
  c=('#4f9ab0','#3a7b90') if m>0 else ('#d98a9a','#b56a7c')
  return L2('M138 704V560M112 704L138 680L164 704',7,'#8a5f3c')+pt('M106 566C112 520 98 500 102 448C106 420 122 416 126 402H150C154 416 170 420 174 448C178 500 164 520 170 566Z',c[0],TF)+pt('M154 404C158 418 170 422 174 448C178 500 164 520 170 566H150C160 500 156 440 154 404Z',c[1])+f'<circle cx="138" cy="392" r="10" fill="#b47a48" {TF}/>'+''.join(f'<circle cx="138" cy="{y}" r="4" fill="#f0e2c2" {TF}/>' for y in(440,468,496))+L2('M112 440Q138 470 164 440',4,'#e9b64a')
 cs=['#c8655a','#4f9a92','#d9a05a','#7a68a8','#e2d3b0','#a8b25a'];R=random.Random(6);M={}
 def ret(x,z,k,i,n):c=cs[(i*5+n*3)%6];w=.2;o=q(x-w/2+.006,z+w/2-.005,x+w/2-.006,z-w/2+.005,c,TR)+'<path d="M'+'L'.join('{:.1f} {:.1f}'.format(*P(x+a,z+b)) for a,b in((-.078,.078),(.078,.078),(.078,-.078),(-.078,-.078)))+'Z" fill="none" stroke="#fff0d0" stroke-width="1.7" stroke-dasharray="7 5" opacity=".7"/>';return o+(elipse(x,z,.03,.03,cs[(i+n+1)%6],TR) if (i+2*n)%4==0 else '')
 return f,esp(man),xadrez('#c8655a','#4f9a92',.2,ret)
def v5(h):
 f=parede(262,18,32)+''.join(reto(44+i*45+2,206+j*45+2,41,41,hs(262+(i*j)%3*6,20,37+(i+j)%2*3),'rx="3"') for i in range(12) for j in range(10))
 def lado(m):
  o=''
  for j,y in enumerate((372,476,580)):
   o+=prat(88,y,100,'#9a6a42')
   for i,x in enumerate((100,128,156)):
    c=['#e0674f','#e9b64a','#8fb35a','#d98a9a','#4f9ab0','#b47a48'][(i+j*2+(m<0)*3)%6];o+=reto(x,y-46,24,46,'#dfe6dc',TF)+reto(x+2,y-32,20,30,c)+reto(x-1,y-54,26,10,'#8a5f3c',TF)
  return o+L2('M90 620H186',5,'#8a93a0')+''.join(L2(f'M{x} 622V640',3,'#8a93a0')+f'<circle cx="{x}" cy="664" r="{r}" fill="{c}" {TF}/><circle cx="{x}" cy="664" r="{r*.66}" fill="rgba(34,14,16,.25)"/>' for x,r,c in((112,22,'#c8744a'),(160,20,'#8d96a8')))
 return f,esp(lado),xadrez('#d98a9f','#f2e5d2',.2)
def v6(h):
 f=parede(350,24,26)+''.join(reto(150+i*54,300+j*54,50,50,hs(350,24,18),TF)+(pt(f'M{156+i*54} {318+j*54}h38v24h-38Z',hs(36,36,62),TF)+f'<path d="M{156+i*54} {318+j*54}l19 14l19 -14" fill="none" stroke="{K}" stroke-opacity=".6" stroke-width="2"/>' if (i*3+j*5)%4 else '') for i in range(6) for j in range(6))
 def lado(m):
  return reto(88,250,86,454,'#7a4a2c',TF)+''.join(reto(94+a*40,262+b*62,34,54,'#43261a',TF)+''.join(pt(f'M{96+a*40+k*3} {312+b*62-k*9}v-12h26v12Z',['#f0e2c2','#e7b9a8','#b9d3d9'][(a+b+k)%3],TF) for k in range((a*2+b+(m<0))%4)[::-1]) for a in range(2) for b in range(7))+sombra_lado(156,254,18,450)
 return f,esp(lado),tijolo(['#a8413a','#983632','#b64f44'],.3,.14,'#2b1214',9)
def v7(h):
 f=parede(234,28,24)+reto(196,300,228,300,'#d8c39a',TF)+reto(206,310,208,280,hs(226,44,20))+''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff0d0"/>' for x,y in((230,340),(270,420),(246,500),(392,470),(350,540),(300,350)))+'<path d="M376 352a34 34 0 1 0 22 56a28 28 0 1 1 -22 -56Z" fill="#f6e6b4"/>'+pt('M206 590V540Q260 500 310 536T414 520V590Z',hs(220,30,28))+reto(305,310,10,280,'#d8c39a',TF)+reto(206,446,208,9,'#d8c39a',TF)
 return f,cortina(224,34,40,262,YB-4,82)+L2('M84 262H536',8,'#d9a548'),tabuas(['#4f629a','#45568a','#5a6ea8','#3d4d7c'],.18,pregos='#23305a')
def v8(h):
 f=morro(560,90,hs(130,24,30),5)+morro(630,80,hs(126,28,26),2)
 def tre(m):
  o=''.join(f'<path d="M{84+i*24} 300L{84+i*24+110} 700M{84+i*24+10} 300L{84+i*24-100} 700" stroke="#9a6a42" stroke-width="5"/>' for i in range(-3,6))
  g=f'<clipPath id="tr{m+1}"><rect x="84" y="300" width="100" height="404"/></clipPath><g clip-path="url(#tr{m+1})">{o}</g>'+reto(82,292,106,12,'#b47a48',TF)+reto(180,292,10,412,'#b47a48',TF)
  R=random.Random(5+m)
  for _ in range(22):
   x,y=R.uniform(92,180),R.uniform(310,690);a=R.uniform(-50,50);g+=f'<path transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})" d="M0 14C-15 4 -13 -12 0 -18C13 -12 15 4 0 14Z" fill="{R.choice(["#5f9f54","#4a8444","#77b064"])}" {TF}/>'
  for _ in range(5):x,y=R.uniform(98,176),R.uniform(330,670);g+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{R.choice(["#e98aa0","#f2d06a"])}" {TF}/><circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="{K}"/>'
  return g
 def cen(x,z,R):
  a,b=P(x,z);s=1/z;return f'<g transform="translate({a:.0f} {b:.0f}) scale({s:.2f})"><path d="M-9 0C-9 9 9 9 9 0C9 -7 -9 -7 -9 0Z" fill="#e0803f" {TR}/><path d="M0 -3C-14 -12 -12 -26 -8 -30C-5 -20 -2 -16 0 -32C3 -18 6 -20 10 -28C13 -18 10 -10 0 -3Z" fill="#5f9f54" {TR}/></g>'
 return f,esp(tre),chao_terra(['#5c9a4e','#4a8444','#6fac58'],'#7c4f34',21,cen,sulco=('#7c4f34','#6a422b'))
def v9(h):
 f=reto(40,200,540,502,hs(196,28,22))+''.join(pt(f'M310 250L{60+i*50} 420V702H{110+i*50}V420Z','#a84440' if i%2 else '#d9c8a8') for i in range(10))+reto(40,200,540,502,hs(196,30,24,.45))
 b=''.join(pt(f'M{x} {y}h26l-13 28Z',c,TF) for x,y,c in((120,318,'#e9b64a'),(152,332,'#4f9ab0'),(184,344,'#e0674f'),(410,344,'#4f9ab0'),(442,332,'#e9b64a'),(474,318,'#e0674f')))
 return f,L2('M90 302Q200 372 310 372T530 302',3,'#5b3a2a')+b+cortina(4,52,40,262,YB-4,74)+L2('M84 262H536',8,'#d9a548'),lona()
def v10(h):
 f=parede(166,26,24)+''.join(f'<path d="M60 {360+i*18}Q185 {300+i*18} 310 {352+i*18}T560 {340+i*18}" fill="none" stroke="#e0c98e" stroke-opacity=".55" stroke-width="3"/>' for i in range(5))+''.join(f'<ellipse cx="{x}" cy="{y}" rx="11" ry="8" fill="#e0c98e" opacity=".75" transform="rotate(-20 {x} {y})"/><path d="M{x+10} {y-2}V{y-48}" stroke="#e0c98e" stroke-opacity=".75" stroke-width="3.4"/>' for x,y in((214,378),(262,402),(366,412),(420,384)))+reto(40,560,540,142,hs(168,24,18))
 cx=lambda m:reto(92,520,66,184,'#4a3026',TF)+f'<circle cx="125" cy="566" r="22" fill="#2b2226" {TF}/><circle cx="125" cy="566" r="9" fill="#8d96a8"/><circle cx="125" cy="642" r="28" fill="#2b2226" {TF}/><circle cx="125" cy="642" r="12" fill="#8d96a8"/>'+sombra_lado(146,522,12,180)
 lu=lambda x,z,i:elipse(x,z,.022,.022,'#ffe3a0',TR)
 return f,cortina(352,46,36,262,YB-4,78)+L2('M84 262H536',8,'#d9a548')+esp(cx),tabuas(['#9a6440','#8c5937','#a8704a'],.17,pregos='#4a2c1c')+''.join(lu(-.66+i*.12,ZB-.05,i) for i in range(12))
MODOS={'concurso':([c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11],[84,28,214,264,348,304,212,20,186,158,150,236]),
'vida':([v0,v1,v2,v3,v4,v5,v6,v7,v8,v9,v10],[84,28,214,42,18,264,348,236,130,186,160])}
def cena(modo,f):
 fs,hh=MODOS[modo];h=hh[f];l,p,c=fs[f](h)
 if c is None:c=chao_terra(['#5f7a44','#50683a','#6f8a50'],'#5a4030',17,sulco=('#6b4d38','#5a3f2e'))
 return h,l,p,c
