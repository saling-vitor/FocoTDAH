"""Gera assets/atlas-obra: a arte de cada conquista e missão, montada com as obras do Civitas.
Uso: python docs/gerar_medalhas_vida.py [ids] ou, para as placas do Foco e da Semana, python docs/gerar_medalhas_vida.py placas   (requer playwright, numpy e Pillow). Fonte: assets/js/animum-pecas.js
Conquista: ID.webp (cor) e ID-r.webp (esboço). Missão: ID.webp (entregue), ID-r.webp (projeto) e ID-c.webp (projeto em cor).
A conquista é a Horizonte em traço: noite na cor da família, a história da arquitetura em linha de latão, a obra em cor,
o medalhão com o símbolo pintado no alto e o número na placa. A moldura é um friso clássico, grego ou romano conforme a categoria,
em bronze (comum), prata (rara) ou ouro (lendária)."""
import json,io,re,math,random,threading,functools,os,sys
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from PIL import Image
R=Path(__file__).resolve().parents[1];CT=json.load(open(R/'docs/catalogo-vida.json'));S=R/'assets/atlas-vida';(S/'mini').mkdir(parents=True,exist_ok=True);so=set(sys.argv[1:])
class Q(SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/'
js=(R/'assets/js/animum.js').read_text(encoding='utf-8');IC=dict(re.findall(r"(\w+):'(<(?:path|circle|g)[^']*)'",js[js.index('const IC='):js.index('const H=')]))
# categoria: matiz, saturação, ícone e ordem do friso (g grego, r romano)
TEMA={'Sessões':(84,1,'foco','r'),'Tempo':(28,1,'relogio','g'),'Dias distintos':(214,1,'mes','r'),'Assuntos':(264,1,'livro','g'),'Revisões':(348,1,'revisao','r'),'Foco':(304,1,'meta','g'),'Concursos e edital':(212,1,'edital','g'),'Meus erros':(20,1,'erro','g'),'Planejamento':(186,1,'plano','r'),'Rotina e retomada':(158,1,'rotina','r'),'Equilíbrio':(150,1,'balanca','g'),'Missões':(236,1,'missao','r'),'Expedição inicial':(186,1,'perfil','g'),'Territórios avançados':(28,1,'perfil','r'),'Horizontes do atlas':(264,1,'perfil','g'),
'Coleção original':(186,1,'motiva','g'),'Memória':(348,1,'ideia','r'),'Edital':(212,1,'edital','g'),'Aprendizagem ativa':(20,1,'retorno','r'),'Organização':(186,1,'plano','r'),'Autonomia':(150,1,'lanterna','g'),'Campanhas':(210,.45,'bandeira','r'),'Expedições':(210,.45,'jornada','g'),'Lendárias':(40,.35,'trofeu','r')}
CORES={'identity-1':20,'identity-2':160,'identity-3':192,'identity-4':264,'identity-5':26,'identity-6':192,'identity-7':214,'identity-8':160,'identity-9':264,'identity-10':26,'identity-11':192,'identity-12':18,'identity-13':154,'identity-14':214,'identity-15':234,'identity-16':214,'identity-17':352,'identity-18':348,'spec-1':130,'spec-2':350,'spec-3':264,'spec-4':160,'spec-5':302,'spec-6':154,'spec-7':302,'spec-8':302,'spec-9':302,'spec-10':348,'spec-11':350,'spec-12':348,'spec-13':214,'spec-14':214,'spec-15':214,'spec-16':18,'spec-17':18,'spec-18':20,'spec-19':192,'spec-20':192,'spec-21':160,'spec-22':130,'spec-23':154,'spec-24':234,'special-1':214,'special-2':214,'special-3':214,'special-4':214,'special-5':192,'special-6':192,'special-7':192,'special-8':202,'special-9':202,'special-10':202,'special-11':204,'special-12':202}  # matiz próprio das identidades, especializações e especiais, herdado das placas de origem
ICONE=dict(zip([f'identity-{i}' for i in range(1,37)],'o5 o15 fogueira onda nota cadeado lapis o15 perfil onda balanca livro jornada mapa grade livro ritmo historico lapis ciclo sol meta busca o25 volta bandeira tempo jornada mapa busca farol volta busca balanca o25 tempo'.split()))
ICONE.update(zip([f'spec-{i}' for i in range(1,25)],'ritmo ideia padrao volta foco balanca play lapis busca revisao dados retorno edital medalha prova erro historico meta plano ciclo lanterna rotina sol missao'.split()))
ICONE.update(zip([f'special-{i}' for i in range(1,13)],'bandeira mapa trofeu motiva jornada farol fogueira cadeado onda missao tempo mes'.split()))
TEMA={'Começos':(84,1,'play','r'),'Tempo':(28,1,'relogio','g'),'Presença':(214,1,'mes','r'),'Rápidas':(42,1,'ritmo','g'),'Etapas':(18,1,'lapis','r'),'Obras prontas':(264,1,'o25','g'),'Correio':(348,1,'nota','r'),'Fim do dia':(236,1,'fogueira','g'),'Hábitos':(130,1,'ciclo','r'),'Equilíbrio':(186,1,'balanca','g'),'Pausas':(160,1,'onda','r'),'Trabalho':(204,1,'meta','g'),'Casa':(28,1,'o15','r'),'Saúde':(130,1,'sol','g'),'Dinheiro':(48,1,'cadeado','r'),'Pessoas':(350,1,'perfil','g'),'Para mim':(276,1,'motiva','r'),'Seis casas':(210,.45,'grade','r'),'Temporadas':(210,.45,'bandeira','g'),'Voltas':(210,.45,'volta','r'),'Missões':(210,.45,'missao','g'),'A casa':(26,1,'o5','r'),'O bairro':(18,1,'o5','g'),'O jardim':(110,1,'o5','r'),'A oficina':(42,1,'o5','g'),'O caminho':(186,1,'o5','r'),'O horizonte':(236,1,'o5','r')}
CORES={};ICONE=dict(zip([f'identity-{i}' for i in range(1,19)],'o5 o15 lanterna fogueira nota cadeado jornada mapa livro lapis ritmo historico bandeira farol onda busca balanca tempo'.split()))
ROMANA=re.compile('coliseu|panteao|aqueduto|forum|termas|arco-|castelo|cidadela|fortaleza|muralha|basilica');GREGA=re.compile('partenon|grego|templo|academia')
MUNDO='90-partenon 25-torre-de-pisa 90-coliseu 90-notre-dame 50-big-ben 90-taj-mahal 90-torre-eiffel 50-domo-de-florenca 90-castelo 90-sao-basilio 25-arcos-da-lapa 90-santa-sofia 90-piramide-de-kukulcan 50-portao-de-brandemburgo'.split()
SAT=1
hs=lambda h,s,l,a=1:f'hsl({h%360:.0f} {s*SAT:.0f}% {l:.0f}% / {a})'
def img(u,x,y,w,h,e=''):return f'<image href="/{u}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" preserveAspectRatio="none" {e}/>'
MET=[('#5d3517','#c98b50','#f0c795','#8a5429'),('#4c5157','#b9c0c6','#f5f8fa','#7b838a'),('#6e4a12','#dca63e','#ffeab0','#96691d')]
def met(t):a,b,c,d=MET[t];return f'<linearGradient id="me" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{c}"/><stop offset=".28" stop-color="{b}"/><stop offset=".5" stop-color="{d}"/><stop offset=".72" stop-color="{c}"/><stop offset="1" stop-color="{b}"/></linearGradient><linearGradient id="mv" x2="0" y2="1"><stop stop-color="{c}"/><stop offset=".5" stop-color="{b}"/><stop offset="1" stop-color="{d}"/></linearGradient>'
LAT='<linearGradient id="lt" x2="0" y2="1"><stop stop-color="#ffe9b8"/><stop offset=".5" stop-color="#d9ae62"/><stop offset="1" stop-color="#94672b"/></linearGradient>'
def ico(n,x,y,s,cor='#f8e6bd',k='#ffd98a',sw=1.5):return f'<g transform="translate({x-s/2} {y-s/2}) scale({s/24})" fill="none" stroke="{cor}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round">'+IC[n].replace('class="k"',f'fill="{k}" stroke="{k}" stroke-width=".6"').replace('class="f"',f'fill="{cor}"')+'</g>'
_r=random.Random(11);EST=[]
while len(EST)<60:
 p=(_r.randint(118,502),_r.randint(190,450))
 if math.hypot(p[0]-310,p[1]-240)>124 and all(math.hypot(p[0]-a,p[1]-b)>30 for a,b in EST):EST.append(p)
# o símbolo do alto é o medalhão pintado, desenhado por docs/medalhao.js
MEDALHAO=lambda *a:g.evaluate('a=>Medalhao.medalhao(...a)',list(a))
txt=lambda x,y,s,t,c='#2a1a06',a='middle',w=750,e='':f'<text x="{x}" y="{y}" font-family="Archivo" font-size="{s}" font-weight="{w}" fill="{c}" text-anchor="{a}" {e}>{t}</text>'
def placa(n,y=842,w=0):
 w=w or max(112,len(n)*31+56);x=310;return f'<g filter="url(#so)"><path d="M{x-w/2+16} {y-31}H{x+w/2-16}L{x+w/2} {y}L{x+w/2-16} {y+31}H{x-w/2+16}L{x-w/2} {y}Z" fill="url(#mv)" stroke="#120c06" stroke-width="3"/><path d="M{x-w/2+20} {y-24}H{x+w/2-20}L{x+w/2-8} {y}L{x+w/2-20} {y+24}H{x-w/2+20}L{x-w/2+8} {y}Z" fill="none" stroke="#2a1a06" stroke-opacity=".5" stroke-width="1.6"/></g>'+txt(x,y+16,46,n)
def O2(k,x,base,mw,mh,suf,flt='filter="url(#so)"'):
 w,h=SZ[k];z=min(mw/w,mh/h);w*=z;h*=z;return img(f'assets/animum/civ/{k}{suf}.webp',x-w/2,base-h,w,h,flt),w,h
def fila2(L,ch,alt,seed,op):
 r=random.Random(seed);x=54;o=''
 while x<566:k=r.choice(L);w,h=SZ[k];z=alt*r.uniform(.72,1.12)/h;o+=img(f'assets/animum/civ/{k}-risco@2.webp',x,ch-h*z,w*z,h*z);x+=w*z*.95
 return f'<g opacity="{op}">{o}</g>'
def lg(i,*p,x=0):return f'<linearGradient id="{i}" x2="{x}" y2="{0 if x else 1}">'+''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a,c in p)+'</linearGradient>'
def cena(h,t,o,ic,n,sem,lk):
 d=lg('c',(0,'#08080a'),(.42,hs(h,44,10)),(.72,hs(h,50,27)),(1,hs(h+14,56,46)))+lg('ag',(0,hs(h,50,17)),(1,'#070707'))
 HS=[x for x in MUNDO if x!=o]
 ob,w,hh=O2(o,310,748,396,370,'-esb@2' if lk else '@2')
 fl=lambda alt,s,op:fila2(HS,748,alt,s,op)
 b=f'<ellipse cx="310" cy="690" rx="230" ry="190" fill="#ffd98a" opacity=".2" filter="url(#bl)"/>'
 ch=f'<rect x="40" y="746" width="540" height="280" fill="url(#ag)"/><path d="M40 748H580" stroke="#ffdf9c" stroke-width="5"/>'+''.join(f'<path d="M{120+i*7} {770+i*18}H{500-i*7}" stroke="#ffdf9c" stroke-opacity="{.3-i*.04}" stroke-width="2.4" stroke-dasharray="{90-i*9} {26+i*8} 40 18"/>' for i in range(7))
 st=''.join(f'<circle cx="{EST[i][0]}" cy="{EST[i][1]}" r="{1.6+i%3*.8}" fill="#ffeec4" opacity=".75"/>' for i in range(14+t*9))
 return d,f'<rect width="620" height="1024" fill="url(#c)"/>{st}{fl(330,sem,.62)}{fl(210,sem+7,1)}{b}{ch}{ob}{placa(n)}'
