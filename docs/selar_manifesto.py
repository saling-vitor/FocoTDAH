"""Recalcula docs/ATLAS_INTEGRATED_MANIFEST.json depois de uma mudança intencional.
Uso: python docs/selar_manifesto.py   (requer Pillow)"""
from pathlib import Path
import hashlib,json,re
from PIL import Image
R=Path(__file__).resolve().parents[1];F=R/'docs/ATLAS_INTEGRATED_MANIFEST.json';m=json.loads(F.read_text(encoding='utf-8'))
sha=lambda p:hashlib.sha256((R/p).read_bytes()).hexdigest()
art={}
for f in sorted((R/'assets/atlas-v5').glob('*.webp')):
 p=f.relative_to(R).as_posix();q=f'assets/atlas-v5/mini/{f.name}';art[f.stem]={'path':p,'sha256':sha(p),'size':list(Image.open(f).size),'mini':q,'mini_sha256':sha(q),'mini_size':list(Image.open(R/q).size)}
m['v5_art']=art
novos=['assets/css/animum.css','assets/css/animum-base.css','assets/js/animum.js','assets/js/animum-ponte.js','assets/fonts/ibm-plex-sans-latin-wght-normal.woff2','assets/fonts/ibm-plex-sans-latin-wght-italic.woff2',*(f.relative_to(R).as_posix() for f in sorted((R/'assets/animum').glob('*.webp')))]
for p in ['assets/css/foco-v5.css','assets/js/foco-v5.js',*novos,*(x for a in art.values() for x in (a['path'],a['mini']))]:m['distribution_sha256'].setdefault(p,'')
for k in ('distribution_sha256','release_controls'):m[k]={p:sha(p) for p in m[k]}
for p in ('tests/foco_v5.py','tests/animum.py','tests/animum_dados.js','tests/classica/sitecustomize.py'):m['release_controls'][p]=sha(p)
mudou=[p for p,h in m['preserved_files'].items() if sha(p)!=h]
for p in mudou:del m['preserved_files'][p]
F.write_text(json.dumps(m,ensure_ascii=False,indent=1)+'\n',encoding='utf-8');print(len(m['distribution_sha256']),'arquivos selados; alterados intencionalmente:',mudou)
