"""Recalcula docs/ATLAS_INTEGRATED_MANIFEST.json depois de uma mudança intencional.
Uso: python docs/selar_manifesto.py   (requer Pillow)"""
from pathlib import Path
import hashlib,json,re
from PIL import Image
R=Path(__file__).resolve().parents[1];F=R/'docs/ATLAS_INTEGRATED_MANIFEST.json';m=json.loads(F.read_text(encoding='utf-8'))
def inteira(f):
 try:Image.open(f).load();return True
 except Exception:return False
ruins=[f.relative_to(R).as_posix() for f in (R/'assets').rglob('*') if f.is_file() and (f.stat().st_size==0 or f.suffix in('.webp','.png') and not inteira(f))]
if ruins:raise SystemExit('Imagem vazia ou quebrada, gere de novo: '+', '.join(ruins))
sha=lambda p:hashlib.sha256((R/p).read_bytes()).hexdigest()
art={}
for f in sorted((R/'assets/atlas-v5').glob('*.webp')):
 p=f.relative_to(R).as_posix();q=f'assets/atlas-v5/mini/{f.name}';art[f.stem]={'path':p,'sha256':sha(p),'size':list(Image.open(f).size),'mini':q,'mini_sha256':sha(q),'mini_size':list(Image.open(R/q).size)}
m['v5_art']=art
# total do primeiro download, mostrado na barra de atualização
sw=(R/'sw.js').read_text(encoding='utf-8');casca=json.loads(re.search(r'const SHELL=(\[.*?\])',sw,re.S).group(1));casca+=json.loads(re.search(r'const VIDA=(\[.*?\]);',sw,re.S).group(1));peso=sum((R/x).stat().st_size for x in casca)
(R/'sw.js').write_text(re.sub(r'const PESO=\d+','const PESO=%d'%peso,sw),encoding='utf-8')
novos=[p.relative_to(R).as_posix() for d in('capa','vivo') for p in sorted((R/'assets/animum'/d).glob('*.webp'))]+['assets/animum/vivas.js']+['assets/animum/paginas.js','assets/animum/perfil.js','assets/animum/retrato-mais.js','assets/animum/capas-brasil.js','assets/animum/obra/o-masp.webp','assets/animum/obra/o-pampulha.webp','assets/animum/obra/o-catedral.webp','assets/animum/obra/o-mac.webp','assets/animum/medalhao.js','assets/brand/intentio-app-180.png','assets/brand/intentio-app-192.png','assets/brand/intentio-app-512.png','assets/brand/intentio-app-maskable.png','assets/brand/intentio-app-32.png','assets/brand/intentio-app-48.png','assets/brand/intentio-app-64.png','assets/ui/topografia.webp','assets/ui/topografia-m.webp','assets/js/animum-jornada.js','assets/js/animum-avisos.js','assets/js/animum-pecas.js','assets/js/animum-canteiro.js','assets/js/animum-fachada.js','assets/js/animum-gente.js','assets/js/animum-capas.js','assets/js/animum-cenas.js','assets/js/animum-marca.js','assets/brand/intentio.svg','assets/brand/intentio-chama.svg','assets/brand/intentio-aviso.png','assets/brand/intentio-traco.svg','assets/brand/intentio-uma-cor.svg','assets/brand/intentio-selo.png','assets/brand/intentio-compartilhar.png','assets/js/animum-retrato.js','assets/js/animum-janelas.js','assets/js/animum-vida.js','assets/js/animum-player.js',*(f.relative_to(R).as_posix() for f in sorted((R/'assets/animum/cena').glob('*.webp'))),*(f.relative_to(R).as_posix() for d in('atlas-obra','atlas-camadas') for f in sorted((R/'assets'/d).rglob('*.webp'))),'assets/js/animum-cidade.js','assets/js/animum-civitas.js','assets/js/intentio-modo.js',*(f.relative_to(R).as_posix() for f in sorted((R/'assets/vida').glob('*'))),*(f.relative_to(R).as_posix() for f in sorted((R/'assets/atlas-vida').rglob('*.webp'))),*(f.relative_to(R).as_posix() for f in sorted((R/'assets/animum/civ').glob('*.webp'))),*(f.relative_to(R).as_posix() for f in sorted((R/'assets/animum/obra').glob('*.webp'))),*(f.relative_to(R).as_posix() for f in sorted((R/'assets/animum/fundo').glob('*.webp'))),'assets/js/animum-frases.js','assets/js/animum-orgaos.js','assets/js/animum-rumo.js','assets/js/intentio-temas.js','assets/som/aviso.mp3','assets/js/animum-som.js','assets/brand/animum.ico',*('assets/brand/animum-%s.png'%k for k in('32','180','192','512','maskable')),'assets/css/animum.css','assets/css/animum-base.css','assets/js/animum.js','assets/js/animum-ponte.js','assets/fonts/ibm-plex-sans-latin-wght-normal.woff2','assets/fonts/ibm-plex-sans-latin-wght-italic.woff2',*(f.relative_to(R).as_posix() for f in sorted((R/'assets/animum').glob('*.webp')))]
for p in ['assets/css/foco-v5.css','assets/js/foco-v5.js',*novos,*(x for a in art.values() for x in (a['path'],a['mini']))]:m['distribution_sha256'].setdefault(p,'')
for f in sorted((R/'assets/animum').glob('*.webp')):m['distribution_sha256'].setdefault(f.relative_to(R).as_posix(),'')
# arquivos retirados de propósito (camadas antigas) saem do selo
m['distribution_sha256']={p:h for p,h in m['distribution_sha256'].items() if (R/p).exists()}
# desenho que já existia mudou: renova a memória de imagens dos aparelhos, senão eles seguem mostrando o antigo
ARTE=re.compile(r'^assets/(animum|atlas-[a-z0-9-]+|medals|especializacoes|identidades|som|ui/topogra[\w-]*)[/.]?[\w./@-]*\.(webp|svg|png|mp3|js)$')
trocadas=[p for p,h in m['distribution_sha256'].items() if h and ARTE.match(p) and sha(p)!=h]
if trocadas:
 # poucos: entram na lista RENOVA, e o aparelho baixa só eles. Muitos: a memória inteira é trocada
 sw=(R/'sw.js').read_text(encoding='utf-8');lista=sorted(set(json.loads(re.search(r'const RENOVA=(\[.*?\]);',sw,re.S).group(1)))|set(trocadas));v=int(re.search(r'foco-tdah-artes-v(\d+)',sw).group(1))
 if len(lista)>120:v+=1;lista=[]
 sw=re.sub(r'foco-tdah-artes-v\d+',f'foco-tdah-artes-v{v}',sw);sw=re.sub(r'const RENOVA=\[.*?\];',lambda _:'const RENOVA='+json.dumps(lista)+';',sw,flags=re.S);(R/'sw.js').write_text(sw,encoding='utf-8');print(len(trocadas),'desenhos mudaram; memória de imagens v',v,'com',len(lista),'para renovar')
for k in ('distribution_sha256','release_controls'):m[k]={p:sha(p) for p in m[k]}
for p in ('tests/foco_v5.py','tests/animum.py','tests/animum_dados.js','tests/classica/sitecustomize.py'):m['release_controls'][p]=sha(p)
mudou=[p for p,h in m['preserved_files'].items() if sha(p)!=h]
for p in mudou:del m['preserved_files'][p]
F.write_text(json.dumps(m,ensure_ascii=False,indent=1)+'\n',encoding='utf-8');print(len(m['distribution_sha256']),'arquivos selados; alterados intencionalmente:',mudou)
