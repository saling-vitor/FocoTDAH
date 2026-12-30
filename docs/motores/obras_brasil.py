"""Obras históricas dos estados brasileiros, no mesmo traço."""
from motor_obras import *
from obras_mundo import *
BR=(244,232,206);AM=(232,184,92);RS=(214,124,112);PT2=(150,112,78)
def cruz(o,x,y,h=18):o.l([(x,y),(x,y+h)],2.6,(122,84,44,255));o.l([(x-h*.32,y+h*.32),(x+h*.32,y+h*.32)],2.6,(122,84,44,255))
def jan(o,x,y,w,h,m=BC,v=VI,arco=1):
  if arco:o.arco(x,y,w,h,m,1,1.5);o.arco(x+2.6,y+3,w-5.2,h-4,v,1,0)
  else:o.r(x,y,w,h,m,1,1.5);o.r(x+2.6,y+2.6,w-5.2,h-4,v,1,0)
def igreja(o,cor=BR,det=SB,porta=MD,torres=2,topo='piram',fr=1.0,teto=TE,cunhal=1):
  o.chao();b=o.H-15;C=o.W/2;w=o.W*.27*fr;tw=o.W*.17;ty=o.H*.4;xs=[C-w-tw+4,C+w-4][:torres] if torres else []
  for x in xs:
    o.r(x,ty,tw,b-ty,cor,4.4);o.r(x-3,ty-3,tw+6,7,det,1.6,1.6);o.r(x-3,ty+54,tw+6,6,det,1.4,1.6);o.arco(x+tw*.28,ty+13,tw*.44,36,PT,1.4,1.6);jan(o,x+tw*.3,ty+76,tw*.4,30,det)
    if topo=='piram':o.p([(x,ty-2),(x+tw/2,ty-o.H*.2),(x+tw,ty-2)],teto,3)
    elif topo=='bulbo':o.p([(x+1,ty-2),(x+4,ty-20),(x+tw*.3,ty-34),(x+tw*.7,ty-34),(x+tw-4,ty-20),(x+tw-1,ty-2)],teto,4);o.p([(x+tw*.4,ty-33),(x+tw/2,ty-52),(x+tw*.6,ty-33)],det,1.6)
    elif topo=='chato':
      o.p([(x+7,ty-2),(x+tw/2,ty-20),(x+tw-7,ty-2)],teto,2,1.7)
      for k in(0,tw-8):o.p([(x+k,ty-2),(x+k+4,ty-16),(x+k+8,ty-2)],det,1.4,1.6)
    cruz(o,x+tw/2,ty-(o.H*.2 if topo=='piram' else 52 if topo=='bulbo' else 18)-14,16)
  o.p([(C-w,b),(C-w,o.H*.5),(C-w*.86,o.H*.45),(C-w*.55,o.H*.42),(C-w*.36,o.H*.33),(C,o.H*.28),(C+w*.36,o.H*.33),(C+w*.55,o.H*.42),(C+w*.86,o.H*.45),(C+w,o.H*.5),(C+w,b)],cor,5);cruz(o,C,o.H*.28-20)
  if cunhal:
    for s_ in(-1,1):o.r(C+s_*(w-4)-4,o.H*.5,8,b-o.H*.5,det,1.4,1.6)
  o.r(C-w,o.H*.56,2*w,6,det,1.4,1.6);o.e(C,o.H*.44,9,9,det,1.8,1.8);o.e(C,o.H*.44,5.5,5.5,AC,1.2,1)
  for k in(-.62,0,.62):jan(o,C+k*w-9,o.H*.6,18,31,det,VI,1)
  o.arco(C-18,b-60,36,60,det,2);o.arco(C-12,b-53,24,53,porta,2);o.l([(C,b-48),(C,b)],1.3)
