"""Late starters (test round 3: Mei 10 Feb, Priya 1 Sep). Idempotent.
- PetalReveal: day one starts with a seed, hopes are optional ("Plant my first seed"; links Plant hopes /
  Edit my petals). The prototype swaps back to the hopes-first copy for January "Start fresh".
- HomeEmpty: "No catching up needed." + "Add one from earlier this year" -> CaptureA.
- CaptureA: when chip cycles Today / Yesterday / This month / Last month / Earlier this year.
- Wheel + WheelEmpty: "Started after June?" first-look card (prototype: G.late, no scores yet).
- New board WheelFirstLook (copy of WheelEmpty with the card shown) on the canvas.
"""
import sys, os, json, re
D = sys.argv[1]
A = "font-family:'Archivo',sans-serif"

def rw(name, fn):
    p = os.path.join(D, name + '.dc.html'); t = open(p).read(); u = fn(t)
    if u != t:
        open(p, 'w').write(u); print(name, ': late')
    else:
        print(name, 'already')

# PetalReveal
def reveal(t):
    if 'data-yb-late' in t: return t
    t = t.replace('These are your petals. Plant a hope for the year in each, or skip for now.',
                  'These are your petals. Start with one seed: a moment from this week, big or small. No catching up needed.')
    t = t.replace('<a href="PlantHopes.dc.html" class="yb-btn" style="margin-top:4px;',
                  '<a href="HomeEmpty.dc.html" data-yb-late="1" class="yb-btn" style="margin-top:4px;')
    t = t.replace('text-decoration:none">Plant my hopes</a>', 'text-decoration:none">Plant my first seed</a>', 1)
    t = t.replace('<a href="HomeEmpty.dc.html" style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:16px;color:#17142B;padding:8px;text-decoration:none">Skip for now</a>',
                  '<a href="PlantHopes.dc.html" style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:16px;color:#17142B;padding:8px;text-decoration:none">Plant hopes first</a>')
    assert 'Plant my first seed' in t and 'Plant hopes first' in t
    return t
rw('PetalReveal', reveal)

# HomeEmpty
def home(t):
    if 'data-yb-earlier' in t: return t
    old = 'max-width:280px">A single word is enough. Today, yesterday or months ago.</div>'
    assert old in t
    return t.replace(old, 'max-width:280px">No catching up needed. A single word is enough.</div>'
                     f'<a href="CaptureA.dc.html" data-yb-earlier="1" style="margin-top:4px;display:inline-flex;align-items:center;height:44px;padding:0 18px;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 1.5px rgba(23,20,43,.14);{A};font-weight:700;font-size:15px;color:#17142B;text-decoration:none">+ Add one from earlier this year</a>')
rw('HomeEmpty', home)

# CaptureA
def cap(t):
    old = "const D=['Today, 14 Dec','Yesterday','12 Oct','Pick a date']"
    if old not in t: return t
    t = t.replace(old, "const D=['Today','Yesterday','This month','Last month','Earlier this year']")
    t = t.replace('nextDate:()=>this.setState({d:(d+1)%4}', 'nextDate:()=>this.setState({d:(d+1)%5}')
    return t
rw('CaptureA', cap)

# Wheel + WheelEmpty first look
CARD = ('<sc-if value="{{ firstLook }}" hint-placeholder-val="{{ false }}"><div data-yb-firstlook="1" style="display:flex;flex-direction:column;gap:10px;background:#fff;border-radius:20px;padding:16px 16px 14px 18px">'
        f'<span style="{A};font-weight:800;font-size:17px;color:#17142B">Started after June?</span>'
        f'<span style="{A};font-size:15px;line-height:1.4;color:#17142B">Take a first look at your Wheel now, so December has something to compare with. It takes about 3 minutes.</span>'
        f'<a href="WheelIntro.dc.html" style="align-self:flex-start;background:#2445FF;color:#fff;border-radius:999px;padding:11px 18px;{A};font-weight:700;font-size:15px;text-decoration:none">Take a first look</a></div></sc-if>')
def wheel(demo):
    def f(t):
        if 'data-yb-firstlook' in t: return t
        anchor = '<sc-if value="{{ juneOpen }}"'
        assert t.count(anchor) == 1
        t = t.replace(anchor, CARD + anchor)
        a = "const any=A.some(a=>sc[a.k]);"
        t = t.replace(a, a + "const firstLook=G?(!!G.late&&!any):" + demo + ";")
        t = t.replace("return {juneOpen:juneOpen,", "return {firstLook:firstLook,juneOpen:juneOpen,", 1)
        assert 'firstLook:firstLook' in t
        return t
    return f
rw('Wheel', wheel('false'))
rw('WheelEmpty', wheel('false'))

# WheelFirstLook board
src = open(os.path.join(D, 'WheelEmpty.dc.html')).read()
fl = src.replace("const firstLook=G?(!!G.late&&!any):false;", "const firstLook=G?(!!G.late&&!any):true;")
fl = fl.replace("const juneOpen=G?(!!G.juneOpen&&JSON.stringify(G.scores||{})===G.juneAt):true;",
                "const juneOpen=G?(!!G.juneOpen&&JSON.stringify(G.scores||{})===G.juneAt):false;")
fl = re.sub(r'<title>[^<]*</title>', '<title>Wheel, first look (started after June)</title>', fl, count=1)
open(os.path.join(D, 'WheelFirstLook.dc.html'), 'w').write(fl)
c = json.load(open(os.path.join(D, 'canvas.json'))); bd = c['boards']; k = 'WheelFirstLook.dc.html'
if k not in bd:
    ref = bd['WheelEmpty.dc.html']; y = ref['y']
    x = max(v['x'] + v.get('w', 390) for v in bd.values() if isinstance(v, dict) and v.get('y') == y) + 80
    bd[k] = {'h': 844, 'w': 390, 'is_interactive': True, 'x': x, 'y': y, 'title': 'Wheel, first look (started July to November)'}
    json.dump(c, open(os.path.join(D, 'canvas.json'), 'w'), ensure_ascii=False, separators=(',', ':')); print('canvas: WheelFirstLook', x, y)
