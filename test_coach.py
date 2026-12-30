import json,os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME_BIN'),args=['--disable-gpu'])
 t=b.new_page(viewport={'width':390,'height':860})
 t.set_default_timeout(4500)
 errors=[];t.on('pageerror',lambda e:errors.append(str(e)))
 for i in (1,2,3,4):
  t.goto(Path(__file__).with_name('Coach-Trial.html').resolve().as_uri())
  t.fill('#a','Synthetic A');t.fill('#b','Synthetic B');t.select_option('#role','Automated test');t.select_option('#order',str(i));t.click('#begin button')
  for j in [0,1]:
   assert t.inner_text('#task')=='Start to reveal the assignment.'
   t.click('#start');t.click('#opened');t.click('#first')
   t.select_option('#decision','Pair located' if j==0 else 'Inconclusive')
   t.fill('#verdict','Automated test');t.fill('#drill','Fixture')
   if not j:
    t.fill('#r1','1');t.fill('#r2','1');t.click('#result button');assert t.inner_text('#error')
    t.fill('#r2','3');t.click('#opened')
   assert t.evaluate('document.documentElement.scrollWidth <= innerWidth')
   t.click('#result button')
  with t.expect_download() as d:t.click('#save')
  data=json.loads(d.value.path().read_text());records=data['records']
  assert data['accuracy']=='unscored' and data['role']=='Automated test' and data['order']==i
  assert [x['opened'] for x in records]==[2,1]
  assert all(0<x['first_candidate_ms']<=x['total_ms'] for x in records)
  assert len({x['task'] for x in records})==2 and len({x['mode'] for x in records})==2
  print('PASS synthetic reviewer assignment',i,flush=True)
 assert not errors,errors
 b.close()
