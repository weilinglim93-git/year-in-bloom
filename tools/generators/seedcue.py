#!/usr/bin/env python3
"""Seeds you'll remember (her pick 15 Dec 7:21pm, 'Light nudges (all four)'): rotating specific examples in the seed box,
hint line 'Something only you would know is best', recap seed chips show month + petal + who/where,
board HomeCue (canvas view of the one-time 'Who or where?' ask). Idempotent."""
import sys, re, json
P = sys.argv[1].rstrip('/') + '/'
EX = ['A few words…', 'Kopi with Ah Ma, Bedok', 'First 5km at East Coast', 'Passed my driving test']
ROT = '<span class="yb-cue-rot">' + ''.join(f'<span>{t}</span>' for t in EX) + '</span>'
CSS = ('/*yb-cue*/.yb-cue-rot{display:inline-grid;max-width:250px}.yb-cue-rot>span{grid-area:1/1;opacity:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;animation:ybCue 12s infinite}'
       '.yb-cue-rot>span:nth-child(2){animation-delay:3s}.yb-cue-rot>span:nth-child(3){animation-delay:6s}.yb-cue-rot>span:nth-child(4){animation-delay:9s}'
       '@keyframes ybCue{0%{opacity:0}3%{opacity:1}22%{opacity:1}25%{opacity:0}100%{opacity:0}}'
       '@media (prefers-reduced-motion:reduce){.yb-cue-rot>span{animation:none}.yb-cue-rot>span:first-child{opacity:1}}')
HOMES = ['DecHome', 'DecHomeNew', 'HomeC', 'HomeEmpty', 'HomeJune', 'HomeSaved', 'NewYearHome']
def rd(b):
    try: return open(P + b + '.dc.html', encoding='utf-8').read()
    except FileNotFoundError: return None
def wr(b, s): open(P + b + '.dc.html', 'w', encoding='utf-8').write(s)
for b in HOMES:
    s = rd(b)
    if s is None: continue
    if 'yb-cue-rot"' not in s: s = s.replace('>A few words…</span>', '>' + ROT + '</span>', 1)
    if '/*yb-cue*/' not in s: s = s.replace('</style>', CSS + '</style>', 1)
    wr(b, s)
HINT = {
    'CaptureA': ('A single word is enough.', 'A few words are enough. Something only you would know is best.'),
    'HomeEmpty': ('A few words about a moment. A single word is enough.', 'A few words about a moment. Something only you would know is best.'),
    'DecHomeNew': ('A single word is enough. Or wrap', 'A few words are enough. Or wrap'),
    'NewYearHome': ('A single word is enough. Your', 'A few words are enough. Your'),
}
for b, (o, n) in HINT.items():
    s = rd(b)
    if s: wr(b, s.replace(o, n))
# recap seed chips: month · petal · who/where
s = rd('RecapA')
o = "seeds=G?(G.seeds||[]).slice(0,5).map(x=>[x.t,x.m||''])"
n = "seeds=G?(G.seeds||[]).slice(0,5).map(x=>[x.t,[x.m,((A.find(a=>a.k===x.k)||{}).n),x.x].filter(Boolean).join(' · ')])"
s = s.replace(o, n)
wr('RecapA', s)
# canvas board: the one-time ask after a vague seed
s = rd('HomeC')
CARD = ('<div data-yb="cue" style="display:flex;flex-direction:column;gap:10px;background:rgba(36,69,255,.07);border-radius:20px;padding:14px 16px">'
        '<span style="display:flex;flex-direction:column;gap:2px"><span style="font-family:\'Archivo\',sans-serif;font-weight:700;font-size:16px;color:#17142B">Planted. Who or where?</span>'
        '<span style="font-family:\'Archivo\',sans-serif;font-size:14px;color:#17142B">It helps you remember “tired” in December.</span></span>'
        '<span style="display:flex;gap:8px;align-items:center"><span style="flex:1;height:44px;border-radius:14px;background:#fff;display:flex;align-items:center;padding:0 14px;font-family:\'Instrument Serif\',serif;font-style:italic;font-size:19px;color:rgba(23,20,43,.45)">with Ma, at Bedok…</span>'
        '<span style="height:44px;display:flex;align-items:center;padding:0 16px;border-radius:999px;background:#2445FF;color:#fff;font-family:\'Archivo\',sans-serif;font-weight:700;font-size:15px">Add</span>'
        '<span style="height:44px;display:flex;align-items:center;padding:0 8px;font-family:\'Archivo\',sans-serif;font-weight:600;font-size:15px;color:#17142B">Skip</span></span></div>')
if s and 'data-yb="cue"' not in s:
    i = s.find('>Lately</h2>')
    j = s.rfind('<div', 0, s.rfind('<h2', 0, i))
    s2 = s[:j] + CARD + s[j:]
    s2 = s2.replace('<title>', '<title>Who or where? ', 1)
    wr('HomeCue', s2)
cj = json.load(open(P + 'canvas.json'))
hb = cj['boards'].get('HomeC.dc.html', {})
cj['boards']['HomeCue.dc.html'] = {"h": 844, "w": 390, "is_interactive": True, "x": 5640, "y": hb.get("y", 0), "title": "Home: one-time 'Who or where?' after a vague seed (once a day, stops after 2 skips)"}
if 'HomeCue.dc.html' not in cj['order']:
    k = cj['order'].index('HomeC.dc.html') + 1 if 'HomeC.dc.html' in cj['order'] else len(cj['order'])
    cj['order'].insert(k, 'HomeCue.dc.html')
json.dump(cj, open(P + 'canvas.json', 'w'), ensure_ascii=False)
print('cue ok')