I2='M310 81L522 230V795L310 943L98 795V230Z';O2_='M310 27L566 207V818L310 997L54 818V207Z'
MID=[(310,53.9),(544,218.4),(544,806.5),(310,970.1),(76,806.5),(76,218.4)]
def tiles(w,fn,mg=34):
 g=''
 for (x0,y0),(x1,y1) in zip(MID,MID[1:]+MID[:1]):
  L=math.hypot(x1-x0,y1-y0);a=math.degrees(math.atan2(y1-y0,x1-x0));u=L-2*mg
  vert=abs(x0-x1)<1;tr=[(mg,L-mg)] if not vert else [(mg,L/2-82),(L/2+82,L-mg)]
  for p,q in tr:
   n=max(1,round((q-p)/w));k=(q-p)/n/w
   g+=f'<g transform="translate({x0:.1f} {y0:.1f}) rotate({a:.2f})">'+''.join(f'<g transform="translate({p+i*w*k:.2f} 0) scale({k:.4f} 1)">{fn(i,n)}</g>' for i in range(n))+'</g>'
 return g
def esp(cx,cy,r,volt,s=1,a0=0):
 P=[]
 for i in range(int(volt*22)+1):q=i/(volt*22);an=a0+s*q*volt*2*math.pi;R=r*(1-q*.86);P.append((cx+R*math.cos(an),cy+R*math.sin(an)))
 return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)
