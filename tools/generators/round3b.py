"""Test round 3, the smaller points (ages 13 to 50). Idempotent per board (marker yb-r3b).
- RecapA: opener says whose year it is and "About 1 minute" (not a second instruction);
  "Skip to my card" on every slide before the card; "Now, plant 2027" is a pill, not a small link.
- WheelCheckIn, DecWheel, DecWheelNew: 4 short reasons that fit one row, no sideways scroll.
- PlantHopes: hope ideas wrap onto lines instead of a sideways row.
- CaptureA: placeholder starts with "e.g."; after planting, "Add more detail" opens Edit seed.
- RecapTab: hopes line says they're sealed; new "My 2026 so far" row opens Seeds.
- Wheel, WheelEmpty: before any scores, petal labels show how many seeds each petal has.
"""
import sys, os
D = sys.argv[1]
A = "font-family:'Archivo',sans-serif"
M = '/*yb-r3b*/'

def rw(name, fn):
    p = os.path.join(D, name + '.dc.html'); t = open(p).read()
    if M in t:
        print(name, 'already'); return
    u = fn(t)
    u = u.replace('</style>', M + '</style>', 1)
    open(p, 'w').write(u); print(name, ': r3b')

def must(t, a, b):
    assert a in t, a[:90]
    return t.replace(a, b, 1)

def recap(t):
    t = must(t, '<div style="position:absolute;left:28px;right:28px;top:420px"><div class="yb-rise" style="font-family:\'Archivo\',sans-serif;font-stretch:125%;font-weight:800;letter-spacing:-.02em;font-size:64px;font-weight:900;line-height:.95">2026,</div>',
             '<div style="position:absolute;left:28px;right:28px;top:380px"><div class="yb-rise" style="font-family:\'Instrument Serif\',serif;font-style:italic;font-size:34px;line-height:1;margin-bottom:6px">Wei’s</div><div class="yb-rise" style="font-family:\'Archivo\',sans-serif;font-stretch:125%;font-weight:800;letter-spacing:-.02em;font-size:64px;font-weight:900;line-height:.95">2026,</div>')
    t = must(t, 'font-size:16px;margin-top:16px">Tap to begin</div>', 'font-size:16px;margin-top:16px">About 1 minute</div>')
    t = must(t, '<a href="PlantIntro.dc.html" style="font-family:\'Archivo\',sans-serif;font-weight:700;font-size:16px;color:#2445FF;text-decoration:none;padding:6px">Now, plant 2027</a>',
             f'<a href="PlantIntro.dc.html" style="{A};font-weight:700;font-size:16px;color:#fff;background:#2445FF;text-decoration:none;padding:10px 18px;border-radius:999px">Now, plant 2027</a>')
    # Skip to my card: above the tap zones, bottom left
    anchor = '<sc-if value="{{ more }}" hint-placeholder-val="{{ true }}"><button type="button" aria-label="Back" onClick="{{ back }}"'
    SKIP = ('<sc-if value="{{ canSkip }}" hint-placeholder-val="{{ true }}"><button type="button" onClick="{{ skipCard }}" '
            f'style="all:unset;cursor:pointer;position:absolute;left:20px;bottom:34px;z-index:3;height:44px;display:flex;align-items:center;padding:0 16px;border-radius:999px;background:rgba(255,255,255,.75);{A};font-weight:700;font-size:15px;color:#17142B">Skip to my card</button></sc-if>')
    t = must(t, anchor, SKIP + anchor)
    t = must(t, 'next:()=>this.setState({i:Math.min(N-1,i+1)}),', 'next:()=>this.setState({i:Math.min(N-1,i+1)}),canSkip:i>0&&i<N-1,skipCard:()=>this.setState({i:N-1}),')
    return t
rw('RecapA', recap)

def score(t):
    t = must(t, 'const WHY=["Out of my hands", "Timing", "Energy", "People", "Other priorities", "By choice"];',
             'const WHY=["Timing", "Energy", "People", "By choice"];')
    t = must(t, 'height:34px;display:flex;gap:6px;overflow-x:auto;padding:0 20px', 'height:34px;display:flex;gap:6px;overflow:hidden;justify-content:center;padding:0 20px')
    return t
for b in ('WheelCheckIn', 'DecWheel', 'DecWheelNew'):
    rw(b, score)

