"""Fundo Horizonte em 4K: cidade em linha, toda em vetor (nenhuma imagem ampliada), com marcos do Brasil.
As obras da frente cobrem as de trás. Cada função desenha uma obra com o pé em y=0, crescendo para cima, e devolve (largura, desenho).
Uso: python docs/gerar_horizonte.py   (requer playwright, Pillow e Chrome)"""
import io,math,os,random
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parents[1]/'assets/animum/fundo'
r_=lambda x,y,w,h,q=0:f'<rect x="{x:.1f}" y="{-y-h:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{q}"/>'
p_=lambda d,f=1:f'<path d="{d}"'+('' if f else ' fill="none"')+'/>'
l_=lambda *a:p_('M'+'L'.join(f'{x:.1f} {-y:.1f}' for x,y in a),0)
g_=lambda *a:p_('M'+'L'.join(f'{x:.1f} {-y:.1f}' for x,y in a)+'Z')
c_=lambda x,y,r:f'<circle cx="{x:.1f}" cy="{-y:.1f}" r="{r:.1f}"/>'
arco=lambda x,y,w,h:p_(f'M{x:.1f} {-y:.1f}V{-(y+h-w/2):.1f}a{w/2:.1f} {w/2:.1f} 0 0 1 {w:.1f} 0V{-y:.1f}Z')
grade=lambda x,y,w,h,n,m,a,b,f=None:''.join((f or r_)(x+w*(i+.5)/n-a/2,y+h*(j+.5)/m-b/2,a,b) for i in range(n) for j in range(m))
def templo(n=6,h=92,l=26):
 w=n*l+18;return w+24,r_(0,0,w+24,7)+r_(6,7,w+12,6)+''.join(r_(18+i*l,13,9,h)+r_(15+i*l,13+h,15,5) for i in range(n))+r_(8,18+h,w+8,11)+g_((4,29+h),(w/2+12,29+h+w*.17),(w+20,29+h))+g_((26,34+h),(w/2+12,29+h+w*.13),(w-2,34+h))
def cupula():
 return 250,r_(0,0,250,8)+r_(10,8,230,84)+r_(4,92,242,9)+grade(14,14,222,72,9,1,13,44,arco)+r_(75,101,100,12)+r_(82,113,86,34)+grade(84,115,82,30,6,1,7,20,arco)+p_('M78 -147a47 50 0 0 1 94 0Z')+''.join(p_(f'M125 -197Q{125+k} -178 {125+k*1.35} -147',0) for k in(-22,0,22))+r_(117,196,16,16)+p_('M115 -212a10 10 0 0 1 20 0Z')+l_((125,222),(125,240))
def igreja():
 t=lambda x:r_(x,0,44,150)+r_(x-4,150,52,7)+r_(x+4,157,36,34)+arco(x+14,161,16,24)+p_(f'M{x} -191Q{x+22} -196 {x+22} -232Q{x+22} -196 {x+44} -191Z')+l_((x+22,232),(x+22,250))+l_((x+16,243),(x+28,243))+arco(x+15,96,14,28)+c_(x+22,56,7)
 return 200,p_('M44 0V-134Q70 -138 74 -160Q100 -188 126 -160Q130 -138 156 -134V0Z')+t(0)+t(156)+arco(84,0,32,62)+arco(56,84,16,34)+arco(92,84,16,34)+arco(128,84,16,34)+c_(100,146,9)+r_(-6,0,212,6)
def deco():
 b=''.join(r_(x,y,w,h) for x,y,w,h in((0,0,150,120),(18,120,114,70),(36,190,78,56),(54,246,42,30)));return 150,b+''.join(l_((x,8),(x,112)) for x in range(15,150,15))+''.join(l_((x,128),(x,184)) for x in range(33,130,14))+''.join(l_((x,196),(x,240)) for x in range(49,112,13))+l_((75,276),(75,322))+arco(62,0,26,40)
def torre(w=92,h=250,n=5,m=14):
 return w,r_(0,0,w,h)+grade(6,26,w-12,h-36,n,m,(w-12)/n*.56,(h-36)/m*.5)+r_(w*.28,h,w*.44,12)+l_((w*.5,h+12),(w*.5,h+40))+r_(8,0,w-16,18)
def laminas(w=130,h=205):
 k=int(h/13);return w,r_(0,0,w,h)+''.join(l_((4,14+i*13),(w-4,14+i*13)) for i in range(k-1))+''.join(l_((x,14),(x,h-12)) for x in(w*.25,w*.5,w*.75))+r_(-5,h,w+10,6)
