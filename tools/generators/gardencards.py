#!/usr/bin/env python3
"""Her ask (16 Dec 7:13pm): she loves the garden journey but also the look and feel of the gradient cards,
"any way I can integrate much more?". Board GardenCards = the garden story told in the gradient-card style:
5 stops, each a full-bleed gradient (cards' cobalt / pink-coral / yellow-green-lilac, plus a lilac-sky blur
and a December night), the garden pieces as die-cut stickers with a white edge, white chips, sparkles,
round button, Skip on every stop. Replaces BOTH the garden journey and the three cards (5 screens, not 8).
Last stop: "Let's go" -> Name (by month). Idempotent (rewrites the board)."""
import sys, json, math
sys.path.insert(0, '/mnt/project-files/yib-playground/gen')
P = sys.argv[1].rstrip('/') + '/'
_src = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'gardenwalk.py')).read(); _src = _src[:_src.index("html = _page(")]
_ns = {}; _a = sys.argv; sys.argv = ['x', P]; exec(compile(_src, 'gardenwalk', 'exec'), _ns); sys.argv = _a
globals().update({k: v for k, v in _ns.items() if not k.startswith('__')})

STK = ('<filter id="gcS" x="-30%" y="-30%" width="160%" height="160%"><feMorphology in="SourceAlpha" operator="dilate" radius="3.2" result="d"></feMorphology>'
       '<feFlood flood-color="#fff"></feFlood><feComposite in2="d" operator="in" result="w"></feComposite>'
       '<feGaussianBlur in="d" stdDeviation="5" result="b"></feGaussianBlur><feOffset in="b" dy="5" result="bo"></feOffset><feFlood flood-color="#17142B" flood-opacity=".16"></feFlood><feComposite in2="bo" operator="in" result="sh"></feComposite>'
       '<feMerge><feMergeNode in="sh"></feMergeNode><feMergeNode in="w"></feMergeNode><feMergeNode in="SourceGraphic"></feMergeNode></feMerge></filter>'
       '<linearGradient id="gcH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".26"></stop><stop offset="1" stop-color="#fff" stop-opacity="0"></stop></linearGradient>'
       '<filter id="gcB" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"></feGaussianBlur></filter>'
       '<filter id="gcT" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="2.4"></feGaussianBlur></filter>')
def stk(inner): return f'<g filter="url(#gcS)">{inner}</g>'
def spark(x, y, r, c):
    pts = ' '.join(f'{x + (r if k % 2 == 0 else r * .42) * math.sin(math.radians(k * 22.5)):.1f},{y - (r if k % 2 == 0 else r * .42) * math.cos(math.radians(k * 22.5)):.1f}' for k in range(16))
    return f'<polygon points="{pts}" fill="{c}"></polygon>'
def hill(o):
    return ''
def HILL():
    d = f'M-10 {GROUND+6}' + ''.join(f' C{o+90} {GROUND-14} {o+260} {GROUND+2} {o+400} {GROUND-4}' for o in range(0, W*N, W))
    return (f'<path d="{d} V560 H-10Z" fill="url(#gcH)"></path>'
            f'<path d="{d}" stroke="#fff" stroke-opacity=".7" stroke-width="2.4" fill="none" stroke-linecap="round"></path>')
# stop 0: the blur (lilac-sky): soft blobs, blurred words, one sharp cobalt seed
o = 0
haze = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{op}" filter="url(#gcB)"></circle>' for x, y, r, c, op in
               ((70, 150, 44, '#fff', .55), (310, 120, 36, YEL, .5), (230, 300, 40, PINK, .35), (90, 360, 30, '#fff', .5)))
fog = ''.join(f'<text x="{x}" y="{y}" filter="url(#gcT)" opacity=".7" style="font-family:\'Instrument Serif\',serif;font-style:italic;font-size:{s}px" fill="#fff">{t}</text>'
              for x, y, s, t in ((34, 120, 23, 'that Tuesday…'), (200, 196, 25, 'March?'), (40, 262, 21, 'who was there again'), (210, 352, 23, 'the dinner, maybe')))
