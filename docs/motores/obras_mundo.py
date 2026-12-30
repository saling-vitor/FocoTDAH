"""Obras do mundo, em domínio público."""
from motor_obras import *
def stonehenge(o):
  o.chao();b=o.H-15;P=(186,176,160);Q=(160,150,136)
  for x in(58,152):o.r(x,54,17,b-54,Q);o.r(x+31,54,17,b-54,Q)
  for x in(54,148):o.r(x,40,56,17,Q)
  for x,w in((14,20),(50,22),(104,24),(158,22),(198,20)):o.p([(x,b),(x+2,70),(x+w-1,68),(x+w,b)],P,4)
  o.p([(10,54),(78,52),(76,71),(12,72)],P,4);o.p([(98,52),(184,54),(184,71),(100,72)],P,4);o.p([(210,b),(214,b-16),(238,b-13),(240,b)],P,4)
def torii(o):
  o.chao();b=o.H-15;V=(204,70,52)
  for x in(54,178):o.p([(x-3,b),(x,46),(x+15,46),(x+18,b)],V,4);o.r(x-7,b-15,29,15,PT)
  for x in(30,204):o.r(x,118,12,b-118,V);o.r(x-3,b-9,18,9,PT)
  o.r(24,132,60,8,V);o.r(162,132,60,8,V);o.r(34,78,178,13,V);o.r(114,46,18,32,LT)
  o.p([(16,26),(60,36),(186,36),(230,26),(226,46),(186,50),(60,50),(20,46)],V,3.4);o.p([(6,10),(60,23),(186,23),(240,10),(232,29),(186,36),(60,36),(14,29)],PT,3.4)
def trulli(o):
  o.chao();b=o.H-15
  for cx,w,h,t in((62,96,66,92),(196,96,70,96),(130,104,84,120)):
    y=b-h;o.r(cx-w/2+5,y,w-10,h,BC,4);o.p([(cx-w/2-2,y+5)]+[(cx-w/2*(1-(i/8)**.86),y+5-t*(i/8)) for i in range(1,8)]+[(cx,y-t+3)]+[(cx+w/2*(1-(i/8)**.86),y+5-t*(i/8)) for i in range(7,0,-1)]+[(cx+w/2+2,y+5)],CZ,4)
    for i in range(1,7):
      f=(1-(i/7.2)**.86)*w/2-3;o.l([(cx-f,y+4-t*i/7.4),(cx+f,y+4-t*i/7.4)],1.1,OUT+(110,))
    o.e(cx,y-t+1,6,6,BC,2)
  o.arco(116,b-52,28,52,MD);o.arco(44,b-34,18,20,VI);o.arco(188,b-34,18,20,VI);o.l([(130,b-122),(130,b-104)],3,(245,235,210,255));o.l([(122,b-114),(138,b-114)],3,(245,235,210,255))
def moinho(o):
  o.chao();b=o.H-15;cx=o.W/2
  o.p([(cx-56,b),(cx-34,138),(cx+34,138),(cx+56,b)],BC,5);o.r(cx-62,b-52,124,9,MD);o.p([(cx-40,140),(cx-34,112),(cx-16,96),(cx+16,96),(cx+34,112),(cx+40,140)],TE,4.4)
  for x in range(-56,57,16):o.l([(cx+x,b-62),(cx+x,b-52)],2)
  o.l([(cx-62,b-62),(cx+62,b-62)],2.4);o.arco(cx-12,b-38,24,38,VD);o.r(cx-9,164,18,20,AC,1.6);o.r(cx-9,206,18,20,AC,1.6)
  for g in(38,128,218,308):
    a=math.radians(g);u=(math.cos(a),math.sin(a));n=(-u[1],u[0]);q=lambda d,s_:(cx+u[0]*d+n[0]*s_,116+u[1]*d+n[1]*s_)
    o.p([q(26,2),q(108,2),q(108,24),q(26,20)],(236,214,170),1.8,2)
    for d in range(38,108,14):o.l([q(d,3),q(d,22)],1.1,OUT+(150,))
    o.l([q(26,12),q(108,13)],1.1,OUT+(150,));o.p([q(0,-3.4),q(112,-2.6),q(112,2.6),q(0,3.4)],MD,1.6,2)
  o.e(cx,116,9,9,LT,2)
