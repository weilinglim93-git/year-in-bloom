# Hope ideas (click-through side): the idea added by "Another idea" pops in. Idempotent (/*yb-ideap*/).
import sys
p=sys.argv[1]; s=open(p).read()
if '/*yb-ideap*/' in s: print('ideapage: already'); sys.exit()
a="  if(cur==='PlantHopes'){const bt=e.composedPath().find(x=>x.localName==='button');"
assert a in s
s=s.replace(a,a+"if(bt&&bt.dataset&&bt.dataset.ybMoreidea){/*yb-ideap*/setTimeout(()=>{const n=sr.querySelector('[data-yb-new=\"1\"]');if(n&&n.animate)n.animate([{transform:'scale(.6)',opacity:0},{transform:'scale(1.06)',opacity:1,offset:.7},{transform:'scale(1)',opacity:1}],{duration:420,easing:'cubic-bezier(.34,1.56,.64,1)'})},20)}",1)
open(p,'w').write(s); print('ideapage: done')
