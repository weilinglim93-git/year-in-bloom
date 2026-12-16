#!/usr/bin/env python3
"""Her ask (16 Dec 3:38pm): more introduction at the start, "like a garden journey".
Writes board GardenJourney (was the walk-through for 2 hours; she then chose the gradient cards back) as ONE soft-focus garden
that pans as you go: 5 stops (blur -> seed -> flower -> December opens -> every year leaves a flower),
Skip on every stop, back from stop 2. Style: the deck's Soft focus garden + swirl (pinwheel) petals.
Old three cards stay in gen/glance.py. Idempotent (rewrites the board)."""
import sys, json, math
sys.path.insert(0, '/mnt/project-files/yib-playground/gen')
from common import _page, INK, PAPER, COB, SKY, PINK, YEL, GRN, LIL, CORAL, ORG, DISP, SERIF, BODY
P = sys.argv[1].rstrip('/') + '/'
W, H, N = 390, 500, 5
PERI = '#7D92FF'

def swirl(cx, cy, ang, L, w, fill, r0=7, op=1):
    # one swirl petal, pointing up then rotated; the tip leans clockwise like a pinwheel sail
    d = (f'M0 {-r0:.1f} C{-w*1.15:.1f} {-L*.42:.1f} {-w*.7:.1f} {-L*.92:.1f} {L*.24:.1f} {-L:.1f} '
         f'C{w*.95:.1f} {-L*.78:.1f} {w*.85:.1f} {-L*.38:.1f} 0 {-r0:.1f}Z')
    return f'<path d="{d}" fill="{fill}" opacity="{op}" transform="translate({cx} {cy}) rotate({ang:.1f})"></path>'

def pinflower(cx, cy, lens, w=None, cls='', heart=9):
    cols = [COB, CORAL, SKY, YEL, GRN, LIL, ORG, PERI]
    ps = ''.join(swirl(0, 0, i * 45, L, (w or L * .36), cols[i]) for i, L in enumerate(lens))
    return (f'<g transform="translate({cx} {cy})"><g class="{cls}">{ps}<circle r="{heart + 3}" fill="{PAPER}"></circle>'
            f'<circle r="{heart}" fill="{PINK}"></circle></g></g>')

def stem(x, y0, y1, leaf=True, col=GRN):
    s = f'<path d="M{x} {y0} C{x+3} {(y0+y1)/2} {x-3} {(y0+y1)/2+10} {x} {y1}" stroke="{col}" stroke-width="3.2" fill="none" stroke-linecap="round"></path>'
    if leaf:
        m = (y0 + y1) / 2 + 14
        s += f'<path d="M{x} {m} q14 -14 26 -6 q-12 12 -26 6Z" fill="{GRN}"></path><path d="M{x} {m+16} q-14 -12 -24 -4 q10 10 24 4Z" fill="{GRN}"></path>'
    return s

def seed(x, y, r, c):
    return f'<ellipse cx="0" cy="0" rx="4.2" ry="7" fill="{c}" transform="translate({x} {y}) rotate({r})"></ellipse>'

def sprout(x, y):
    return (f'<path d="M{x} {y} v-16" stroke="{GRN}" stroke-width="2.4" stroke-linecap="round"></path>'
            f'<path d="M{x} {y-12} q-9 -9 -14 -2 q7 6 14 2Z M{x} {y-14} q9 -10 14 -3 q-7 7 -14 3Z" fill="{GRN}"></path>')

def blurfl(x, y, r, c1, c2, op=.45, f='gwB'):
    ps = ''.join(f'<ellipse cx="0" cy="{-r*.9:.1f}" rx="{r*.62:.1f}" ry="{r*.9:.1f}" fill="{c1 if i%2 else c2}" transform="translate({x} {y}) rotate({i*60})"></ellipse>' for i in range(6))
    return f'<g filter="url(#{f})" opacity="{op}">{ps}<circle cx="{x}" cy="{y}" r="{r*.45:.1f}" fill="{YEL}"></circle></g>'