drop = (f'<g class="yb-gw-fall"><path d="M195 170 C188 240 204 300 196 {GROUND-12}" stroke="#fff" stroke-opacity=".8" stroke-width="2.2" stroke-dasharray="1 8" stroke-linecap="round" fill="none"></path>'
        + stk(f'<g transform="translate(196 {GROUND-14}) rotate(18)"><ellipse rx="10" ry="15" fill="{COB}"></ellipse></g>') + '</g>')
S0 = haze + fog + hill(0) + drop + spark(330, 300, 9, '#fff')
# stop 1: seeds (cobalt card): ivory seeds + sprouts as stickers
o = 390
sd = [(30, 2, -20, YEL), (62, -2, 30, PINK), (92, 4, -40, '#fff'), (130, -1, 10, SKY), (168, 3, 50, CORAL), (204, 0, -15, YEL), (240, 4, 25, LIL), (272, -2, -35, '#fff'), (312, 3, 15, PINK), (346, 1, -25, SKY)]
S1 = hill(o) + stk(''.join(seed(o + x, GROUND - 4 + dy, r, c) for x, dy, r, c in sd) + sprout(o + 112, GROUND - 2) + sprout(o + 288, GROUND - 1)) \
     + spark(o + 330, 92, 15, YEL) + spark(o + 40, 410, 9, PINK)
# stop 2: the flower (pink-coral card): pinwheel sticker, seeds flying in
o = 780
S2 = (hill(o) + stk(stem(o + 195, GROUND - 4, 300, True) + pinflower(o + 195, 250, [62] * 8, 24, 'yb-gw-turn', 10))
      + ''.join(f'<path d="M{o+a} {b} Q{o+c} {d} {o+e} {f}" stroke="#fff" stroke-opacity=".85" stroke-width="2.2" stroke-dasharray="1 8" stroke-linecap="round" fill="none"></path>' + stk(seed(o + a, b, 20, col))
                for a, b, c, d, e, f, col in ((44, 382, 90, 300, 150, 262, YEL), (350, 396, 320, 330, 246, 276, SKY), (330, 150, 300, 180, 244, 218, '#fff')))
      + spark(o + 52, 120, 14, YEL) + spark(o + 348, 250, 9, '#fff'))
# stop 3: December night: full bloom, white dotted ring, fairy lights
o = 1170
lens = [96, 70, 88, 54, 104, 78, 62, 92]
lights = ''.join(f'<circle cx="{o+x}" cy="{y}" r="3.4" fill="{YEL}"></circle><circle cx="{o+x}" cy="{y}" r="9" fill="{YEL}" opacity=".25"></circle>' for x, y in ((20, 380), (70, 392), (120, 398), (270, 396), (320, 388), (368, 378)))
S3 = (hill(o) + f'<path d="M{o+10} 378 Q{o+100} 412 {o+190} 398 T{o+380} 376" stroke="#fff" stroke-opacity=".5" stroke-width="1.4" fill="none"></path>' + lights
      + f'<circle cx="{o+195}" cy="226" r="114" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="0.1 10"></circle>'
      + stk(stem(o + 195, GROUND - 4, 330, True) + pinflower(o + 195, 226, lens, None, 'yb-gw-open', 11))
      + spark(o + 340, 70, 8, '#fff') + spark(o + 60, 150, 6, '#fff') + f'<circle cx="{o+330}" cy="120" r="16" fill="#fff" opacity=".9"></circle><circle cx="{o+338}" cy="114" r="14" fill="#3B2A8C"></circle>')
# stop 4: garden (yellow-green-lilac card)
o = 1560
S4 = (hill(o) + stk(tulip(o + 36, 322, ORG) + daisy(o + 92, 278) + dots4(o + 146, 318, COB)
      + stem(o + 204, GROUND - 2, 252, True) + pinflower(o + 204, 238, [48, 40, 45, 34, 50, 42, 37, 46], None, '', 8)
      + lav(o + 262, 300) + ring(o + 312, 268) + bud(o + 356, 372)) + spark(o + 340, 120, 14, PINK) + spark(o + 40, 150, 10, COB))
