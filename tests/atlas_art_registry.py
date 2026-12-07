"""Fail closed on art registration, integrity, coverage and cache inconsistency."""
from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[1]
def read(p):return (ROOT/p).read_text(encoding='utf-8')
s=read('assets/js/atlas-catalog.js');c=json.loads(s[s.index('{'):s.rindex('}')+1])
items=[x for k in ('medals','identities','specs','specials') for x in c[k]]
plan=json.loads(read('docs/atlas_art_catalog.json'))['items']
assert len(items)==len(plan)==114
assert len({x['id'] for x in items})==114
assert all(x['filename']==('MMF_ATLAS_'+x['id'].split('-')[0].upper()+'_'+x['id'].split('-')[1].zfill(2)+'.png') for x in plan)
assert len({x['filename'] for x in plan})==114
assert [(x['id'],x['name'],x['family'],x['category'],x['key'],x['target']) for x in items]==[(x['id'],x['name'],x['family'],x['category'],x['key'],x['target']) for x in plan]
registry=json.loads(re.search(r'const FINAL_ART=Object.freeze\((\{.*?\})\);',read('assets/js/atlas-ui.js')).group(1))
cache=json.loads(re.search(r'const FINAL_ART_FILES=(\[.*?\]);',read('sw.js')).group(1))
assert set(registry)<=set(x['id'] for x in items)
assert set(cache)=={v['path'] for v in registry.values()} and len(cache)==len(registry)
assert len({v['master_sha256'] for v in registry.values()})==len(registry)
assert len({v['sha256'] for v in registry.values()})==len(registry)
for ident,v in registry.items():
    assert v['path']=='assets/atlas-final/'+ident+'.webp'
    data=(ROOT/v['path']).read_bytes()
    assert data[:4]==b'RIFF' and data[8:12]==b'WEBP'
    assert hashlib.sha256(data).hexdigest()==v['sha256']
    assert re.fullmatch('[0-9a-f]{64}',v['master_sha256'])
    assert max(v['web_size'])<=1024
actual={str(p.relative_to(ROOT)).replace('\\','/') for p in (ROOT/'assets/atlas-final').glob('*.webp')}
assert actual==set(cache)
print(f'Atlas art registry: 114/114 catalog IDs; {len(registry)} approved assets; {114-len(registry)} pending; {95+len(registry)} distribution hashes')
