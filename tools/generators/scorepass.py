"""scorepass: council on the Wheel of Life scoring page (15 Dec 1:55pm). 6 of 7 found the live line
joining the petal tips jagged and judging (the shape now shows only on Your shape), 5 of 7 wanted the
1 to 10 higher on screen, 3 of 7 said a low score in the petal's coral reads as red. Changes: no line
while scoring, smaller flower, every chosen score in one calm cobalt, larger scale labels, and
"Skip this petal". Boards: WheelCheckIn, DecWheel, DecWheelNew.
Idempotent (marker data-yb-score). Usage: python3 scorepass.py <boards_dir>"""
import sys, os
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
A = "font-family:'Archivo',sans-serif"
def one(t, old, new):
    assert t.count(old) == 1, old[:70]; return t.replace(old, new)
for b in ('WheelCheckIn', 'DecWheel', 'DecWheelNew'):
    p = os.path.join(D, b + '.dc.html'); t = open(p).read()
    if 'data-yb-score' in t: print(b, 'already done'); continue
    t = one(t, '<polygon points="{{ poly }}" fill="rgba(255,255,255,.18)" stroke="#17142B" stroke-width="2" stroke-linejoin="round"></polygon>', '')
    t = one(t, 'style="width:196px;height:196px;overflow:visible"', 'data-yb-score="1" style="width:124px;height:124px;overflow:visible"')
    t = one(t, "st:n===v?'background:'+cur.c+';color:#17142B;font-weight:800;box-shadow:inset 0 0 0 2px #17142B'",
            "st:n===v?'background:#2445FF;color:#fff;font-weight:800;box-shadow:none'")
    t = one(t, '<div style="display:flex;justify-content:space-between;font-family:\'Archivo\',sans-serif;font-weight:600;font-size:14px;color:#4A4560"><span>1 = not at all</span><span>10 = fully</span></div>',
            '<div style="display:flex;justify-content:space-between;font-family:\'Archivo\',sans-serif;font-weight:600;font-size:15px;color:#3C3752"><span>1 = not at all</span><span>10 = fully</span></div>'
            f'<sc-if value="{{{{ skipShow }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{ next }}}}" style="all:unset;cursor:pointer;align-self:center;padding:6px 12px;{A};font-weight:700;font-size:15px;color:#2445FF">Skip this petal</button></sc-if>')
    t = one(t, "has:!!v,none:!v,", "skipShow:!v&&i<A.length-1,has:!!v,none:!v,")
    open(p, 'w').write(t); print(b + ': calmer scoring')