def wchip(x, y, r, t):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);background:#fff;color:{INK};border-radius:999px;padding:8px 15px;'
            f"font-family:'Instrument Serif',serif;font-style:italic;font-size:18px;white-space:nowrap;box-shadow:0 6px 18px rgba(23,20,43,.16)\">{t}</div>")
CH = (wchip(390 + 26, 160, -3, 'Kopi with Ma before work') + wchip(390 + 92, 244, 2, 'Failed my driving test. Again.') + wchip(390 + 48, 328, -2, 'Rainy run at East Coast')
      + ''.join(f'<span style="position:absolute;left:{x}px;top:{y}px;background:#fff;color:{INK};border-radius:999px;padding:5px 11px;font-family:Archivo,sans-serif;font-size:14px;font-weight:700;white-space:nowrap;box-shadow:0 4px 12px rgba(23,20,43,.14)">{t}</span>'
                for x, y, t in ((780 + 222, 118, 'Love'), (780 + 36, 208, 'Family'), (780 + 262, 300, 'Health')))
      + f'<span style="position:absolute;left:{1170+272}px;top:340px;transform:rotate(8deg);background:{YEL};color:{INK};border-radius:999px;padding:7px 13px;font-family:Archivo,sans-serif;font-stretch:125%;font-weight:900;font-size:18px;box-shadow:0 6px 16px rgba(23,20,43,.2)">+1</span>'
      + f'<span style="position:absolute;left:{1170+24}px;top:96px;font-family:Archivo,sans-serif;font-size:13px;font-weight:700;color:#fff">a full ten</span>')
SCENE = (f'<svg viewBox="0 0 {W*N} 560" width="{W*N}" height="560" aria-hidden="true" style="position:absolute;left:0;top:0;overflow:visible"><defs>{STK}</defs>'
         f'{HILL()}{S0}{S1}{S2}{S3}{S4}</svg>' + CH)
BG = ['linear-gradient(170deg,#B9A6FF 0%,#C9C2FF 45%,#9FD8FF 100%)',
      'radial-gradient(120% 70% at 0% 0%,#7FA0FF 0%,rgba(127,160,255,0) 60%),linear-gradient(170deg,#2445FF 0%,#3D63FF 50%,#5AA8FF 100%)',
      'radial-gradient(100% 60% at 100% 0%,#FFB3DC 0%,rgba(255,179,220,0) 60%),linear-gradient(170deg,#FF4FB0 0%,#FF6A9A 55%,#FF7A66 100%)',
      'radial-gradient(90% 50% at 50% 100%,#FF7A66 0%,rgba(255,122,102,0) 70%),linear-gradient(175deg,#17142B 0%,#2A2470 45%,#6B3FA0 100%)',
      'radial-gradient(90% 60% at 100% 55%,#B9F0C8 0%,rgba(185,240,200,0) 70%),linear-gradient(170deg,#FFE14D 0%,#D8F27A 45%,#CDBBFF 100%)']
