# Prompt 3 bug 4 (click-through side): leaving the Wheel screens pauses the music without marking it off,
# and if music was on (not turned off), it comes back on the next tap of a score or Next. Idempotent (/*yb-musicp*/).
import sys
p=sys.argv[1]; s=open(p).read()
if '/*yb-musicp*/' in s: print('musicpage: already'); sys.exit()
a="test(name))window.__ybMusic.toggle();"
assert s.count(a)==1
s=s.replace(a,"test(name))(window.__ybMusic.stop||window.__ybMusic.toggle).call(window.__ybMusic);/*yb-musicp*/")
a="sr.addEventListener('click',e=>{\n  if(dpClick(e))return;\n"
assert a in s
s=s.replace(a,"sr.addEventListener('click',e=>{const M=window.__ybMusic;if(G&&G.music==='on'&&G.slow&&M&&!M.on&&/^(WheelCheckIn|DecWheel(New)?)$/.test(cur)){const t=e.composedPath().find(x=>x.getAttribute&&(x.getAttribute('role')==='radio'||(x.localName==='button'&&/^(Next|Decide later|See my shape)/.test((x.textContent||'').trim()))));if(t)M.toggle()}},true);\n"+a,1)
open(p,'w').write(s); print('musicpage: done')
