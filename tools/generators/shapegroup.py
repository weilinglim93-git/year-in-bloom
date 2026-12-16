#!/usr/bin/env python3
"""Your shape (WheelReflect), her ask 16 Dec 11am: group the scores (Most full / Room to grow / The rest)
instead of labels round the flower, and a bigger "What do you notice?" box. First view fits with no scrolling;
"The next 6 months" stays below it. Idempotent (marker data-yb-groups). Run after calmpass, before readpass."""
import os, sys
D = sys.argv[1] if len(sys.argv) > 1 else 'project'
p = os.path.join(D, 'WheelReflect.dc.html')
s = open(p).read()
if 'data-yb-groups' in s:
    print('shapegroup: nothing to do'); sys.exit()

def cut(s, a, b):
    i = s.index(a); j = s.index(b, i) + len(b)
    return s[:i], s[i:j], s[j:]

# 1. one-line subtitle, scroll area starts higher
old_sub = 'The longer the petal, the higher your score. Most shapes are uneven, and that’s normal.'
assert old_sub in s
s = s.replace(old_sub, 'Longer petal, higher score. Uneven is normal.', 1)
SCROLL = '<div style="position:absolute;left:0;right:0;top:206px;bottom:104px;overflow-y:auto;padding:0 22px 18px;display:flex;flex-direction:column;gap:14px">'
assert SCROLL in s
s = s.replace('<div style="position:absolute;left:24px;right:24px;top:82px;display:flex;flex-direction:column;gap:8px"><h1', '<div style="position:absolute;left:24px;right:160px;top:84px;display:flex;flex-direction:column;gap:8px"><h1', 1)
s = s.replace(SCROLL, '__FLOWER__' + SCROLL.replace('top:206px', 'top:212px').replace('gap:14px', 'gap:14px;padding-top:4px'), 1)

# 2. flower without the name labels + grouped scores, replacing labels, HL chips, even line, low note and the score key
FLOWER = ('<div data-yb-key="1" style="position:absolute;right:16px;top:68px;width:132px;height:132px">'
          '<svg viewBox="-6 -6 212 212" role="img" aria-label="Your Wheel of Life" style="position:absolute;inset:0;width:132px;height:132px;overflow:visible">'
          '<sc-for list="{{ petals }}" as="p" hint-placeholder-count="9"><path d="{{ p.d }}" transform="{{ p.t }}" fill="{{ p.fill }}" fill-opacity="{{ p.fo }}" stroke="{{ p.st }}" stroke-width="{{ p.sw }}" stroke-dasharray="{{ p.dash }}"></path></sc-for>'
          '<polygon points="{{ poly }}" fill="rgba(255,255,255,.18)" stroke="#17142B" stroke-opacity=".7" stroke-width="1.6" stroke-linejoin="round"></polygon>'
          '<circle cx="100" cy="100" r="11" fill="#FFE14D" stroke="#17142B" stroke-width="1.5"></circle></svg></div>')
CHIP = ("<span style=\"display:inline-flex;align-items:center;gap:6px;height:28px;padding:0 10px 0 9px;border-radius:999px;background:{{ c.bg }};"
        "font-family:'Archivo',sans-serif;font-size:14px;color:#17142B;white-space:nowrap\">"
        '<span aria-hidden="true" style="width:9px;height:9px;border-radius:50%;flex:none;background:{{ c.col }}"></span>'
        '{{ c.n }} <b style="font-variant-numeric:tabular-nums">{{ c.v }}</b></span>')
GROUPS = ('<div data-yb-groups="1" style="background:rgba(255,255,255,.86);border-radius:20px;padding:6px 14px;display:flex;flex-direction:column">'
          '<sc-for list="{{ groups }}" as="g" hint-placeholder-count="3">'
          '<div style="display:flex;flex-direction:column;gap:7px;padding:10px 0;{{ g.line }}">'
          "<span style=\"font-family:'Archivo',sans-serif;font-weight:700;font-size:13px;line-height:1.2;color:{{ g.lc }}\">{{ g.lab }}</span>"
          '<span style="display:flex;flex-wrap:wrap;gap:6px">'
          '<sc-for list="{{ g.items }}" as="c" hint-placeholder-count="2">' + CHIP + '</sc-for></span></div></sc-for></div>'
          '<sc-if value="{{ lowNote }}" hint-placeholder-val="{{ true }}"><div style="text-align:center;font-family:\'Instrument Serif\',serif;font-style:italic;font-size:18px;line-height:1.3;color:#3C3752;margin-top:-4px">A short petal can mean a hard season, not a failing.</div></sc-if>')
a, mid, b = cut(s, '<div data-yb-key="1"', '<label style="display:flex;flex-direction:column;gap:8px">')
s = a + GROUPS + '<label style="display:flex;flex-direction:column;gap:8px">' + b

s = s.replace('__FLOWER__', FLOWER, 1)
# 3. bigger notice box
s = s.replace('resize:none;min-height:84px"></textarea>', 'resize:none;min-height:140px"></textarea>', 1)
s = s.replace('<span style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="{{ starters }}"', '<span style="display:flex;flex-wrap:nowrap;overflow-x:auto;gap:6px;margin:0 -22px;padding:0 22px"><sc-for list="{{ starters }}"', 1)
s = s.replace('data-yb-starter="1" onClick="{{ c.pick }}" style="all:unset;cursor:pointer;height:34px;', 'data-yb-starter="1" onClick="{{ c.pick }}" style="all:unset;cursor:pointer;flex:none;white-space:nowrap;height:34px;', 1)
s = s.replace('<textarea rows="3" data-yb-notice="1"', '<textarea rows="5" data-yb-notice="1"', 1)

# 4. data for the groups
JS = ("groups:(()=>{if(!hi)return [];const hv=sc[hi.k],lv=sc[lo.k];const chip=(a)=>({n:a.n,v:sc[a.k],col:a.c,bg:a.c+'26'});"
      "const desc=(l)=>l.slice().sort((x,y)=>sc[y.k]-sc[x.k]);let G2;"
      "if(hv===lv)G2=[{lab:'All petals',items:sco.map(chip)}];"
      "else G2=[{lab:'Most full',items:sco.filter(a=>sc[a.k]===hv).map(chip)},{lab:'Room to grow',items:sco.filter(a=>sc[a.k]===lv).map(chip)},"
      "{lab:'The rest',items:desc(sco.filter(a=>sc[a.k]!==hv&&sc[a.k]!==lv)).map(chip)}].filter(g=>g.items.length);"
      "return G2.map((g,i)=>Object.assign(g,{line:i?'border-top:1px solid #ECE8F3':'',lc:g.lab==='The rest'?'#4A4560':'#17142B'}));})(),")
assert 'labels:labels,' in s
s = s.replace('labels:labels,', JS + 'labels:labels,', 1)
open(p, 'w').write(s)
print('shapegroup: WheelReflect')
