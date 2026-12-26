"""Casa de Cultura Mario Quintana e Usina do Gasômetro pintadas para as capas de Porto Alegre, no mesmo traço das obras.
Uso: python docs/gerar_poa.py   (requer playwright, Pillow e Chrome)"""
import io,os,math
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parents[1]/'assets/animum/obra';T='#2a1216'
def G(i,a,b,c=None):return f'<linearGradient id="{i}" x2="0" y2="1"><stop stop-color="{a}"/>'+(f'<stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/>' if c else f'<stop offset="1" stop-color="{b}"/>')+'</linearGradient>'
R=lambda x,y,w,h,f,q=0,s=5:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{f}" stroke-width="{s}"/>'
P=lambda d,f='none',s=5,o='':f'<path d="{d}" fill="{f}" stroke-width="{s}" {o}/>'
L=lambda d,c,s=2.5,o=1:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{s}" stroke-opacity="{o}"/>'
arc=lambda x,y,w,h:f'M{x} {y+h}V{y+w/2}a{w/2} {w/2} 0 0 1 {w} 0V{y+h}Z'
FIL='''<filter id="tx" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".035 .05" numOctaves="4" seed="7" result="n"/><feColorMatrix in="n" values="0 0 0 0 .16  0 0 0 0 .05  0 0 0 0 .04  0 0 0 .85 -.4" result="m"/><feComposite in="m" in2="SourceAlpha" operator="in" result="g"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="g"/></feMerge></filter><pattern id="ht" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><path d="M0 0V9" stroke="#3a1014" stroke-width="2" stroke-opacity=".3"/></pattern>'''
def casa():
 d=FIL+G('pk','#f7bfae','#ec9f8f','#d07c6e')+G('pe','#c9776a','#8c4540')+G('tr','#ffe0d2','#e9a897')+G('gr','#d9cf8c','#8f8a4a')+G('dk','#4a2028','#1e0d14')+G('st','#f1dcb8','#b08f66')+G('tn','#7a2c26','#2a0e12')+G('vd','#31506a','#152636')
 def jan(x,y,w=44,h=74,sac=0):
  o=R(x-7,y-9,w+14,h+15,'url(#tr)',4,3.4)+R(x,y,w,h,'url(#vd)',2,3.4)+R(x,y,w*.36,h,'url(#gr)',1,2.8)+R(x+w*.64,y,w*.36,h,'url(#gr)',1,2.8)
  for k in range(1,6):o+=L(f'M{x+2} {y+k*h/6}h{w*.36-4}M{x+w*.64+2} {y+k*h/6}h{w*.36-4}','#5f5c2c',1.8,.7)
  if sac:o+=balc(x-16,y+h-14,w+32,24)
  return o
 def balc(x,y,w,h,cor='url(#tr)'):
  n=max(4,int(w/12));return ''.join(L(f'M{x+5+(w-10)*i/n} {y}v{h}','#4b2a2c',3) for i in range(n+1))+R(x,y-4,w,6,'#5b3436',2,2.4)+R(x-4,y+h-3,w+8,9,cor,3,3.6)+P(f'M{x+8} {y+h+6}q8 12 20 0M{x+w-28} {y+h+6}q12 12 20 0','url(#pk)',3)
 def ala(x,w,topo,esp=0):
  o=R(x,topo,w,1000-topo-20,'url(#pk)',2)
  # cunhais em relevo e faixas de cada andar
  for y in range(topo+24,960,26):o+=L(f'M{x+3} {y}h20M{x+w-23} {y}h20','#a95649',2.4,.6)
  o+=L(f'M{x+25} {topo+8}V976M{x+w-25} {topo+8}V976','#b9695c',2.6,.7)
  for y in(330,456,582,708):
   if y>topo+30:o+=R(x-7,y,w+14,12,'url(#tr)',4,3.6)
  c=x+w/2
  # frontão curvo
  o+=P(f'M{c-92} {topo}V{topo-14}a92 62 0 0 1 184 0V{topo}Z','url(#pk)')+P(f'M{c-68} {topo-8}a68 42 0 0 1 136 0','none',4)+R(x-12,topo-8,w+24,18,'url(#tr)',5)+R(x-6,topo-24,26,18,'url(#tr)',3,3.6)+R(x+w-20,topo-24,26,18,'url(#tr)',3,3.6)+''.join(R(c-46+i*34,topo-36,22,24,'url(#vd)',2,3) for i in range(3))
  for k,y in enumerate((topo+22 if topo<250 else 0,362,488,614)):
   if not y or y<topo+20:continue
   for i in range(3):o+=jan(round(x+36+i*(w-72-40)/2),y,40,66 if k==0 else 72,k in(1,3) and i==1)
  # térreo: embasamento riscado e portas altas
  o+=R(x-4,720,w+8,262,'url(#pk)',2)+''.join(L(f'M{x} {y}h{w}','#a95649',2.6,.55) for y in range(748,976,28))+R(x-9,716,w+18,16,'url(#tr)',5)
  for i in range(3):
   a=round(x+24+i*(w-48-58)/2);o+=P(arc(a-6,762,70,214),'url(#tr)',3.6)+P(arc(a+2,772,54,204),'url(#dk)',3.6)+R(a+5,832,23,144,'url(#gr)',2,3)+R(a+30,832,23,144,'url(#gr)',2,3)+L(f'M{a+29} 776V832M{a+4} 832h50','#d8cc8a',3.4)
  return o
 # corpo do meio, recuado: varandas curvas, uma sobre a outra
 m=R(318,250,264,730,'url(#pe)',0)+R(318,250,30,470,'url(#pk)',0,4)+R(552,250,30,470,'url(#pk)',0,4)
 for y,h in((322,104),(446,112),(576,124)):
  m+=P(f'M352 {y+h}V{y+30}Q450 {y-22} 548 {y+30}V{y+h}Z','url(#dk)',4)+P(f'M392 {y+h}V{y+48}Q450 {y+22} 508 {y+48}V{y+h}Z','url(#tn)',3.4)+R(436,y+44,28,h-44,'url(#gr)',2,3)
  m+=''.join(L(f'M{350+i*200/16:.0f} {y+h-32+abs(i-8)*-.9:.0f}v34','#3c1c20',3) for i in range(17))+P(f'M346 {y+h-36}Q450 {y+h-18} 554 {y+h-36}','none',6)+L(f'M346 {y+h-36}Q450 {y+h-18} 554 {y+h-36}','#7d4a4a',2.6)+P(f'M338 {y+h-2}Q450 {y+h+18} 562 {y+h-2}V{y+h+12}Q450 {y+h+36} 338 {y+h+12}Z','url(#tr)',4.4)
 # grande arco e a travessa, com arcos que se afastam
 m+=P('M330 980V850A120 122 0 0 1 570 850V980Z','url(#tr)')+P('M346 980V850A104 106 0 0 1 554 850V980Z','url(#tn)',4.4)+P('M374 980V862A76 80 0 0 1 526 862V980Z','#6b2723',4)+P('M400 980V874A50 54 0 0 1 500 874V980Z','url(#dk)',4)+P('M424 980V888A26 28 0 0 1 476 888V980Z','#ffcf8a',3.4)+''.join(L(f'M{x} 900V976','#e9b27a',3,.75) for x in(384,392,508,516))+R(438,722,24,30,'url(#tr)',4,4)
 # torreão redondo: colunas, faixas e a coroa
 def cil(x,y,w,h,f,k):return P(f'M{x} {y}Q{x+w/2} {y+k} {x+w} {y}V{y+h}Q{x+w/2} {y+h+k} {x} {y+h}Z',f)
 t=cil(322,150,256,150,'url(#pk)',22)
 for i,x in enumerate((346,386,432,482,524)):t+=P(arc(x,186+[4,9,11,9,4][i],[24,30,36,30,24][i],88),'url(#dk)',3.6)
 for x in(336,376,422,476,518,554):t+=R(x-2,176,11,116,'url(#tr)',3,3.2)
 t+=cil(308,136,284,20,'url(#tr)',26)+cil(314,288,272,18,'url(#tr)',26)+cil(340,78,220,56,'url(#pk)',18)+''.join(R(364+i*34,100+[2,6,8,8,6,2][i],16,22,'url(#vd)',2,2.8) for i in range(6))+cil(328,62,244,18,'url(#tr)',22)+P('M352 62Q450 14 548 62Q450 84 352 62Z','url(#tr)')
 return 900,1000,d,'<g filter="url(#tx)">'+m+ala(52,266,232)+ala(582,266,232)+t+R(22,972,856,24,'url(#st)',5)+'</g>'+f'<path d="M190 232H318V972H52V640ZM720 232H848V972H582V700Z" fill="url(#ht)" stroke="none"/>'