def f_igreja(**k):return lambda o:igreja(o,**k)
def palafita(o):
  o.r(3,o.H-15,o.W-6,13,(96,140,128));b=o.H-15;C=o.W/2
  for x in(36,74,112,150,188,o.W-36-8):o.r(x,b-46,8,46,PT2,1.6,1.8)
  o.r(20,b-56,o.W-40,12,MD,2);o.r(38,b-126,o.W-76,70,(206,152,96),4)
  for y in range(int(b-116),int(b-60),11):o.l([(40,y),(o.W-40,y)],1,OUT+(110,))
  o.p([(16,b-120),(62,b-172),(o.W-62,b-172),(o.W-16,b-120)],(188,160,104),4.4)
  for i in range(9):o.l([(24+i*(o.W-48)/8,b-122),(66+i*(o.W-132)/8,b-170)],1.1,OUT+(110,))
  o.r(C-13,b-106,26,50,VD,2);jan(o,56,b-104,28,26,BC,VI,0);jan(o,o.W-84,b-104,28,26,BC,VI,0)
  for i in range(6):o.r(C-24,b-44+i*8,48,3.6,MD,1,1.2)
  for i in range(12):
    x=24+i*(o.W-54)/11
    if abs(x-C)>26:o.r(x,b-74,4,20,MD,1,1.2)
  for s_ in(-1,1):o.r(C+s_*70-46,b-77,92,4,MD,1,1.2)
def macapa(o):
  o.chao();b=o.H-15;P=(196,156,116);W=o.W
  o.r(60,b-58,W-120,58,P,4)
  for i in range(12):o.r(66+i*(W-144)/11,b-70,12,13,P,1.6,1.6)
  for x,s_ in((6,1),(W-6,-1)):o.p([(x,b),(x+s_*12,b-74),(x+s_*62,b-74),(x+s_*78,b)],P,5);o.p([(x+s_*8,b-72),(x+s_*66,b-72),(x+s_*66,b-80),(x+s_*8,b-80)],SB,1.6,1.8)
  C=W/2;o.p([(C-44,b),(C-44,b-84),(C,b-110),(C+44,b-84),(C+44,b)],BR,4);o.arco(C-17,b-60,34,60,SB,2);o.arco(C-11,b-53,22,53,PT,1.6);o.e(C,b-84,7,7,SB,1.6,1.6)
  for x in(34,W-34):o.r(x-9,b-108,18,29,BR,2.4);o.e(x,b-107,12,14,P,2.4,2,180,360);o.r(x-3,b-101,6,12,PT,1,1)
  for x in(C-86,C+66):o.r(x,b-100,20,28,TE,2)
def jalencar(o):
  o.chao();b=o.H-15;W=o.W;C=W/2;F=(92,150,112);F2=(212,96,84)
  o.r(24,86,W-48,b-86,(226,210,178),4);o.r(18,80,W-36,9,F2,1.8)
  o.p([(C-70,82),(C-58,54),(C-24,44),(C,26),(C+24,44),(C+58,54),(C+70,82)],F,3.4);o.e(C,60,12,12,AM,2);o.l([(C,10),(C,28)],2.2)
  for x in(30,W-46):o.r(x,58,16,24,F,2);o.e(x+8,56,7,8,AM,1.6,1.8)
  for y,h in((94,58),(162,b-168)):
    n=8
    for i in range(n):
      x=32+i*(W-64-24)/(n-1);o.arco(x,y,24,h,(248,238,214),1.2,1.6);o.arco(x+4,y+4,16,h-6,(78,120,150) if i%2 else (190,96,84),1.2,1);o.l([(x+12,y+6),(x+12,y+h-3)],1.3,F+(255,))
    for i in range(n+1):o.r(26+i*(W-64-24)/(n-1),y-4,5,h+6,F,1.4,1.4)
  o.r(20,150,W-40,8,F,1.6)
  for i in range(22):o.l([(26+i*(W-52)/21,138),(26+i*(W-52)/21,151)],1.4,F+(255,))
  o.r(20,136,W-40,3.6,F2,1,1.2)
