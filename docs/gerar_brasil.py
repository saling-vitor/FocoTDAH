"""MASP, Igreja da Pampulha, Catedral de Brasília e MAC de Niterói pintados para as capas do Brasil, no mesmo traço das obras.
Uso: python docs/gerar_brasil.py [nome]   (requer playwright, Pillow e Chrome). As peças de desenho são as de docs/gerar_poa.py."""
import sys
from pathlib import Path
exec(Path(__file__).with_name('gerar_poa.py').read_text(encoding='utf-8').split('def casa():')[0])
FIL=FIL.replace(' .85 -.4',' .42 -.2')
fmt=lambda x:f'{x:.1f}'
def masp():
 d=FIL+G('vm','#ef6f55','#c8402f','#8c231f')+G('vm2','#f5866a','#b8372b')+G('co','#e9dfcd','#b7a993')+G('vd','#7fb0c4','#3b6a86','#1f3f58')+G('dk','#4a4744','#242021')+G('st','#efe0c0','#a98f6a')
 o=''
 # laje de baixo, vista por dentro do vão: sombra rala no teto
 o+=R(70,336,1260,30,'url(#dk)',2)
 # caixa de vidro: dois andares, caixilhos finos e lajes de concreto
 o+=R(62,112,1276,232,'url(#vd)',2)
 for i in range(1,42):o+=L(f'M{62+i*1276/42:.1f} 124V332','#dfe9e6' if i%3 else '#f4ead2',2.2 if i%3 else 4,.6 if i%3 else .9)
 o+=''.join(P(f'M{a} 128h{w}L{a+w-46} 214h-{w}Z','#d8f0f4',0,'opacity=".22" stroke="none"') for a,w in((150,120),(520,170),(930,110),(1150,90)))
 o+=''.join(P(f'M{a} 240h{w}L{a+w-46} 330h-{w}Z','#d8f0f4',0,'opacity=".18" stroke="none"') for a,w in((280,140),(700,120),(1060,130)))
 o+=R(52,212,1296,24,'url(#co)',2,4)+R(50,100,1300,22,'url(#co)',2,4.4)+R(46,326,1308,30,'url(#co)',3)
 o+=L('M60 332H1340','#fff6e2',3,.8)
 # pórticos vermelhos: duas vigas e quatro pilares
 for x in(20,1306):o+=R(x,56,74,614,'url(#vm)',3,6)+L(f'M{x+14} 70V656','#ffb09a',5,.75)+L(f'M{x+60} 90V656','#6e1916',4,.45)
 o+=R(8,40,1384,58,'url(#vm2)',4,6)+L('M20 52H1380','#ffc2ac',5,.8)+L('M20 88H1380','#6e1916',4,.5)
 # escada solta que desce do volume
 o+=P('M1010 356L1010 384L1198 652L1240 652L1240 632L1062 356Z','url(#co)',4.4)+''.join(L(f'M{1022+i*21} {372+i*29}h34','#6f6556',3,.8) for i in range(9))+L('M1064 340L1252 620','#f4ead2',4,.9)
 o+=R(0,660,1400,26,'url(#st)',5)
 return 1400,700,d,'<g filter="url(#tx)">'+o+'</g><path d="M700 130H1300V320H700Z" fill="url(#ht)" stroke="none" opacity=".5"/>'