def usina():
 d=FIL+G('pa','#f7dcab','#e3b57c','#b98253')+G('cl','#fff0cd','#d9b384')+G('tl','#c98a5c','#85502f')+G('vi','#5a86a0','#1f3c50')+G('dk','#4b3022','#20120c')+G('st','#e7d3ad','#9b7c55')+'<linearGradient id="ch"><stop stop-color="#f0c48c"/><stop offset=".42" stop-color="#cf9660"/><stop offset="1" stop-color="#83502f"/></linearGradient><linearGradient id="cc"><stop stop-color="#ffe6bb"/><stop offset="1" stop-color="#a87246"/></linearGradient>'
 def bloco(x,y,w,n,alt,v2=1):
  o=R(x,y,w,980-y,'url(#pa)',2);p=w/n
  for i in range(n):
   a=x+p*i+p*.24;q=p*.52;o+=P(arc(round(a-5),y+34,round(q+10),alt+8),'url(#cl)',3.4)+P(arc(round(a),y+40,round(q),alt),'url(#vi)',3.4)+L(f'M{a+q/2} {y+42}v{alt-4}'+''.join(f'M{a+2} {y+40+alt*k}h{q-4}' for k in(.3,.52,.74)),'#ffe9bd',2.6,.85)
   if v2:o+=R(round(a),y+alt+74,round(q),46,'url(#vi)',2,3.4)+R(round(a-4),y+alt+122,round(q+8),7,'url(#cl)',2,2.8)
  for i in range(n+1):o+=R(round(x+p*i-7),y+14,14,966-y,'url(#cl)',2,3.2)
  o+=R(x-12,y+alt+50,w+24,12,'url(#cl)',3,3.6)+R(x-16,y-4,w+32,20,'url(#cl)',5)+''.join(R(round(x-4+k*(w-8)/(n*2)),y+16,14,10,'url(#pa)',1,2.6) for k in range(n*2+1));return o
 # telhado de duas águas da sala de máquinas, atrás
 # telhado de quatro águas, só sobre a sala de máquinas, com o lanternim no meio
 o=P('M40 644L176 524H450L586 644Z','url(#tl)')+''.join(L(f'M{x} 526L{x+(x-313)*.92:.0f} 640','#6d3f24',2.4,.6) for x in range(190,450,22))+R(166,512,294,16,'url(#cl)',5)+P('M228 512V478L313 444L398 478V512Z','url(#pa)')+P('M216 482L313 436L410 482','none',8)+L('M216 482L313 436L410 482','#fff0cd',3.4)+''.join(P(arc(x,474,18,34),'url(#vi)',2.8) for x in(268,304,340))
 # corpo de ligação, da altura dos vizinhos: fecha o vão e recebe a chaminé
 o+=R(560,676,200,304,'url(#pa)',2)+R(566,662,188,18,'url(#cl)',5)
 # chaminé: 117 metros, cor de tijolo claro, com anéis
 o+=P('M612 980L634 92H706L728 980Z','url(#ch)')
 for i in range(24):
  y=128+i*36;k=(y-92)/888*22;o+=L(f'M{634-k+4:.0f} {y}Q670 {y+7} {706+k-4:.0f} {y}','#6d3f24',2.4,.42)
 for y in(196,356,516):k=(y-92)/888*22;o+=R(round(630-k),y,round(80+2*k),15,'url(#cc)',4,3.6)
 o+=R(624,78,92,22,'url(#cc)',5)+R(630,58,80,22,'url(#cc)',4)+P('M638 58Q670 48 702 58Q670 68 638 58Z','#2a160e',3.4)
 o+=bloco(48,640,530,8,150)+bloco(742,680,320,5,112)
 # frontão curvo do pavilhão da frente
 o+=P('M800 678Q826 672 832 646Q902 596 972 646Q978 672 1004 678Z','url(#pa)')+P('M790 680Q824 674 830 644Q902 590 974 644Q980 674 1014 680','none',8)+L('M790 680Q824 674 830 644Q902 590 974 644Q980 674 1014 680','#fff0cd',3.6)+f'<circle cx="902" cy="650" r="15" fill="url(#vi)" stroke-width="3.6"/>'
 # corpo de ligação e porta
 o+=P('M590 748L604 700H732L744 748Z','url(#cc)')+R(598,686,140,18,'url(#cl)',4,4)+R(574,748,170,232,'url(#pa)',2)+R(564,736,188,18,'url(#cl)',5)+P(arc(617,804,84,176),'url(#cl)',4)+P(arc(627,814,64,166),'url(#dk)',4)+L('M659 818V978M629 880h60','#c79a62',3.4)+R(588,790,20,50,'url(#vi)',2,3)+R(710,790,20,50,'url(#vi)',2,3)
 o+=R(18,972,1074,24,'url(#st)',5)
 return 1110,1000,d,'<g filter="url(#tx)">'+o+'</g>'+'<path d="M300 700H578V972H48V880ZM900 740H1062V972H742V860Z" fill="url(#ht)" stroke="none"/>'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None),args=['--no-sandbox'])
 for n,f in(('o-quintana',casa),('o-gasometro',usina)):
  w,h,d,c=f();g=b.new_page(viewport={'width':w,'height':h});g.set_content(f'<style>body{{margin:0;background:transparent}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" stroke="{T}" stroke-linejoin="round" stroke-linecap="round"><defs>{d}</defs>{c}</svg>');i=Image.open(io.BytesIO(g.screenshot(omit_background=True)));i=i.crop(i.getbbox());i.save(D/f'{n}.webp',quality=88,method=6);print(n,i.size,(D/f'{n}.webp').stat().st_size)
 b.close()