FG = ['#17142B', '#fff', '#fff', '#fff', '#17142B']
layers = ''.join(f'<div aria-hidden="true" style="position:absolute;inset:0;background:{b};opacity:{{{{ o{i} }}}};transition:opacity .8s ease"></div>' for i, b in enumerate(BG))
ARROW = '<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"></path></svg>'
BACK = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12H5M11 6l-6 6 6 6"></path></svg>'
dots = ''.join(f'<span style="width:{{{{ d{i}w }}}};height:8px;border-radius:999px;background:{{{{ d{i}c }}}};transition:width .3s"></span>' for i in range(N))
F_D = "font-family:'Archivo',sans-serif;font-stretch:125%;letter-spacing:-.02em"
F_S = "font-family:'Instrument Serif',serif;font-weight:400"
F_B = "font-family:'Archivo',sans-serif"
body = (f'<div data-yb-glance data-yb-garden data-yb-gcards style="width:390px;height:844px;position:relative;overflow:hidden;background:#2445FF;color:{{{{ fg }}}}">{layers}'
        f'<div data-yb-gwscene class="{{{{ sceneCls }}}}" style="position:absolute;left:0;top:36px;width:{W*N}px;height:560px;transform:translateX({{{{ sx }}}});transition:transform .8s cubic-bezier(.45,.05,.2,1)">{SCENE}</div>'
        '<div style="position:absolute;left:20px;right:24px;top:20px;display:flex;justify-content:space-between;align-items:center">'
        '<sc-if value="{{ notFirst }}" hint-placeholder-val="{{ false }}"><button type="button" onClick="{{ prev }}" aria-label="Back"'
        f' style="width:44px;height:44px;border-radius:50%;border:0;background:rgba(255,255,255,.9);display:flex;align-items:center;justify-content:center;color:{INK};cursor:pointer;padding:0">{BACK}</button></sc-if>'
        '<sc-if value="{{ first }}" hint-placeholder-val="{{ true }}"><span style="width:44px;height:44px"></span></sc-if>'
        '<a href="{{ goHref }}" data-yb-glancego data-yb-skip '
        f'style="{F_B};font-weight:700;font-size:16px;color:{{{{ fg }}}};text-decoration:none;min-height:44px;display:flex;align-items:center">Skip</a></div>'
        f'<div style="position:absolute;left:28px;right:28px;top:{{{{ ty }}}};display:flex;flex-direction:column;gap:10px">'
        f'<h1 style="margin:0;{F_D};font-weight:900;font-size:34px;line-height:1">{{{{ title }}}}</h1>'
        f'<p style="margin:0;{F_S};font-size:21px;line-height:1.22">{{{{ line }}}}</p></div>'
        '<sc-if value="{{ notLast }}" hint-placeholder-val="{{ true }}">'
        f'<div style="position:absolute;left:28px;right:28px;bottom:36px;display:flex;align-items:center;justify-content:space-between">'
        f'<div aria-label="{{{{ stepLabel }}}}" style="display:flex;align-items:center;gap:6px">{dots}</div>'
        f'<button type="button" onClick="{{{{ next }}}}" aria-label="Next" class="yb-btn" style="width:64px;height:64px;border-radius:50%;border:0;background:{{{{ bbg }}}};color:{{{{ bfg }}}};display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0;box-shadow:0 8px 20px rgba(23,20,43,.18)">{ARROW}</button></div></sc-if>'
        '<sc-if value="{{ last }}" hint-placeholder-val="{{ false }}">'
        f'<div style="position:absolute;left:28px;right:28px;bottom:26px;display:flex;flex-direction:column;gap:12px">'
        f'<div aria-label="{{{{ stepLabel }}}}" style="display:flex;align-items:center;gap:6px">{dots}</div>'
        f'<a href="{{{{ goHref }}}}" data-yb-glancego class="yb-btn" style="display:block;text-align:center;background:{INK};color:#fff;{F_B};font-weight:700;font-size:18px;padding:19px;border-radius:999px;text-decoration:none">Let’s go</a>'
        f'<p style="margin:0;text-align:center;{F_B};font-size:14px;color:{INK}">Free, and all yours. Your year lives on this phone.</p></div></sc-if>'
        '</div>')
