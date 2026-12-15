#!/usr/bin/env python3
"""Walk-through after Name: three swipe cards (Plant a seed / Watch it bloom / Keep your year).
Replaces the 'at a glance' timeline (council of wellness coach + UX copywriter + UI designer, 15 Dec 7pm).
Board name stays YearGlance so routing keeps working. Idempotent (rewrites the board)."""
import sys, json, math, re
sys.path.insert(0, '/mnt/project-files/yib-playground/gen')
from common import page, BQ, INK, PAPER, COB, SKY, PINK, YEL, GRN, LIL, CORAL, ORG, DISP, SERIF, BODY
from almond import soft
P = sys.argv[1].rstrip('/') + '/'

def pet(cx, cy, ang, L, half, fill, stroke='#fff', sw=3):
    a = math.radians(ang - 90)
    tx, ty = cx + L * math.cos(a), cy + L * math.sin(a)
    return f'<path d="{soft(cx, cy, tx, ty, half)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"></path>'

ARROW = '<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"></path></svg>'
BACK = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12H5M11 6l-6 6 6 6"></path></svg>'
STAR = lambda c, s, r, x, y: f'<svg viewBox="0 0 64 64" aria-hidden="true" class="yb-stk" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({r}deg);overflow:visible"><path d="M32 3l6 11 12-4-3 12 12 6-11 7 6 11-13-1-2 13-9-9-9 9-2-13-13 1 6-11-11-7 12-6-3-12 12 4z" fill="{c}" stroke="#fff" stroke-width="3" stroke-linejoin="round"></path></svg>'
GRAIN = '<div class="yb-grain" style="position:absolute;inset:0;pointer-events:none"></div>'

# card 1: a seed with a sprout + two seed chips
seed = (f'<svg viewBox="0 0 240 260" aria-hidden="true" class="yb-gl-drop" style="position:absolute;left:75px;top:150px;width:240px;height:260px;overflow:visible;transform:rotate(-6deg)">'
        f'<path d="M120 112 C118 80 122 60 128 40" fill="none" stroke="{GRN}" stroke-width="7" stroke-linecap="round"></path>'
        + pet(126, 62, -55, 58, 15, GRN, '#fff', 3) + pet(124, 74, 50, 50, 13, '#2BD07F', '#fff', 3) +
        pet(120, 250, 0, 150, 48, '#FFF4DE', '#fff', 5) +
        '</svg>')
chip = lambda t, x, y, r, bg='#fff', col=INK: f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);background:{bg};color:{col};border-radius:999px;padding:9px 16px;{SERIF};font-style:italic;font-size:19px;white-space:nowrap;box-shadow:0 6px 18px rgba(23,20,43,.12)">{t}</div>'
ART1 = seed + chip('Kopi with Ma before work', 22, 120, -4) + chip('Failed my driving test. Again.', 120, 404, 3) + STAR(YEL, 46, 12, 300, 160) + STAR(PINK, 30, -10, 46, 360)

# card 2: the flower, petals at different lengths, three seeds flying in
cols = [PINK, ORG, SKY, CORAL, COB, YEL, GRN, LIL]
lens = [112, 84, 100, 70, 118, 92, 78, 104]
fl = ''.join(pet(195, 290, i * 45, lens[i], lens[i] * .27, cols[i], '#fff', 3) for i in range(8))
fl = f'<g class="yb-gl-bloom" style="transform-origin:195px 290px">{fl}<circle cx="195" cy="290" r="20" fill="{YEL}" stroke="#fff" stroke-width="4"></circle></g>'
seeds = ''.join(f'<g transform="translate({x} {y}) rotate({r})">{pet(0, 14, 0, 28, 9, "#FFF4DE", "#fff", 2.5)}</g>' for x, y, r in ((58, 168, -30), (330, 150, 25), (316, 430, 160)))
trail = f'<path d="M70 176 Q120 200 160 250 M322 162 Q280 200 236 246 M310 420 Q270 380 232 326" fill="none" stroke="rgba(255,255,255,.7)" stroke-width="2.5" stroke-dasharray="2 9" stroke-linecap="round"></path>'
ART2 = f'<svg viewBox="0 0 390 520" aria-hidden="true" style="position:absolute;left:0;top:0;width:390px;height:520px;overflow:visible">{trail}{seeds}{fl}</svg>' + chip('Family', 236, 430, 4, '#fff') + STAR(YEL, 40, -8, 40, 400)

# card 3: her bouquet + stickers
ART3 = (f'<div class="yb-gl-sway" style="position:absolute;left:100px;top:96px;width:190px;height:300px">{BQ.replace("<svg", "<svg style=\"width:100%;height:100%;overflow:visible\"", 1)}</div>'
        + STAR(PINK, 50, 10, 296, 130) + STAR(COB, 34, -14, 52, 190) + STAR(YEL, 28, 20, 76, 380)
)

