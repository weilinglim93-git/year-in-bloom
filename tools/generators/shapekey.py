"""shapekey: her comment (15 Dec 1:18pm) on "Your shape": without more detail she can't tell what the
picture means. Adds a plain explanation under the title, a "Your scores" key (dot, petal, score
high to low) under the flower, and one line on what the line means.
Idempotent (marker data-yb-key). Usage: python3 shapekey.py <boards_dir>"""
import sys, os
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
A = "font-family:'Archivo',sans-serif"
p = os.path.join(D, 'WheelReflect.dc.html'); t = open(p).read()
def one(t, old, new):
    assert t.count(old) == 1, old[:70]; return t.replace(old, new)
if 'data-yb-key' in t: print('WheelReflect already done'); sys.exit()
t = one(t, '>Your shape is a starting point. What do you notice?</div>',
        '>Each petal is one part of your life. The longer the petal, the higher you scored it.</div>')
KEY = ('<sc-if value="{{ hasKey }}" hint-placeholder-val="{{ true }}"><div data-yb-key="1" style="background:rgba(255,255,255,.8);border-radius:18px;padding:14px 16px;display:flex;flex-direction:column;gap:10px">'
       f'<span style="{A};font-weight:700;font-size:15px">Your scores <span style="font-weight:500;color:#4A4560">· out of 10</span></span>'
       '<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:16px;row-gap:8px">'
       f'<sc-for list="{{{{ keyRows }}}}" as="r" hint-placeholder-count="9"><div style="display:flex;align-items:center;gap:8px;min-width:0;{A};font-size:14px;color:#17142B">'
       '<span aria-hidden="true" style="width:9px;height:9px;border-radius:50%;flex:none;{{ r.dot }}"></span>'
       '<span style="flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">{{ r.n }}</span>'
       '<b style="flex:none;font-variant-numeric:tabular-nums">{{ r.v }}</b></div></sc-for></div>'
       f'<span style="{A};font-size:13px;line-height:1.4;color:#4A4560">The line joins the petal tips into your shape. Most shapes are uneven, and that’s normal. It shows where your year went.</span></div></sc-if>')
anchor = '<label style="display:flex;flex-direction:column;gap:8px"><span style="font-family:\'Archivo\',sans-serif;font-weight:700;font-size:17px">What do you notice?'
t = one(t, anchor, KEY + anchor)
t = one(t, 'placeholder="A line is enough"', 'placeholder="Maybe a petal surprised you. A line is enough."')
t = one(t, 'return {petals:PET(A,sc,-1,false),',
        "return {hasKey:sco.length>0,keyRows:sco.slice().sort((a,b)=>sc[b.k]-sc[a.k]).map(a=>({n:a.n,v:sc[a.k],dot:'background:'+a.c})),petals:PET(A,sc,-1,false),")
open(p, 'w').write(t); print('WheelReflect: shape key added')