CSS = '''<style>/*yb-gcards*/
@keyframes ybGwFall{0%{transform:translateY(-120px);opacity:0}70%{transform:translateY(6px);opacity:1}100%{transform:none}}
@keyframes ybGwTurn{0%{transform:rotate(-50deg)}100%{transform:rotate(0)}}
@keyframes ybGwOpen{0%{transform:scale(.55) rotate(-30deg)}100%{transform:scale(1) rotate(0)}}
.yb-gw-fall{animation:ybGwFall 1.1s cubic-bezier(.3,1.3,.5,1) .2s both}
.yb-gw-s2 .yb-gw-turn{animation:ybGwTurn 1.2s cubic-bezier(.2,.8,.2,1) .5s both;transform-box:fill-box;transform-origin:center}
.yb-gw-s3 .yb-gw-open{animation:ybGwOpen 1.2s cubic-bezier(.3,1.2,.5,1) .5s both;transform-box:fill-box;transform-origin:center}
@media (prefers-reduced-motion:reduce){[data-yb-gwscene],[data-yb-gcards] div{transition:none!important}.yb-gw-fall,.yb-gw-turn,.yb-gw-open{animation:none!important}}
</style>'''
STOPS = [
    ('By December, most of the year is a blur.', 'Year in Bloom keeps your moments, so you can see your whole year.'),
    ('Every moment is a seed.', 'The good bits fade fast. Keep a few words about a moment, any day. Heavy ones too.'),
    ('Your seeds grow a flower.', 'Each seed lands on a petal, a part of your life. See what feels full, and what needs care.'),
    ('In December, it opens.', 'Score each petal from 1 to 10 and see your year whole. Then ask: what would a +1 look like?'),
    ('Every year leaves a flower.', '{{KEEP}}'),
]
JS = ("renderVals(){const s=this.state||{};const set=(o)=>this.setState(o);const N=5;const c=Math.max(0,Math.min(N-1,s.c||0));\n"
      "const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;\n"
      "const MO=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];\n"
      "const td=(G&&G.today)||'10 Feb';const mi=Math.max(0,MO.indexOf((td.split(' ')[1]||'Feb').slice(0,3)));\n"
      "const KEEP=mi===11?'It’s December, so start by wrapping this year from what you remember. Then plant hopes for the year ahead.':mi===0?'Wrap last year from memory, or start fresh. Then each December, keep your year as a recap.':'Each December, wrap your seeds into a recap to keep. Then plant hopes for the year ahead.';\n"
      "const ST=" + json.dumps(STOPS, ensure_ascii=False) + ";const FG=" + json.dumps(FG) + ";\n"
      "const fg=FG[c];const dark=fg==='#fff';\n"
      "const D={fg:fg,bbg:dark?'#fff':'#17142B',bfg:dark?'#17142B':'#fff'};for(let i=0;i<N;i++){D['o'+i]=i===c?'1':'0';D['d'+i+'w']=i===c?'22px':'8px';D['d'+i+'c']=i<=c?fg:(dark?'rgba(255,255,255,.4)':'rgba(23,20,43,.22)');}\n"
      "return Object.assign(D,{first:c===0,notFirst:c>0,last:c===N-1,notLast:c<N-1,sx:(-c*390)+'px',sceneCls:'yb-gw-s'+c,ty:c===N-1?'514px':'552px',\n"
      "title:ST[c][0],line:ST[c][1]==='{{KEEP}}'?KEEP:ST[c][1],stepLabel:'Stop '+(c+1)+' of '+N,\n"
      "next:()=>set({c:Math.min(N-1,c+1)}),prev:()=>set({c:Math.max(0,c-1)}),\n"
      "goHref:mi===11?'NameDec.dc.html':mi===0?'NameJan.dc.html':'Name.dc.html'});}")
html = _page('Walk-through', body + CSS, logic=JS)
open(P + 'GardenCards.dc.html', 'w', encoding='utf-8').write(html)
cj = json.load(open(P + 'canvas.json'))
cj['boards']['GardenCards.dc.html'] = {'h': 844, 'w': 390, 'is_interactive': True, 'x': 5170, 'y': 2500,
    'title': 'Walk-through option: the garden story as gradient cards (5 stops, replaces garden + cards)'}
if 'GardenCards.dc.html' not in cj.get('order', []):
    o_ = cj.setdefault('order', []); o_.insert(o_.index('GardenJourney.dc.html') + 1 if 'GardenJourney.dc.html' in o_ else len(o_), 'GardenCards.dc.html')
json.dump(cj, open(P + 'canvas.json', 'w'), ensure_ascii=False)
print('garden cards ok')
