"""Pass a local axe.min.js as the argument. No external requests or uploads."""
import os,sys
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv("CHROME_BIN"),args=['--disable-gpu'])
 pg=b.new_page(viewport={"width":1280,"height":830})
 for path,views in [('index.html',['scout','review','proof','impact','replay','scout','brief']),('Coach-Trial.html',['setup'])]:
    pg.goto(Path(__file__).with_name(path).resolve().as_uri())
    pg.add_script_tag(path=sys.argv[1])
    for v in views:
        if v!='setup':pg.click('#'+v)
        results=pg.evaluate("""async()=>{let r=await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}});return [r.passes.length,r.incomplete.map(x=>[x.id,x.nodes.map(n=>n.target)]),r.violations.map(x=>[x.id,x.nodes.map(n=>n.target),x.nodes[0].failureSummary])]}""")
        print(v,results,flush=True)
 b.close()