CARDS = [
    ('c0', f'radial-gradient(120% 70% at 0% 0%,#7FA0FF 0%,rgba(127,160,255,0) 60%),radial-gradient(90% 60% at 100% 30%,{SKY} 0%,rgba(76,194,255,0) 70%),linear-gradient(170deg,{COB} 0%,#3D63FF 50%,#5AA8FF 100%)', '#fff', ART1,
     'Plant a seed.', 'The good bits fade fast. Keep a few words about a moment, any day. Heavy ones too.'),
    ('c1', f'radial-gradient(100% 60% at 100% 0%,#FFB3DC 0%,rgba(255,179,220,0) 60%),radial-gradient(90% 60% at 0% 100%,{ORG} 0%,rgba(255,154,60,0) 70%),linear-gradient(170deg,{PINK} 0%,#FF6A9A 55%,{CORAL} 100%)', '#fff', ART2,
     'Watch it bloom.', 'Each seed lands on a petal, a part of your life. See what feels full, and what needs care.'),
    ('c2', f'radial-gradient(100% 60% at 0% 0%,#FFF2A6 0%,rgba(255,242,166,0) 60%),radial-gradient(90% 60% at 100% 55%,#B9F0C8 0%,rgba(185,240,200,0) 70%),linear-gradient(170deg,{YEL} 0%,#D8F27A 45%,#CDBBFF 100%)', INK, ART3,
     'Keep your year.', '{{ keepLine }}'),
]

def dots(i, col):
    out = ''
    for j in range(3):
        on = j == i
        out += f'<svg viewBox="0 0 20 20" width="{18 if on else 10}" height="{18 if on else 10}" aria-hidden="true"><path d="{soft(10, 19, 10, 1, 4.2)}" transform="rotate(90 10 10)" fill="{col if on else "none"}" stroke="{col}" stroke-width="2"></path></svg>'
    return f'<div aria-label="Card {i + 1} of 3" style="display:flex;align-items:center;gap:8px">{out}</div>'

body = '<div data-yb-glance style="width:390px;height:844px;position:relative;overflow:hidden;background:#FAF7F0">'
for i, (k, bg, fg, art, title, line) in enumerate(CARDS):
    back = '<span style="width:44px;height:44px"></span>' if i == 0 else ('<button type="button" onClick="{{ prev }}" aria-label="Previous card"' + \
        f' style="width:44px;height:44px;border-radius:50%;border:0;background:rgba(255,255,255,.85);display:flex;align-items:center;justify-content:center;color:{INK};cursor:pointer;padding:0">{BACK}</button>')
    if i < 2:
        foot = (f'<div style="position:absolute;left:28px;right:28px;bottom:40px;display:flex;align-items:center;justify-content:space-between">{dots(i, fg)}'
                f'<button type="button" onClick="{{{{ next }}}}" aria-label="Next" class="yb-btn" style="width:64px;height:64px;border-radius:50%;border:0;background:{INK if fg == INK else "#fff"};color:{"#fff" if fg == INK else INK};display:flex;align-items:center;justify-content:center;cursor:pointer">{ARROW}</button></div>')
    else:
        foot = (f'<div style="position:absolute;left:28px;right:28px;bottom:40px;display:flex;flex-direction:column;gap:18px">{dots(i, fg)}'
                f'<a href="{{{{ goHref }}}}" data-yb-glancego class="yb-btn" style="display:block;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:19px;border-radius:999px;text-decoration:none">Let’s go</a><p style="margin:-4px 0 0;text-align:center;{BODY};font-size:14px;line-height:20px;color:{INK}">Free, and all yours. Your year lives on this phone.</p></div>')
    skip = '' if i == 2 else f'<a href="{{{{ goHref }}}}" data-yb-glancego data-yb-skip style="{BODY};font-weight:700;font-size:16px;color:{fg};text-decoration:none;min-height:44px;display:flex;align-items:center">Skip</a>'
    body += (f'<sc-if value="{{{{ {k} }}}}" hint-placeholder-val="{{{{ {"true" if i == 0 else "false"} }}}}"><div class="yb-gl-card" style="position:absolute;inset:0;background:{bg};color:{fg}">{GRAIN}'
             f'<div style="position:absolute;inset:0">{art}</div>'
             f'<div style="position:absolute;left:20px;right:24px;top:20px;display:flex;justify-content:space-between;align-items:center">{back}{skip}</div>'
             f'<div style="position:absolute;left:28px;right:28px;top:{548 if i < 2 else 452}px;display:flex;flex-direction:column;gap:12px">'
             f'<h1 style="margin:0;{DISP};font-weight:900;font-size:36px;line-height:1">{title}</h1>'
             f'<p style="margin:0;{SERIF};font-size:23px;line-height:1.2">{line}</p></div>{foot}</div></sc-if>')