GROUND = 440
def ground():
    return ('<defs><linearGradient id="gwGr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE6CF"></stop><stop offset=".5" stop-color="#D7EFE0"></stop><stop offset="1" stop-color="#FAF7F0" stop-opacity="0"></stop></linearGradient></defs>'
            f'<path d="M-40 {GROUND+8} C300 {GROUND-18} 700 {GROUND-4} 1000 {GROUND-14} S1700 {GROUND-20} 2000 {GROUND-6} V{GROUND+62} H-40Z" fill="url(#gwGr)"></path>'
            f'<path d="M-40 {GROUND+22} C400 {GROUND+6} 800 {GROUND+20} 1200 {GROUND+10} S1800 {GROUND+4} 2000 {GROUND+16} V{GROUND+64} H-40Z" fill="url(#gwGr)"></path>')

# ---- stop 0: the blur (x 0..390)
haze = ''.join(blurfl(x, y, r, a, b, op, 'gwA') for x, y, r, a, b, op in
               ((70, 150, 38, LIL, SKY, .5), (300, 120, 30, CORAL, YEL, .45), (220, 300, 34, SKY, LIL, .42), (90, 360, 26, ORG, YEL, .4)))
fog = ''.join(f'<text x="{x}" y="{y}" filter="url(#gwT)" opacity=".55" style="{SERIF};font-style:italic;font-size:{s}px" fill="{INK}">{t}</text>'
              for x, y, s, t in ((34, 120, 22, 'that Tuesday…'), (196, 196, 24, 'March?'), (40, 262, 20, 'who was there again'), (214, 352, 22, 'the dinner, maybe')))
drop = (f'<g class="yb-gw-fall"><path d="M195 170 C188 240 204 300 196 {GROUND-12}" stroke="{INK}" stroke-opacity=".35" stroke-width="2" stroke-dasharray="1 8" stroke-linecap="round" fill="none"></path>'
        f'<g transform="translate(196 {GROUND-14}) rotate(18)"><ellipse rx="9" ry="14" fill="{COB}"></ellipse><ellipse rx="3" ry="5" cx="-2" cy="-4" fill="#fff" opacity=".5"></ellipse></g></g>')
S0 = haze + fog + drop

# ---- stop 1: seeds, the good, the hard, the in-between (x 390..780)
o = 390
sd = [(30, 2, -20, COB), (62, -2, 30, PINK), (92, 4, -40, YEL), (130, -1, 10, INK), (168, 3, 50, SKY), (204, 0, -15, ORG), (240, 4, 25, LIL), (272, -2, -35, GRN), (312, 3, 15, CORAL), (346, 1, -25, INK)]
S1 = ''.join(seed(o + x, GROUND - 2 + dy, r, c) for x, dy, r, c in sd) + sprout(o + 112, GROUND - 2) + sprout(o + 288, GROUND - 1)
def chip(x, y, r, t):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);background:#fff;color:{INK};border-radius:999px;padding:8px 15px;'
            f'{SERIF};font-style:italic;font-size:18px;white-space:nowrap;box-shadow:0 6px 18px rgba(23,20,43,.10)">{t}</div>')
CH1 = chip(o + 26, 168, -3, 'Kopi with Ma before work') + chip(o + 92, 252, 2, 'Failed my driving test. Again.') + chip(o + 48, 336, -2, 'Rainy run at East Coast')
CH1 += ''.join(f'<span style="position:absolute;left:{o+x}px;top:{y}px;{BODY};font-size:13px;font-weight:700;color:#4A4560">{t}</span>'
               for x, y, t in ((228, 150, 'a good one'), (36, 234, 'a hard one'), (232, 320, 'an in-between')))