def hopes(t):
    t = must(t, 'style="display:flex;gap:6px;flex-wrap:nowrap;overflow-x:auto;margin:0 -16px;padding:0 16px 2px;scrollbar-width:none"',
             'style="display:flex;gap:6px;flex-wrap:wrap;padding:0 0 2px"')
    # only the ideas that fit on two lines
    t = must(t, "sug:cur.sug.map(t=>", "sug:(()=>{let r=1,x=0;const o=[];for(const q of cur.sug){const w=q.length*7.3+34;if(x&&x+6+w>318){r++;x=0}if(r>2)break;x+=(x?6:0)+w;o.push(q)}return o})().map(t=>")
    # Why it matters folds away until wanted
    a = '<label style="display:flex;flex-direction:column;gap:6px"><span style="font-family:\'Archivo\',sans-serif;font-weight:700;font-size:15px">Why it matters'
    i = t.index(a); j = t.index('</label>', i) + len('</label>')
    t = t[:i] + '<sc-if value="{{ whyOpen }}" hint-placeholder-val="{{ false }}">' + t[i:j] + '</sc-if>' + (
        '<sc-if value="{{ whyClosed }}" hint-placeholder-val="{{ true }}"><button type="button" onClick="{{ openWhy }}" '
        f'style="all:unset;cursor:pointer;align-self:flex-start;height:40px;display:flex;align-items:center;{A};font-weight:700;font-size:15px;color:#2445FF">+ Why it matters <span style="font-weight:500;color:#4A4560;margin-left:4px">· optional</span></button></sc-if>') + t[j:]
    t = must(t, "cta:'Next: one word',", "cta:'Next: one word',whyOpen:!!((this.state||{}).whyOpen||(Y[cur.k]||'').trim()),whyClosed:!((this.state||{}).whyOpen||(Y[cur.k]||'').trim()),openWhy:()=>this.setState({whyOpen:true}),")
    return t
rw('PlantHopes', hopes)

def cap(t):
    t = must(t, 'placeholder="first swim of the year"', 'placeholder="e.g. first swim of the year"')
    t = must(t, '<a href="HomeC.dc.html" style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:17px;color:#17142B;padding:10px">Back to Home</a>',
             f'<div style="display:flex;gap:22px"><a href="SeedEdit.dc.html" data-yb-more="1" style="{A};font-weight:600;font-size:17px;color:#17142B;padding:10px">Add more detail</a>'
             '<a href="HomeC.dc.html" style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:17px;color:#17142B;padding:10px">Back to Home</a></div>')
    return t
rw('CaptureA', cap)

def rtab(t):
    t = must(t, '>A hope for any petal. Change it any time.<', '>Sealed till your December wrap.<')
    ROW = ('<a href="Seeds.dc.html" data-yb-sofar="1" style="display:flex;align-items:center;gap:14px;background:#fff;border-radius:20px;padding:10px 16px 10px 10px;text-decoration:none;color:#17142B">'
           '<span style="width:46px;height:46px;border-radius:14px;background:#E6F7EE;display:flex;align-items:center;justify-content:center;flex:none"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="#18B26B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20v-8M12 12c0-4-3-6-7-6 0 4 3 6 7 6zM12 14c0-3 2.5-5 6-5 0 3-2.5 5-6 5z"></path></svg></span>'
           '<span style="display:flex;flex-direction:column;gap:1px;min-width:0"><span style="font-family:\'Instrument Serif\',serif;font-weight:400;font-style:italic;font-size:23px;line-height:1.1">My 2026 so far</span>'
           f'<span style="{A};font-weight:600;font-size:14px">24 seeds, month by month</span></span></a>')
    return must(t, '<a href="MyHopes.dc.html" style="display:flex;align-items:center;gap:14px;background:#fff;border-radius:20px;', ROW + '<a href="MyHopes.dc.html" style="display:flex;align-items:center;gap:14px;background:#fff;border-radius:20px;')
rw('RecapTab', rtab)

def wheel(t):
    return must(t, "return {n:a.n,v:sc[a.k]||'',", "const _n=(a.s||[]).length;return {n:a.n,v:sc[a.k]||(any||!_n?'':(_n===1?'· 1 seed':'· '+_n+' seeds')),")
for b in ('Wheel', 'WheelEmpty', 'WheelFirstLook'):
    rw(b, wheel)
