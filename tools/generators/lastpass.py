"""Plant 2027 hopes: a light look back. Shows how each petal felt last time (score as 10 dots,
plus 'you wanted to lift it' and its seed count) above the hope, only when there is a last score.
Idempotent (marker data-yb-last). Usage: python3 lastpass.py <boards_dir>"""
import sys, os
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
p = os.path.join(D, 'PlantHopes.dc.html'); s = open(p).read()
if 'data-yb-last' in s:
    print('PlantHopes already done'); sys.exit()
label = '''<label style="display:flex;flex-direction:column;gap:6px"><span style="font-family:'Archivo',sans-serif;font-weight:700;font-size:15px">In 2027, I hope…</span>'''
row = ('''<sc-if value="{{ hasLast }}" hint-placeholder-val="{{ true }}"><div data-yb-last="1" style="display:flex;align-items:center;gap:10px;background:#F6F4FA;border-radius:14px;padding:10px 12px">'''
       '''<span aria-hidden="true" style="display:flex;gap:3px;flex:none"><sc-for list="{{ lastDots }}" as="d" hint-placeholder-count="10"><span style="width:6px;height:6px;border-radius:50%;background:{{ d.bg }}"></span></sc-for></span>'''
       '''<span style="font-family:'Archivo',sans-serif;font-size:14px;line-height:1.3;color:#17142B">{{ lastLine }}</span></div></sc-if>''')
logic_a = "const cur=A[i]||A[0];"
logic_b = ("const cur=A[i]||A[0];"
           "const LS=G?(G.scores||{}):{\"love\":8,\"family\":6,\"friends\":7,\"health\":5,\"work\":6,\"money\":4,\"growth\":7,\"fun\":8,\"makan\":9};"
           "const LL=G?(G.lift||''):'health';const LY=(!G||G.wrapped)?'In 2026':'Last check-in';"
           "const LN=G?((G.seeds||[]).filter(x=>x&&x.k===cur.k).length):(cur.k==='health'?2:0);const lv=LS[cur.k]||0;"
           "const lastLine=LY+': '+lv+' out of 10'+(LL===cur.k?' · you wanted to lift it':'')+(LN?' · '+LN+(LN>1?' seeds':' seed'):'');")
ret_a = "return {name:cur.n,"
ret_b = "return {hasLast:lv>0,lastLine:lastLine,lastDots:Array.from({length:10},(_,n)=>({bg:n<lv?cur.c:'rgba(23,20,43,.14)'})),name:cur.n,"
for a, b in [(label, row + label), (logic_a, logic_b), (ret_a, ret_b)]:
    assert s.count(a) == 1, (a[:50], s.count(a)); s = s.replace(a, b)
open(p, 'w').write(s); print('PlantHopes patched')