def pampulha():
 d=FIL+G('br','#fffaf0','#d9d6cc')+G('az','#8cc4e8','#3f86c4','#22548f')+G('az2','#bfe0f2','#6faedb')+G('st','#efe0c0','#a98f6a')+G('md','#c98f58','#7a4a28')
 o='';B=640
 def arco(c,w,h,cor):
  q=lambda m:f'M{c-w/2-m} {B}C{c-w*.36-m} {B-h*1.02-m} {c-w*.24} {B-h-m*1.1} {c} {B-h-m*1.1}S{c+w*.36+m} {B-h*1.02-m} {c+w/2+m} {B}Z'
  return P(q(15),'url(#br)',5.4)+P(q(0),cor,4)
 # abóbadas menores primeiro, a nave no meio
 for c,w,h in((150,220,230),(850,220,230),(312,230,300),(688,230,300)):
  o+=arco(c,w,h,'url(#az)');r=__import__('random').Random(c)
  for i in range(7):
   x=c+(r.random()-.5)*w*.52;y=B-30-r.random()*h*.62;s=13+r.random()*12;o+=P(f'M{x-s} {y}q{s} {-s*1.3} {s*2} 0q{-s} {s*.9} {-s*2} 0Z','#eaf5fb' if i%2 else 'url(#az2)',2.4)
  o+=L(f'M{c-w*.3} {B-h*.36}q{w*.15} -34 {w*.3} 0t{w*.3} 0M{c-w*.36} {B-h*.16}q{w*.18} -30 {w*.36} 0t{w*.36} 0','#eaf5fb',4,.9)
 o+=arco(500,400,470,'url(#az)')
 # painel de azulejo abstrato: faixas de onda, folhas, peixes e um sol
 cl='<clipPath id="nv"><path d="M300 640C356 160 404 170 500 170S644 160 700 640Z"/></clipPath>'
 z=''.join(f'<rect x="{x}" y="{y}" width="34" height="34" fill="#0f3b73" fill-opacity="{.05+.1*((x//34*7+y//34*3)%4)/3:.2f}" stroke="#d9eefa" stroke-opacity=".28" stroke-width="1.2"/>' for x in range(306,700,34) for y in range(170,640,34))
 z+=f'<circle cx="500" cy="268" r="44" fill="#eaf5fb" stroke-width="4"/><circle cx="500" cy="268" r="25" fill="url(#az2)" stroke-width="3"/>'+''.join(L(f'M{500+56*math.cos(a):.0f} {268+56*math.sin(a):.0f}L{500+76*math.cos(a):.0f} {268+76*math.sin(a):.0f}','#eaf5fb',6) for a in [k*math.pi/6 for k in range(12)])
 for k,y in enumerate((400,470,545)):z+=P(f'M280 {y}q55 -52 110 0t110 0t110 0t110 0V{y+34}q-55 -52 -110 0t-110 0t-110 0t-110 0Z','#eaf5fb' if k%2==0 else '#1c4c86',3.4)
 for x,y,s in((410,378,1),(585,372,-1),(455,452,-1),(560,520,1),(420,598,1),(600,600,-1),(505,612,1)):z+=f'<g transform="translate({x} {y}) scale({s} 1)">'+P('M-34 0Q0 -26 34 0Q0 26 -34 0ZM30 0L54 -15V15Z','url(#br)',3)+'<circle cx="-18" cy="-3" r="3.4" fill="#17395f" stroke="none"/></g>'
 o+=f'<g clip-path="url(#nv)">{z}</g>'+P('M300 640C356 160 404 170 500 170S644 160 700 640','none',4)
 # campanário: mais largo no alto, com ripas; marquise de laje fina liga à igreja
 o+=R(906,520,146,16,'url(#br)',3,4)+R(1020,536,9,104,'url(#br)',1,3)
 o+=P('M1040 640L1022 130H1118L1100 640Z','url(#br)',5)+P('M1036 164H1104L1094 560H1046Z','#24507f',3.6)+''.join(P(f'M{1036+i*10.2:.0f} 164h5L{1048+i*7.2:.0f} 560h-4Z','url(#md)',1.6) for i in range(1,7))+R(1012,116,116,18,'url(#br)',3,4.4)
 o+=L('M1070 116V62M1052 80H1088',T,9)+L('M1070 114V64M1054 80H1086','#fff3d4',4)
 o+=R(10,634,1130,24,'url(#st)',5)
 return 1150,670,d+cl,'<g filter="url(#tx)">'+o+'</g>'