def pelourinho(o):
  o.chao();b=o.H-15;X=[(8,68,150,AZ),(76,62,176,LT),(138,66,158,(208,112,132)),(204,64,186,(106,168,132))]
  for x,w,h,c in X:
    y=b-h;o.r(x,y,w,h,c,3.6);o.p([(x-3,y),(x+7,y-20),(x+w-7,y-20),(x+w+3,y)],TE,3);o.r(x-3,y-3,w+6,7,BC,1.6)
    n=int((h-52)//46);
    for k in range(n+1):
      yy=y+16+k*(h-66)/max(1,n)
      if k<n or n==0:
        for q in(.12,.56):
          o.arco(x+w*q-1,yy-2,w*.32+2,32,BC,1,1.6);o.arco(x+w*q+2,yy+2,w*.32-4,27,VI,1,0)
    for q,cc in((.12,MD),(.56,MD)):o.arco(x+w*q-1,b-42,w*.32+2,42,BC,1,1.6);o.arco(x+w*q+2,b-38,w*.32-4,38,cc,1.4,0)
    o.r(x+3,b-52,w-6,5,BC,1.2,1.4)
def amsterda(o):
  o.r(3,o.H-15,o.W-6,13,AC);b=o.H-15;X=[(10,56,170,(150,70,56),0),(66,52,196,(96,74,62),1),(118,58,178,(190,128,70),2),(176,54,204,(120,56,58),0),(230,52,166,(84,96,84),1)]
  for x,w,h,c,g in X:
    y=b-h;m=x+w/2;o.r(x,y,w,h,c,3)
    if g==0:o.p([(x,y+2)]+sum([[(x+i*w/10,y-i*9),(x+(i+1)*w/10,y-i*9)] for i in range(4)],[])+[(x+4*w/10,y-40),(x+6*w/10,y-40)]+sum([[(x+w-(i+1)*w/10,y-i*9),(x+w-i*w/10,y-i*9)] for i in range(3,-1,-1)],[])+[(x+w,y+2)],c,2.6);o.r(x+.36*w,y-46,.28*w,7,BC,1.4)
    elif g==1:o.p([(x,y+2),(x+4,y-14),(x+w*.26,y-20),(x+w*.3,y-40),(m,y-52),(x+w*.7,y-40),(x+w*.74,y-20),(x+w-4,y-14),(x+w,y+2)],c,2.6);o.e(m,y-24,6,6,BC,1.4,1.6)
    else:o.p([(x,y+2),(m,y-44),(x+w,y+2)],c,3);o.e(m,y-14,6,6,BC,1.4,1.6)
    for k in range(int((h-52)//40)):
      for q in(.1,.39,.68):o.r(x+w*q,y+12+k*40,w*.22,26,BC,1,1.4);o.r(x+w*q+2,y+14+k*40,w*.22-4,22,VI,1,0)
    o.r(x+w*.36,b-38,w*.28,38,VD if g else MD,1.6);o.r(x+w*.08,b-34,w*.2,22,VI,1,1.6);o.r(x+w*.72,b-34,w*.2,22,VI,1,1.6)
def pisa(o):
  o.chao();b=o.H-15;cx,ang=104,math.radians(5.2);R=lambda x,y:(cx+(x)*math.cos(ang)+(b-y)*math.sin(ang),b-(b-y)*math.cos(ang)+x*math.sin(ang))
  q=lambda x,y,w,h,c,bv=2.6,lw=2:o.p([R(x,y),R(x+w,y),R(x+w,y+h),R(x,y+h)],c,bv,lw)
  o.r(38,b-7,150,8,GR);y=b-48;q(-50,y,100,50,BC,5)
  for i in range(5):
    x=-42+i*18;o.p([R(x,b-6),R(x,b-28),R(x+6,b-36),R(x+12,b-28),R(x+12,b-6)],(204,170,120) if i!=2 else MD,1.4,1.6)
  for k in range(6):
    q(-48,y-37,96,37,(214,196,164),4)
    for i in range(8):q(-46+i*12,y-28,5.4,26,BC,1,1.3)
    q(-52,y-38,104,8,BC,1.8);y-=37
  q(-37,y-32,74,33,BC,3.6)
  for i in range(4):
    x=-31+i*17;o.p([R(x,y),R(x,y-16),R(x+5.5,y-24),R(x+11,y-16),R(x+11,y)],PT,1,1.4)
  q(-40,y-37,80,7,BC,1.6)
def lapa(o):
  o.chao();b=o.H-15;o.r(10,52,o.W-20,b-52,BC,4);n=6;w=(o.W-20)/n
  for i in range(n):
    x=10+i*w;o.arco(x+9,124,w-18,b-124,(40,64,84));o.arco(x+9,66,w-18,46,(40,64,84))
  o.r(6,112,o.W-12,8,BC,1.8);o.r(4,46,o.W-8,9,BC,2)
  o.l([(20,8),(o.W-20,8)],1.2);[o.r(q-1.6,5,3.2,42,PT,.6,1.2) for q in(20,o.W-20)];x=112;o.r(x,16,86,24,LT,3);o.p([(x-3,17),(x+6,9),(x+80,9),(x+89,17)],VD,2)
  for i in range(5):o.r(x+6+i*16,21,11,12,AC,1,1.4)
  o.e(x+18,42,5,5,PT,1.4,1.4);o.e(x+68,42,5,5,PT,1.4,1.4);o.l([(x+43,9),(x+43,2)],2)
def ouropreto(o):
  o.chao();b=o.H-15;C=o.W/2
  for x in(26,o.W-26-56):
    o.r(x,92,56,b-92,BC,4.5);o.r(x-3,92,62,8,SB,1.6);o.r(x-3,152,62,7,SB,1.6);o.arco(x+17,108,22,38,PT);o.r(x+18,178,20,30,VI,1.4)
    o.p([(x+2,92),(x+6,66),(x+16,50),(x+40,50),(x+50,66),(x+54,92)],TE,4);o.p([(x+22,51),(x+28,26),(x+34,51)],SB,2);o.l([(x+28,8),(x+28,28)],2.2);o.l([(x+23,14),(x+33,14)],2.2)
  o.p([(C-66,b),(C-66,122),(C-58,112),(C-40,108),(C-26,88),(C,78),(C+26,88),(C+40,108),(C+58,112),(C+66,122),(C+66,b)],BC,5)
  o.l([(C,56),(C,80)],3,SB+(255,));o.l([(C-8,63),(C+8,63)],3,SB+(255,));o.e(C,126,15,15,SB,3);o.e(C,126,9,9,AC,2,1.4)
  for x in(-60,52):o.r(C+x,122,8,b-122,SB,1.6)
  o.r(C-50,166,22,30,VI,1.4);o.r(C+28,166,22,30,VI,1.4);o.r(C-28,150,56,8,SB,1.6);o.arco(C-21,164,42,b-164,SB,2);o.arco(C-15,172,30,b-172,VD,2);o.l([(C,176),(C,b)],1.4)
def bigben(o):
  o.chao();b=o.H-15;C=196
  o.r(8,b-104,150,104,PD,4)
  for i in range(6):
    x=16+i*24;o.ogiva(x,b-92,14,36,VI);o.ogiva(x,b-46,14,38,VI)
  for i in range(7):o.p([(6+i*24.6,b-103),(10+i*24.6,b-126),(14+i*24.6,b-103)],SB,1.4,1.6)
  o.r(6,b-108,154,7,SB,1.6)
  o.r(C-36,150,72,b-150,PD,4.6)
  for i in range(4):
    for k in range(4):o.ogiva(C-30+i*16,166+k*48,11,38,(120,84,52),1.3)
  o.r(C-40,b-10,80,10,SB,1.8);o.r(C-42,88,84,64,PD,4);o.r(C-46,146,92,8,SB,1.8);o.r(C-46,84,92,8,SB,1.8);o.e(C,119,25,25,LT,2);o.e(C,119,20,20,(248,240,220),1.4,1.6)
  for g in range(12):o.l([(C+16*math.cos(g*math.pi/6),119+16*math.sin(g*math.pi/6)),(C+18.6*math.cos(g*math.pi/6),119+18.6*math.sin(g*math.pi/6))],1.4)
  o.l([(C,119),(C,105)],2.2);o.l([(C,119),(C+10,124)],2.6)
  o.p([(C-40,85),(C-28,60),(C+28,60),(C+40,85)],VI,3);o.r(C-26,46,52,15,LT,2)
  for i in range(4):o.arco(C-22+i*12,48,8,12,PT,1,1.2)
  o.p([(C-28,47),(C-6,14),(C,3),(C+6,14),(C+28,47)],VI,3)
def brandemburgo(o):
  o.chao();b=o.H-15;W=o.W;o.r(10,b-8,W-20,9,SB,1.6);o.r(18,84,W-36,34,PD,4);o.r(12,78,W-24,8,BC,1.6);o.r(12,116,W-24,8,BC,1.6);o.r(84,60,W-168,19,PD,3)
  o.r(22,124,W-44,b-132,(92,66,46),2)
  for i in range(6):
    x=24+i*(W-48-24)/5;o.r(x,134,24,b-150,BC,4.4);o.r(x-3,124,30,11,PD,1.8);o.r(x-3,b-18,30,11,PD,1.8);
    for k in(8,16):o.l([(x+k,137),(x+k,b-20)],.9,OUT+(90,))
  for i in range(9):o.r(26+i*(W-66)/8.6,91,14,19,SB,1,1.2)
  C=W/2
  for x in(-46,-24,14,36):o.p([(C+x-9,60),(C+x-9,44),(C+x-4,38),(C+x-6,26),(C+x+3,20),(C+x+8,28),(C+x+8,60)],VD,2.2,2)
  o.r(C-11,40,22,20,VD,2);o.p([(C-9,42),(C-6,20),(C+6,20),(C+9,42)],VD,2);o.e(C,14,6,6.5,VD,1.6,1.8);o.l([(C+12,2),(C+12,42)],2.2);o.e(C+12,6,5,5,LT,1.4,1.6)
def amazonas(o):
  o.chao();b=o.H-15;W=o.W;C=W/2;RS=(214,120,116)
  o.r(16,b-14,W-32,14,BC,2);o.r(30,150,W-60,b-164,RS,4.6);o.r(24,144,W-48,9,BC,2);o.r(30,b-76,W-60,7,BC,1.6)
  for i in range(4):
    for x in(40+i*24,W-54-i*24):
      if abs(x+7-C)>50:o.arco(x,164,14,34,BC,1,1.4);o.arco(x+2.6,167,9,30,VI,1,0);o.arco(x,b-62,14,46,BC,1,1.4);o.arco(x+2.6,b-59,9,42,VI,1,0)
  o.r(C-52,138,104,b-152,BC,4)
  for i in range(5):
    x=C-46+i*20;o.r(x,150,9,62,(250,238,212),2,1.6);o.r(x,b-70,9,56,(250,238,212),2,1.6)
  for i in range(4):x=C-36+i*20;o.arco(x,b-58,9.6,44,PT,1,1.2);o.arco(x,160,9.6,48,VI,1,1.2)
  # a cúpula assenta no corpo central: tambor com janelas, cornija e a calota de telhas nas cores da bandeira
  o.r(C-48,104,96,34,BC,3);
  for i in range(5):o.arco(C-41+i*18,110,10,22,VI,1,1.3)
  o.r(C-58,132,116,10,BC,2.4);o.r(C-54,100,108,8,BC,2);o.e(C,101,50,70,VD,5,2.6,180,360)
  for k,cc in((-34,LT),(-12,AZ),(12,LT),(34,AZ)):o.p([(C+k-6,99),(C+k*.8-5,66),(C+k*.34,36),(C+k*.8+5,66),(C+k+6,99)],cc,1.6,1.4)
  o.r(C-8,22,16,13,BC,1.6);o.p([(C-9,23),(C,6),(C+9,23)],LT,1.8)
def eiffel(o):
  o.chao();b=o.H-15;C=o.W/2;F=(176,122,74);f2=(150,98,58)
  def lado(y):return 8+ (max(0,(y-40)/(b-40)))**2.15*104
  for s_ in(-1,1):
    ys=[b-i*(b-206)/10 for i in range(11)];ext=[(C+s_*lado(y),y) for y in ys];inn=[(C+s_*(lado(y)-34+ (b-y)/(b-206)*8),y) for y in ys];o.p(ext+inn[::-1],F,3.4)
    for i in range(0,10,2):o.l([ext[i],inn[i+2]],1.3,OUT+(170,));o.l([inn[i],ext[i+2]],1.3,OUT+(170,))
  o.p([(C-74,b-60)]+[(C-62*math.cos(math.pi*i/20),b-64-56*math.sin(math.pi*i/20)) for i in range(21)]+[(C+74,b-60)]+[(C+74*math.cos(math.pi*i/20),b-64-70*math.sin(math.pi*i/20)) for i in range(21)],f2,2.4,2)
  o.r(C-62,204,124,15,F,2.6)
  for i in range(10):o.l([(C-55+i*12.2,207),(C-55+i*12.2,217)],1.2)
  o.p([(C-lado(204)+4,206),(C-lado(134),134),(C+lado(134),134),(C+lado(204)-4,206)],F,3.4);o.p([(C-9,204),(C-5,148),(C+5,148),(C+9,204)],(58,40,28),1,1.4)
  for y in(150,168,186):o.l([(C-lado(y)+3,y),(C-9,y+12)],1.2,OUT+(170,));o.l([(C+lado(y)-3,y),(C+9,y+12)],1.2,OUT+(170,))
  o.r(C-lado(134)-6,124,2*lado(134)+12,12,F,2.2);o.p([(C-lado(126),126),(C-6,34),(C+6,34),(C+lado(126),126)],F,3)
  for y in range(46,124,13):o.l([(C-lado(y)+3,y),(C+lado(y)-3,y+9)],1.1,OUT+(150,))
  o.r(C-10,26,20,10,F,1.8);o.p([(C-5,27),(C-3,17),(C+3,17),(C+5,27)],F,1.6,1.8);o.l([(C,3),(C,19)],2.4)
def taj(o):
  W=o.W;C=W/2;b=o.H-15;M=(238,228,210);N=(214,202,182);o.chao();o.r(14,b-26,W-28,26,M,3.4)
  for x in(30,W-30):
    o.p([(x-9,b-26),(x-7,124),(x+7,124),(x+9,b-26)],M,3.4)
    for y in(172,226,280):o.r(x-11,y,22,6,N,1.2,1.6)
    o.r(x-11,120,22,6,N,1.2,1.6);o.r(x-6,108,12,13,M,1.4,1.6);o.bulbo(x,109,18,24,M,2)
  o.r(66,196,W-132,b-222,M,4.6)
  for x in(74,W-74-28):
    o.ogiva(x,206,28,44,(160,136,112),1.6);o.ogiva(x,260,28,b-26-264,(160,136,112),1.6)
  for x in(98,W-98):o.r(x-15,170,30,26,M,2);o.arco(x-6,176,12,20,PT,1,1.2);o.bulbo(x,171,38,38,M,2.2)
  o.r(C-38,120,76,56,M,3);o.bulbo(C,122,112,104,M,2.6);o.l([(C,4),(C,24)],2.6,(214,160,70,255));o.e(C,14,3.6,3.6,LT,1,1.2)
  o.r(C-43,166,86,b-192,M,4);o.r(C-37,172,74,b-198,N,1.6,1.4);o.ogiva(C-27,190,54,b-216,(130,104,84),2);o.ogiva(C-12,b-86,24,60,PT,1.4)
  o.r(C-30,b-20,60,8,AC,1.2,1.4)
def partenon(o):
  W=o.W;C=W/2;b=o.H-15;o.chao()
  for i in range(3):o.r(12+i*8,b-12*(i+1),W-24-16*i,12,BC,2)
  y1=b-36;o.r(44,142,W-88,y1-142,(110,78,54),2)
  for i in range(8):
    x=38+i*(W-76-25)/7;o.p([(x+1,y1),(x+4,150),(x+21,150),(x+24,y1)],BC,4.4)
    for k in(9,16):o.l([(x+k,154),(x+k,y1-4)],.9,OUT+(100,))
    o.r(x-1,138,27,12,PD,1.8)
  o.r(28,120,W-56,19,PD,2.6)
  for i in range(15):o.r(36+i*(W-84)/14.4,123,9,12,SB,1,1.2)
  o.r(22,112,W-44,9,BC,1.8);o.p([(18,113),(C,54),(W-18,113)],BC,4);o.p([(52,108),(C,66),(W-52,108)],(168,96,74),2,1.6)
  for x,h in((-62,14),(-38,22),(-14,31),(14,31),(38,22),(62,14)):o.p([(C+x-7,107),(C+x-6,107-h*.7),(C+x,107-h),(C+x+6,107-h*.7),(C+x+7,107)],BC,1.6,1.4)
def basilio(o):
  o.chao();b=o.H-15;C=o.W/2;T=(190,84,62);o.r(24,b-66,o.W-48,66,BC,4)
  for i in range(8):o.arco(34+i*(o.W-68-26)/7,b-52,26,52,T,2)
  o.r(18,b-72,o.W-36,9,VD,1.8)
  D=[(66,214,40,62,(VD,LT)),(o.W-66,214,40,62,(AZ,BC)),(110,184,42,74,(VM,BC)),(o.W-110,184,42,74,(VD,VM))]
  for cx,y,w,h,(c1,c2) in D:
    o.r(cx-w/2,y,w,b-72-y,T,3.4);o.r(cx-w/2-3,y,w+6,7,BC,1.4,1.6);o.arco(cx-6,y+18,12,28,BC,1,1.4);o.arco(cx-3.6,y+22,7.2,23,VI,1,0);o.bulbo(cx,y+2,w*1.5,h,c1)
    for s_ in(-1,1):o.p([(cx+s_*w*.2,y),(cx+s_*w*.42,y-h*.26),(cx+s_*w*.12,y-h*.7),(cx+s_*w*.2,y-h*.3)],c2,1.4,1.2)
    o.l([(cx,y-h-15),(cx,y-h+4)],2.2,(214,160,70,255));o.l([(cx-5,y-h-9),(cx+5,y-h-9)],2.2,(214,160,70,255))
  o.r(C-33,196,66,b-268,T,4);o.r(C-37,192,74,8,BC,1.6);o.arco(C-9,216,18,42,VI);o.r(C-27,150,54,44,T,3)
  for i in range(3):o.arco(C-23+i*16.5,158,12,34,BC,1,1.4);o.arco(C-20.6+i*16.5,162,7.4,29,VI,1,0)
  o.p([(C-34,152),(C-9,58),(C+9,58),(C+34,152)],VD,4)
  for k in(-14,0,14):o.l([(C+k*1.7,150),(C+k*.4,62)],1.6,(236,200,130,230))
  o.r(C-10,48,20,12,BC,1.6);o.bulbo(C,50,34,34,LT);o.l([(C,2),(C,20)],2.4,(214,160,70,255));o.l([(C-6,8),(C+6,8)],2.4,(214,160,70,255))
def kukulcan(o):
  o.chao();b=o.H-15;C=o.W/2;n=9;P=(206,184,146)
  for i in range(n):
    w=o.W/2-14-i*14.5;y=b-(i+1)*23;o.p([(C-w,y+23),(C-w+5,y),(C+w-5,y),(C+w,y+23)],P,3)
    for x in range(int(-w+16),int(w-14),24):
      if abs(x+7)>34:o.r(C+x,y+7,14,9,SB,1,1)
  t=b-n*23;o.p([(C-30,b),(C-22,t),(C+22,t),(C+30,b)],BC,2.6)
  for i in range(26):y=b-6-i*(n*23-8)/26;o.l([(C-29+i*.3,y),(C+29-i*.3,y)],1,OUT+(130,))
  for s_ in(-1,1):o.p([(C+s_*30,b),(C+s_*22,t),(C+s_*28,t),(C+s_*39,b)],P,2);o.p([(C+s_*24,b),(C+s_*26,b-17),(C+s_*46,b-15),(C+s_*48,b)],VD,2.4)
  o.r(C-46,t-46,92,46,P,3.4);o.r(C-50,t-54,100,10,BC,1.8);o.r(C-40,t-68,80,15,P,2);o.r(C-15,t-36,30,36,PT,1.6);o.r(C-38,t-28,12,18,SB,1.2,1.2);o.r(C+26,t-28,12,18,SB,1.2,1.2)
def notredame(o):
  o.chao();b=o.H-15;C=o.W/2;P=(226,202,162)
  o.p([(C-7,150),(C,6),(C+7,150)],VI,2.4)
  o.r(C-108,190,216,b-190,P,5)
  for s_ in(-1,1):
    x=C+s_*74-34;o.r(x,74,68,118,P,4.6);o.r(x-4,70,76,8,BC,1.6)
    for q in(9,37):o.ogiva(x+q,92,22,88,PT,1.8)
  for y in(186,270):o.r(C-112,y,224,8,BC,1.8)
  o.r(C-38,150,76,38,P,2.6)
  for i in range(5):o.ogiva(C-34+i*14,156,10,30,(120,92,64),1.2)
  o.e(C,232,31,31,BC,2.6);o.e(C,232,25,25,AZ,2,1.6)
  for g in range(8):o.l([(C,232),(C+24*math.cos(g*math.pi/4),232+24*math.sin(g*math.pi/4))],1.6,(240,216,170,255))
  o.e(C,232,7,7,VM,1.4,1.4)
  for x in(-74,74):o.ogiva(C+x-20,204,17,54,VI,1.6);o.ogiva(C+x+3,204,17,54,VI,1.6)
  for i in range(14):o.r(C-104+i*15.2,280,9,16,SB,1,1)
  for x,w in((-74,42),(0,52),(74,42)):o.ogiva(C+x-w/2-5,300,w+10,b-300,BC,1.8);o.ogiva(C+x-w/2,307,w,b-307,MD,1.4);o.l([(C+x,322),(C+x,b)],1.6)

def zigurate(o):
  o.chao();b=o.H-15;C=o.W/2;P=(206,158,104)
  for i,(w,h) in enumerate(((C-10,62),(C-52,46),(C-92,34))):
    y=b-sum((62,46,34)[:i+1]);o.p([(C-w,y+h),(C-w+12,y),(C+w-12,y),(C+w,y+h)],P,4)
    for k in range(int(w*2//26)):
      x=C-w+18+k*26
      if x<C+w-24 and abs(x+4-C)>36:o.p([(x+2,y+h),(x+4,y+5),(x+11,y+5),(x+13,y+h)],(184,134,84),1.2,1)
  t=b-142;o.p([(C-30,b),(C-15,t),(C+15,t),(C+30,b)],BG,2.6)
  for i in range(18):o.l([(C-28+i*.7,b-6-i*7.7),(C+28-i*.7,b-6-i*7.7)],1,OUT+(130,))
  for s_ in(-1,1):
    o.p([(C+s_*118,b),(C+s_*40,b-62),(C+s_*28,b-62),(C+s_*92,b)],BG,2.4)
    for i in range(7):o.l([(C+s_*(110-i*11),b-6-i*8.8),(C+s_*(90-i*9.4),b-6-i*8.8)],1,OUT+(130,))
  o.r(C-36,t-40,72,40,AZ,3);o.r(C-40,t-46,80,8,LT,1.8);o.arco(C-11,t-30,22,30,PT)
def santasofia(o):
  o.chao();b=o.H-15;C=o.W/2;R_=(212,130,98)
  for x in(20,o.W-20):
    o.p([(x-10,b),(x-8,90),(x+8,90),(x+10,b)],BC,3);o.r(x-12,138,24,7,PD,1.4,1.6);o.r(x-12,88,24,7,PD,1.4,1.6);o.p([(x-9,89),(x,28),(x+9,89)],VI,2.4);o.l([(x,16),(x,34)],2.2,(214,160,70,255))
  o.r(44,206,o.W-88,b-206,R_,4.6)
  for s_ in(-1,1):o.e(C+s_*92,206,48,52,VI,4,2.4,180,360);o.p([(C+s_*66,b),(C+s_*66,150),(C+s_*78,140),(C+s_*92,150),(C+s_*92,b)],R_,3.6)
  o.r(C-66,160,132,b-160,R_,4.6);o.r(C-66,133,132,30,BC,3,2.2);o.e(C,166,58,34,BC,2.4,2,180,360);o.arco(C-44,140,88,60,VI,2)
  for i in range(5):o.l([(C-34+i*17,150),(C-34+i*17,198)],2.4,(212,130,98,255))
  o.r(C-62,112,124,24,BC,3)
  for i in range(8):o.arco(C-57+i*15,115,9,19,VI,1,1.2)
  o.e(C,114,64,68,VI,6,2.4,180,360);
  for k in(-40,-20,0,20,40):o.l([(C+k*1.3,110),(C+k*.62,62),(C+k*.1,48)],1.2,(130,150,176,200))
  o.l([(C,20),(C,48)],2.6,(214,160,70,255));o.e(C,30,4,4,LT,1,1.2)
  for i in range(5):x=C-54+i*24;o.arco(x,b-52,13,52 if i==2 else 30,MD if i==2 else VI,1.2,1.6)
  for s_ in(-1,1):
    for k in(0,1):o.arco(C+s_*(106+k*24)-6,b-56,12,28,VI,1.2,1.6)
def florenca(o):
  o.chao();b=o.H-15;C=226;T=(206,96,62);V=(96,140,116)
  o.r(12,178,150,b-178,BC,4);o.p([(8,180),(86,146),(166,180)],T,3)
  for i in range(5):o.r(18+i*29,186,23,b-196,V,1,1.2);o.r(21+i*29,189,17,b-202,BC,1,1)
  o.arco(66,b-72,40,72,V,1.8);o.arco(72,b-64,28,64,MD,1.6);o.e(86,206,15,15,BC,2);o.e(86,206,10,10,AZ,1.6,1.4)
  x=30;o.r(x-16,58,38,122,BC,3)
  for k in range(3):o.r(x-18,92+k*34,42,5,V,1,1.2);o.ogiva(x-8,64+k*34,22,26,PT,1.4)
  o.r(x-19,52,44,8,PD,1.6)
  o.r(C-74,190,148,b-190,BC,4)
  for i in range(3):o.arco(C-60+i*44,b-64,32,64,V,1.6);o.arco(C-55+i*44,b-57,22,57,VI,1.4,1.4)
  for s_ in(-1,1):o.e(C+s_*52,192,26,26,T,3,2.2,180,360)
  o.r(C-62,146,124,46,BC,3.4);o.r(C-66,142,132,8,PD,1.6)
  for i in range(3):o.e(C-38+i*38,170,11,11,V,1.4,1.6);o.e(C-38+i*38,170,7,7,VI,1.2,1)
  pf=[(-62,143),(-60,116),(-50,88),(-34,64),(-14,48)];o.p([(C+a,y) for a,y in pf]+[(C-a,y) for a,y in pf[::-1]],T,6)
  for f in(-.62,-.22,.22,.62):o.l([(C+a*-f,y) for a,y in pf],2.8,(244,228,196,255))
  o.r(C-11,28,22,22,BC,2);o.arco(C-4,32,8,18,PT,1,1);o.p([(C-13,29),(C,10),(C+13,29)],T,2);o.e(C,8,4,4,LT,1,1.4)
def rotonda(o):
  o.chao();b=o.H-15;C=o.W/2;T=(206,112,76)
  o.p([(48,118),(76,96),(o.W-76,96),(o.W-48,118)],T,3);o.r(54,116,o.W-108,b-116,BC,4.6)
  for x in(70,o.W-70-22):o.r(x,138,22,32,PD,1.4,1.4);o.r(x+3,141,16,27,VI,1,0);o.r(x+2,b-28,18,16,VI,1,1.4)
  o.r(50,b-46,o.W-100,6,PD,1.4,1.6);o.r(C-40,78,80,20,BC,3);o.e(C,80,44,44,T,5,2.4,180,360);o.r(C-7,28,14,10,BC,1.6);o.e(C,28,7,7,T,1.6,1.8,180,360)
  o.p([(C-66,118),(C,86),(C+66,118)],BC,3);o.p([(C-42,114),(C,94),(C+42,114)],T,1.6,1.4)
  for x in(-62,0,62):o.p([(C+x-4,90 if x==0 else 118),(C+x-3,76 if x==0 else 104),(C+x+3,76 if x==0 else 104),(C+x+4,90 if x==0 else 118)],PD,1.2,1.4)
  o.r(C-66,116,132,9,PD,1.6);o.r(C-58,125,116,b-171,(120,88,62),1.6,1.6);o.r(C-10,138,20,b-184,MD,1.4,1.4)
  for i in range(6):o.r(C-62+i*22.6,125,10,b-171,(250,240,218),2,1.6)
  for i in range(7):o.p([(C-64-i*4.4,b-46+i*6.6),(C+64+i*4.4,b-46+i*6.6),(C+68+i*4.4,b-39+i*6.6),(C-68-i*4.4,b-39+i*6.6)],BG,1,1.4)
def oca(o):
  o.chao();b=o.H-15;C=o.W/2;P=(214,170,96);pf=[(-122,0),(-118,34),(-100,72),(-70,102),(-36,120)]
  o.p([(C+a,b-y) for a,y in pf]+[(C-a,b-y) for a,y in pf[::-1]],P,7)
  for k in range(1,7):
    f=k/7;w=122*(1-f**2.3);o.l([(C-w+3,b-118*f),(C-w*.5,b-118*f+5),(C,b-118*f+6.5),(C+w*.5,b-118*f+5),(C+w-3,b-118*f)],1.6,OUT+(150,))
  for k in range(-9,10):
    for q in(12,44,74):
      if abs(k*12)<112-q*.8:o.l([(C+k*12,b-q),(C+k*11.6,b-q-9)],1.1,OUT+(110,))
  o.p([(C-44,b-116),(C-52,b-140),(C-38,b-128),(C+38,b-128),(C+52,b-140),(C+44,b-116)],MD,2.6)
  o.arco(C-19,b-62,38,62,(120,76,40),2);o.arco(C-13,b-54,26,54,PT,1.6)
  for x in(-96,-72,72,96):o.r(C+x-3,b-26,6,26,MD,1.4,1.6)
def forte(o):
  b=o.H-15;o.r(3,b,o.W-6,13,AC);C=o.W/2;P=(222,196,152)
  o.p([(14,b),(24,b-62),(o.W-24,b-62),(o.W-14,b)],P,5);o.r(18,b-68,o.W-36,8,PD,1.8)
  for i in range(11):o.r(24+i*(o.W-64)/10.4,b-82,16,15,P,1.8,1.8)
  for i in range(7):
    if i!=3:o.r(40+i*(o.W-98)/6.1,b-46,17,13,PT,1.2,1.4)
  o.arco(C-15,b-46,30,46,MD,2)
  o.r(C-56,b-124,112,56,(238,222,190),4);o.p([(C-62,b-122),(C-46,b-142),(C+46,b-142),(C+62,b-122)],TE,3)
  for x in(-42,-14,14,32):o.arco(C+x-5,b-110,11,28,AZ,1.2,1.4)
  for x in(30,o.W-30):o.r(x-12,b-112,24,46,P,3);o.e(x,b-111,15,17,TE,2.6,2.2,180,360);o.r(x-3,b-98,6,14,PT,1,1)
  o.l([(C,b-182),(C,b-142)],2.4);o.p([(C+1,b-182),(C+32,b-178),(C+26,b-170),(C+32,b-161),(C+1,b-163)],VD,2)
def templodoceu(o):
  o.chao();b=o.H-15;C=o.W/2;A=(52,92,160);V=(188,58,48)
  for i,(w,c) in enumerate(((C-8,BC),(C-32,BC),(C-56,BC))):
    y=b-(i+1)*20;o.r(C-w,y,2*w,20,c,2.4)
    for k in range(int(w*2//14)):o.r(C-w+4+k*14,y-8,4,9,BC,1,1.1)
    o.r(C-w,y-10,2*w,3.4,BC,1,1.2)
  o.p([(C-26,b),(C-20,b-60),(C+20,b-60),(C+26,b)],BG,2)
  for i in range(8):o.l([(C-25,b-4-i*7.4),(C+25,b-4-i*7.4)],1,OUT+(130,))
  y=b-60;L=((96,58,118),(74,34,94),(52,30,70))
  for i,(w,h,tw) in enumerate(L):
    o.r(C-w+6,y-h,2*w-12,h,V,3.4);o.r(C-w+6,y-h,2*w-12,9,VD,1.4,1.4)
    for k in range(7 if i==0 else 5):
      n=6 if i==0 else 4;x=C-w+10+k*(2*w-28)/n;o.r(x,y-h+(12 if i==0 else 9),8,h-(12 if i==0 else 9),LT if i==0 else (150,40,36),1.2,1.2)
    if i==0:o.r(C-12,y-40,24,40,PT,1.6)
    y-=h;top=26 if i<2 else 62;tn=L[i+1][0]-8 if i<2 else 5
    pts=[(C-tw,y+6),(C-tw*.8,y-2),(C-tn-(tw-tn)*.3,y-top*.55),(C-tn,y-top)];o.p(pts+[(2*C-a,q) for a,q in pts[::-1]],A,4)
    for k in range(-4,5):o.l([(C+k*tw/4.7,y+2),(C+k*tn/4.7,y-top+2)],1,(140,176,226,150))
    y-=top-2
  o.e(C,y-8,9,11,LT,2)
def angkor(o):
  o.chao();b=o.H-15;C=o.W/2;P=(190,162,122);Q=(160,132,96)
  o.r(10,b-14,o.W-20,14,Q,2);o.r(20,b-52,o.W-40,38,P,3.4);o.p([(14,b-50),(26,b-66),(o.W-26,b-66),(o.W-14,b-50)],Q,2.4)
  for i in range(16):
    x=28+i*(o.W-66)/15.2
    if abs(x+5-C)>22:o.r(x,b-46,10,30,PT,1,1.2)
  o.r(66,b-112,o.W-132,46,P,3.4);o.p([(60,b-110),(72,b-124),(o.W-72,b-124),(o.W-60,b-110)],Q,2.2)
  for i in range(9):
    x=76+i*(o.W-168)/8.2
    if abs(x+5-C)>20:o.r(x,b-104,9,30,PT,1,1.2)
  def torre(cx,y,w,h):
    n=8;pts=[]
    for i in range(n):
      f=i/n;r=w/2*(1-f**1.9)+1.5;pts+=[(r+2.4,y-h*f),(r,y-h*(f+.75/n))]
    o.p([(cx-r,q) for r,q in pts]+[(cx,y-h-8)]+[(cx+r,q) for r,q in pts[::-1]],P,4.4)
    for i in range(1,n):
      f=i/n;r=w/2*(1-f**1.9);o.l([(cx-r,y-h*f),(cx+r,y-h*f)],1.6,OUT+(150,))
  torre(96,b-122,46,84);torre(o.W-96,b-122,46,84);torre(142,b-122,48,104);torre(o.W-142,b-122,48,104);torre(C,b-122,66,152)
  o.p([(C-24,b),(C-17,b-120),(C+17,b-120),(C+24,b)],(214,190,150),2.2)
  for i in range(14):o.l([(C-23+i*.5,b-5-i*8.2),(C+23-i*.5,b-5-i*8.2)],1,OUT+(130,))
  o.r(C-11,b-146,22,27,PT,1.4)
L=[('05-stonehenge','Stonehenge',245,146,stonehenge),('05-portal-torii','Portal torii',246,200,torii),
('15-trulli','Trulli de Alberobello',260,226,trulli),('15-moinho-holandes','Moinho holandês',236,280,moinho),('15-casaroes-do-pelourinho','Casarões do Pelourinho',276,226,pelourinho),('15-casas-de-amsterda','Casas de Amsterdã',292,270,amsterda),
('15-oca','Oca xinguana',262,162,oca),('25-villa-rotonda','Villa Rotonda',300,238,rotonda),('25-forte-de-sao-marcelo','Forte de São Marcelo',310,204,forte),('25-torre-de-pisa','Torre de Pisa',200,345,pisa),('25-arcos-da-lapa','Arcos da Lapa',326,222,lapa),('25-sao-francisco-de-ouro-preto','São Francisco, Ouro Preto',262,268,ouropreto),
('50-big-ben','Big Ben',252,392,bigben),('50-portao-de-brandemburgo','Portão de Brandemburgo',330,262,brandemburgo),('50-teatro-amazonas','Teatro Amazonas',340,300,amazonas),
('50-zigurate-de-ur','Zigurate de Ur',352,212,zigurate),('50-domo-de-florenca','Domo de Florença',312,330,florenca),('50-templo-do-ceu','Templo do Céu',290,330,templodoceu),('90-santa-sofia','Santa Sofia',372,330,santasofia),('90-angkor-wat','Angkor Wat',384,300,angkor),('90-torre-eiffel','Torre Eiffel',250,420,eiffel),('90-taj-mahal','Taj Mahal',380,372,taj),('90-partenon','Partenon',372,276,partenon),('90-sao-basilio','Catedral de São Basílio',330,384,basilio),('90-piramide-de-kukulcan','Pirâmide de Kukulcán',372,308,kukulcan),('90-notre-dame','Notre-Dame de Paris',270,396,notredame)]

if __name__=='__main__':
  for n,_,W,H,f in L:
    if len(sys.argv)<2 or any(x in n for x in sys.argv[1:]):grava(n,W,H,f)