def copan():
 f=lambda y:f'M0 {-y}C70 {-y-26} 120 {-y+22} 180 {-y}S300 {-y-24} 330 {-y}';return 330,p_('M0 0V-190C70 -216 120 -168 180 -190S300 -214 330 -190V0Z')+''.join(p_(f(y),0) for y in range(12,190,11))
def congresso():
 return 330,r_(0,44,330,16)+''.join(r_(14+i*33,8,5,36) for i in range(10))+r_(-8,0,346,8)+p_('M40 -60a50 38 0 0 1 100 0Z')+p_('M212 -104a48 44 0 0 0 96 0Z')+r_(156,60,20,196)+r_(180,60,20,196)+r_(174,150,8,18)+''.join(l_((156,y),(176,y))+l_((180,y),(200,y)) for y in range(74,254,12))
def catedral_bsb():
 o='';
 for i in range(9):
  u=(i-4)/4;o+=p_(f'M{100+u*86:.0f} 0Q{100+u*30:.0f} -92 {100+u*20:.0f} -112T{100+u*58:.0f} -172',0)
 return 200,p_('M14 0Q70 -92 80 -112H120Q130 -92 186 0Z')+p_('M80 -112Q78 -140 42 -172M120 -112Q122 -140 158 -172',0)+o+r_(-6,0,212,5)+l_((100,112),(100,206))+l_((90,192),(110,192))
def masp():
 return 270,r_(18,0,16,150)+r_(236,0,16,150)+r_(0,128,270,14)+r_(0,58,270,52)+l_((0,84),(270,84))+''.join(l_((x,58),(x,110)) for x in range(18,262,18))+r_(-6,0,282,6)
def niteroi():
 return 230,p_('M96 0V-34L134 -34V0Z')+p_('M0 -96Q18 -40 96 -34H134Q212 -40 230 -96Z')+r_(-2,96,234,7)+p_('M14 -103Q115 -122 216 -103Z')+p_('M13 -78Q115 -66 217 -78M24 -64Q115 -50 206 -64',0)+p_('M134 -8C190 -4 240 -14 236 -40C230 -58 190 -56 178 -46',0)
def arcos(n=6):
 l=42;return n*l,r_(0,0,n*l,146)+''.join(arco(6+i*l,0,30,72)+arco(8+i*l,84,26,46) for i in range(n))+l_((0,78),(n*l,78))+r_(-2,140,n*l+4,8)
def lacerda():
 return 150,r_(0,0,34,230)+r_(-5,206,110,30)+r_(84,0,60,206)+''.join(l_((x,208),(x,234)) for x in range(8,104,12))+l_((17,8),(17,200))+grade(88,12,52,186,3,9,9,12)+r_(4,236,26,10)
def sobrados(n=4):
 o='';x=0
 for i in range(n):
  w=(58,48,66,54)[i%4];h=(74,88,66,96)[i%4];o+=r_(x,0,w,h)+(p_(f'M{x-3} {-h}H{x+w+3}L{x+w-6} {-h-20}H{x+6}Z') if i%2 else p_(f'M{x-2} {-h}H{x+w+2}V{-h-9}H{x-2}Z'))+grade(x+3,h*.46,w-6,h*.5,2 if w<60 else 3,1,11,26,arco)+arco(x+w*.18,0,14,30)+r_(x+w*.58,12,14,18);x+=w
 return x,o
def relogio():
 return 60,r_(0,0,60,10)+r_(8,10,44,170)+r_(2,180,56,8)+r_(8,188,44,44)+c_(30,210,16)+l_((30,221),(30,210),(37,205))+r_(3,232,54,6)+g_((6,238),(30,286),(54,238))+l_((30,286),(30,302))+''.join(arco(23,y,14,28) for y in(36,82,128))
def estaiada():
 o=r_(0,46,360,9);
 for i in range(1,9):o+=l_((180,232-i*7),(180-i*20,55))+l_((180,232-i*7),(180+i*20,55))
 return 360,o+g_((170,0),(176,240),(184,240),(190,0))+r_(40,0,10,46)+r_(310,0,10,46)
def fabrica():
 return 210,r_(0,0,210,72)+''.join(g_((i*42,72),(i*42,106),(i*42+42,72)) for i in range(5))+grade(8,14,194,48,8,1,15,30)+r_(168,72,20,128)+r_(165,200,26,6)
