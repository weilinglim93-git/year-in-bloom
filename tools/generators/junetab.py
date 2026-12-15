"""June invite stays reachable: after "Not now" on Home, the Wheel tab shows "Your June check-in is
open till 30 June" + Check in, until a check-in is done (prototype: G.juneOpen + G.juneAt). Canvas
shows it on WheelEmpty as an example. Boards: Wheel, WheelEmpty. Idempotent."""
import sys, os
D = sys.argv[1]
A = "font-family:'Archivo',sans-serif"
CARD = ('<sc-if value="{{ juneOpen }}" hint-placeholder-val="{{ false }}"><div data-yb-junetab="1" style="display:flex;align-items:center;gap:12px;background:#fff;border-radius:18px;padding:12px 14px 12px 16px">'
        f'<span style="flex:1;{A};font-size:15px;line-height:1.35;color:#17142B"><b>Your June check-in</b> is open till 30 June.</span>'
        f'<a href="WheelIntro.dc.html" style="flex:none;background:#2445FF;color:#fff;border-radius:999px;padding:9px 14px;{A};font-weight:700;font-size:15px;text-decoration:none">Check in</a></div></sc-if>')
for B, demo in (('Wheel', 'false'), ('WheelEmpty', 'true')):
    p = os.path.join(D, B + '.dc.html'); t = open(p).read()
    if 'data-yb-junetab' in t: print(B, 'already'); continue
    i = t.index('>{{ when }}</div></sc-if>') + len('>{{ when }}</div></sc-if>')
    t = t[:i] + CARD + t[i:]
    a = "const any=A.some(a=>sc[a.k]);"
    assert t.count(a) == 1
    t = t.replace(a, a + "const juneOpen=G?(!!G.juneOpen&&JSON.stringify(G.scores||{})===G.juneAt):" + demo + ";")
    t = t.replace("return {labels:labels,", "return {juneOpen:juneOpen,labels:labels,", 1)
    open(p, 'w').write(t); print(B, ': June line')
