# Prompt 3 bug 2 (click-through side): Edit seed keeps its scroll place on each tap (morph, no rebuild),
# the feelings panel scrolls into view, and "+ your word" adds the word on Enter. Idempotent (marker /*yb-feelp*/).
import sys
p=sys.argv[1]; s=open(p).read()
if '/*yb-feelp*/' in s: print('feelpage: already'); sys.exit()
a="const MORPH=new Set(['WheelCheckIn','DecWheel','DecWheelNew']);"
assert a in s
s=s.replace(a,"const MORPH=new Set(['WheelCheckIn','DecWheel','DecWheelNew','SeedEdit']);/*yb-feelp*/\nfunction feelShow(sel){setTimeout(()=>{const el=sr.querySelector(sel);if(!el)return;const box=el.closest('div[style*=\"overflow-y:auto\"]');if(!box)return;const sv=[...sr.querySelectorAll('a')].find(x=>/^Save changes$/.test(x.textContent.trim()));const b=box.getBoundingClientRect();const lim=Math.min(b.bottom,sv?sv.getBoundingClientRect().top:b.bottom)-16;const r=el.getBoundingClientRect();const k=box.offsetHeight?b.height/box.offsetHeight:1;const over=(r.bottom-lim)/k;if(over>0)box.scrollTo({top:Math.min(box.scrollTop+over,box.scrollHeight-box.clientHeight),behavior:'smooth'})},120)}",1)
a="sr.addEventListener('click',e=>{\n  if(dpClick(e))return;\n"
assert a in s
s=s.replace(a,a+"  if(cur==='SeedEdit'){const bt=e.composedPath().find(x=>x.localName==='button');const tx=bt?bt.textContent.trim():'';if(tx==='Feeling')feelShow('button[aria-label=\"A high\"]');else if(bt&&/^(A low|In-between|A high)$/.test(bt.getAttribute('aria-label')||''))feelShow('input[aria-label=\"Your own feeling word\"]')}\n",1)
a="sr.addEventListener('keydown',e=>{"
s=s.replace(a,a+"if(cur==='SeedEdit'&&e.key==='Enter'&&e.target.getAttribute&&e.target.getAttribute('aria-label')==='Your own feeling word'){e.preventDefault();const v=e.target.value.trim().replace(/[<>&\"']/g,'').slice(0,20);if(v&&comp){const w=v[0].toUpperCase()+v.slice(1).toLowerCase();const st=comp.state||{};const cur0=st.fl||((G&&seedSel&&(G.seedFeel||{})[seedSel])||[]);if(!cur0.includes(w)){const nv=cur0.concat(w);if(G&&seedSel)G.seedFeel=Object.assign({},G.seedFeel||{},{[seedSel]:nv});comp.setState({fl:nv})}e.target.value=''}return}",1)
open(p,'w').write(s); print('feelpage: done')