def dup(d,w,c,esc='#120c06',f='none'):return f'<path d="{d}" fill="{f}" stroke="{esc}" stroke-width="{w+3}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def gema(x,y,rx,ry,h,m=8):
 return f'<g filter="url(#so)"><path d="M{x} {y-ry-m}L{x+rx+m} {y}L{x} {y+ry+m}L{x-rx-m} {y}Z" fill="url(#mv)" stroke="#120c06" stroke-width="3"/>'+f'<path d="M{x} {y-ry}L{x-rx} {y}L{x} {y}Z" fill="{hs(h,62,64)}"/><path d="M{x} {y-ry}L{x+rx} {y}L{x} {y}Z" fill="{hs(h,60,46)}"/><path d="M{x} {y+ry}L{x-rx} {y}L{x} {y}Z" fill="{hs(h,60,36)}"/><path d="M{x} {y+ry}L{x+rx} {y}L{x} {y}Z" fill="{hs(h,62,24)}"/><path d="M{x} {y-ry*.5}L{x+rx*.5} {y}L{x} {y+ry*.5}L{x-rx*.5} {y}Z" fill="#fff" opacity=".2"/><path d="M{x} {y-ry}L{x+rx} {y}L{x} {y+ry}L{x-rx} {y}Z" fill="none" stroke="#120c06" stroke-width="2"/></g>'