# ---- stop 2: your flower (x 780..1170), short even petals = before December
o = 780
S2 = (stem(o + 195, GROUND - 4, 300, True) + pinflower(o + 195, 250, [58] * 8, 22, 'yb-gw-turn', 9)
      + ''.join(f'<path d="M{o+a} {b} Q{o+c} {d} {o+e} {f}" stroke="{INK}" stroke-opacity=".3" stroke-width="2" stroke-dasharray="1 8" stroke-linecap="round" fill="none"></path>{seed(o+a, b, 20, col)}'
                for a, b, c, d, e, f, col in ((44, 382, 90, 300, 150, 262, PINK), (350, 396, 320, 330, 246, 276, SKY), (330, 150, 300, 180, 244, 218, YEL))))
CH2 = ''.join(f'<span style="position:absolute;left:{o+x}px;top:{y}px;background:{bg};color:{fg};border-radius:999px;padding:5px 11px;{BODY};font-size:14px;font-weight:700;white-space:nowrap">{t}</span>'
              for x, y, t, bg, fg in ((222, 118, 'Love', '#fff', INK), (36, 208, 'Family', '#fff', INK), (262, 300, 'Health', '#fff', INK)))

# ---- stop 3: December, it opens (x 1170..1560): petals as long as their scores, dotted ring = 10
o = 1170
lens = [96, 70, 88, 54, 104, 78, 62, 92]
S3 = (stem(o + 195, GROUND - 4, 330, True)
      + f'<circle cx="{o+195}" cy="226" r="112" fill="none" stroke="#4A4560" stroke-opacity=".38" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0.1 10"></circle>'
      + pinflower(o + 195, 226, lens, None, 'yb-gw-open', 11))
CH3 = (f'<span style="position:absolute;left:{o+272}px;top:340px;transform:rotate(8deg);background:{YEL};color:{INK};border-radius:999px;padding:7px 13px;{DISP};font-weight:900;font-size:18px;box-shadow:0 6px 16px rgba(23,20,43,.12)">+1</span>'
       f'<span style="position:absolute;left:{o+24}px;top:96px;{BODY};font-size:13px;font-weight:700;color:#4A4560">a full ten</span>')

# ---- stop 4: every year leaves a flower (x 1560..1950)
o = 1560
def head(x, y, k, inner):
    return f'<g transform="translate({x} {y}) scale({k})">{inner}</g>'
def tulip(x, y, c):
    return stem(x, GROUND - 2, y + 12, True) + head(x, y, 1.5, f'<path d="M-16 -6 q2 26 16 26 q14 0 16 -26 l-8 8 l-8 -12 l-8 12Z" fill="{c}"></path>')
def daisy(x, y):
    p = ''.join(f'<ellipse cx="0" cy="-13" rx="4.2" ry="10" fill="#fff" stroke="{INK}" stroke-width="1.2" transform="rotate({i*30})"></ellipse>' for i in range(12))
    return stem(x, GROUND - 2, y + 8, True) + head(x, y, 1.45, p + f'<circle r="7" fill="{YEL}"></circle>')
def dots4(x, y, c):
    return stem(x, GROUND - 2, y + 10, True) + head(x, y, 1.4, ''.join(f'<circle cx="{dx}" cy="{dy}" r="11" fill="{c}"></circle>' for dx, dy in ((0, -11), (11, 0), (0, 11), (-11, 0))) + f'<circle r="6" fill="{YEL}"></circle>')
def lav(x, y):
    return stem(x, GROUND - 2, y + 50, False) + head(x, y, 1.35, ''.join(f'<ellipse cx="{3 if i%2 else -3}" cy="{i*9}" rx="5" ry="6" fill="{LIL}"></ellipse>' for i in range(7)))
def ring(x, y):
    p = ''.join(f'<circle cx="{13*math.cos(math.radians(a)):.1f}" cy="{13*math.sin(math.radians(a)):.1f}" r="9" fill="#fff" stroke="{LIL}" stroke-width="1.6"></circle>' for a in range(0, 360, 60))
    return stem(x, GROUND - 2, y + 12, True) + head(x, y, 1.4, p + f'<circle r="5" fill="{PINK}"></circle>')