body += '</div>'

CSS = '''<style>/*yb-walk*/
@keyframes ybDrop{0%{transform:translateY(-40px) rotate(-6deg);opacity:0}60%{transform:translateY(6px) rotate(-6deg);opacity:1}100%{transform:translateY(0) rotate(-6deg)}}
@keyframes ybBloom{0%{transform:scale(.2) rotate(-20deg);opacity:0}100%{transform:scale(1) rotate(0);opacity:1}}
@keyframes ybSway{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(2deg)}}
@keyframes ybIn{from{opacity:0;transform:translateX(24px)}to{opacity:1;transform:none}}
.yb-gl-card{animation:ybIn .35s ease-out both}
.yb-gl-drop{animation:ybDrop .7s cubic-bezier(.3,1.4,.5,1) both}
.yb-gl-bloom{animation:ybBloom .8s cubic-bezier(.3,1.3,.5,1) both}
.yb-gl-sway{transform-origin:50% 100%;animation:ybSway 6s ease-in-out infinite}
@media (prefers-reduced-motion:reduce){.yb-gl-card,.yb-gl-drop,.yb-gl-bloom,.yb-gl-sway{animation:none}}
</style>'''

JS = r"""renderVals(){const s=this.state||{};const set=(o)=>this.setState(o);const c=s.c||0;
const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;
const MO=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const td=(G&&G.today)||'10 Feb';const mi=Math.max(0,MO.indexOf((td.split(' ')[1]||'Feb').slice(0,3)));
const wrapSeason=mi===11||mi===0;
return {c0:c===0,c1:c===1,c2:c===2,next:()=>set({c:Math.min(2,c+1)}),prev:()=>set({c:Math.max(0,c-1)}),
keepLine:mi===11?'It’s December, so start by wrapping this year from what you remember. Then plant hopes for the year ahead.':mi===0?'Wrap last year from memory, or start fresh. Then each December, keep your year as a recap.':'Each December, wrap your seeds into a recap to keep. Then plant hopes for the year ahead.',
goHref:mi===11?'NameDec.dc.html':mi===0?'NameJan.dc.html':'Name.dc.html'};}"""

html = page('Walk-through', body + CSS, logic=JS)
open(P + 'YearGlance.dc.html', 'w', encoding='utf-8').write(html)
cj = json.load(open(P + 'canvas.json'))
cj['boards']['YearGlance.dc.html'] = {"h": 844, "w": 390, "is_interactive": True, "x": 4230, "y": 2500, "title": "Walk-through: three cards (first open, after the opening screen; replaces Welcome)"}
if 'YearGlance.dc.html' not in cj['order']:
    cj['order'].insert(cj['order'].index('Petals.dc.html'), 'YearGlance.dc.html')
json.dump(cj, open(P + 'canvas.json', 'w'), ensure_ascii=False)

# small fixes the council flagged
for b in ('Petals', 'DecPetals', 'WheelAreas', 'WheelIntro'):
    f = P + b + '.dc.html'
    try: s = open(f, encoding='utf-8').read()
    except FileNotFoundError: continue
    s = s.replace('Most people pick 8. Choose 6 to 12.', 'Choose 6 to 12.')
    s = s.replace('In December you rate each one from 1 to 10 and see your shape.', 'In December, and once in June if you like, you score each one from 1 to 10 and see your shape.')
    s = s.replace('Most people pick 8. Anywhere from 6 to 12 works.', 'Anywhere from 6 to 12 works.')
    open(f, 'w', encoding='utf-8').write(s)
# the why, under the welcome title (wellness coach's line)
WHY = '<p data-yb-why style="margin:-2px 0 2px;font-family:\'Archivo\',sans-serif;font-size:17px;line-height:23px;font-weight:600;color:#17142B">The good bits fade fast. Keep them, and see your year whole.</p>'
for b in ('WelcomeB', 'DecWelcome', 'JanWelcome'):
    f = P + b + '.dc.html'
    try: s = open(f, encoding='utf-8').read()
    except FileNotFoundError: continue
    if 'data-yb-why' in s: continue
    i = s.find('<h1'); j = s.find('</h1>', i)
    if i < 0 or j < 0: print('no h1', b); continue
    s = s[:j + 5] + WHY + s[j + 5:]
    open(f, 'w', encoding='utf-8').write(s)
# Name now comes after the cards: its back goes to the walk-through
for b in ('Name', 'NameDec', 'NameJan'):
    f = P + b + '.dc.html'
    try: s = open(f, encoding='utf-8').read()
    except FileNotFoundError: continue
    s = re.sub(r'href="(WelcomeB|DecWelcome|JanWelcome)\.dc\.html"', 'href="YearGlance.dc.html"', s)
    open(f, 'w', encoding='utf-8').write(s)
print('walk ok')
