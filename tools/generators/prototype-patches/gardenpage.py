# Garden journey (click-through side): the walk-through morphs (so the garden pans smoothly) and you can swipe
# left/right between stops. Idempotent (/*yb-gardenp*/).
import sys
p=sys.argv[1]; s=open(p).read()
if '/*yb-gardenp*/' in s: print('gardenpage: already'); sys.exit()
if "'GardenJourney'" not in s.split('const MORPH')[1][:200]:
    s=s.replace("'SeedEdit','PlantHopes']);","'SeedEdit','PlantHopes','GardenJourney']);",1)
a="sr.addEventListener('keydown',e=>{"
assert a in s
s=s.replace(a,"/*yb-gardenp*/{let gx=null,gy=null;sr.addEventListener('pointerdown',e=>{if(cur==='GardenJourney'){gx=e.clientX;gy=e.clientY}},true);sr.addEventListener('pointerup',e=>{if(cur!=='GardenJourney'||gx===null)return;const dx=e.clientX-gx,dy=e.clientY-gy;gx=null;if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy)*1.5){const b=sr.querySelector(dx<0?'button[aria-label=\"Next\"]':'button[aria-label=\"Back\"]');if(b)b.click()}},true)}\n"+a,1)
open(p,'w').write(s); print('gardenpage: done')
