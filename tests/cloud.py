"""Isolated browser contract tests. Mock REST is not evidence of a live Supabase session."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import os,json,time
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
  f=q.post_data_json; uid=other if f.get('email')=='other@example.test' else owner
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
  def login(email):
   page.locator('#focoCloudEmail').fill(email);page.locator('#focoCloudPassword').fill('synthetic-password');page.locator('#focoCloudLogin button').click()
  login('foco@example.test');page.locator('[data-cloud=bind]').wait_for()
  check('authenticated, no upload before opt in',len(rows)==0)
  page.locator('[data-cloud=bind]').click();page.wait_for_function("JSON.parse(localStorage.getItem('meus-mapas-foco.cloud.meta.v1')).revision===1")
  check('first isolated revision',len(rows)==1 and rows[0]['user_id']==owner and rows[0]['payload']['timer'] is None)
  c.set_offline(True);page.evaluate("db.settings.goal=200;save()")
  check('offline edit queued',page.evaluate("JSON.parse(localStorage.getItem('meus-mapas-foco.cloud.meta.v1')).pending") and len(rows)==1)
  c.set_offline(False);page.wait_for_function("JSON.parse(localStorage.getItem('meus-mapas-foco.cloud.meta.v1')).revision===2")
  check('queue sends on reconnect',len(rows)==2 and rows[1]['parent_revision']==1 and rows[1]['payload']['settings']['goal']==200)
  check('previous snapshot preserved',rows[0]['payload']['settings']['goal']==180)
  page.locator('[data-cloud=logout]').click();page.locator('#focoCloudLogin').wait_for()
  check('logout preserves records',page.evaluate("db.settings.goal===200"))
  login('other@example.test');page.wait_for_function("document.querySelector('#focoCloud [role=status]').textContent.includes('outra conta')")
  check('other account cannot upload bound profile',len(rows)==2 and page.evaluate("localStorage.getItem('meus-mapas-foco.cloud.auth.v1')===null"))
  check('other app table never accessed',all('/rest/v1/' not in u or '/rest/v1/foco_cloud_revisions' in u for _,u in calls))
  check('no runtime errors',not errors)
  c.close();b.close()
finally:srv.shutdown()
print(f'Cloud browser mock: {len(checks)}/{len(checks)} checks passed')
print('\n'.join(checks))