def bud(x, y):
    return (stem(x, GROUND - 2, y + 10, False) + head(x, y, 1.4, f'<path d="M0 -14 q12 10 0 22 q-12 -12 0 -22Z" fill="{PERI}"></path>'
            + f'<path d="M0 8 q-10 -2 -10 -12 q8 2 10 12Z M0 8 q10 -2 10 -12 q-8 2 -10 12Z" fill="{GRN}"></path>'))
S4 = (tulip(o + 36, 322, ORG) + daisy(o + 92, 278) + dots4(o + 146, 318, COB)
      + f'<g>{stem(o + 204, GROUND - 2, 252, True)}{pinflower(o + 204, 238, [48, 40, 45, 34, 50, 42, 37, 46], None, "", 8)}</g>'
      + lav(o + 262, 300) + ring(o + 312, 268) + bud(o + 356, 372))
CH4 = (f'<span style="position:absolute;left:{o+322}px;top:452px;{BODY};font-size:13px;font-weight:700;color:#4A4560;white-space:nowrap">this year</span>'
       f'<span style="position:absolute;left:{o+24}px;top:170px;{BODY};font-size:13px;font-weight:700;color:#4A4560">years you’ve wrapped</span>')

DEFS = ('<defs><filter id="gwA" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"></feGaussianBlur></filter>'
        '<filter id="gwB" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"></feGaussianBlur></filter>'
        '<filter id="gwT" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="2.6"></feGaussianBlur></filter></defs>')
# soft edges that pan with the garden: blurred flowers between the stops
EDGE = ''.join(blurfl(x, y, r, a, b, op) for x, y, r, a, b, op in
               ((392, 110, 30, SKY, LIL, .4), (760, 400, 26, PINK, YEL, .35), (1000, 96, 34, YEL, CORAL, .38), (1172, 400, 30, LIL, SKY, .35), (1540, 120, 30, CORAL, YEL, .38), (1930, 330, 34, SKY, LIL, .4)))
SCENE = (f'<svg viewBox="0 0 {W*N} 560" width="{W*N}" height="560" aria-hidden="true" style="position:absolute;left:0;top:0;overflow:visible">{DEFS}'
         f'{EDGE}{ground()}{S0}{S1}{S2}{S3}{S4}</svg>' + CH1 + CH2 + CH3 + CH4)

ARROW = '<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"></path></svg>'
BACK = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12H5M11 6l-6 6 6 6"></path></svg>'
GLOW = ('<div aria-hidden="true" style="position:absolute;inset:0;pointer-events:none;'
        'background:radial-gradient(90% 55% at 105% -5%,rgba(255,225,77,.55) 0%,rgba(255,233,168,.25) 40%,rgba(250,247,240,0) 75%),'
        'radial-gradient(70% 40% at -10% 45%,rgba(182,156,255,.18) 0%,rgba(250,247,240,0) 70%)"></div>')
LIGHTS = ''.join(f'<span aria-hidden="true" class="yb-gw-light" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:{c};opacity:{op};filter:blur(4px);animation-delay:{dl}s"></span>'
                 for x, y, s, c, op, dl in ((40, 470, 18, '#fff', .8, 0), (330, 90, 14, YEL, .6, 2), (300, 430, 20, '#fff', .7, 4), (120, 70, 10, SKY, .5, 1), (250, 520, 12, LIL, .5, 3)))

