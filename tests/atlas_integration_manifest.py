"""Verify the exact local integrated candidate before any browser tests."""
from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[1]
m=json.loads((ROOT/'docs/ATLAS_INTEGRATED_MANIFEST.json').read_text(encoding='utf-8'))
sha=lambda p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
assert len(m['distribution_sha256'])==664
for p,h in m['distribution_sha256'].items(): assert sha(p)==h, p
for p,h in m['preserved_files'].items(): assert sha(p)==h, p
for p,h in m['release_controls'].items(): assert sha(p)==h, p
r=json.loads(re.search(r'const FINAL_ART=Object.freeze\((\{.*?\})\);',(ROOT/'assets/js/atlas-ui.js').read_text(encoding='utf-8')).group(1))
assert len(r)==114 and r==m['registry']
assert len({x['sha256'] for x in r.values()})==114
assert len({x['master_sha256'] for x in r.values()})==114
assert {p.relative_to(ROOT).as_posix() for p in (ROOT/'assets/atlas-final').glob('*.webp')}=={x['path'] for x in r.values()}
for x in r.values(): assert sha(x['path'])==x['sha256'], x['path']
rev=json.loads((ROOT/'docs/ATLAS_REV07_ART_MANIFEST.json').read_text(encoding='utf-8'))
assert len(rev['artworks'])==150 and len(rev['missions'])==52 and len(rev['sha256'])==352
assert len({x['id'] for x in rev['artworks']})==150 and len({x['id'] for x in rev['missions']})==52
assert {p.relative_to(ROOT).as_posix() for p in (ROOT/'assets/atlas-rev07').rglob('*.svg')}==set(rev['sha256'])
for path,h in rev['sha256'].items(): assert sha(path)==h==m['distribution_sha256'][path],path
source_ids={x['id']:x.get('source_id',x['id']) for x in rev['artworks']}
source={('MISSOES/'+path.split('/')[-1] if '/missions/' in path else 'SVG/'+source_ids[path.split('/')[-2]]+'/'+path.split('/')[-1]):h for path,h in rev['sha256'].items()}
assert hashlib.sha256(''.join(p+':'+source[p]+'\n' for p in sorted(source)).encode()).hexdigest()==rev['source_digest']=='65ed64da5b48afe1a245084330f9195dcc3652d932d8bee054690ed942b809ec'
print('Atlas integration: 664/664 exact distribution SHA-256; 352/352 REV07 SVGs; 114/114 previous artwork IDs; '+str(len(m['preserved_files']))+' baseline files unchanged')

mission_art=json.loads((ROOT/"docs/ATLAS_MISSIONS_DRIVE_MANIFEST.json").read_text(encoding="utf-8"))["missions"]
assert len(mission_art)==52 and len({x["sha256"] for x in mission_art})==52
assert {(x["id"],x["name"]) for x in mission_art}=={(x["id"],x["name"]) for x in rev["missions"]}
assert {x["path"] for x in mission_art}=={p.relative_to(ROOT).as_posix() for p in (ROOT/"assets/atlas-missions").glob("*.webp")}
for x in mission_art: assert sha(x["path"])==x["sha256"]==m["distribution_sha256"][x["path"]],x["id"]
print("52/52 Drive mission artworks verified; all original REV07 assets retained")

# The current identity art is a separate, complete, immutable layer; retain every older registry and SVG.
identity=json.loads(re.search(r'const IDENTITY_ART=Object.freeze\((\{.*?\})\);',(ROOT/'assets/js/atlas-ui.js').read_text(encoding='utf-8')).group(1))
assert identity==m['identity_art'] and set(identity)=={f'identity-{i}' for i in range(1,19)}
assert len({x['sha256'] for x in identity.values()})==18 and len({x['master_sha256'] for x in identity.values()})==18
assert {p.relative_to(ROOT).as_posix() for p in (ROOT/'assets/atlas-identities-new').glob('*.webp')}=={x['path'] for x in identity.values()}
for k,x in identity.items():
 assert x['id']==k and x['path']==f'assets/atlas-identities-new/{k}.webp' and x['web_size']==[620,1024]
 assert sha(x['path'])==x['sha256']==m['distribution_sha256'][x['path']] and (ROOT/x['path']).stat().st_size==x['bytes']
print('18/18 current identities verified; original identities and archives retained')

medals=json.loads(re.search(r'const MEDAL_ART=Object.freeze\((\{.*?\})\);',(ROOT/'assets/js/atlas-ui.js').read_text(encoding='utf-8')).group(1))
assert medals==m['medal_art'] and set(medals)=={f'medal-{i}' for i in range(1,23)}
assert len({x['master_sha256'] for x in [*identity.values(),*medals.values()]})==40
assert {p.relative_to(ROOT).as_posix() for p in (ROOT/'assets/atlas-medals-new').glob('*.webp')}=={x['path'] for x in medals.values()}
for k,x in medals.items():
 assert x['id']==k and x['path']==f'assets/atlas-medals-new/{k}.webp' and x['web_size']==[620,1024]
 assert sha(x['path'])==x['sha256']==m['distribution_sha256'][x['path']] and (ROOT/x['path']).stat().st_size==x['bytes']
print('22/22 current medals verified; 40/40 distinct supplied artworks integrated')
