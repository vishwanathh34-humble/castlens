"""Run using Playwright Chromium. Optional CHROME_BIN environment and local regenerated TSV path argument."""
from playwright.sync_api import sync_playwright
import os,sys
from pathlib import Path
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv("CHROME_BIN"),args=['--disable-gpu'])
    page=b.new_page(viewport={"width":1300,"height":830})
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
    page.set_default_timeout(9000)
    page.wait_for_selector('#sA2')
    assert page.locator('#sA2').get_attribute('aria-pressed')=='true'
    assert '30 of 38' in page.inner_text('#view') and '15/19' in page.inner_text('#view')
    assert '42 casts from A2 count as 30 rounds' in page.inner_text('#view')
    print('PASS default, overlap, opponents')
    page.select_option('#range','2972931')
    assert '8 of 12' in page.inner_text('#view')
    page.select_option('#phase','L')
    assert '38' in page.inner_text('#view') and 'Pre-round' not in page.inner_text('#view')
    page.select_option('#phase','P')
    page.select_option('#map',index=0)
    assert 'Compare B2 with B3' in page.inner_text('#view')
    page.click('#sB3')
    assert '16 of 71' in page.inner_text('#view') and '8/12' in page.inner_text('#view')
    print('PASS sample, phase, shift, sector')
    page.select_option('#team','FlyQuest Red')
    page.select_option('#phase','L')
    assert 'No verified cast' in page.inner_text('#view')
    page.select_option('#phase','P')
    page.click('#review')
    assert 'No verified pair' in page.inner_text('#view') and 'R6' not in page.inner_text('#view')
    assert page.is_disabled('#no')
    page.select_option('#team','SwimTrek Blue')
    assert 'R13 · A2' in page.inner_text('#view') and 'R14 · B3' in page.inner_text('#view')
    assert not page.is_checked('#yes') and not page.is_checked('#no')
    page.fill('#notes','<b>test</b>')
    page.click('#preview')
    assert not page.locator('#text b').count()
    with page.expect_download() as event:page.click('#download')
    txt=event.value.path().read_text()
    assert '5 of 7' in txt and 'R14 · B3' in txt and 'Unchecked' in txt and '<b>test</b>' in txt
    page.click('#closeBtn');page.select_option('#team','Cloud9 GC')
    assert page.input_value('#notes')==''
    print('PASS zero, review pair, unchecked default, literal download, note isolation')
    page.click('#importBtn')
    page.set_input_files('#file',{'name':'test.tsv','mimeType':'text/plain','buffer':b'invalid'})
    page.wait_for_selector('#status:not(:empty)')
    page.click('#closeBtn')
    print('PASS malformed file rejected')
    if len(sys.argv)>1:
        page.click('#importBtn');page.set_input_files('#file',sys.argv[1]);page.wait_for_selector('#pop',state='hidden')
        assert page.inner_text('#mode')=='Local file'
        print('PASS local import')
    result=page.evaluate("""() => {
     let total=0;let rounds=0;
     for(let r of data){
      let sub=data.filter(x=>x.id===r.id&&x.combo===r.combo&&x.team===r.team);
      let [pre,live,both]=['P','L','*'].map(h=>sub.find(x=>x.phase===h));
      if(!pre||!live||!both||pre.casts+live.casts!==both.casts||pre.n!==live.n||pre.n!==both.n)throw Error('bad phase join')
      if(r.phase==='*')rounds+=r.n;
      for(let i=0;i<9;i++){
        if(both.c[i]<Math.max(pre.c[i],live.c[i])||both.c[i]>pre.c[i]+live.c[i]||pre.raw[i]+live.raw[i]!==both.raw[i])throw Error('bad count')
        total++;
      }
     }
     return [total,rounds]
    }""")
    if len(sys.argv)>1:assert result==[18522,7123]
    print('PASS phase invariants, row-sector visits and agent-rounds',result)
    page.click('#replay')
    assert '64 / 124' in page.inner_text('#view') and '33 / 124' in page.inner_text('#view') and '18/62 vs 24/62' in page.inner_text('#view')
    print('PASS replay totals and negative case')
    page.click('#impact')
    assert '49.8%' in page.inner_text('#view')
    page.click('#VCT')
    assert '195 / 379' in page.inner_text('#view')
    page.click('#NA')
    assert '650 / 1123' in page.inner_text('#view')
    print('PASS external benchmark, both cohort filters')
    for w in [360,390,768,1280]:
        page.set_viewport_size({'width':w,'height':840})
        for t in ['scout','review','proof','replay','impact']:
            page.click('#'+t)
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(w,t)
    assert not errors,errors
    print('PASS twenty responsive view checks, no browser exceptions')
    b.close()