def cravo(x,y,h,r=9):return f'<circle cx="{x}" cy="{y}" r="{r+3}" fill="#120c06"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#mv)"/><circle cx="{x}" cy="{y}" r="{r*.45:.1f}" fill="{hs(h,58,34)}"/><circle cx="{x-r*.35:.1f}" cy="{y-r*.4:.1f}" r="{r*.22:.1f}" fill="#fff" opacity=".8"/>'
def aro(h,t,fundo=1):
 g=''
 if fundo:g+=f'<path d="{O2_}{I2}" fill-rule="evenodd" fill="{hs(h,52,15)}"/><path d="{O2_}{I2}" fill-rule="evenodd" fill="url(#ban)"/>'
 else:g+=f'<path d="{O2_}{I2}" fill-rule="evenodd" fill="#0b0a0a" fill-opacity=".82"/>'
 return g
def rims(t):
 return f'<path d="{O2_}" fill="none" stroke="#120c06" stroke-width="20" stroke-linejoin="round"/><path d="{O2_}" fill="none" stroke="url(#me)" stroke-width="{13+t}" stroke-linejoin="round"/><path d="{O2_}" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="1.8" transform="translate(-1.5 -2)"/><path d="{I2}" fill="none" stroke="#120c06" stroke-width="13" stroke-linejoin="round"/><path d="{I2}" fill="none" stroke="url(#me)" stroke-width="{7+t}" stroke-linejoin="round"/><path d="{I2}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.4"/>'
CANT=[(544,218),(544,806),(76,806),(76,218)]
def frontao(y,h,s):
 # frontão grego: cornija, tímpano com pedra e acrotérios
 T=f'transform="translate(310 {y}) scale(1 {s})"'
 return f'<g filter="url(#so)"><g {T}><path d="M0 -46L74 8V22H-74V8Z" fill="url(#mv)" stroke="#120c06" stroke-width="3.4" stroke-linejoin="round"/><path d="M0 -29L46 5H-46Z" fill="{hs(h,56,20)}" stroke="#120c06" stroke-width="2.4" stroke-linejoin="round"/><path d="M-68 14H68" stroke="#120c06" stroke-opacity=".5" stroke-width="2"/>'+''.join(f'<rect x="{x-4}" y="22" width="8" height="8" fill="url(#mv)" stroke="#120c06" stroke-width="1.8"/>' for x in range(-60,61,15))+''.join(f'<path d="M{q*74} 8q{q*2} -15 {-q*9} -17q{-q*5} 6 {-q*2} 9Z" fill="url(#mv)" stroke="#120c06" stroke-width="2.2"/>' for q in(-1,1))+f'<circle cy="-50" r="6.5" fill="url(#mv)" stroke="#120c06" stroke-width="2.4"/></g></g>'+gema(310,y-7*s,8,10,h,3)
def arco(y,h,s):
 # arco romano: aduelas, pedra-chave e impostas
 T=f'transform="translate(310 {y}) scale(1 {s})"';p=lambda r,a:(r*math.cos(a),-r*math.sin(a)+22);o=''
 for i in range(9):
  A,B=math.pi*i/9,math.pi*(i+1)/9;q=[p(62,A),p(62,B),p(36,B),p(36,A)];o+='<path d="M'+'L'.join(f'{x:.1f} {z:.1f}' for x,z in q)+'Z" fill="url(#mv)" stroke="#120c06" stroke-width="2.4" stroke-linejoin="round"/>'
 return f'<g filter="url(#so)"><g {T}><path d="M-36 22A36 36 0 0 1 36 22Z" fill="{hs(h,56,18)}"/>{o}<path d="M-13 -46H13L8 -8H-8Z" fill="url(#mv)" stroke="#120c06" stroke-width="3" stroke-linejoin="round"/>'+''.join(f'<rect x="{x}" y="20" width="34" height="11" rx="2" fill="url(#mv)" stroke="#120c06" stroke-width="2.6"/>' for x in(-66,32))+'</g></g>'+gema(310,y+9*s,11,14,h,4)
