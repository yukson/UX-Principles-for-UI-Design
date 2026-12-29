"""Automated checks used in this test. Needs Playwright for Python and axe-core:
  npm i axe-core && python3 measure.py
"""
import json
from pathlib import Path
D=Path(__file__).resolve().parent
from playwright.sync_api import sync_playwright
AXE=(D/'node_modules/axe-core/axe.min.js').read_text()
R=[(t,c,f'{t}-{c}-skill',w) for t,w in(('checkout',390),('orders',1280),('subscription',390)) for c in('without','with')]
JS='''()=>{const vis=e=>e.checkVisibility({opacityProperty:true,visibilityProperty:true})&&e.getBoundingClientRect().width>1&&e.getBoundingClientRect().height>1;
let min=[99,''];document.querySelectorAll('body *').forEach(e=>{const t=[...e.childNodes].filter(n=>n.nodeType==3).map(n=>n.textContent.trim()).join('');if(t&&vis(e)&&!['SCRIPT','STYLE'].includes(e.tagName)){const f=parseFloat(getComputedStyle(e).fontSize);if(f<min[0])min=[f,t.slice(0,40)]}});
const T=[];document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,[role=button],[role=tab],summary').forEach(e=>{
 let b=e;if(['checkbox','radio'].includes(e.type)&&e.labels&&e.labels[0]&&vis(e.labels[0]))b=e.labels[0];if(!vis(b))return;
 if(e.tagName=='A'&&getComputedStyle(e).display=='inline'&&e.parentElement.textContent.trim().length>e.textContent.trim().length+10)return;
 const r=b.getBoundingClientRect();T.push([(e.getAttribute('aria-label')||e.textContent||e.name||e.type||'').trim().slice(0,30),Math.round(r.width),Math.round(r.height)])});
return{min,total:T.length,u44:T.filter(t=>Math.min(t[1],t[2])<44),u24:T.filter(t=>Math.min(t[1],t[2])<24)}}'''
out=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for task,cond,d,w in R:
        pg=b.new_page(viewport={'width':w,'height':844 if w<500 else 900},reduced_motion='reduce');errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto((D/f'{d}.html').as_uri());pg.wait_for_timeout(1500);
        m=pg.evaluate(JS);pg.evaluate(AXE);v=pg.evaluate("axe.run({runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}).then(r=>r.violations.map(x=>[x.id,x.nodes.length]))")
        pg.set_viewport_size({'width':320,'height':700});pg.wait_for_timeout(200);sw=pg.evaluate('document.documentElement.scrollWidth')
        o=dict(task=task,cond=cond,run=d,axe=v,min=m['min'],targets=m['total'],u44=len(m['u44']),u24=len(m['u24']),w320=sw,errors=errs);out.append(o);print(json.dumps(o,ensure_ascii=False));print('   u44 sample',m['u44'][:6])
