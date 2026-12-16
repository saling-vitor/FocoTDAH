"""One-time, checksum-locked import of the user's 52 mission PNGs. Never changes study data."""
from pathlib import Path
import hashlib,json,re,io,time,concurrent.futures
import requests
from PIL import Image
R=Path(__file__).resolve().parents[1]
def read(p): return (R/p).read_text(encoding='utf-8')
def write(p,s): (R/p).write_text(s,encoding='utf-8')
def sha(b): return hashlib.sha256(b).hexdigest()
mp='docs/ATLAS_INTEGRATED_MANIFEST.json'
manifest=json.loads(read(mp))
for section in ('distribution_sha256','preserved_files','release_controls'):
    for path,digest in manifest[section].items():
        assert sha((R/path).read_bytes())==digest,('baseline integrity',path)
sources=json.loads(read('tools/mission-drive-sources.json'))
cat=json.loads(read('assets/js/atlas-catalog.js').split('globalThis.FocoAtlasCatalog = ',1)[1].strip().removesuffix(';'))
assert len(sources)==52 and [(s['id'],s['name']) for s in sources]==[(m['id'],m['name']) for m in cat['missions']]
assert len({s['drive_id'] for s in sources})==52
def convert(s):
    original=None
    for attempt in range(4):
        try:
            url=('https://drive.usercontent.google.com/download' if attempt%2==0 else 'https://drive.google.com/uc')
            with requests.get(url,params={'id':s['drive_id'],'export':'download','confirm':'t'},timeout=(25,120),stream=True) as response:
                response.raise_for_status()
                b=bytearray()
                for chunk in response.iter_content(262144):
                    b.extend(chunk)
                    if len(b)>s['source_bytes']: raise ValueError('Unexpected size')
            if len(b)!=s['source_bytes'] or sha(b)!=s['source_sha256']:
                raise ValueError('Source bytes or SHA-256 differ from inspected original')
            original=bytes(b)
            break
        except Exception as exc:
            print(f"{s['id']}: retry {attempt+1}: {type(exc).__name__}",flush=True)
            time.sleep(2**attempt)
    assert original is not None,('download failed',s['id'])
    im=Image.open(io.BytesIO(original)).convert('RGBA')
    assert im.size==(2048,2048)
    l,t,r,b=im.getchannel('A').point(lambda a:255 if a>128 else 0).getbbox()
    margin=round(max(r-l,b-t)*.04)
    box=(max(0,l-margin),max(0,t-margin),min(2048,r+margin),min(2048,b+margin))
    crop=im.crop(box)
    crop.thumbnail((610,610),Image.Resampling.LANCZOS)
    canvas=Image.new('RGBA',(640,640))
    canvas.paste(crop,((640-crop.width)//2,(640-crop.height)//2))
    path='assets/atlas-missions/'+s['id']+'.webp'
    dst=R/path
    dst.parent.mkdir(parents=True,exist_ok=True)
    canvas.save(dst,'WEBP',quality=83,method=0,alpha_quality=100)
    with Image.open(dst) as out:
        assert out.format=='WEBP' and out.size==(640,640) and out.mode=='RGBA'
        assert out.getchannel('A').getextrema()==(0,255)
    data=dst.read_bytes()
    print(f"{s['id']}: source verified, {len(data)} WebP bytes",flush=True)
    return {k:v for k,v in s.items() if k!='drive_id'}|{'source_size':[2048,2048],'path':path,'sha256':sha(data),'bytes':len(data),'web_size':[640,640],'crop':list(box)}
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
    records=list(pool.map(convert,sources))
assert len({r['sha256'] for r in records})==52
newdoc='docs/ATLAS_MISSIONS_DRIVE_MANIFEST.json'
write(newdoc,json.dumps({'count':52,'source_bytes':sum(r['source_bytes'] for r in records),'web_bytes':sum(r['bytes'] for r in records),'processing':'WebP RGBA 640x640; proportional crop, original artwork preserved; no redraw','missions':records},ensure_ascii=False,indent=2)+'\n')
changed=set()
def replace(p,a,b):
    s=read(p)
    assert a in s,(p,a)
    write(p,s.replace(a,b));changed.add(p)
def append(p,s):
    write(p,read(p)+s);changed.add(p)
replace('assets/js/atlas-ui.js',"assets/atlas-rev07/missions/'+html(id)+'.svg","assets/atlas-missions/'+html(id)+'.webp")
append('assets/css/atlas.css','\n/* R04: the 52 original Drive artworks, without a second artificial frame. */\n.atlas-mission-icon:has(.atlas-mission-art){width:76px;height:76px;border:0;background:transparent;border-radius:0;overflow:hidden}.atlas-mission-icon .atlas-mission-art{max-width:none;max-height:none;width:100%;height:100%;object-fit:contain}.atlas-mission-tile .atlas-mission-icon:has(.atlas-mission-art){width:108px;height:108px}.atlas-mission-tile>.row.between{align-items:flex-start}.atlas-home-mission{align-items:center}.atlas-event-art .atlas-mission-art{width:42px;height:42px;object-fit:contain}\n@media(max-width:600px){.atlas-mission-icon:has(.atlas-mission-art){width:64px;height:64px}.atlas-mission-tile .atlas-mission-icon:has(.atlas-mission-art){width:64px;height:64px}}\n')
paths=[r['path'] for r in records]
replace('sw.js','4.0-integrado-rc1-r3','4.0-integrado-rc1-r4-missoes')
replace('sw.js','"assets/js/preparation-ui.js"]).map', '"assets/js/preparation-ui.js",'+','.join(json.dumps(p) for p in paths)+']).map')
for p in ['index.html','assets/js/pwa.js','tests/update.py','tests/shell.py']:
    replace(p,'4.0 RC1','4.0 RC1 R04')
for p in ['tests/pwa.py','tests/update.py']:
    replace(p,'4.0-integrado-rc1-r3','4.0-integrado-rc1-r4-missoes')
replace('tests/live.py','assert len(paths)==566 and len(set(paths))==566','assert len(paths)==566 and len(set(paths))==566\npaths.extend(x["path"] for x in json.loads((ROOT/"'+newdoc+'").read_text(encoding="utf-8"))["missions"])\nassert len(paths)==618 and len(set(paths))==618')
replace('tests/atlas_integration_manifest.py','==566','==618')
replace('tests/atlas_integration_manifest.py','566/566 exact distribution','618/618 exact distribution')
append('tests/atlas_integration_manifest.py','\nmission_art=json.loads((ROOT/"'+newdoc+'").read_text(encoding="utf-8"))["missions"]\nassert len(mission_art)==52 and len({x["sha256"] for x in mission_art})==52\nassert {(x["id"],x["name"]) for x in mission_art}=={(x["id"],x["name"]) for x in rev["missions"]}\nassert {x["path"] for x in mission_art}=={p.relative_to(ROOT).as_posix() for p in (ROOT/"assets/atlas-missions").glob("*.webp")}\nfor x in mission_art: assert sha(x["path"])==x["sha256"]==m["distribution_sha256"][x["path"]],x["id"]\nprint("52/52 Drive mission artworks verified; all original REV07 assets retained")\n')
anchor="   assert page.locator('#atlasPanel .atlas-mission-tile img.atlas-mission-art').count()>0"
replace('tests/atlas_integrated_art.py',anchor,anchor+'''
   while page.locator('#atlasPanel [data-atlas=mission-more]').count():page.locator('#atlasPanel [data-atlas=mission-more]').click()
   tiles=page.locator('#atlasPanel .atlas-mission-tile img.atlas-mission-art')
   mission_art=json.loads((ROOT/'docs/ATLAS_MISSIONS_DRIVE_MANIFEST.json').read_text(encoding='utf-8'))['missions']
   expected={x['path'] for x in mission_art}
   assert tiles.count()==52
   assert set(tiles.evaluate_all("(imgs)=>imgs.map(i=>i.getAttribute('src'))"))==expected
   for start in range(0,52,12):
    assert page.evaluate("""async paths=>{const loaded=await Promise.all(paths.map(async p=>{const i=new Image();i.src=p;await i.decode();return i.naturalWidth===640&&i.naturalHeight===640}));return loaded.every(Boolean)}""",[x['path'] for x in mission_art[start:start+12]])
   for w in (320,390,820,1440):
    page.set_viewport_size({'width':w,'height':900})
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
    assert tiles.evaluate_all("(imgs)=>imgs.every(i=>{const r=i.getBoundingClientRect(),b=i.parentElement.getBoundingClientRect();return r.width>=60&&r.height>=60&&r.width<=b.width+1&&r.height<=b.height+1})")
   page.set_viewport_size({'width':1440,'height':900})
   checks.append(f'52/52 Drive mission artworks decoded {"offline" if offline else "online"}')
''')
replace('.github/workflows/pages.yml','branches: [main, v4-integrado-rc1]','branches: [main, v4-integrado-rc1, v4-missoes-drive]')
replace('.github/workflows/pages.yml','Verify 566 files, 352 REV07 SVGs and 114 final arts','Verify 618 files, 352 REV07 SVGs, 114 final arts and 52 mission artworks')
append('README.md','\n## V4.0 RC1 R04 — arte das missões\n\nAs 52 missões utilizam as artes fornecidas pelo autor, em WebP transparente de 640×640, armazenadas no próprio aplicativo e no cache offline. O catálogo, os critérios e os registros permanecem inalterados; os SVGs REV07 anteriores foram preservados.\n')
write('CHANGELOG.md','# V4.0 RC1 R04 — artes das missões\n\n- 52 artes fornecidas pelo autor, com associação individual ao catálogo e verificação SHA-256.\n- Exibição ampliada no catálogo, missão atual, recomendação e tela Hoje.\n- Recursos locais e offline; nenhuma alteração de critérios, conquistas ou dados de estudo.\n\n'+read('CHANGELOG.md'));changed.add('CHANGELOG.md')
for r in records:manifest['distribution_sha256'][r['path']]=r['sha256']
changed.add(newdoc)
for p in sorted(changed):
    digest=sha((R/p).read_bytes())
    if p in manifest['distribution_sha256']:manifest['distribution_sha256'][p]=digest
    else:manifest['release_controls'][p]=digest
    manifest['preserved_files'].pop(p,None)
assert len(manifest['distribution_sha256'])==618
write(mp,json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('52/52 original SHA-256 confirmed; 52 optimized artworks; 618 distribution resources',flush=True)
