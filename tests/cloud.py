"""Isolated browser contract tests. Mock REST is not evidence of a live Supabase session."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import os,json,time,copy
ROOT=Path(__file__).resolve().parents[1]
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=srv.serve_forever,daemon=True).start()
checks=[]
def check(name,ok):
 assert ok,name
 checks.append(name)
rows=[]; calls=[]; owner='11111111-1111-4111-8111-111111111111'
other='22222222-2222-4222-8222-222222222222'
def route(r):
 q=r.request; url=q.url; calls.append((q.method,url))
 headers={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*','Access-Control-Allow-Methods':'GET,POST,OPTIONS'}
 def reply(value,status=200):r.fulfill(status=status,headers=headers,content_type='application/json',body=json.dumps(value))
 if q.method=='OPTIONS':reply({});return
 if '/auth/v1/token' in url:
  f=q.post_data_json
  if f.get('email')=='invalid@example.test':reply({'error':'invalid_grant'},400);return
  uid=other if f.get('email')=='other@example.test' else owner
  reply({'access_token':uid,'refresh_token':'mock-'+uid,'expires_in':3600});return
 if '/auth/v1/user' in url:
  uid=q.headers.get('authorization','').removeprefix('Bearer ')
  reply({'id':uid,'email':'other@example.test' if uid==other else 'foco@example.test'});return
 if '/auth/v1/logout' in url:reply({});return
 if '/rest/v1/foco_cloud_revisions' not in url:reply({},403);return
 uid=q.headers.get('authorization','').removeprefix('Bearer ')
 if q.method=='GET':
  reply([x for x in reversed(rows) if x['user_id']==uid][:1]);return
 data=q.post_data_json
 if data['user_id']!=uid:reply({},403);return
 if any(x['user_id']==uid and x['parent_revision']==data['parent_revision'] for x in rows):reply({},409);return
 row={**data,'revision':len(rows)+1,'created_at':'2026-12-06T23:00:00Z'};rows.append(row);reply([row],201)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
  c=b.new_context(viewport={'width':390,'height':844}); c.route('https://hapyzjfhbobtaellaejv.supabase.co/**',route)
  page=c.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(f'http://127.0.0.1:{srv.server_port}/');page.wait_for_function('!!navigator.serviceWorker.controller')
  page.evaluate("go('settings')");page.locator('[data-final=setting-tab][data-value=data]').click()
  check('local by default',not calls and page.locator('#focoCloudLogin').is_visible())
  c.set_offline(True);page.wait_for_function("document.getElementById('sidebarStorage').dataset.cloudState==='offline'")
  check('unauthenticated offline retains local label',page.locator('#sidebarStorageText').text_content()=='Dados locais' and page.locator('#focoCloudSideMeta').text_content()=='Dados locais disponíveis')
  c.set_offline(False);page.wait_for_function("document.getElementById('sidebarStorage').dataset.cloudState==='idle'")
  def login(email):
   page.locator('#focoCloudEmail').fill(email);page.locator('#focoCloudPassword').fill('synthetic-password');page.locator('#focoCloudLogin button').click()
  login('invalid@example.test');page.wait_for_function("document.querySelector('#focoCloud [role=status]').textContent.includes('HTTP 400')")
  check('invalid login leaves local data intact',len(rows)==0 and page.evaluate("db.settings.goal===180 && localStorage.getItem('meus-mapas-foco.cloud.auth.v1')===null"))
  login('foco@example.test');page.locator('[data-cloud=bind]').wait_for()
  check('authenticated, no upload before opt in',len(rows)==0)
  page.locator('[data-cloud=bind]').click();page.wait_for_function("JSON.parse(localStorage.getItem('meus-mapas-foco.cloud.meta.v1')).revision===1")
  check('first isolated revision',len(rows)==1 and rows[0]['user_id']==owner and rows[0]['payload']['timer'] is None)
  page.wait_for_function("document.getElementById('sidebarStorage').dataset.cloudState==='online'")
  check('connected reference labels',page.locator('#sidebarStorageText').text_content()=='Nuvem conectada' and page.locator('#focoCloudSideMeta').text_content()=='Sincronização ativa')
  page.evaluate("go('home')")
  check('cloud state persists on every route',page.locator('#sidebarStorage').get_attribute('data-cloud-state')=='online')
  page.set_viewport_size({'width':1440,'height':900})
  check('reference cloud mask and two-line geometry',page.locator('.foco-cloud-icon').evaluate("e=>getComputedStyle(e).maskImage.includes('data:image/png;base64')&&e.getBoundingClientRect().width===14") and page.locator('#focoCloudSideMeta').evaluate("e=>getComputedStyle(e).paddingLeft==='22px'"))
  page.evaluate("updateStorage();go('settings')");page.locator('[data-final=setting-tab][data-value=data]').click()
  check('storage refresh retains connected label',page.locator('#sidebarStorageText').text_content()=='Nuvem conectada')
  page.set_viewport_size({'width':390,'height':844})
  c.set_offline(True);page.evaluate("db.settings.goal=200;db.rewards23={enabled:true,feedback:true,visual:true,home:true};db.atlasV3={...FocoAtlasEngine.defaults(),enabled:true};db.atlasV3=FocoAtlasEngine.begin(db,'start',Date.now(),'cloud-fixture');save()")
  check('offline reference status',page.locator('#sidebarStorage').get_attribute('data-cloud-state')=='offline' and page.locator('#focoCloudSideMeta').text_content()=='Alterações salvas neste aparelho')
  check('offline edit queued',page.evaluate("JSON.parse(localStorage.getItem('meus-mapas-foco.cloud.meta.v1')).pending") and len(rows)==1)
  c.set_offline(False);page.wait_for_function("JSON.parse(localStorage.getItem('meus-mapas-foco.cloud.meta.v1')).revision===2")
  check('queue sends on reconnect',len(rows)==2 and rows[1]['parent_revision']==1 and rows[1]['payload']['settings']['goal']==200)
  check('previous snapshot preserved',rows[0]['payload']['settings']['goal']==180)
  check('Atlas snapshot synced without extra XP',rows[1]['payload']['atlasV3']['mission']['id']=='start' and not rows[1]['payload']['sessions'] and page.evaluate('validateBackup(db)&&FocoAtlas.catalog().xp===0'))
  def external(goal):
   remote=copy.deepcopy(rows[-1]);remote['parent_revision']=rows[-1]['revision'];remote['revision']=len(rows)+1;remote['payload']['settings']['goal']=goal
   remote['payload_hash']=page.evaluate("""async v=>{const c=x=>x===null||typeof x!=='object'?JSON.stringify(x):Array.isArray(x)?'['+x.map(c).join(',')+']':'{'+Object.keys(x).sort().map(k=>JSON.stringify(k)+':'+c(x[k])).join(',')+'}';return [...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(c(v))))].map(n=>n.toString(16).padStart(2,'0')).join('')}""",remote['payload'])
   rows.append(remote)
  page.evaluate('db.settings.goal=210;save()');external(220)
  page.locator('[data-cloud=sync]').click();page.locator('[data-cloud=local]').wait_for()
  check('conflict reference status',page.locator('#sidebarStorage').get_attribute('data-cloud-state')=='warn' and page.locator('#focoCloudSideMeta').text_content()=='Revisões diferentes')
  check('conflict does not overwrite either side',len(rows)==3 and rows[-1]['payload']['settings']['goal']==220 and page.evaluate('db.settings.goal===210'))
  page.locator('[data-cloud=local]').click();page.wait_for_function("JSON.parse(localStorage.getItem('meus-mapas-foco.cloud.meta.v1')).revision===4")
  check('local choice appends after latest revision',len(rows)==4 and rows[-1]['parent_revision']==3 and rows[-1]['payload']['settings']['goal']==210 and rows[2]['payload']['settings']['goal']==220)
  page.evaluate('db.settings.goal=230;save()');external(240)
  page.locator('[data-cloud=sync]').click();page.locator('[data-cloud=remote]').wait_for()
  page.locator('[data-cloud=remote]').click();page.wait_for_function("db.settings.goal===240 && JSON.parse(localStorage.getItem('meus-mapas-foco.cloud.meta.v1')).revision===5")
  check('remote choice restores with recovery copy',len(rows)==5 and page.evaluate("Object.keys(localStorage).filter(k=>k.startsWith('meus-mapas-foco.cloud.recovery.')).some(k=>JSON.parse(localStorage.getItem(k)).settings.goal===230)"))
  external(250);page.locator('[data-cloud=sync]').click();page.wait_for_function("db.settings.goal===250 && JSON.parse(localStorage.getItem('meus-mapas-foco.cloud.meta.v1')).revision===6")
  check('clean local replica adopts remote revision',len(rows)==6)
  check('Atlas state preserved by remote restore',page.evaluate("db.atlasV3.enabled&&db.atlasV3.mission.run==='cloud-fixture'&&validateBackup(db)"))
  seed=page.evaluate("Object.fromEntries([KEY,'meus-mapas-foco.cloud.auth.v1','meus-mapas-foco.cloud.meta.v1'].map(k=>[k,localStorage.getItem(k)]))")
  page.locator('[data-cloud=logout]').click();page.locator('#focoCloudLogin').wait_for()
  check('logout resets reference status',page.locator('#sidebarStorageText').text_content()=='Dados locais' and page.locator('#focoCloudSideMeta').text_content()=='Entre para sincronizar')
  check('logout preserves records',page.evaluate("db.settings.goal===250"))
  login('other@example.test');page.wait_for_function("document.querySelector('#focoCloud [role=status]').textContent.includes('outra conta')")
  check('other account cannot upload bound profile',len(rows)==6 and page.evaluate("localStorage.getItem('meus-mapas-foco.cloud.auth.v1')===null"))
  check('other app table never accessed',all('/rest/v1/' not in u or '/rest/v1/foco_cloud_revisions' in u for _,u in calls))
  # Separate browser profiles, same synthetic account. Both record offline.
  profiles=[]
  for label in ['A','B']:
   device=b.new_context(viewport={'width':390,'height':844})
   device.route('https://hapyzjfhbobtaellaejv.supabase.co/**',route)
   device.add_init_script("if(location.protocol==='http:'&&location.hostname==='127.0.0.1'&&!sessionStorage.getItem('fo-seeded')){for(const [k,v] of Object.entries("+json.dumps(seed)+"))localStorage.setItem(k,v);sessionStorage.setItem('fo-seeded','1')}")
   p2=device.new_page();p2.on('pageerror',lambda e:errors.append(str(e)))
   p2.goto(f'http://127.0.0.1:{srv.server_port}/');p2.wait_for_function('!!navigator.serviceWorker.controller')
   p2.evaluate("go('settings')");p2.locator('[data-final=setting-tab][data-value=data]').click()
   device.set_offline(True)
   p2.evaluate("""label=>{db.sessions.push({id:'device-'+label,date:today(),created:Date.now(),seconds:90,course:'',topic:'',label:'Offline '+label,manual:false,daySeconds:[[today(),90]]});save()}""",label)
   check('FO05 independent offline session '+label,p2.evaluate("db.sessions.length===1&&validateBackup(db)&&JSON.parse(localStorage.getItem('meus-mapas-foco.cloud.meta.v1')).pending"))
   profiles.append((device,p2))
  first,pa=profiles[0];second,pb=profiles[1]
  first.set_offline(False)
  pa.wait_for_function("JSON.parse(localStorage.getItem('meus-mapas-foco.cloud.meta.v1')).revision===7")
  second.set_offline(False);pb.locator('[data-cloud=remote]').wait_for()
  check('FO05 two-profile collision stops silent overwrite',len(rows)==7 and rows[-1]['payload']['sessions'][0]['id']=='device-A' and pb.evaluate("db.sessions[0].id==='device-B'"))
  pb.locator('[data-cloud=remote]').click()
  pb.wait_for_function("db.sessions[0]?.id==='device-A'")
  check('FO29 remote selection retains conflicting local session',pb.evaluate("Object.keys(localStorage).filter(k=>k.startsWith('meus-mapas-foco.cloud.recovery.')).some(k=>JSON.parse(localStorage.getItem(k)).sessions.some(s=>s.id==='device-B'&&s.seconds===90))"))
  check('FO05 cloud retains exact day allocation',rows[-1]['payload']['sessions'][0]['daySeconds'][0][1]==90)
  # The first edit after adopting a remote revision must not be classified as stale.
  second.set_offline(True)
  pb.evaluate("db.notes.push({id:'after-restore',text:'After restore',date:today()});save()")
  check('AF28 first edit after remote restore persists',pb.evaluate("db.notes.some(n=>n.id==='after-restore')&&JSON.parse(localStorage.getItem(KEY)).notes.some(n=>n.id==='after-restore')&&db.sessions[0].id==='device-A'") and pb.evaluate("Object.keys(localStorage).filter(k=>k.startsWith(AF_SESSION_RECOVERY)).some(k=>{const p=JSON.parse(localStorage.getItem(k));return validateBackup(p)&&p.sessions.some(s=>s.id==='device-A'&&s.seconds===90)})"))
  pb.reload(wait_until='domcontentloaded')
  pb.wait_for_function("typeof db!=='undefined'&&db.notes.some(n=>n.id==='after-restore')")
  check('AF28 first edit survives offline reload',pb.evaluate("db.sessions.length===1&&db.sessions[0].id==='device-A'&&validateBackup(db)"))
  check('AF28 displaced session recovery retained',pb.evaluate("Object.keys(localStorage).filter(k=>k.startsWith('meus-mapas-foco.cloud.recovery.')).some(k=>JSON.parse(localStorage.getItem(k)).sessions.some(s=>s.id==='device-B'))"))

  for device,_ in profiles:device.close()
  check('no runtime errors',not errors)
  c.close();b.close()
finally:srv.shutdown()
print(f'Cloud browser mock: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