dots = ''.join(f'<span style="width:{{{{ d{i}w }}}};height:8px;border-radius:999px;background:{{{{ d{i}c }}}};transition:width .3s"></span>' for i in range(N))
body = (f'<div data-yb-glance data-yb-garden style="width:390px;height:844px;position:relative;overflow:hidden;background:{PAPER};color:{INK}">{GLOW}'
        f'<div data-yb-gwscene class="{{{{ sceneCls }}}}" style="position:absolute;left:0;top:36px;width:{W*N}px;height:560px;transform:translateX({{{{ sx }}}});transition:transform .8s cubic-bezier(.45,.05,.2,1)">{SCENE}</div>'
        f'{LIGHTS}'
        # top bar
        '<div style="position:absolute;left:20px;right:24px;top:20px;display:flex;justify-content:space-between;align-items:center">'
        '<sc-if value="{{ notFirst }}" hint-placeholder-val="{{ false }}"><button type="button" onClick="{{ prev }}" aria-label="Back"'
        f' style="width:44px;height:44px;border-radius:50%;border:0;background:rgba(255,255,255,.85);display:flex;align-items:center;justify-content:center;color:{INK};cursor:pointer;padding:0">{BACK}</button></sc-if>'
        '<sc-if value="{{ first }}" hint-placeholder-val="{{ true }}"><span style="width:44px;height:44px"></span></sc-if>'
        '<a href="{{ goHref }}" data-yb-glancego data-yb-skip '
        f'style="{BODY};font-weight:700;font-size:16px;color:{INK};text-decoration:none;min-height:44px;display:flex;align-items:center">Skip</a></div>'
        # words
        f'<div style="position:absolute;left:28px;right:28px;top:548px;display:flex;flex-direction:column;gap:10px">'
        f'<h1 style="margin:0;{DISP};font-weight:900;font-size:30px;line-height:1.02">{{{{ title }}}}</h1>'
        f'<p style="margin:0;{SERIF};font-size:21px;line-height:1.22">{{{{ line }}}}</p></div>'
        # foot
        '<sc-if value="{{ notLast }}" hint-placeholder-val="{{ true }}">'
        f'<div style="position:absolute;left:28px;right:28px;bottom:36px;display:flex;align-items:center;justify-content:space-between">'
        f'<div aria-label="{{{{ stepLabel }}}}" style="display:flex;align-items:center;gap:6px">{dots}</div>'
        f'<button type="button" onClick="{{{{ next }}}}" aria-label="Next" class="yb-btn" style="width:64px;height:64px;border-radius:50%;border:0;background:{INK};color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0">{ARROW}</button></div></sc-if>'
        '<sc-if value="{{ last }}" hint-placeholder-val="{{ false }}">'
        f'<div style="position:absolute;left:28px;right:28px;bottom:36px;display:flex;align-items:center;justify-content:space-between">'
        f'<div aria-label="{{{{ stepLabel }}}}" style="display:flex;align-items:center;gap:6px">{dots}</div>'
        f'<a href="YearGlance.dc.html" data-yb-gwcards="1" aria-label="Next" class="yb-btn" style="width:64px;height:64px;border-radius:50%;background:{INK};color:#fff;display:flex;align-items:center;justify-content:center;text-decoration:none">{ARROW}</a></div></sc-if>'
        '</div>')

CSS = '''<style>/*yb-garden*/
@keyframes ybGwFall{0%{transform:translateY(-120px);opacity:0}70%{transform:translateY(6px);opacity:1}100%{transform:none}}
@keyframes ybGwTurn{0%{transform:rotate(-50deg)}100%{transform:rotate(0)}}
@keyframes ybGwOpen{0%{transform:scale(.55) rotate(-30deg)}100%{transform:scale(1) rotate(0)}}
@keyframes ybGwLight{0%,100%{transform:translate(0,0)}50%{transform:translate(6px,-26px)}}
.yb-gw-fall{animation:ybGwFall 1.1s cubic-bezier(.3,1.3,.5,1) .2s both}
.yb-gw-s2 .yb-gw-turn{animation:ybGwTurn 1.2s cubic-bezier(.2,.8,.2,1) .5s both}
.yb-gw-s3 .yb-gw-open{animation:ybGwOpen 1.2s cubic-bezier(.3,1.2,.5,1) .5s both}
.yb-gw-light{animation:ybGwLight 8s ease-in-out infinite}
@media (prefers-reduced-motion:reduce){[data-yb-gwscene]{transition:none!important}.yb-gw-fall,.yb-gw-turn,.yb-gw-open,.yb-gw-light{animation:none!important}}
</style>'''

