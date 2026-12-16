# Prompt 3 bug 3 (click-through side): Plant hopes keeps its place on each tap (morph), and opening
# "Why it matters" scrolls the card to the box and puts the cursor in it. Idempotent (marker /*yb-hwhy*/).
import sys
p=sys.argv[1]; s=open(p).read()
if '/*yb-hwhy*/' in s: print('hopepage: already'); sys.exit()
a="'SeedEdit']);/*yb-feelp*/"
assert a in s
s=s.replace(a,"'SeedEdit','PlantHopes']);/*yb-feelp*//*yb-hwhy*/",1)
a="  if(cur==='SeedEdit'){const bt="
assert a in s
s=s.replace(a,"  if(cur==='PlantHopes'){const bt=e.composedPath().find(x=>x.localName==='button');if(bt&&/^\\+ Why it matters/.test(bt.textContent.trim()))setTimeout(()=>{const c=sr.querySelector('[data-yb-hcard]');const ta=c&&[...c.querySelectorAll('textarea')].pop();if(c)c.scrollTo({top:c.scrollHeight,behavior:'smooth'});if(ta)ta.focus({preventScroll:true})},60)}\n"+a,1)
a="if(cur==='SeedDate')datePicker(scr);\n"
assert a in s
s=s.replace(a,a+'  if(cur===\'PlantHopes\'){const c=scr.querySelector(\'[data-yb-hcard]\');const nm=c&&c.querySelector(\'span[style*="font-size:22px"]\');const k=nm?nm.textContent:\'\';if(c&&c.__n!==k){c.scrollTop=0;c.__n=k}}\n',1)
open(p,'w').write(s); print('hopepage: done')
