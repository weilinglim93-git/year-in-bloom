#!/usr/bin/env python3
"""Click-through: "Intro style" switch on the first-open walk-through. Gradient garden (GardenCards, default) or
Garden then cards (GardenJourney -> YearGlance). Marker /*yb-istyle*/. Idempotent."""
import sys
p = sys.argv[1]; t = open(p).read()
if '/*yb-istyle*/' in t: print('istyle already'); sys.exit()
def rep(a, b, n=1):
    global t
    assert t.count(a) >= 1, a[:80]
    t = t.replace(a, b, n)
row = '<div class="row" id="gstyle" hidden>'
rep(row, '<div class="row" id="istyle" hidden><small style="width:100%;margin:6px 0 -2px">Intro style</small><button type="button" data-i="cards" class="pri">Gradient garden (new)</button><button type="button" data-i="journey">Garden, then cards</button></div>\n      ' + row)
rep('function resolve(n){\n', "function resolve(n){/*yb-istyle*/\n  if(n==='GardenJourney'&&window.__ybIntro!=='journey')return 'GardenCards';\n  if(n==='YearGlance'&&/^Name/.test(cur||'')&&window.__ybIntro!=='journey')return 'GardenCards';\n")
rep("function gardenArt(scr){\n", "function gardenArt(scr){\n  {const is=document.getElementById('istyle');if(is){is.hidden=!/^Garden(Journey|Cards)$/.test(cur);is.querySelectorAll('button').forEach(b=>b.classList.toggle('pri',b.dataset.i===(window.__ybIntro||'cards')))}}\n")
rep("window.__ybGStyle=window.__ybGStyle||'soft';", "window.__ybGStyle=window.__ybGStyle||'soft';window.__ybIntro=window.__ybIntro||'cards';\ndocument.getElementById('istyle').addEventListener('click',e=>{const b=e.target.closest('button[data-i]');if(!b)return;window.__ybIntro=b.dataset.i;go('GardenJourney',false)});")
rep("'PlantHopes','GardenJourney']", "'PlantHopes','GardenJourney','GardenCards']")
rep("if(cur==='GardenJourney'){gx=e.clientX", "if(/^Garden(Journey|Cards)$/.test(cur)){gx=e.clientX")
rep("if(cur!=='GardenJourney'||gx===null)", "if(!/^Garden(Journey|Cards)$/.test(cur)||gx===null)")
open(p, 'w').write(t); print('istyle ok')