STOPS = [
    ('By December, most of the year is a blur.', 'Year in Bloom keeps your moments, so you can see your whole year.'),
    ('Every moment is a seed.', 'Plant a few words about a moment, any day. The good, the hard, the in-between.'),
    ('Your seeds grow a flower.', 'Each petal is a part of your life, like Love, Family or Health. Your seeds land on its petals.'),
    ('In December, it opens.', 'Score each petal from 1 to 10 and see your year whole. Then ask: what would a +1 look like?'),
    ('Every year leaves a flower.', '{{KEEP}}'),
]
JS = ("renderVals(){const s=this.state||{};const set=(o)=>this.setState(o);const N=5;const c=Math.max(0,Math.min(N-1,s.c||0));\n"
      "const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;\n"
      "const MO=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];\n"
      "const td=(G&&G.today)||'10 Feb';const mi=Math.max(0,MO.indexOf((td.split(' ')[1]||'Feb').slice(0,3)));\n"
      "const KEEP='Wrap your year into a recap to keep, plant hopes for the next, and watch your garden grow.';\n"
      "const ST=" + json.dumps(STOPS, ensure_ascii=False) + ";\n"
      "const D={};for(let i=0;i<N;i++){D['d'+i+'w']=i===c?'22px':'8px';D['d'+i+'c']=i<=c?'#17142B':'rgba(23,20,43,.2)';}\n"
      "return Object.assign(D,{c0:c===0,first:c===0,notFirst:c>0,last:c===N-1,notLast:c<N-1,sx:(-c*390)+'px',sceneCls:'yb-gw-s'+c,\n"
      "title:ST[c][0],line:ST[c][1]==='{{KEEP}}'?KEEP:ST[c][1],stepLabel:'Stop '+(c+1)+' of '+N,\n"
      "next:()=>set({c:Math.min(N-1,c+1)}),prev:()=>set({c:Math.max(0,c-1)}),\n"
      "goHref:mi===11?'NameDec.dc.html':mi===0?'NameJan.dc.html':'Name.dc.html'});}")

html = _page('Walk-through', body + CSS, logic=JS)
open(P + 'GardenJourney.dc.html', 'w', encoding='utf-8').write(html)
cj = json.load(open(P + 'canvas.json'))
# 16 Dec 6:08pm HER PICK: garden first, then the three gradient cards (YearGlance), then Name.
# Skip on any garden stop skips both. SplashFirst's Begin now opens the garden.
if 'YearGlance.dc.html' in cj['boards']:
    cj['boards']['YearGlance.dc.html']['title'] = 'Walk-through 2 of 2: three cards (after the garden journey)'
cj['boards']['GardenJourney.dc.html'] = {'h': 844, 'w': 390, 'is_interactive': True, 'x': 4700, 'y': 2500,
    'title': 'Walk-through 1 of 2: a garden journey (first open, after the opening screen)'}
cj['boards']['GardenJourney.dc.html']['title'] = 'Walk-through 1 of 2: a garden journey (first open, after the opening screen)'
if 'GardenJourney.dc.html' not in cj.get('order', []):
    o = cj.setdefault('order', []); o.insert(o.index('YearGlance.dc.html') + 1 if 'YearGlance.dc.html' in o else len(o), 'GardenJourney.dc.html')
json.dump(cj, open(P + 'canvas.json', 'w'), ensure_ascii=False)
sf = open(P + 'SplashFirst.dc.html').read().replace('href="YearGlance.dc.html"', 'href="GardenJourney.dc.html"')
open(P + 'SplashFirst.dc.html', 'w').write(sf)
print('garden walk ok')