def topo(h,t,rom):
 g=''
 for y,s in((54,1),(970,-1)):
  if t==0:g+=gema(310,y,17,22,h,9) if not rom else f'<g filter="url(#so)"><circle cx="310" cy="{y}" r="30" fill="url(#mv)" stroke="#120c06" stroke-width="3"/><circle cx="310" cy="{y}" r="21" fill="{hs(h,56,20)}" stroke="#120c06" stroke-width="2"/></g>'+gema(310,y,9,12,h,3)
  elif t==1:
   if rom:g+=f'<g filter="url(#so)"><circle cx="310" cy="{y}" r="41" fill="url(#mv)" stroke="#120c06" stroke-width="3"/>'+''.join(f'<circle cx="{310+34*math.cos(a):.1f}" cy="{y+34*math.sin(a):.1f}" r="3.3" fill="#fff" fill-opacity=".75" stroke="#120c06" stroke-width="1.4"/>' for a in [2*math.pi*k/18 for k in range(18)])+f'<circle cx="310" cy="{y}" r="26" fill="{hs(h,56,20)}" stroke="#120c06" stroke-width="2.4"/></g>'+gema(310,y,12,16,h,4)
   else:g+=f'<g filter="url(#so)"><path d="M310 {y-44*s}C332 {y-34*s} 352 {y-22*s} 366 {y-2*s}C352 {y+16*s} 332 {y+30*s} 310 {y+44*s}C288 {y+30*s} 268 {y+16*s} 254 {y-2*s}C268 {y-22*s} 288 {y-34*s} 310 {y-44*s}Z" fill="url(#mv)" stroke="#120c06" stroke-width="3"/>'+''.join(dup(esp(310+q*31,y+2*s,13,1.4,q,math.pi if q>0 else 0),2.6,'#3a3f44') for q in(-1,1))+'</g>'+gema(310,y,14,21,h,6)
  else:g+=(arco if rom else frontao)(y+(0 if rom else 2*s),h,s)
 return g
def lados(h,t):
 g=''
 for s in(-1,1):
  x=310+s*240
  if t:g+='<g filter="url(#so)">'+''.join(dup(esp(x-s*3,512+q*76,[0,15,19][t],1.5,-q*s,q*math.pi/2),4,'url(#mv)') for q in(-1,1))+'</g>'
  g+=gema(x+s*8,512,[26,28,32][t],[52,54,60][t],h,9)
  if t==2:g+=''.join(cravo(x+s*8,512+q*92,h,6) for q in(-1,1))
 return g
def friso_grego(h,t):
 a,b,c,d=MET[t]
 if t==0:return 19,lambda i,n:f'<rect x="3" y="-13" width="13" height="19" fill="url(#mv)" stroke="#120c06" stroke-width="2.4"/><path d="M0 13H19" stroke="{b}" stroke-width="3"/>'
 gr=dup('M0 12H30V-12H7V4H19',3.6,b)
 if t==1:return 37,lambda i,n:gr
 return 62,lambda i,n:gr+f'<path d="M47 12C36 6 36 -8 47 -14C58 -8 58 6 47 12Z" fill="{hs(h,56,40)}" stroke="{c}" stroke-width="2.4"/><path d="M47 8V-8" stroke="{c}" stroke-width="2"/><path d="M30 12H62" stroke="{b}" stroke-width="3.6"/>'
def friso_romano(h,t):
 a,b,c,d=MET[t]
 fo=lambda x,s,k=1:f'<path d="M{x} 0C{x+3} {-13*s*k} {x+15} {-15*s*k} {x+23} {-12*s*k}C{x+20} {-3*s*k} {x+11} {2*s*k} {x} 0Z" fill="url(#mv)" stroke="#120c06" stroke-width="2"/><path d="M{x+3} {-2*s*k}L{x+17} {-10*s*k}" stroke="#120c06" stroke-opacity=".5" stroke-width="1.4"/>'
 # comum: festão de louro. rara: guilhochê dos mosaicos. lendária: guilhochê com rosetas esmaltadas
 if t==0:return 17,lambda i,n:f'<path d="M0 0H17" stroke="{b}" stroke-width="3"/>'+fo(0,1)+fo(0,-1)
 gu=dup('M0 -10C11 -10 13 10 24 10S37 -10 48 -10',5,d)+dup('M0 10C11 10 13 -10 24 -10S37 10 48 10',5,b)+dup('M20 -10C24 -10 27 -8 30 -5',5,b)+f'<circle cx="24" r="4.2" fill="{c}" stroke="#120c06" stroke-width="1.8"/><circle cx="0" r="4.2" fill="{c}" stroke="#120c06" stroke-width="1.8"/><circle cx="48" r="4.2" fill="{c}" stroke="#120c06" stroke-width="1.8"/>'
 if t==1:return 48,lambda i,n:gu
 ro='<g transform="translate(66 0)"><circle r="16" fill="url(#mv)" stroke="#120c06" stroke-width="2.6"/>'+''.join(f'<path transform="rotate({k*45})" d="M0 0C-6 -5 -5 -12 0 -13C5 -12 6 -5 0 0Z" fill="{hs(h,58,44)}" stroke="{c}" stroke-width="1.4"/>' for k in range(8))+f'<circle r="4" fill="{c}" stroke="#120c06" stroke-width="1.4"/></g>'
 return 84,lambda i,n:gu+ro
