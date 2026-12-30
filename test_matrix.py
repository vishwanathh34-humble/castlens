"""Compare the running app and its brief to all sector references in the bundled demonstration summary."""
from pathlib import Path
import os,json,re,collections
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
s=(root/'index.html').read_text()
rows=re.search(r'const embedded=`([^`]+)`',s)[1].strip().splitlines()
co=json.loads((root/'score.json').read_text())
for key,value in co['combined'].items():
    if key!='median':
        assert value==co['NA'][key]+co['VCT'][key],key
for name,a in co.items():
    assert a['samples']==a['pairs']+a['abstained']
    assert a['direct']==2*a['pairs']
    assert a['direct']<=a['sequential']
    print(name,a['pairs'],'pairs,',a['abstained'],'withheld,',round(100*(1-a['direct']/a['sequential']),1),'% fewer openings')
cells='A1 B1 C1 A2 B2 C2 A3 B3 C3'.split()
totals=collections.Counter()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROME_BIN'),args=['--disable-gpu'])
    pg=b.new_page(viewport={'width':1360,'height':860})
    errors=[];requests=[]
    pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.on('request',lambda r: requests.append(r.url) if r.url.startswith('http') else None)
    pg.goto((root/'index.html').as_uri())
    assert pg.evaluate('impact')==co
    for line in rows:
        team,game,side,agent,skill,num,patch,phase,n,casts,located,lost,counts,clips,raw=line.split('\t')
        options=[team,game.title()+' · '+skill.capitalize()+' · '+('DEF' if side=='defender' else 'ATK'),phase,num]
        checks=pg.evaluate("""opts=>{
          for(let [i,id] of ['team','map','phase','range'].entries()){
            let s=document.getElementById(id);s.value=opts[i];s.dispatchEvent(new Event('change'));if(s.value!==opts[i])throw Error('Selection '+opts[i]);
          }
          return cells.map(c=>{
            document.getElementById('scout').click();
            document.getElementById('s'+c).click();
            let fraction=document.querySelector('#s'+c+' span').textContent;
            document.getElementById('review').click();
            let no=document.getElementById('no'),yes=document.getElementById('yes');
            let result=[fraction,yes.disabled,no.disabled,yes.checked||no.checked];
            document.getElementById('preview').click();
            result.push(document.getElementById('text').textContent);
            document.getElementById('closeBtn').click();
            return result
          })
        }""",options)
        for i,(k,clip,actual) in enumerate(zip(map(int,counts.split(',')),clips.split(','),checks)):
            y,m,alt=map(int,clip.split('/'))
            frac,yd,md,checked,brief=actual
            assert frac==f'{k} / {n}' and k<=int(n)
            assert not checked and yd==(not y) and md==(not(y and m))
            if y:assert f'#{num} · R{y} · {cells[i]}' in brief
            if y and m:
                assert y!=m and 0<alt<=9 and alt!=i+1
                assert f'#{num} · R{m} · {cells[alt-1]}' in brief
                assert brief.count('Unchecked')>=2
                totals['paired']+=1
            else:
                assert 'No verified pair' in brief
                totals['withheld']+=1
    b.close()
    assert not errors and not requests
    print('PASS',len(rows),'summary rows x 9 sectors =',sum(totals.values()),'display and export checks',dict(totals))
    print('PASS no browser errors or network requests during local exercise')
    print('Scope: consistency with the bundled summary. This does not verify the underlying match footage.')
