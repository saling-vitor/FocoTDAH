"""Verify the exact local integrated candidate before any browser tests."""
from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[1]
m=json.loads((ROOT/'docs/ATLAS_INTEGRATED_MANIFEST.json').read_text(encoding='utf-8'))
sha=lambda p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
assert len(m['distribution_sha256'])==209
for p,h in m['distribution_sha256'].items(): assert sha(p)==h, p
for p,h in m['preserved_files'].items(): assert sha(p)==h, p
for p,h in m['release_controls'].items(): assert sha(p)==h, p
r=json.loads(re.search(r'const FINAL_ART=Object.freeze\((\{.*?\})\);',(ROOT/'assets/js/atlas-ui.js').read_text(encoding='utf-8')).group(1))
assert len(r)==114 and r==m['registry']
assert len({x['sha256'] for x in r.values()})==114
assert len({x['master_sha256'] for x in r.values()})==114
assert {p.relative_to(ROOT).as_posix() for p in (ROOT/'assets/atlas-final').glob('*.webp')}=={x['path'] for x in r.values()}
for x in r.values(): assert sha(x['path'])==x['sha256'], x['path']
print('Atlas integration: 209/209 exact distribution SHA-256; 114/114 artwork IDs; '+str(len(m['preserved_files']))+' baseline files unchanged')