def moldura(h,t,rom):
 w,f=(friso_romano if rom else friso_grego)(h,t);pil=''
 for x,y in CANT:
  k=24+2*(t==2);v=17+3*(t==2)
  if rom:pil+=f'<g filter="url(#so)"><circle cx="{x}" cy="{y}" r="{k-1}" fill="url(#mv)" stroke="#120c06" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{k-9}" fill="{hs(h,56,24)}" stroke="#120c06" stroke-width="2"/></g>'+''.join(f'<path transform="translate({x} {y}) rotate({q*60})" d="M0 0C-5 -4 -4 -11 0 -12C4 -11 5 -4 0 0Z" fill="{MET[t][2]}" stroke="#120c06" stroke-width="1.2"/>' for q in range(6))
  else:
   pil+=f'<g filter="url(#so)"><rect x="{x-k}" y="{y-v}" width="{2*k}" height="{2*v}" rx="3" fill="url(#mv)" stroke="#120c06" stroke-width="3"/>'+(f'<path d="M{x-16} {y-8}H{x+16}M{x-16} {y}H{x+16}M{x-16} {y+8}H{x+16}" stroke="#120c06" stroke-opacity=".45" stroke-width="2"/>' if t<2 else dup(esp(x-12,y,9,1.4,1,0),2,'#6b4711','#0000')+dup(esp(x+12,y,9,1.4,-1,math.pi),2,'#6b4711','#0000'))+'</g>'
 return aro(h,t)+tiles(w,f,40 if t<2 else 46)+rims(t)+pil+lados(h,t)+topo(h,t,rom)
