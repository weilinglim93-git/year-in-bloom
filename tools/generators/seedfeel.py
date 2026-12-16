# Prompt 3 bug 2: feelings in Edit seed are kept per seed (G.seedFeel), own words show as chips,
# and the panel reopens with the saved words. Idempotent (marker /*yb-feel*/).
import sys, os
d=sys.argv[1]; p=os.path.join(d,'SeedEdit.dc.html'); s=open(p).read()
if '/*yb-feel*/' in s: print('seedfeel: already'); sys.exit()
R=[
 ("const o=s.o||{};const fl=s.fl||[];",
  "/*yb-feel*/const sf=(G&&sk&&(G.seedFeel||{})[sk])||[];const o=s.o||(sf.length?{feel:true}:{});const fl=s.fl||sf;const setFl=(v)=>{if(G&&sk){G.seedFeel=Object.assign({},G.seedFeel||{},{[sk]:v})}this.setState({fl:v})};"),
 ("words:fg<0?[]:W[fg].w.map(n=>{const on=fl.includes(n);const c=W[fg].c;return {n,pick:()=>up({fl:on?fl.filter(x=>x!==n):fl.concat(n)})",
  "words:fg<0?[]:W[fg].w.concat(fl.filter(x=>!W.some(g=>g.w.includes(x)))).map(n=>{const on=fl.includes(n);const c=W[fg].c;return {n,pick:()=>setFl(on?fl.filter(x=>x!==n):fl.concat(n))"),
]
for a,b in R:
    assert s.count(a)==1, a[:60]
    s=s.replace(a,b)
open(p,'w').write(s); print('seedfeel: done')
