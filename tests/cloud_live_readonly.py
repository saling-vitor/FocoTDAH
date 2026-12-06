"""Read-only checks of the actual Supabase endpoint; no credentials, accounts or records created."""
from pathlib import Path
import urllib.request,urllib.error,re,json
ROOT=Path(__file__).resolve().parents[1]
js=(ROOT/'assets/js/cloud.js').read_text()
url,key=re.search(r'const URL=("[^"]+"),PUBLIC_KEY=("[^"]+")',js).groups()
url,key=json.loads(url),json.loads(key)
assert url=='https://hapyzjfhbobtaellaejv.supabase.co' and key.startswith('sb_publishable_')
def get(path,token=None):
 h={'apikey':key,'Accept':'application/json'}
 if token:h['Authorization']='Bearer '+token
 req=urllib.request.Request(url+path,headers=h,method='GET')
 try:
  with urllib.request.urlopen(req,timeout=20) as res:return res.status
 except urllib.error.HTTPError as e:return e.code
assert get('/auth/v1/health')==200,'Real Auth health endpoint unavailable'
assert get('/auth/v1/user','invalid-foco-r4-test-token') in (401,403),'Invalid token was not rejected'
assert get('/rest/v1/foco_cloud_revisions?select=revision&limit=1') in (401,403),'Anonymous table access not denied'
print('Cloud live read-only: 3/3 checks passed (health, invalid token, anonymous denial); no valid user login tested')