def penha(o):
  o.chao();b=o.H-15;C=o.W/2
  o.p([(12,b),(34,b-54),(58,b-78),(76,b-116),(98,b-138),(o.W-92,b-138),(o.W-70,b-108),(o.W-46,b-86),(o.W-26,b-44),(o.W-10,b)],(118,132,92),6)
  for p in([(48,b-20),(70,b-48),(66,b-72)],[(150,b-24),(168,b-62),(160,b-90)],[(214,b-18),(200,b-46),(208,b-72)]):o.l(p,1.4,OUT+(110,))
  y=b-134;o.r(82,y-54,o.W-164,54,BR,4);o.p([(76,y-52),(90,y-70),(o.W-90,y-70),(o.W-76,y-52)],TE,3)
  for i in range(6):jan(o,90+i*(o.W-196)/5,y-44,15,24,SB,VI,0)
  o.r(C-19,y-100,38,100,BR,4);o.p([(C-23,y-98),(C,y-126),(C+23,y-98)],TE,3);o.arco(C-7,y-86,14,24,PT,1.4);o.arco(C-9,y-34,18,34,MD,1.6);cruz(o,C,y-144)
  for i in range(5):o.p([(C-14-i*9,b-i*27),(C+16-i*9,b-i*27),(C+8-i*9,b-14-i*27),(C-20-i*9,b-14-i*27)],BG,1.4,1.4)