def teatro():
 return 230,r_(-6,0,242,7)+r_(0,7,230,86)+r_(-5,93,240,8)+grade(8,14,60,74,3,1,13,44,arco)+grade(162,14,60,74,3,1,13,44,arco)+''.join(r_(74+i*17,7,7,92) for i in range(6))+g_((66,101),(115,134),(172,101))+r_(72,122,86,18)+p_('M72 -140a43 46 0 0 1 86 0Z')+''.join(p_(f'M115 -186Q{115+k} -168 {115+k*1.5} -140',0) for k in(-19,0,19))+l_((115,186),(115,204))
def oca():
 return 190,p_('M0 0Q12 -62 95 -62T190 0Z')+''.join(p_(f'M{22+i*21} -5a8 8 0 0 1 16 0Z') for i in range(7))
def palmeira(h=84):
 return 40,p_(f'M18 0Q22 {-h*.5:.0f} 19 {-h}H22Q26 {-h*.5:.0f} 24 0Z')+''.join(p_(f'M20 {-h}q{a*.5:.0f} {b-8} {a} {b+8}',0) for a,b in((-26,6),(-22,-12),(-9,-20),(9,-20),(22,-12),(26,6)))
FR=[sobrados,igreja,palmeira,copan,palmeira,congresso,catedral_bsb,masp,relogio,teatro,arcos,niteroi,palmeira,templo,deco]
ME=[cupula,laminas,lambda:torre(84,236),fabrica,lacerda,lambda:templo(8,80,22),lambda:torre(104,268,6,15),igreja,lambda:laminas(110,240),teatro,estaiada,relogio,deco,arcos,cupula,lambda:torre(78,214)]
FU=[lambda:torre(74,190,4,11),deco,lambda:laminas(96,170),lambda:torre(88,226,5,13),cupula,relogio,lambda:torre(70,170,4,10),lambda:laminas(120,206),igreja,lambda:torre(96,240,5,14),fabrica,deco]
def morros(W,b,h,s):
 r=random.Random(s);d=f'M0 {b}';x=0
 while x<W:w=r.uniform(200,420);k=r.uniform(.45,1)*h;d+=f'C{x+w*.3:.0f} {b:.0f} {x+w*.32:.0f} {b-k:.0f} {x+w*.52:.0f} {b-k:.0f}S{x+w*.78:.0f} {b:.0f} {x+w:.0f} {b}';x+=w*.82;d+=f'M{x:.0f} {b}'
 return f'<path d="{d}" fill="none" stroke-opacity=".09"/>'
def cena(W,H,b,e):
 o='<defs><linearGradient id="c" x2="0" y2="1"><stop offset=".3" stop-color="#080808"/><stop offset="1" stop-color="#12100c"/></linearGradient></defs>'+f'<rect width="{W}" height="{H}" fill="url(#c)" stroke="none"/>'+morros(W,b-104*e,150*e,5)
 for L,y,z,op,som,x in((FU,b-92*e,.78*e,.13,'#0b0a09',-60),(ME,b-44*e,.98*e,.2,'#0d0c0a',-120),(FR,b,1.2*e,.32,'#0f0d0b',-30)):
  o+=f'<rect x="-2" y="{y:.0f}" width="{W+4}" height="{H-y+4:.0f}" fill="{som}" stroke-opacity="{op}"/>';i=0
  while x<W+40:
   w,d=L[i%len(L)]();o+=f'<g transform="translate({x:.0f} {y:.0f}) scale({z:.3f})" fill="{som}" stroke-opacity="{op}" stroke-width="{1.25/z:.2f}">{d}</g>';x+=w*z+(14+(i*7)%19)*z;i+=1
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" stroke="#d6b274" stroke-linejoin="round" stroke-linecap="round">{o}</svg>'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None),args=['--no-sandbox'])
 for n,W,H,pe,e in(('horizonte',2560,1600,1560,1),('horizonte-m',1100,2000,1900,.82)):
  g=b.new_page(viewport={'width':W,'height':H},device_scale_factor=1.5);g.set_content('<style>body{margin:0;background:#080808}svg{display:block}</style>'+cena(W,H,pe,e));Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(D/f'{n}.webp',quality=90,method=6);print(n,Image.open(D/f'{n}.webp').size,(D/f'{n}.webp').stat().st_size)
 b.close()
