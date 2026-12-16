# Prompt 3 bug 3: on Plant hopes the card ran under the "Next" button, so "Why it matters" opened out of sight.
# The card now stops above the button and scrolls inside (no visible scrollbar). Idempotent (marker data-yb-hcard).
import sys, os
d=sys.argv[1]; p=os.path.join(d,'PlantHopes.dc.html'); s=open(p).read()
if 'data-yb-hcard' in s: print('hopewhy: already'); sys.exit()
a='<div style="position:absolute;left:16px;right:16px;top:340px;background:#fff;border-radius:28px;padding:14px 16px 16px;display:flex;flex-direction:column;gap:10px">'
assert s.count(a)==1
s=s.replace(a,'<div data-yb-hcard="1" style="position:absolute;left:16px;right:16px;top:340px;max-height:396px;box-sizing:border-box;overflow-y:auto;overscroll-behavior:contain;background:#fff;border-radius:28px;padding:14px 16px 16px;display:grid;grid-template-columns:minmax(0,1fr);align-content:start;gap:10px">')
for a,b in [("pick:()=>keep({i:j})","pick:()=>keep({i:j,whyOpen:false})"),("prev:()=>keep({i:(i+A.length-1)%A.length})","prev:()=>keep({i:(i+A.length-1)%A.length,whyOpen:false})"),("next:()=>keep({i:(i+1)%A.length})","next:()=>keep({i:(i+1)%A.length,whyOpen:false})")]:
    assert s.count(a)==1, a
    s=s.replace(a,b)
open(p,'w').write(s); print('hopewhy: done')
