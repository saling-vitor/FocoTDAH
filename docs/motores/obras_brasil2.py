"""Segunda leva de obras do Brasil, a partir do guia por estado. Mesmo traço (motor_obras.py)."""
from motor_obras import *
from obras_brasil import igreja,f_igreja,jan,cruz,BR,AM,RS,PT2
CR=(246,232,204);RO=(222,150,130);OC=(224,176,96);VZ=(140,176,140);TJ=(182,88,62);FE=(110,132,142);AG=(84,150,190);PE=(176,158,130);BRA=(238,226,206);COB=(104,160,140)
def bal(o,x,y,w,h=9,c=CR,n=None):
  o.r(x,y,w,2.6,c,1,1.3);o.r(x,y+h,w,2.6,c,1,1.3)
  for i in range(n or int(w//7)):o.l([(x+4+i*7,y+3),(x+4+i*7,y+h)],2,c+(255,))
def col(o,x,y,h,w=9,c=CR):o.r(x-w/2-2,y,w+4,5,c,1,1.4);o.r(x-w/2,y+4,w,h-9,c,2.4,1.7);o.r(x-w/2-2,y+h-5,w+4,5,c,1,1.4);o.l([(x-1,y+8),(x-1,y+h-8)],1,OUT+(70,))
def front(o,cx,y,w,h,c=CR,ci=None):o.p([(cx-w/2,y),(cx,y-h),(cx+w/2,y)],c,3);o.p([(cx-w/2+15,y-4),(cx,y-h+7),(cx+w/2-15,y-4)],ci or SB,1.6,1.4)
def urna(o,x,y,c=CR,s=1):o.r(x-3*s,y-5*s,6*s,5*s,c,1,1.3);o.e(x,y-10*s,5*s,6*s,c,2,1.6)
def fila(o,xs,y,w,h,m=CR,v=VI,arco=1):
  for x in xs:jan(o,x-w/2,y,w,h,m,v,arco)
def riobranco(o):
  o.chao();b=o.H-15;W=o.W;C=W/2
  o.r(16,b-104,W-32,104,CR,4.4);o.r(12,b-110,W-24,8,SB,1.6);bal(o,18,b-122,W-36,10,CR)
  for s in(-1,1):fila(o,[C+s*k for k in(84,112,140)],b-92,16,32,SB);fila(o,[C+s*k for k in(84,112,140)],b-44,16,34,SB)
  o.r(C-62,b-120,124,120,BRA,3);o.r(C-66,b-126,132,8,CR,1.6);front(o,C,b-126,140,34,CR,OC)
  for i in range(6):col(o,C-52+i*20.8,b-116,104,9)
  o.arco(C-9,b-46,18,46,SB,1.4);o.arco(C-6,b-42,12,42,MD,1.4);o.r(C-68,b-8,136,8,BG,1.6);o.l([(C,b-160),(C,b-188)],2.4);o.p([(C+1,b-188),(C+24,b-183),(C+1,b-174)],VD,1.6,1.6)
def adolpho(o):
  o.chao();b=o.H-15;W=o.W;C=W/2;F=(206,92,70);F2=(120,150,160)
  for x,w,h,t in((14,86,78,58),(W-100,86,78,58),(C-62,124,96,86)):
    cx=x+w/2;o.r(x,b-h,w,h,F2,3);n=5 if w>100 else 3
    for i in range(n):
      q=(w-10)/n;o.arco(x+5+i*q+1,b-h+14,q-2,h-14,CR,1.4,1.5);o.arco(x+5+i*q+4,b-h+19,q-8,h-19,VI if i%2 else (92,120,130),1.2,1);o.l([(x+5+i*q+q/2,b-h+20),(x+5+i*q+q/2,b)],1.2,CR+(255,))
    o.r(x-4,b-h-5,w+8,8,F,1.8);o.p([(x-6,b-h-4),(cx,b-h-t+16),(x+w+6,b-h-4)],F,4);o.p([(x+8,b-h-8),(cx,b-h-t+26),(x+w-8,b-h-8)],AC,1.6,1.6)
    for i in range(1,6):o.l([(x+8+i*(w-16)/6,b-h-9),(cx,b-h-t+28)],1,OUT+(150,))
    o.r(cx-8,b-h-t+6,16,14,F2,1.6);o.p([(cx-12,b-h-t+8),(cx,b-h-t-8),(cx+12,b-h-t+8)],F,2)
  o.arco(C-16,b-52,32,52,F,2);o.arco(C-10,b-45,20,45,PT,1.4)
def dapaz(o):
  o.chao();b=o.H-15;W=o.W;C=W/2;P=(228,176,150)
  o.r(14,b-128,W-28,128,P,4.6);o.r(10,b-134,W-20,9,CR,1.8);o.r(14,b-62,W-28,6,CR,1.4)
  for s in(-1,1):fila(o,[C+s*k for k in(98,128)],b-118,17,44,CR);fila(o,[C+s*k for k in(98,128)],b-50,17,50,CR,MD)
  o.r(C-76,b-124,152,66,(92,70,64),2)
  for i in range(8):col(o,C-68+i*19.4,b-126,68,9)
  bal(o,C-76,b-70,152,10,CR);o.r(C-80,b-60,160,8,CR,1.6)
  for i in range(5):o.arco(C-66+i*28,b-50,20,50,CR,1.6);o.arco(C-62+i*28,b-45,12,45,MD,1.2,1)
  o.r(C-84,b-150,168,20,CR,2.6);o.r(C-50,b-168,100,20,P,2.4);front(o,C,b-168,112,24,CR,P)
  for x in(C-74,C+74):urna(o,x,b-150)
  for i in range(3):o.r(C-90-i*5,b-7+i*2.4,180+i*10,4,BG,1,1.2)
def mamore(o):
  o.chao();b=o.H-15;W=o.W;L=(222,190,122);R=(150,72,52)
  o.r(12,b-84,190,84,L,4)
  for y in range(int(b-76),int(b),9):o.l([(14,y),(200,y)],1,OUT+(70,))
  o.p([(0,b-80),(24,b-120),(190,b-120),(214,b-80)],R,4.4);o.p([(70,b-118),(107,b-150),(144,b-118)],R,3);o.p([(84,b-118),(107,b-139),(130,b-118)],L,2);o.e(107,b-125,7,7,CR,1.6)
  for x in(26,62,140,174):jan(o,x,b-68,20,34,CR,VI,0)
  o.r(96,b-60,24,60,CR,1.6);o.r(100,b-56,16,56,VD,1.6)
  for x in(6,54,154,202):o.r(x,b-82,5,82,PT2,1.2,1.5)
  x=222;o.r(x-6,b-6,W-x+2,5,FE,1.2);o.r(x+34,b-58,78,32,(66,84,88),4);o.e(x+112,b-42,8,16,(66,84,88),2);o.r(x+94,b-84,13,28,(66,84,88),2);o.p([(x+90,b-82),(x+88,b-94),(x+113,b-94),(x+111,b-82)],AM,2);o.e(x+72,b-60,9,10,AM,2,2,180,360);o.r(x,b-88,38,62,TJ,3.4);o.r(x-5,b-94,48,8,(66,84,88),2);jan(o,x+8,b-80,22,22,AM,AC,0)
  for k,r in((16,13),(48,13),(76,13),(104,8)):o.e(x+k,b-r,r,r,R,2.4,2);o.e(x+k,b-r,r*.35,r*.35,AM,1,1.3)
  o.l([(x+16,b-13),(x+76,b-13)],3.4,AM+(255,));o.p([(x+112,b-22),(x+128,b-3),(x+110,b-3)],AM,2)
def lacerda(o):
  o.chao();b=o.H-15;W=o.W;c=BRA;T=78
  o.p([(W-122,b),(W-122,b-196),(W-104,b-214),(W-3,b-214),(W-3,b)],(120,128,82),6)
  for x,y,s in((W-98,b-40,16),(W-60,b-90,20),(W-30,b-46,17),(W-84,b-128,16),(W-26,b-150,18)):o.e(x,y,s,s*.8,(94,140,88),4,2)
  o.r(W-96,b-248,90,36,OC,3);o.p([(W-102,b-246),(W-86,b-266),(W-16,b-266),(W-1,b-246)],TE,3)
  for i in range(4):jan(o,W-90+i*21,b-242,14,28,CR,VI)
  o.r(T-2,b-238,W-T-92,28,c,3);o.r(T-6,b-243,W-T-84,7,CR,1.6)
  for i in range(7):o.r(T+48+i*14,b-233,9,14,AC,1.2,1.3)
  for x in(T+88,):o.p([(x-6,b-210),(x+6,b-210),(x+13,b),(x-13,b)],c,3)
  o.r(T-34,b-256,68,256,c,5)
  for x in(-24,-8,8,24):o.r(T+x-3,b-244,6,214,CR,1.6,1.3)
  for x in(-16,0,16):
    for k in range(9):o.r(T+x-4,b-236+k*23,8,15,AC,1,1.2)
  o.r(T-40,b-262,80,9,CR,2);o.r(T-28,b-284,56,24,c,3);o.r(T-18,b-302,36,20,c,2.6)
  for i in range(3):jan(o,T-22+i*16,b-281,11,18,CR,AC,0)
  o.l([(T,b-302),(T,b-326)],2.4);o.arco(T-14,b-34,28,34,CR,2);o.arco(T-9,b-29,18,29,PT,1.4);o.r(T-46,b-12,92,12,CR,2)
def alcantara(o):
  o.chao();b=o.H-15;W=o.W;P=(188,150,112);P2=(166,128,94)
  o.p([(16,b),(16,b-150),(26,b-162),(40,b-150),(52,b-172),(74,b-166),(82,b-178),(108,b-160),(122,b-166),(140,b-146),(150,b-152),(160,b-128),(160,b)],P,6)
  for x,h in((38,46),(82,60),(126,46)):o.arco(x-14,b-h,28,h,PE,2);o.arco(x-9,b-h+6,18,h-6,(96,140,180),1.4)
  for x in(38,82,126):jan(o,x-10,b-124,20,34,PE,(96,140,180))
  for x,y,w in((24,b-74,16),(60,b-86,14),(104,b-82,17),(138,b-92,13),(56,b-148,12),(108,b-140,14)):o.r(x,y,w,7,P2,1.2,1.2)
  o.p([(168,b),(168,b-74),(178,b-88),(196,b-80),(206,b-52),(214,b)],P2,5)
  X=238;o.r(X-22,b-16,44,16,PE,2.4);o.r(X-16,b-24,32,10,PE,2);o.r(X-7,b-112,14,90,BRA,3);o.r(X-12,b-118,24,8,BRA,1.6);o.p([(X-13,b-116),(X,b-134),(X+13,b-116)],BRA,2);o.e(X,b-140,6,7,AM,1.8);o.e(X,b-84,7,9,OC,1.6)
  for x,r in((12,9),(166,10),(212,8),(272,9)):o.e(x,b-4,r,r*.7,(96,146,90),2.4,1.8)
def olinda(o):
  o.chao();b=o.H-15;W=o.W
  o.p([(3,b),(20,b-34),(70,b-64),(140,b-84),(214,b-70),(280,b-36),(W-3,b)],(118,140,84),6)
  C=150;q=b-78;o.r(C-34,q-68,68,68,BR,4);o.p([(C-38,q-66),(C,q-94),(C+38,q-66)],BR,3);o.r(C-40,q-68,80,6,SB,1.4)
  for x in(C-50,C+30):o.r(x,q-94,20,94,BR,3.4);o.r(x-2,q-98,24,6,SB,1.4);o.p([(x-1,q-97),(x+10,q-122),(x+21,q-97)],TE,2.4);o.arco(x+5,q-86,10,20,PT,1.2);cruz(o,x+10,q-138,14)
  cruz(o,C,q-112,16);o.arco(C-9,q-30,18,30,SB,1.4);o.arco(C-6,q-26,12,26,VD,1.2,1);jan(o,C-22,q-54,12,18,SB);jan(o,C+10,q-54,12,18,SB)
  for x,y in((40,b-52),(232,b-62),(262,b-40)):
    o.l([(x,y),(x+3,y-52)],4,PT2+(255,))
    for a in(-70,-30,10,50,150,190,230):r=math.radians(a);o.p([(x+3,y-52),(x+3+22*math.cos(r)-4*math.sin(r),y-52+20*math.sin(r)*.7-3),(x+3+26*math.cos(r),y-50+22*math.sin(r)*.7+5)],(78,150,96),1.6,1.5)
  for i,(x,w,h,c) in enumerate(((8,42,52,AZ),(48,40,60,OC),(86,44,50,RO),(128,42,58,VZ),(168,44,50,CR),(210,40,58,TJ),(248,42,50,(120,150,196)))):
    o.r(x,b-h,w,h,c,3);o.p([(x-3,b-h+2),(x+6,b-h-14),(x+w-6,b-h-14),(x+w+3,b-h+2)],TE,2.6);jan(o,x+6,b-h+9,11,17,CR);jan(o,x+w-17,b-h+9,11,17,CR);o.arco(x+w/2-6,b-26,12,26,CR,1.2,1.4);o.arco(x+w/2-3.6,b-23,7.2,23,MD,1,.8)
def torregoiania(o):
  o.chao();b=o.H-15;W=o.W;C=W/2;c=(240,224,190);d=OC
  for i,(w,h) in enumerate(((150,34),(104,62),(74,150),(58,196),(40,224))):o.r(C-w/2,b-h,w,h,c,4.4);o.r(C-w/2-3,b-h-3,w+6,6,d,1.6,1.6)
  for x in(-18,-6,6,18):o.r(C+x-2.4,b-190,4.8,128,d,1.4,1.3)
  o.e(C,b-172,22,22,c,2.6);o.e(C,b-172,17,17,(252,246,228),1.6,1.5);o.l([(C,b-172),(C,b-185)],2.4);o.l([(C,b-172),(C+9,b-167)],2.4)
  for i in range(12):a=math.radians(i*30);o.l([(C+14*math.cos(a),b-172+14*math.sin(a)),(C+16.4*math.cos(a),b-172+16.4*math.sin(a))],1.3)
  o.r(C-12,b-242,24,20,c,2.6);o.l([(C,b-242),(C,b-272)],3)
  for s in(-1,1):
    o.r(C+s*62-7,b-54,14,20,AC,1.4)
    for k in range(3):o.l([(C+s*40-10,b-52+k*7),(C+s*40+10,b-52+k*7)],1.8,d+(255,))
  o.r(C-13,b-44,26,44,d,2);o.r(C-8.6,b-39,17.2,39,PT,1.4)
def nob(o):
  o.chao();b=o.H-15;W=o.W;C=W/2;T=(206,142,98)
  o.r(12,b-76,W-24,76,T,4.4);o.r(12,b-82,W-24,7,CR,1.6);o.p([(4,b-80),(24,b-108),(W-24,b-108),(W-4,b-80)],TE,4)
  o.r(C-42,b-122,84,122,T,4);o.p([(C-50,b-120),(C,b-162),(C+50,b-120)],TE,4);o.p([(C-32,b-123),(C,b-149),(C+32,b-123)],CR,2);o.e(C,b-131,9,9,(252,246,228),1.6);o.l([(C,b-131),(C,b-137)],1.6);o.l([(C,b-131),(C+4,b-129)],1.6)
  fila(o,[34,66,98,W-34,W-66,W-98],b-64,17,30,CR);fila(o,[C-24,C,C+24],b-108,14,26,CR)
  o.r(-0+6,b-32,W-12,6,FE,1.6)
  for i in range(9):x=14+i*(W-28)/8;o.r(x-2,b-28,4,28,FE,1.2,1.3)
  o.arco(C-13,b-62,26,62,CR,1.8);o.arco(C-8.6,b-56,17.2,56,MD,1.4)
def anchieta(o):
  o.chao();b=o.H-15;W=o.W;C=W/2;c=(238,214,170)
  for i in range(7):o.r(C-84+i*7,b-i*7-7,168-i*14,8,PE,1.4,1.4)
  q=b-34;o.r(12,b-34,W-24,34,(196,170,132),3.4)
  for i in range(3):o.r(C-52+i*7,b-9-i*8,104-i*14,9,BG,1.4,1.4)
  o.r(16,q-108,W-32,108,c,4.6);o.r(12,q-114,W-24,8,CR,1.6);bal(o,16,q-126,W-32,10,CR);o.r(16,q-56,W-32,5,CR,1.4)
  X=[34+i*(W-68)/8 for i in range(9)];fila(o,X,q-98,17,34,CR);fila(o,[x for x in X if abs(x-C)>12],q-46,17,34,CR)
  o.r(C-34,q-132,68,132,BRA,3);o.p([(C-42,q-130),(C-30,q-150),(C,q-166),(C+30,q-150),(C+42,q-130)],CR,3);o.e(C,q-144,9,9,OC,1.8);fila(o,[C-18,C+18],q-120,15,34,SB);o.arco(C-14,q-54,28,54,SB,1.8);o.arco(C-9,q-48,18,48,MD,1.4)
  for x in(18,W-18,C-40,C+40):urna(o,x,q-126)
def congonhas(o):
  o.chao();b=o.H-15;W=o.W;C=W/2
  q=b-54;S2=(206,170,116);w=o.W*.17
  o.r(C-46,q-104,92,104,BR,4);o.p([(C-50,q-102),(C-34,q-120),(C-16,q-124),(C,q-140),(C+16,q-124),(C+34,q-120),(C+50,q-102)],BR,3);cruz(o,C,q-160,17);o.r(C-50,q-104,100,6,S2,1.4)
  for s in(-1,1):
    x=C+s*58-13;o.r(x,q-124,26,124,BR,3.8);o.r(x-3,q-128,32,6,S2,1.4);o.p([(x-1,q-127),(x+3,q-142),(x+9,q-152),(x+17,q-152),(x+23,q-142),(x+27,q-127)],(96,120,140),3);o.l([(x+13,q-152),(x+13,q-164)],2.2);o.arco(x+7,q-116,12,24,PT,1.2);jan(o,x+7,q-70,12,20,S2)
  o.e(C,q-84,9,9,S2,1.8);o.e(C,q-84,5.4,5.4,AC,1.2,1);jan(o,C-30,q-66,14,24,S2);jan(o,C+16,q-66,14,24,S2);o.arco(C-13,q-46,26,46,S2,1.8);o.arco(C-8.4,q-40,16.8,40,VD,1.4)
  o.p([(10,b),(10,b-38),(54,b-54),(W-54,b-54),(W-10,b-38),(W-10,b)],(206,186,150),4.6);o.r(8,b-40,W-16,5,PE,1.4)
  for i in range(6):o.r(C-34+i*3,b-8-i*8,68-i*6,8,BG,1.3,1.3)
  for x,y in((22,b-42),(58,b-52),(94,b-54),(W-94,b-54),(W-58,b-52),(W-22,b-42)):
    o.r(x-7,y-6,14,8,PE,1.4,1.4);o.p([(x-6,y-6),(x-5,y-22),(x+5,y-22),(x+6,y-6)],(156,158,146),2.4,1.8);o.e(x,y-27,4.4,5,(156,158,146),1.6,1.6);o.p([(x-6,y-29),(x,y-37),(x+6,y-29)],(136,138,128),1.2,1.4)
def liberdade(o):
  o.chao();b=o.H-15;W=o.W;C=W/2;c=(232,190,160)
  o.r(14,b-112,W-28,112,c,4.6);o.r(10,b-118,W-20,8,CR,1.6);o.r(14,b-58,W-28,6,CR,1.4)
  X=[32,60,88,W-88,W-60,W-32];fila(o,X,b-104,17,38,CR);fila(o,X,b-48,17,36,CR)
  o.p([(16,b-116),(28,b-142),(W-28,b-142),(W-16,b-116)],FE,3)
  o.r(C-56,b-128,112,128,BRA,3.6);o.r(C-60,b-134,120,8,CR,1.6)
  for i in range(4):col(o,C-45+i*30,b-126,64,9)
  for i in range(3):o.arco(C-40+i*30,b-116,20,48,CR,1.4,1.4);o.arco(C-36.6+i*30,b-111,13.2,43,VI,1.2,1)
  bal(o,C-56,b-68,112,10,CR)
  for i in range(3):o.arco(C-44+i*32,b-52,24,52,CR,1.6);o.arco(C-39+i*32,b-46,14,46,MD if i==1 else PT,1.2,1)
  o.p([(C-52,b-134),(C-40,b-162),(C-20,b-178),(C+20,b-178),(C+40,b-162),(C+52,b-134)],FE,4.4);o.r(C-10,b-194,20,18,CR,2);o.e(C,b-194,11,11,FE,2.4,2,180,360);o.l([(C,b-204),(C,b-222)],2.2);o.e(C,b-156,8,8,CR,1.6);o.e(C,b-156,4.6,4.6,VI,1,1)
def paco(o):
  o.chao();b=o.H-15;W=o.W;C=W/2
  o.r(12,b-92,W-24,92,BRA,4.4);o.r(9,b-97,W-18,7,PE,1.6);o.p([(4,b-94),(20,b-118),(W-20,b-118),(W-4,b-94)],TE,4)
  o.r(C-68,b-136,136,136,BRA,4);o.r(C-72,b-141,144,7,PE,1.6);o.p([(C-78,b-138),(C-60,b-164),(C+60,b-164),(C+78,b-138)],TE,4)
  for x in(14,C-68,C+61,W-21):o.r(x,b-92 if x in(14,W-21) else b-136,7,92 if x in(14,W-21) else 136,PE,1.6,1.4)
  fila(o,[C-46,C-16,C+16,C+46],b-128,16,30,PE);X=[36,68,100,C-46,C-16,C+16,C+46,W-100,W-68,W-36];fila(o,X,b-82,16,32,PE)
  for x in X:bal(o,x-11,b-54,22,7,(70,70,70),3)
  for x in X:
    if abs(x-C)>20:o.arco(x-9,b-38,18,38,PE,1.4,1.4);o.arco(x-5.6,b-34,11.2,34,VD,1.2,.8)
  o.arco(C-17,b-44,34,44,PE,2);o.arco(C-11,b-38,22,38,PT,1.4)
def valentim(o):
  o.chao();b=o.H-15;W=o.W;C=W/2;P=(190,176,152);Q=(214,200,174)
  for i,(w,h) in enumerate(((150,10),(126,10),(104,10))):o.r(C-w/2,b-10*(i+1),w,10,Q,2.4,1.8)
  q=b-30;o.p([(C-44,q),(C-40,q-86),(C+40,q-86),(C+44,q)],P,5);o.r(C-48,q-94,96,9,Q,2)
  for x in(-34,34):o.r(C+x-5,q-84,10,82,Q,2,1.6)
  o.arco(C-16,q-64,32,64,Q,2);o.arco(C-11,q-57,22,57,(120,112,100),1.6);o.e(C,q-22,13,7,Q,2);o.e(C,q-24,9,3.4,AG,1.2,1)
  bal(o,C-46,q-108,92,11,Q)
  for x in(C-44,C+44):urna(o,x,q-108,Q)
  o.p([(C-24,q-108),(C,q-186),(C+24,q-108)],P,5);o.r(C-28,q-112,56,7,Q,1.6);o.e(C,q-190,7,7,AM,2);o.l([(C,q-196),(C,q-208)],2)
  for s in(-1,1):o.p([(C+s*52,b-30),(C+s*50,b-46),(C+s*74,b-46),(C+s*70,b-30)],Q,2.4);o.e(C+s*62,b-46,13,3.4,AG,1.2,1.3)
def pinacoteca(o):
  o.chao();b=o.H-15;W=o.W;C=W/2;T=(190,96,66)
  o.r(12,b-116,W-24,116,T,4.6)
  for y in range(int(b-110),int(b),8):o.l([(14,y),(W-14,y)],.9,OUT+(48,))
  o.r(9,b-122,W-18,8,SB,1.6);o.r(12,b-58,W-24,6,SB,1.4);o.r(12,b-10,W-24,10,PE,1.6)
  X=[32,62,92,W-92,W-62,W-32];fila(o,X,b-108,18,42,SB);fila(o,X,b-48,18,36,SB)
  o.r(C-62,b-134,124,134,T,4);o.r(C-66,b-140,132,8,SB,1.8)
  for i in range(6):col(o,C-52+i*20.8,b-128,70,9,(222,180,132))
  for i in range(5):o.arco(C-46+i*20.8-0,b-116,9,50,VI,1.2,1)
  o.r(C-64,b-58,128,7,SB,1.6)
  for i in range(3):o.arco(C-46+i*34,b-48,24,48,SB,1.6);o.arco(C-41+i*34,b-42,14,42,PT,1.2,1)
  front(o,C,b-140,132,28,SB,T);o.r(C-24,b-14,48,14,PE,1.6)
  for x in(16,W-16):o.r(x-6,b-134,12,14,SB,1.6)
def pacolib(o):
  o.chao();b=o.H-15;W=o.W;C=W/2;c=(236,206,158)
  o.r(16,b-112,W-32,112,c,4.6);o.r(12,b-118,W-24,8,CR,1.6);o.r(16,b-56,W-32,6,CR,1.4)
  X=[34,60,W-60,W-34];fila(o,X,b-104,17,38,CR);fila(o,X,b-46,17,46,CR,MD)
  for i in range(7):o.p([(20+i*(W-52)/6,b-118),(26+i*(W-52)/6,b-132),(32+i*(W-52)/6,b-118)],CR,1.6,1.6)
  o.r(C-32,b-196,64,196,BRA,4.6)
  for y in(b-58,b-116,b-154,b-194):o.r(C-36,y,72,7,CR,1.6)
  o.arco(C-16,b-50,32,50,CR,1.8);o.arco(C-10.6,b-44,21.2,44,MD,1.4);fila(o,[C-14,C+14],b-108,17,38,CR)
  o.e(C,b-174,16,16,CR,2);o.e(C,b-174,12,12,(252,246,228),1.4,1.4);o.l([(C,b-174),(C,b-183)],2);o.l([(C,b-174),(C+6,b-171)],2);fila(o,[C-14,C+14],b-146,13,26,CR)
  o.p([(C-34,b-194),(C-28,b-214),(C-14,b-232),(C+14,b-232),(C+28,b-214),(C+34,b-194)],COB,4);o.r(C-7,b-246,14,16,CR,1.8);o.e(C,b-246,8,10,COB,2,2,180,360);o.l([(C,b-256),(C,b-272)],2.2)
def quintana(o):
  o.chao();b=o.H-15;W=o.W;C=W/2;R=(222,140,132);w=W/2-34
  for s in(0,1):
    x=10 if not s else W-10-w;o.r(x,b-196,w,196,R,4.6);cx=x+w/2
    for y in(b-44,b-84,b-124,b-164,b-198):o.r(x-3,y,w+6,5.4,CR,1.4,1.4)
    for k in range(4):
      for q in(.2,.5,.8):jan(o,x+w*q-7,b-192+k*40+3,14,26,CR,VI,1 if k==0 else 0)
    for q in(.24,.76):o.arco(x+w*q-11,b-37,22,37,CR,1.4,1.5);o.arco(x+w*q-7,b-32,14,32,PT,1.2,1)
    o.r(cx-19,b-222,38,24,CR,2.6);o.p([(cx-21,b-221),(cx-19,b-238),(cx-9,b-252),(cx+9,b-252),(cx+19,b-238),(cx+21,b-221)],(188,96,84),3.6);o.l([(cx,b-252),(cx,b-266)],2.2);fila(o,[cx-9,cx+9],b-219,9,18,SB)
  X0=10+w;L=W-20-2*w
  for k in range(4):y=b-162+k*38;o.r(X0-3,y+10,L+6,8,CR,1.8,1.6);bal(o,X0,y,L,9,CR);o.p([(X0-2,y+18),(X0+L/2,y+25),(X0+L+2,y+18)],R,1.2,1.3)
def gasometro(o):
  o.r(3,o.H-15,o.W-6,13,AG);b=o.H-15;W=o.W;c=(236,196,138)
  o.r(8,b-9,W-16,10,PE,2);q=b-8
  o.p([(W-78,q),(W-71,q-262),(W-47,q-262),(W-40,q)],TJ,5)
  for k in range(7):o.r(W-77+k*1,q-34-k*36,36-k*2,5,(222,130,88),1.2,1.3)
  o.r(W-75,q-268,32,8,CR,1.8)
  o.r(16,q-128,W-108,128,c,5);o.r(12,q-134,W-100,8,CR,1.8)
  for i in range(6):o.r(18+i*(W-124)/5,q-146,12,14,c,1.8,1.6)
  for i in range(6):
    x=28+i*(W-142)/5;o.arco(x-10,q-120,21,72,CR,1.6);o.arco(x-6.6,q-115,14.2,67,AC,1.4,1)
    for k in range(3):o.l([(x-6,q-100+k*17),(x+7,q-100+k*17)],1.2,CR+(255,))
  for i in range(5):x=40+i*(W-156)/4;jan(o,x-9,q-34,18,20,CR,VI,0)
  o.r(16,q-44,W-108,5,CR,1.4)
def viaduto13(o):
  o.chao();b=o.H-15;W=o.W
  for x in(70,124,180,236,W-72):o.p([(x-6,b-192),(x+6,b-192),(x+14.6,b),(x-14.6,b)],(206,198,180),3.4);o.r(x-9,b-192,18,6,(222,214,196),1.4,1.6);[o.l([(x-6-k*.045,b-190+k),(x+6+k*.045,b-190+k)],.9,OUT+(80,)) for k in range(24,180,24)]  # pilares inteiros, do tabuleiro ao vale; o morro passa na frente
  o.p([(3,b),(3,b-196),(26,b-190),(58,b-110),(92,b-34),(120,b)],(96,130,84),6);o.p([(W-3,b),(W-3,b-196),(W-24,b-188),(W-52,b-104),(W-88,b-30),(W-112,b)],(96,130,84),6)
  o.r(3,b-206,W-6,16,(222,214,196),3);o.r(3,b-210,W-6,5,FE,1.4)
  for i,c in enumerate((TJ,OC,(92,124,150),VZ)):
    x=88+i*44;o.r(x,b-238,40,24,c,2.6);o.e(x+9,b-212,4,4,PT,1.2,1.2);o.e(x+31,b-212,4,4,PT,1.2,1.2)
  o.r(264,b-240,34,26,VM,3);o.p([(264,b-240),(270,b-252),(286,b-252),(290,b-240)],VM,2);jan(o,270,b-236,18,12,CR,AC,0);o.e(272,b-212,4,4,PT,1.2,1.2);o.e(291,b-212,4,4,PT,1.2,1.2)
  o.r(110,b-5,W-220,5,AG,1.6)
def hercilio(o):
  o.r(3,o.H-15,o.W-6,13,AG);b=o.H-15;W=o.W;A=(190,196,200);T=[92,W-92];y=b-66
  for x in T:
    for s in(-1,1):o.p([(x+s*13-3.6,b),(x+s*8-3,b-216),(x+s*8+3,b-216),(x+s*13+3.6,b)],A,2.6)
    for k in range(6):q=b-20-k*34;d=12.4-k*.9;o.l([(x-d,q),(x+d,q-34)],2.4,A+(255,));o.l([(x+d,q),(x-d,q-34)],2.4,A+(255,));o.r(x-d-2,q-1.6,2*d+4,3.4,A,1,1.2)
    o.r(x-14,b-222,28,8,A,2);o.r(x-19,b-13,38,14,PE,2.4)
  P=lambda t:(T[0]+t*(T[1]-T[0]),b-216+4*t*(1-t)*108)
  o.l([(3,y-12),(T[0],b-216)],4.4,(120,126,132,255));o.l([(T[1],b-216),(W-3,y-12)],4.4,(120,126,132,255));o.l([P(i/30) for i in range(31)],5,(120,126,132,255))
  for i in range(1,18):
    a,c=P(i/18)
    if c<y-14:o.l([(a,c),(a,y-12)],1.4,(120,126,132,255))
  o.r(3,y-14,W-6,4.4,A,1.4,1.4);o.r(3,y+3,W-6,5.4,A,1.4,1.4)
  n=30
  for i in range(n):x=5+i*(W-10)/n;d=(W-10)/n;o.l([(x,y+3) if i%2 else (x,y-11),(x+d,y-11) if i%2 else (x+d,y+3)],1.8,A+(255,))
  for x in(26,W-26):o.r(x-6,y+6,12,60,PE,2)
def itaipu(o):
  o.r(3,o.H-15,o.W-6,13,AG);b=o.H-15;W=o.W;c=(206,204,192)
  o.r(3,b-150,W-6,20,(96,150,190),2);o.p([(3,b),(3,b-138),(W-108,b-138),(W-108,b)],c,6);o.r(3,b-146,W-104,10,(224,220,206),2)
  n=8
  for i in range(n):
    x=14+i*(W-132)/n;w=(W-132)/n-9;o.p([(x,b-126),(x+w,b-126),(x+w+2,b-34),(x-2,b-34)],(178,176,166),3);o.p([(x+w*.3,b-122),(x+w*.7,b-122),(x+w*.76,b-40),(x+w*.24,b-40)],(236,232,216),2.4,1.6)
  o.r(8,b-36,W-120,36,(226,214,186),3.4)
  for i in range(n):o.r(18+i*(W-132)/n,b-27,17,14,AC,1.3,1.3)
  X=W-106;o.p([(X,b-128),(W-3,b-128),(W-3,b),(X-10,b)],(176,206,220),4)
  for i in range(9):x=X+6+i*11.4;o.l([(x,b-120),(x-6+i*.6,b-6)],3.4,(244,250,252,235) if i%2 else (150,192,214,235))
  for i in range(4):o.r(X+i*33-1,b-156,6,32,c,1.8,1.6)
  o.r(X-4,b-160,110,7,(224,220,206),1.8)
  for i in range(6):o.e(X+6+i*18,b-4,12,8,(244,250,252),3,1.6)
  for x in(40,120,200):o.r(x,b-172,5,28,(206,120,70),1.4,1.4);o.r(x-5,b-176,32,5,(206,120,70),1.4,1.4)
def teatro(o,c=RO,m=CR,n=5,topo='front',cor2=None,alt=110,torr=0):
  o.chao();b=o.H-15;W=o.W;C=W/2;h=alt;o.r(16,b-h,W-32,h,c,4.6);o.r(12,b-h-6,W-24,8,m,1.6);o.r(16,b-h/2-2,W-32,6,m,1.4)
  X=[C+(i-(n-1)/2)*(W-60)/n for i in range(n)]
  for i,x in enumerate(X):
    o.arco(x-9.5,b-h+10,19,h/2-16,m,1.5,1.5);o.arco(x-6,b-h+15,12,h/2-21,VI,1.2,1);bal(o,x-12,b-h/2-11,24,8,m,3);o.arco(x-10.5,b-h/2+10,21,h/2-10,m,1.5,1.5);o.arco(x-6.8,b-h/2+15,13.6,h/2-15,cor2 or MD,1.2,1)
  for i in range(n+1):x=C+(i-n/2)*(W-60)/n;o.r(x-3,b-h+3,6,h/2-7,m,1.6,1.3);o.r(x-3,b-h/2+5,6,h/2-5,m,1.6,1.3)
  y=b-h-6
  if topo=='front':o.r(C-W*.27,y-14,W*.54,15,m,2);front(o,C,y-13,W*.58,30,m,c);urna(o,C,y-42,m)
  if topo=='curvo':
    bal(o,18,y-12,W-36,10,m);o.p([(C-44,y),(C-42,y-22),(C-26,y-28),(C-20,y-42),(C,y-52),(C+20,y-42),(C+26,y-28),(C+42,y-22),(C+44,y)],m,3.4);o.e(C,y-26,10,10,c,2);o.e(C,y-26,6,6,AM,1.4,1)
  if topo=='grade':
    for i in range(3):s=(i-1)*W*.29;o.p([(C+s-22,y),(C+s-20,y-14),(C+s,y-26),(C+s+20,y-14),(C+s+22,y)],m,2.6);o.e(C+s,y-10,5,5,AM,1.4,1.2)
  if topo=='icos':front(o,C,y,W*.72,40,m,c);o.e(C,y-15,7,7,m,1.6);o.e(C,y-15,4,4,VI,1,1)
  for x in(18,W-18):urna(o,x,y-(10 if topo=='curvo' else 0),m)
B=[('50-palacio-rio-branco','Palácio Rio Branco',330,226,riobranco,'Neoclássica','Acre','1930',1930),
('25-sao-jose-de-macapa','Igreja de São José, Macapá',216,232,f_igreja(cor=(244,234,212),det=(118,150,176),porta=(96,120,146),torres=1,topo='piram',fr=1.1),'Colonial','Amapá','1761',1761),
('50-mercado-adolpho-lisboa','Mercado Adolpho Lisboa, Manaus',346,214,adolpho,'Arquitetura do ferro','Amazonas','1883',1883),
('90-teatro-da-paz','Theatro da Paz, Belém',360,216,dapaz,'Neoclássica','Pará','1878',1878),
('50-madeira-mamore','Estação Madeira-Mamoré, Porto Velho',356,176,mamore,'Ferroviária','Rondônia','1907 a 1912',1907),
('25-matriz-de-boa-vista','Matriz do Carmo, Boa Vista',222,250,f_igreja(cor=(246,214,130),det=CR,porta=(150,88,52),torres=1,topo='bulbo',teto=(176,92,64),fr=1.1),'Colonial eclética','Roraima','séc. XIX e XX',1892),
('50-teatro-deodoro','Teatro Deodoro, Maceió',300,206,lambda o:teatro(o,(232,170,138),CR,5,'curvo'),'Eclética','Alagoas','1910',1910.2),
('50-elevador-lacerda','Elevador Lacerda, Salvador',300,352,lacerda,'Obra de mobilidade, Art Déco','Bahia','1873, reforma de 1930',1873),
('50-sao-francisco-de-salvador','São Francisco, Salvador',262,290,f_igreja(cor=(226,196,146),det=(186,140,86),porta=(104,66,44),torres=2,topo='bulbo',teto=(236,222,190)),'Barroco','Bahia','1708 a 1723',1708),
('25-teatro-de-ico','Teatro da Ribeira dos Icós',268,186,lambda o:teatro(o,(244,226,182),(224,170,96),5,'icos',VD,98),'Neoclássica','Ceará','1860',1860),
('25-ruinas-de-alcantara','Ruínas e pelourinho de Alcântara',290,206,alcantara,'Colonial','Maranhão','séc. XVII a XIX',1690),
('50-alto-da-se-de-olinda','Alto da Sé, Olinda',300,262,olinda,'Colonial','Pernambuco','séc. XVI a XVIII',1537),
('50-theatro-4-de-setembro','Theatro 4 de Setembro, Teresina',290,196,lambda o:teatro(o,(240,216,160),(214,140,92),5,'grade',(120,76,48),106),'Eclética','Piauí','1894',1894),
('50-teatro-alberto-maranhao','Teatro Alberto Maranhão, Natal',310,206,lambda o:teatro(o,(158,190,170),CR,6,'grade',(120,82,60),114),'Eclética','Rio Grande do Norte','1904',1904),
('50-torre-do-relogio-de-goiania','Torre do Relógio, Goiânia',190,300,torregoiania,'Art Déco','Goiás','1942',1942),
('25-rosario-de-cuiaba','Rosário e São Benedito, Cuiabá',222,236,f_igreja(cor=(248,240,220),det=(206,160,92),porta=(92,120,150),torres=1,topo='chato',fr=1.15),'Colonial','Mato Grosso','séc. XVIII',1730),
('50-estacao-noroeste','Estação da Noroeste, Campo Grande',330,190,nob,'Ferroviária','Mato Grosso do Sul','1914',1914),
('90-palacio-anchieta','Palácio Anchieta, Vitória',340,226,anchieta,'Colonial, com reformas','Espírito Santo','desde o séc. XVI',1551),
('90-congonhas','Bom Jesus de Matosinhos, Congonhas',300,246,congonhas,'Barroco e rococó','Minas Gerais','séc. XVIII e XIX',1757),
('90-palacio-da-liberdade','Palácio da Liberdade, Belo Horizonte',340,250,liberdade,'Eclética','Minas Gerais','1897',1897),
('90-paco-imperial','Paço Imperial, Rio de Janeiro',350,192,paco,'Colonial','Rio de Janeiro','séc. XVIII',1743),
('25-chafariz-do-mestre-valentim','Chafariz do Mestre Valentim',200,266,valentim,'Colonial, obra de água','Rio de Janeiro','1789',1789),
('90-pinacoteca-de-sao-paulo','Pinacoteca de São Paulo',350,196,pinacoteca,'Eclética','São Paulo','1900',1900),
('50-paco-da-liberdade','Paço da Liberdade, Curitiba',240,300,pacolib,'Eclética com Art Nouveau','Paraná','1916',1916),
('50-casa-mario-quintana','Casa de Cultura Mario Quintana',300,290,quintana,'Eclética, concreto pioneiro','Rio Grande do Sul','1916 a 1933',1917),
('50-usina-do-gasometro','Usina do Gasômetro, Porto Alegre',300,300,gasometro,'Industrial','Rio Grande do Sul','início do séc. XX',1928),
('90-viaduto-13','Viaduto 13, Ferrovia do Trigo',350,276,viaduto13,'Engenharia ferroviária','Rio Grande do Sul','1978',1978),
('90-ponte-hercilio-luz','Ponte Hercílio Luz, Florianópolis',384,252,hercilio,'Ponte pênsil metálica','Santa Catarina','1926',1926),
('50-teatro-alvaro-de-carvalho','Teatro Álvaro de Carvalho',280,190,lambda o:teatro(o,(236,186,166),CR,5,'front',(110,72,52),104),'Neoclássica','Santa Catarina','1894',1894.2),
('90-usina-de-itaipu','Usina de Itaipu, Foz do Iguaçu',384,200,itaipu,'Engenharia hidrelétrica','Paraná','1984',1984)]
if __name__=='__main__':
  for n,_,W,H,f,*_r in B:
    if len(sys.argv)<2 or any(x in n for x in sys.argv[1:]):grava(n,W,H,f)