def catedral():
 W=1000;cx=500;B=760
 # contorno de um hiperbolóide: raio em cada altura (0 no chão, 1 na ponta das colunas)
 def raio(u):return 118+332*max(0,(1-u/.8))**1.75 if u<.8 else 118+250*(u-.8)**1.35
 y=lambda u:B-u*640
 d=FIL+G('br','#fffdf6','#ddd9d2')+G('st','#efe0c0','#a98f6a')+'<linearGradient id="cb"><stop stop-color="#fffdf4"/><stop offset=".55" stop-color="#e9e4da"/><stop offset="1" stop-color="#aaa79f"/></linearGradient>'+G('v1','#9fe0e0','#3f9fb8','#1f5a86')
 U=[i/40 for i in range(33)]
 forma='M'+'L'.join(f'{cx-raio(u):.1f} {y(u):.1f}' for u in U)+'L'+'L'.join(f'{cx+raio(u):.1f} {y(u):.1f}' for u in U[::-1])+'Z'
 d+=f'<clipPath id="vv"><path d="{forma}"/></clipPath>'
 z=f'<rect width="1000" height="800" fill="url(#v1)" stroke="none"/>'
 # vitral: ondas largas de azul, verde e branco entre as colunas
 for k,(c,a) in enumerate((('#e6fbf3',.8),('#2f8f7c',.75),('#7fd0ee',.8),('#1b4f8c',.7),('#bff0dc',.75),('#2f7fbc',.7),('#e6fbf3',.65))):
  q=690-k*84;z+=f'<path d="M0 {q}C160 {q-120} 260 {q+80} 420 {q-26}S700 {q-150} 1000 {q-40}V{q+6}C760 {q-90} 660 {q+30} 480 {q+34}S180 {q-40} 0 {q+44}Z" fill="{c}" fill-opacity="{a}" stroke="none"/>'
 z+=''.join(L('M'+'L'.join(f'{cx+math.sin(t)*raio(u):.1f} {y(u):.1f}' for u in U),'#2a4a5e',1.8,.55) for t in [(-90+k*7.5)*math.pi/180 for k in range(1,24)])+''.join(L(f'M0 {y(u):.0f}H1000','#2a4a5e',1.6,.4) for u in(.1,.2,.3,.4,.5,.6,.7))
 o=f'<g clip-path="url(#vv)">{z}</g>'+P(forma,'none',4)
 # laje redonda do alto e as dezesseis colunas: as de trás só aparecem na coroa
 def col(t,tras=0):
  s=math.sin(t);e=[];f=[]
  for i in range(0,41):
   u=i/40
   if tras and u<.78:continue
   g=(15 if u<.55 else 15-(u-.55)*9)*(.62+.38*abs(math.cos(t)))*(1.25-.5*abs(u-.5));g*= .75 if tras else 1;c=cx+s*raio(u);h=y(u)-(0 if tras else 0);e.append((c-g*(1 if u<.94 else .55),h));f.append((c+g*(1 if u<.94 else .55),h))
  return P('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in e+f[::-1])+'Z','#c9c5bc' if tras else 'url(#cb)',3.8)
 A=[k*math.pi/8 for k in range(-4,5)]
 o+=''.join(col(t+math.pi/16,1) for t in A[:-1])
 o+=f'<ellipse cx="{cx}" cy="{y(.8):.0f}" rx="126" ry="20" fill="url(#br)" stroke-width="4"/>'
 # a cruz nasce na laje do alto, atrás da coluna da frente
 o+=L(f'M{cx} {y(.8):.0f}V44M{cx-27} 78H{cx+27}',T,13)+L(f'M{cx} {y(.81):.0f}V46M{cx-25} 78H{cx+25}','#fff3d4',6)
 o+=''.join(col(t) for t in sorted(A,key=lambda t:-abs(t)))
 o+=R(18,752,964,26,'url(#br)',5)
 return W,790,d,'<g filter="url(#tx)">'+o+'</g>'
def mac():
 d=FIL+G('br','#fffdf6','#e4ded2','#b9b0a4')+G('vd','#6fa9c0','#1f4a66')+G('rm','#ef7d68','#a83434')+G('rk','#a98a6e','#6f5644','#43332c')+G('vg','#8fb36a','#46703f')+G('ag','#a6dcee','#4f9cc4')
 o=''
 # pedra da Boa Viagem, até o mar
 o+=P('M60 860C66 760 96 700 190 668C300 640 420 628 560 628S850 640 960 690C1040 730 1066 800 1070 860Z','url(#rk)',5.4)
 o+=P('M120 706C210 656 380 634 560 634S880 648 984 704C900 690 860 712 800 694C730 676 690 700 620 684C540 668 480 700 410 688C320 676 240 716 120 706Z','url(#vg)',3.6)
 o+=L('M210 730C230 780 200 820 216 858M380 716C410 770 372 810 396 858M600 712C580 770 626 800 604 858M800 722C826 770 790 820 818 858M940 744C950 790 930 820 950 858','#33251f',3.6,.5)
 # espelho d'água na base
 o+='<ellipse cx="560" cy="634" rx="230" ry="20" fill="url(#br)" stroke-width="4"/><ellipse cx="560" cy="632" rx="206" ry="13" fill="url(#ag)" stroke-width="3"/>'
 # corpo: haste que abre em taça
 o+=P('M494 634C502 560 470 500 330 420C240 368 178 330 150 262H970C942 330 880 368 790 420C650 500 618 560 626 634Z','url(#br)',5.6)
 # faixa de janelas inclinada que dá a volta
 o+=P('M146 262C132 244 140 226 156 210H964C980 226 988 244 974 262C900 300 730 318 560 318S220 300 146 262Z','url(#vd)',4.4)
 for i in range(1,18):
  k=-1+i/9;x0=560+k*398;x1=560+k*408;dy=54*(1-k*k)**.5
  o+=L(f'M{x0:.0f} 212L{x1:.0f} {264+dy:.0f}','#f4ead2',3.2,.9)
 o+=P('M126 206C126 176 330 150 560 150S994 176 994 206C994 232 800 246 560 246S126 232 126 206Z','url(#br)',5.4)+L('M300 236C400 244 720 244 820 236','#a59c90',3,.6)+P('M330 158C360 128 450 116 560 116S760 128 790 158Q560 142 330 158Z','url(#br)',5)
 # rampa vermelha em curva
 o+=P('M596 330C700 372 860 366 930 430C978 476 900 530 780 560C720 574 690 596 688 632H636C640 578 690 552 760 534C850 510 906 480 872 452C820 410 690 416 582 362Z','url(#rm)',5)
 o+=L('M604 350C706 384 868 376 932 440C962 470 930 498 880 516','#ffb9a4',4.4)+L('M592 372C690 408 806 408 862 448','#7a2226',3.4,.6)
 return 1120,870,d,'<g filter="url(#tx)">'+o+'</g>'
if __name__=='__main__':
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None),args=['--no-sandbox'])
  for n,f in(('o-masp',masp),('o-pampulha',pampulha),('o-catedral',catedral),('o-mac',mac)):
   if len(sys.argv)>1 and sys.argv[1]not in n:continue
   w,h,d,c=f();g=b.new_page(viewport={'width':w,'height':h});g.set_content(f'<style>body{{margin:0;background:transparent}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" stroke="{T}" stroke-linejoin="round" stroke-linecap="round"><defs>{d}</defs>{c}</svg>');i=Image.open(io.BytesIO(g.screenshot(omit_background=True)));i=i.crop(i.getbbox());i.save(D/f'{n}.webp',quality=88,method=6);print(n,i.size,(D/f'{n}.webp').stat().st_size)
  b.close()