def casario(o,X,tel=TE):
  o.chao();b=o.H-15
  for x,w,h,c,m,an in X:
    y=b-h;o.r(x,y,w,h,c,3.6);o.p([(x-5,y+2),(x+9,y-22),(x+w-9,y-22),(x+w+5,y+2)],tel,3);n=max(2,int(w//24));p=(w-6)/n
    for a in range(an):
      yy=y+12+a*((h-46)/max(1,an-1) if an>1 else 0) if an>1 else y+12
      ult=a==an-1
      for i in range(n):
        xx=x+4+i*p
        ph=40 if an>1 else 60
        if ult:jan(o,xx,b-ph,p-3,ph,m,(VD,MD,AZ)[i%3],1)
        else:jan(o,xx,yy,p-3,30,m,VI,1);o.r(xx-1,yy+27,p-1,4,PT,1,1)
def saoluis(o):
  casario(o,[(10,96,176,(150,186,214),BC,3),(112,78,150,AM,BC,3),(196,84,184,(196,214,196),BC,3)]);b=o.H-15
  for x0,w,h in((10,96,176),(196,84,184)):
    q=Image.new('RGBA',o.im.size);d=ImageDraw.Draw(q)
    for yy in range(int(b-h+4),int(b-4),9):
      for xx in range(int(x0+4),int(x0+w-4),9):d.polygon([((xx+4)*S,yy*S),((xx+8)*S,(yy+4)*S),((xx+4)*S,(yy+8)*S),(xx*S,(yy+4)*S)],outline=(40,80,140,95),width=S//2)
    o.im.alpha_composite(q)
def goias(o):casario(o,[(8,84,92,BR,(66,128,96),1),(96,96,104,BR,AZ,1),(196,84,90,BR,(176,72,62),1)])
def corumba(o):casario(o,[(8,74,150,AM,BC,2),(86,96,176,RS,BC,3),(186,70,146,(150,190,170),BC,2),(260,64,162,BR,SB,3)],SB)
def natividade(o):casario(o,[(8,92,88,(222,190,142),MD,1),(104,84,98,(206,164,116),BC,1),(192,72,84,(232,206,162),MD,1)])
def veropeso(o):
  o.r(3,o.H-15,o.W-6,13,(120,160,170));b=o.H-15;W=o.W;C=W/2;F=(74,116,158);TI=(92,126,150)
  o.r(34,b-88,W-68,88,(140,172,196),4)
  for i in range(9):
    x=44+i*(W-88-22)/8;o.arco(x,b-62,22,62,BC,1.2,1.5);o.arco(x+3,b-58,16,58,VI if i!=4 else PT,1.2,0)
  o.r(28,b-94,W-56,8,F,1.6);o.p([(30,b-92),(54,b-122),(W-54,b-122),(W-30,b-92)],TI,3.4);o.r(70,b-140,W-140,19,(170,196,212),2);o.p([(62,b-138),(82,b-158),(W-82,b-158),(W-62,b-138)],TI,3)
  for i in range(10):o.r(76+i*(W-166)/9,b-136,9,12,VI,1,1.1)
  for x in(8,W-8-44):
    o.r(x,b-136,44,136,(140,172,196),4);o.r(x-3,b-140,50,8,F,1.6);o.arco(x+11,b-56,22,56,PT,1.6);jan(o,x+12,b-120,20,36,BC,VI,1);o.p([(x-4,b-138),(x+4,b-172),(x+14,b-196),(x+22,b-226),(x+30,b-196),(x+40,b-172),(x+48,b-138)],TI,4);o.l([(x+22,b-242),(x+22,b-222)],2.2)
def araucaria(o):
  o.chao();b=o.H-15;C=o.W/2-14
  X=o.W-40;o.p([(X-6,b),(X-3.4,40),(X+3.4,40),(X+6,b)],MD,2,2)                 # araucária: galhos em candelabro, com os tufos nas pontas
  for y,w in((86,17),(68,23),(50,29)):
    for s_ in(-1,1):o.l([(X,y),(X+s_*w*.6,y-2),(X+s_*w,y-11)],5,OUT+(255,));o.l([(X,y),(X+s_*w*.6,y-2),(X+s_*w,y-11)],2.6,MD+(255,));o.e(X+s_*w,y-14,8.5,6.4,(58,104,72),2.4,1.8);o.e(X+s_*w*.55,y-7,7,5.2,(74,126,86),2.2,1.6)
    o.e(X,y-8,8,6,(58,104,72),2.2,1.7)
  o.e(X,34,11,7.4,(74,126,86),2.6,1.8)
  o.r(28,b-18,2*C-56,18,(166,150,132),2);o.r(32,b-102,2*C-64,84,(216,168,104),4)
  for i in range(17):o.l([(38+i*(2*C-76)/16,b-100),(38+i*(2*C-76)/16,b-20)],1.1,OUT+(120,))
  o.p([(C-90,b-96),(C,b-174),(C+90,b-96)],(150,70,56),4);o.p([(C-58,b-100),(C,b-150),(C+58,b-100)],(226,184,122),2.4,1.8);jan(o,C-11,b-134,22,28,BR,VI,0)
  for i in range(13):o.p([(C-90+i*13.8,b-98),(C-83+i*13.8,b-86),(C-76.2+i*13.8,b-98)],BR,1,1.3)
  jan(o,C-60,b-78,28,34,BR,VI,0);jan(o,C+32,b-78,28,34,BR,VI,0);o.r(C-13,b-76,26,58,VD,2);o.r(C-20,b-12,40,12,(166,150,132),1.6)
def malakoff(o):
  o.chao();b=o.H-15;C=o.W/2;P=(226,196,150)
  o.r(24,b-92,o.W-48,92,P,4);o.r(19,b-98,o.W-38,9,BC,1.6)
  for i in range(7):
    if i!=3:jan(o,32+i*(o.W-64-20)/6,b-78,20,28,BC);jan(o,32+i*(o.W-64-20)/6,b-38,20,38,BC,MD)
  o.r(C-34,b-196,68,196,P,4.6)
  for y in(b-100,b-150):o.r(C-38,y,76,7,BC,1.6)
  o.arco(C-17,b-62,34,62,BC,2);o.arco(C-11,b-55,22,55,PT,1.6);jan(o,C-12,b-140,24,34,BC);o.e(C,b-172,16,16,BC,2);o.e(C,b-172,12,12,(250,244,226),1.4,1.4);o.l([(C,b-172),(C,b-181)],2);o.l([(C,b-172),(C+7,b-169)],2)
  o.r(C-39,b-204,78,10,BC,1.8)
  for i in range(5):o.r(C-38+i*16.4,b-216,10,13,P,1.4,1.6)
  o.r(C-15,b-236,30,34,BC,2.4);o.e(C,b-236,20,21,VI,3,2.2,180,360);o.l([(C,b-268),(C,b-256)],2.2)
def reismagos(o):
  o.r(3,o.H-15,o.W-6,13,AC);b=o.H-15;C=o.W/2;P=(236,222,192)
  for s_ in(-1,1):o.p([(C+s_*24,b),(C+s_*24,b-64),(C+s_*100,b-64),(C+s_*(C-6),b-40),(C+s_*(C-10),b)],P,5);o.p([(C+s_*22,b-62),(C+s_*100,b-62),(C+s_*(C-5),b-38),(C+s_*(C-5),b-46),(C+s_*100,b-71),(C+s_*22,b-71)],SB,1.6,1.8)
  o.p([(C-46,b),(C-40,b-78),(C+40,b-78),(C+46,b)],P,4.4);o.r(C-44,b-84,88,8,SB,1.6);o.arco(C-13,b-44,26,44,SB,1.8);o.arco(C-8,b-38,16,38,PT,1.4)
  o.r(C-32,b-124,64,42,P,3.4);o.p([(C-38,b-122),(C,b-152),(C+38,b-122)],TE,3.4);jan(o,C-22,b-112,13,20,SB);jan(o,C+9,b-112,13,20,SB);o.r(C-5,b-114,10,32,VD,1.4,1.6)
  for s_ in(-1,1):
    x=C+s_*112;o.r(x-10,b-96,20,32,P,2.4);o.e(x,b-95,13,14,TE,2.2,2,180,360);o.r(x-2.5,b-88,5,11,PT,1,1)
    for k in(60,88):o.r(C+s_*k-6,b-44,12,10,PT,1.2,1.4)
def missoes(o):
  o.chao();b=o.H-15;P=(202,120,84);Q=(224,152,110);C=o.W/2-22
  o.p([(24,b),(24,b-108),(40,b-116),(66,b-120),(C-36,b-150),(C,b-168),(C+36,b-150),(C+62,b-122),(C+78,b-112),(C+88,b-90),(C+88,b)],P,5)
  for x in(28,60,C-34,C+20,C+54):o.r(x,b-108,11,108,Q,2)
  o.r(20,b-112,C+72,9,Q,1.8);o.r(24,b-58,C+64,6,Q,1.4,1.6)
  o.arco(C-15,b-54,30,54,(66,82,96),2);o.arco(42,b-42,16,42,(66,82,96),1.6);o.arco(C+36,b-42,16,42,(66,82,96),1.6);o.arco(C-9,b-100,18,34,(66,82,96),1.6);o.e(C,b-132,8,8,(66,82,96),1.6,1.6)
  x=o.W-74;o.p([(x,b),(x,b-176),(x+12,b-188),(x+30,b-184),(x+46,b-196),(x+60,b-180),(x+60,b)],P,5)
  for y in(b-60,b-120,b-168):o.r(x-4,y,68,7,Q,1.6)
  o.arco(x+19,b-108,22,40,(66,82,96),1.8);o.arco(x+19,b-160,22,34,(66,82,96),1.8);o.arco(x+20,b-46,20,46,(66,82,96),1.8)
  for gx in(18,C+80,o.W-20):o.e(gx,b,12,9,GR,2,1.8,180,360)
def tresmarias(o):
  o.chao();b=o.H-15;F=(112,122,130)
  for i,(x,y) in enumerate(((52,96),(o.W/2,62),(o.W-52,96))):
    for s_ in(-1,1):
      o.p([(x+s_*36,b),(x+s_*30,y+66),(x+s_*24,y+66),(x+s_*28,b)],F,2,2)
    o.r(x-4,y+60,8,b-y-60,(150,96,62),1.8,1.8)
    for k in range(3):
      ya=y+72+k*(b-y-78)/3;yb=ya+(b-y-78)/3-6;o.l([(x-31-k*1.6,ya),(x+32+k*1.6,yb)],1.8,(84,92,100,255));o.l([(x+31+k*1.6,ya),(x-32-k*1.6,yb)],1.8,(84,92,100,255));o.r(x-34,yb,68,4,F,1,1.4)
    o.p([(x-38,y+42),(x-20,y+62),(x+20,y+62),(x+38,y+42)],(150,86,62),3);o.r(x-40,y,80,46,(176,102,72),5)
    for k in(0,15,30):o.l([(x-39,y+8+k),(x+39,y+8+k)],1.2,OUT+(120,))
    o.p([(x-46,y+3),(x,y-34),(x+46,y+3)],(122,132,140),4);o.e(x,y-34,4,5,F,1.4,1.6)
def maloca(o):
  o.chao();b=o.H-15;C=o.W/2;P=(204,164,98)
  o.r(44,b-44,o.W-88,44,(176,126,78),4)
  for i in range(20):o.l([(50+i*(o.W-100)/19,b-42),(50+i*(o.W-100)/19,b-2)],1.6,OUT+(130,))
  o.p([(16,b-34),(C-14,b-168),(C-20,b-180),(C,b-172),(C+20,b-180),(C+14,b-168),(o.W-16,b-34)],P,6)
  for k in range(1,8):
    f=k/8;w=(C-16)*(1-f)+12*f;y=b-36-132*f;o.l([(C-w+4,y),(C,y+7),(C+w-4,y)],1.5,OUT+(140,))
  o.arco(C-16,b-52,32,52,MD,2);o.arco(C-10,b-45,20,45,PT,1.6)
def enxaimel(o):
  o.chao();b=o.H-15;C=o.W/2;V=(122,72,44)
  o.r(34,b-24,o.W-68,24,(170,152,134),2);o.r(38,b-98,o.W-76,74,(246,236,212),4);o.p([(20,b-94),(C,b-196),(o.W-20,b-94)],(186,76,54),5);o.p([(56,b-98),(C,b-176),(o.W-56,b-98)],(246,236,212),3)
  for x in(38,74,C-24,C+17,o.W-82,o.W-46):o.r(x,b-98,8,74,V,1.4,1.6)
  for y in(b-102,b-64,b-32):o.r(36,y,o.W-72,7,V,1.4,1.6)
  o.l([(46,b-36),(74,b-92)],5,V+(255,));o.l([(o.W-46,b-36),(o.W-74,b-92)],5,V+(255,));o.r(C-46,b-140,92,7,V,1.4,1.6);o.l([(C,b-168),(C,b-138)],5,V+(255,));o.l([(C-40,b-102),(C-22,b-138)],5,V+(255,));o.l([(C+40,b-102),(C+22,b-138)],5,V+(255,))
  jan(o,C-13,b-130,26,26,VD,VI,0);o.r(C-13,b-60,26,60,VD,2)
  for x in(84,o.W-84-26):jan(o,x,b-90,26,24,VD,VI,0);o.p([(x-2,b-66),(x+28,b-66),(x+24,b-58),(x+2,b-58)],VM,1.4,1.4)
def luz(o):
  o.chao();b=o.H-15;W=o.W;T=(204,120,78);C=W/2+40
  o.r(16,b-96,W-32,96,T,4.6);o.r(12,b-102,W-24,9,BC,1.8);o.r(16,b-52,W-32,6,BC,1.4,1.5)
  for i in range(12):
    x=24+i*(W-48-16)/11
    if abs(x+8-C)>34:jan(o,x,b-88,16,30,BC);jan(o,x,b-42,16,42,BC,PT if i%3==1 else VI)
  for x in(20,W-20-46):
    o.r(x,b-122,46,122,T,3.4);o.p([(x-4,b-120),(x+7,b-150),(x+39,b-150),(x+50,b-120)],VI,3);jan(o,x+14,b-112,18,28,BC);jan(o,x+12,b-46,22,46,BC,MD)
  o.p([(66,b-100),(80,b-122),(C-36,b-122),(C-30,b-100)],VI,3);o.p([(C+30,b-100),(C+36,b-122),(W-80,b-122),(W-66,b-100)],VI,2.6)
  o.r(C-26,b-216,52,216,T,4.6)
  for y in(b-106,b-158,b-214):o.r(C-30,y,60,8,BC,1.6)
  o.arco(C-13,b-58,26,58,BC,1.8);o.arco(C-8.6,b-53,17.2,53,PT,1.4,1.2);jan(o,C-9,b-146,18,34,BC);o.e(C,b-184,19,19,BC,2);o.e(C,b-184,14.5,14.5,(250,244,226),1.4,1.5);o.l([(C,b-184),(C,b-194)],2);o.l([(C,b-184),(C+7,b-181)],2)
  for s_ in(-1,1):o.p([(C+s_*18,b-212),(C+s_*23,b-236),(C+s_*28,b-212)],BC,1.4,1.6)
  o.r(C-17,b-238,34,26,BC,2.4);o.e(C,b-237,23,30,VI,4,2.2,180,360);o.p([(C-4,b-266),(C,b-292),(C+4,b-266)],LT,1.6)
B=[('15-palafita-acreana','Palafita da floresta',250,204,palafita,'Vernacular','Acre','tradição viva',30),
('25-nossa-senhora-da-corrente','Igreja da Corrente, Penedo',230,262,f_igreja(cor=BR,det=AZ,porta=AZ,torres=2,topo='piram'),'Barroco colonial','Alagoas','séc. XVIII',31),
('50-fortaleza-de-macapa','Fortaleza de São José, Macapá',352,158,macapa,'Colonial militar','Amapá','inaugurada em 1782',32),
('50-theatro-jose-de-alencar','Theatro José de Alencar',330,270,jalencar,'Arquitetura do ferro','Ceará','1910',33),
('15-igrejinha-de-planaltina','Igrejinha de São Sebastião, Planaltina',210,214,f_igreja(cor=BR,det=AZ,porta=AZ,torres=0,fr=1.4),'Colonial','Distrito Federal','séc. XIX',34),
('50-convento-da-penha','Convento da Penha',300,310,penha,'Colonial religiosa','Espírito Santo','desde 1558',35),
('15-casario-de-goias','Casario da Cidade de Goiás',288,150,goias,'Colonial','Goiás','séc. XVIII',36),
('15-casarao-de-azulejos','Casarões de azulejo, São Luís',290,236,saoluis,'Colonial luso-brasileira','Maranhão','séc. XVIII e XIX',37),
('25-porto-de-corumba','Casario do Porto, Corumbá',332,224,corumba,'Eclética','Mato Grosso do Sul','fim do séc. XIX',38),
('50-ver-o-peso','Mercado Ver-o-Peso',340,270,veropeso,'Arquitetura do ferro','Pará','1901',39),
('25-sao-francisco-de-joao-pessoa','São Francisco, João Pessoa',236,290,f_igreja(cor=(240,226,194),det=(206,166,104),porta=MD,torres=1,topo='bulbo',teto=(96,132,160)),'Barroco','Paraíba','séc. XVII e XVIII',40),
('15-casa-de-araucaria','Casa de araucária',270,216,araucaria,'Imigração polonesa e ucraniana','Paraná','fim do séc. XIX',41),
('25-torre-malakoff','Torre Malakoff, Recife',270,296,malakoff,'Neoclássica com ar oriental','Pernambuco','séc. XIX',42),
('25-matriz-de-oeiras','Matriz de Oeiras',236,262,f_igreja(cor=(236,208,158),det=(168,122,84),porta=VD,torres=2,topo='chato'),'Barroco colonial','Piauí','1733',43),
('25-forte-dos-reis-magos','Forte dos Reis Magos, Natal',330,180,reismagos,'Colonial militar','Rio Grande do Norte','iniciado em 1598',44),
('50-sao-miguel-das-missoes','Ruínas de São Miguel das Missões',320,226,missoes,'Missões jesuíticas','Rio Grande do Sul','séc. XVIII',45),
('25-tres-marias','Três Marias, Porto Velho',290,300,tresmarias,'Ferro, obra de água','Rondônia','início do séc. XX',46),
('15-maloca','Maloca',268,206,maloca,'Indígena','Roraima','tradição viva',47),
('15-casa-enxaimel-catarinense','Casa enxaimel catarinense',258,222,enxaimel,'Imigração alemã','Santa Catarina','séc. XIX',48),
('50-estacao-da-luz','Estação da Luz',352,316,luz,'Eclética, ferro e tijolo','São Paulo','1901',49),
('25-sao-francisco-de-sao-cristovao','São Francisco, São Cristóvão',232,256,f_igreja(cor=BR,det=(204,160,96),porta=(120,74,48),torres=1,topo='piram'),'Colonial religiosa','Sergipe','séc. XVII',50),
('15-casario-de-natividade','Casario de Natividade',272,144,natividade,'Colonial','Tocantins','séc. XVIII',51)]
if __name__=='__main__':
  for n,_,W,H,f,*_r in B:
    if len(sys.argv)<2 or any(x in n for x in sys.argv[1:]):grava(n,W,H,f)