DEF='<filter id="so" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="5" stdDeviation="5" flood-opacity=".55"/></filter><filter id="bl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14"/></filter><linearGradient id="ban" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".18"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".34"/></linearGradient>'
def medalha(id,ca,t,o,n,lk):
 global SAT
 h,SAT,ic,fr=TEMA[ca];h=CORES.get(id,h);ic=ICONE.get(id,ic);rom=True if ROMANA.search(o) else False if GREGA.search(o) else fr=='r'
 d,b=cena(h,t,o,ic,n,sum(map(ord,id))*7,lk)
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 1024" width="620" height="1024" style="display:block"><defs>{DEF}{met(t)}{d}<clipPath id="i"><path d="{I2}"/></clipPath></defs><g style="{"filter:saturate(.5) brightness(.8)" if lk else ""}"><g clip-path="url(#i)">{b}</g>{moldura(h,t,rom)}</g>{MEDALHAO(ic,h,t,"r" if rom else "g",lk,SAT)}</svg>'
# placas do Foco e da Semana: a mesma moldura, mais rica quanto maior o bloco. O chão fica em y=657, onde a obra pisa
PLACA={'5':(17,0,0),'15':(84,0,1),'25':(190,1,0),'50':(264,1,1),'90':(35,2,0),'pausa':(210,0,1)}
ERA={'5':'05-stonehenge 90-piramide 50-zigurate-de-ur 90-piramide-de-kukulcan 15-oca 90-templo-escalonado 05-obelisco'.split(),
'15':'90-partenon 90-coliseu 90-aqueduto 90-panteao 90-arco-monumental 90-forum-romano 90-termas-romanas'.split(),
'25':'90-notre-dame 25-torre-de-pisa 90-castelo 90-catedral-gotica 90-torre-medieval 90-santa-sofia 90-catedral-romanica'.split(),
'50':'50-domo-de-florenca 90-palacio-renascentista 25-villa-rotonda 90-palacio-barroco 50-big-ben 90-basilica 50-portao-de-brandemburgo'.split(),
'90':'90-torre-de-ferro 50-torre-contemporanea 50-edificio-art-deco 50-torre-corporativa-escalonada 90-ponte-pensil 50-edificio-torcido 50-torres-gemeas 50-torre-jardim'.split(),
'pausa':'05-coreto 05-gazebo 15-chale 05-alameda 05-pergolado 15-casa-com-jardim 05-ponte-pedonal'.split()}
def placaFoco(k,parte):
 global SAT
 SAT=1;h,t,rom=PLACA[k];so_=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 1024" width="620" height="1024" style="display:block"><defs>{DEF}{met(t)}{lg("c",(0,hs(h,52,11)),(.5,hs(h,50,25)),(.66,hs(h+8,54,40)))}{lg("ag",(0,hs(h,48,19)),(1,hs(h,52,8)))}<clipPath id="i"><path d="{I2}"/></clipPath></defs>'
 if parte=='moldura':return so_+moldura(h,t,rom)+'</svg>'
 y=657;r=random.Random(h)
 def fila(alt,op,semente,suf='-risco'):
  q=random.Random(semente);x=30;o='';L=[]
  while x<590:
   if not L:L=ERA[k][:];q.shuffle(L)
   n=L.pop();w,a=SZ[n];z=alt*q.uniform(.78,1.1)/a;z=min(z,250/w);o+=img(f'assets/animum/civ/{n}{suf}@2.webp',x,y-a*z,w*z,a*z);x+=w*z*.9
  return f'<g opacity="{op}">{o}</g>'
 st=''.join(f'<circle cx="{a}" cy="{b}" r="{1.6+i%3*.8}" fill="#ffeec4" opacity=".72"/>' for i,(a,b) in enumerate(EST[:24]))
 ceu=lg('c',(0,'#08080a'),(.36,hs(h,42,9)),(.58,hs(h,48,22)),(.65,hs(h+10,54,36)))+lg('ag',(0,hs(h,48,15)),(1,'#070707'))
 so2=re.sub(r'<linearGradient id="(c|ag)".*?</linearGradient>','',so_).replace('<clipPath id="i">',ceu+'<clipPath id="i">')
 return so2+f'<g clip-path="url(#i)"><rect width="620" height="1024" fill="url(#c)"/>{st}{fila(300,.34,h+3)}{fila(185,.62,h+11)}<ellipse cx="310" cy="620" rx="230" ry="150" fill="#ffd98a" opacity=".15" filter="url(#bl)"/><rect x="40" y="{y}" width="540" height="380" fill="url(#ag)"/><path d="M40 {y+1}H580" stroke="#ffdf9c" stroke-width="5"/>'+''.join(f'<path d="M{104+i*5} {y+20+i*11}H{516-i*5}" stroke="#ffdf9c" stroke-opacity="{.26-i*.06:.2f}" stroke-width="2.2" stroke-dasharray="{84-i*12} {30+i*8} 36 20"/>' for i in range(3))+(disco('pausa' if k=='pausa' else 'o'+k,310,330,84) if parte=='luz' else '')+'</g></svg>'
def selo(k,a):
 if not a and k!='vx':return'início'
 if k=='vx':
  n=1
  while 25*n*(n+3)<=a:n+=1
  return f'nível {n}'
 if k in('xp','mTra','mCas','mSau','mDin','mPes','mMim'):
  if k=='foco':a//=60
  return f'{a} min' if a<60 else (f'{a//60}h{a%60}' if a%60 else f'{a//60:,}h'.replace(',','.'))
 return f'{a:,}'.replace(',','.')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None),args=['--no-sandbox']);g=b.new_page(viewport={'width':1000,'height':1100});g.goto(U);g.wait_for_function('window.Animum');g.add_script_tag(path=str(R/'docs/medalhao.js'))
 cat=[[x['id'],x['target'],x['key'],x['category']] for k in('medals','identities','specs','specials') for x in CT[k]]+[['mission-'+x['id'],x['target'],x['key'],x['category'],x['intensity']] for x in CT['missions']]
 HO=dict(vx=0,xp=1/60,count=.5,days=1,rapidas=.08,etapas=.4,projetos=3,cartas=.1,fechos=.25,habitos=.2,varias=1,rest=.15,semana6=6,temporadas=20,returns=4,missionBreadth=2,**{k:1/60 for k in('mTra','mCas','mSau','mDin','mPes','mMim')});rar={}
 for c in cat:
  if c[0][:8]=='identity':n=int(c[0].split('-')[1]);rar[c[0]]='comum' if n<13 else 'rara' if n<25 else 'lend';continue
  if len(c)==4:q=HO[c[2]]*c[1];rar[c[0]]='lend' if q>70 else 'rara' if q>8 or c[0][:7]=='special' else 'comum'
 json.dump(rar,open('/tmp/raridades-vida.json','w'));pec=CT['pecas'];civ=g.evaluate("AnimumCivitas.por");SZ={k:(v['w'],v['h']) for k,v in civ.items()}
 CSS="""@font-face{font-family:Archivo;src:url(/assets/fonts/archivo-latin-wght-normal.woff2);font-weight:200 800}*{box-sizing:border-box}html,body{margin:0;background:transparent!important}@font-face{font-family:A;src:url(/assets/fonts/archivo-latin-wght-normal.woff2);font-weight:100 900}@font-face{font-family:M;src:url(/assets/fonts/ibm-plex-mono-latin-500-normal.woff2)}
 #x{position:relative;width:620px;height:1024px}#x>*{position:absolute}#x img.t{inset:0;width:100%;height:100%}
 #y{position:relative;width:640px;height:640px}.fo{position:absolute;inset:14px;border-radius:16px;overflow:hidden;background:linear-gradient(#ffffff12 2px,#0000 2px) 0 0/44px 44px,linear-gradient(90deg,#ffffff12 2px,#0000 2px) 0 0/44px 44px,radial-gradient(circle at 35% 25%,#235373,#143347);box-shadow:inset 0 0 0 4px #7ba4bb,inset 0 0 0 12px #143347,inset 0 0 0 14px #7ba4bb66}.fe .fo{background:radial-gradient(circle at 50% 38%,#3a3020,#15120d);box-shadow:inset 0 0 0 5px #d9bd8a,inset 0 0 0 13px #15120d,inset 0 0 0 15px #d9bd8a77}
 #y .ch{position:absolute;left:60px;right:60px;top:452px;border-top:4px solid #e3c58a}#y .ob{position:absolute;bottom:184px;left:50%;translate:-50% 0}#y .car{position:absolute;left:52px;right:52px;bottom:50px;height:104px;display:grid;grid-template-columns:1fr auto;align-items:center;border-top:2px dashed #ffffff3a;color:#f3ead2;font:34px/1 M;letter-spacing:-1px}.et{display:flex;gap:20px;padding-left:8px}.et i{width:27px;height:27px;rotate:45deg;border:4px solid #e3c58a}.et .on{background:#e3c58a}
 .cb{position:absolute;right:36px;top:34px;width:130px;height:130px;border-radius:50%;display:grid;place-items:center;rotate:12deg;border:6px double #e3c58a;color:#f3dca4;font:800 19px/1 A;background:#15120dcc}"""
 h=b.new_page(viewport={'width':700,'height':1100},device_scale_factor=1.5);h.goto(U+'manifest.webmanifest');h.set_content('<style>'+CSS+'</style><div id=z></div>')
 def tira(html,arq,mini):
  h.evaluate("async t=>{z.innerHTML=t;await document.fonts.load('750 40px Archivo');await document.fonts.ready;await Promise.all([...document.querySelectorAll('img,image')].map(e=>{const i=new Image();i.src=e.src||e.href.baseVal;return i.decode().catch(()=>{throw Error(i.src)})}))}",html)
  im=Image.open(io.BytesIO(h.locator('#z>*').screenshot(omit_background=True))).convert('RGBA');im.save(S/f'{arq}.webp',quality=84,method=5)
  if mini:im.resize((384,634) if im.height>im.width*1.4 else (384,384),Image.LANCZOS).save(S/f'mini/{arq}.webp',quality=84,method=6)
 if 'placas' in so:
  for k in PLACA:
   h.evaluate("t=>{z.innerHTML=t}",'');tira(placaFoco(k,'moldura'),'../animum/moldura-'+k,0);k=='pausa' or tira(placaFoco(k,'fundo'),'../animum/obra/placa-'+k,0);tira(placaFoco(k,'luz'),'../animum/luz-'+k,0)
  b.close();sys.exit(print('placas prontas'))
 n=0;mis=[c for c in cat if c[0].startswith('mission-')]
 # motor dos símbolos no app: o mesmo desenho, com o mapa de cada medalha
 mapa={}
 for c in cat:
  if c[0].startswith('mission-'):continue
  id,ca=c[0],c[3];h_,sa,ic,fr=TEMA[ca];o_=civ[pec[id][0]]['id'];rom=True if ROMANA.search(o_) else False if GREGA.search(o_) else fr=='r';mapa[id]=[ICONE.get(id,ic),CORES.get(id,h_),['comum','rara','lend'].index(rar[id]),'r' if rom else 'g',sa]
 (R/'assets/vida/medalhao.js').write_text((R/'docs/medalhao.js').read_text(encoding='utf-8')+'Medalhao.mapa('+json.dumps(mapa,ensure_ascii=False,separators=(',',':'))+');\n',encoding='utf-8')
 if 'mapa' in so:b.close();sys.exit(print('mapa pronto'))
 for i,c in enumerate(cat):
  id,alvo,k,ca=c[:4]
  if so and id not in so:continue
  if id.startswith('medal-'):continue  # desde a V18 as medalhas são objetos: docs/gerar_medalhas_conceito.py
  o=civ[pec[id][0]];miss=lambda s:f'{U}assets/animum/civ/{o["id"]}{s}@2.webp'
  if not id.startswith('mission-'):
   for s in('','-r'):tira(medalha(id,ca,['comum','rara','lend'].index(rar[id]),o['id'],selo(k,alvo),bool(s)),id+s,1)
  else:
   z=min(464/o['w'],284/o['h'],2.0);w,a=o['w']*z,o['h']*z;e={'Leve':1,'Regular':2,'Intenso':3}[c[4]];f=mis.index(c)+1
   for s in('','-r','-c'):
    tira(f'<div id=y class="{"" if s else "fe"}"><div class=fo></div><i class=ch></i><img class=ob style="width:{w:.0f}px;height:{a:.0f}px" src="{miss("-risco" if s=="-r" else "")}"><div class=car><span class=et>{"".join(f"<i class={chr(34)}{"on" if j<e else ""}{chr(34)}></i>" for j in range(3))}</span><span>{f:02d}/182</span></div>{"" if s else "<span class=cb>ENTREGUE</span>"}</div>',id+s,1)
  n+=1
 b.close();print(n,'peças')
