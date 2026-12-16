#!/usr/bin/env python3
"""Her ask (16 Dec 7:13pm): she loves the garden journey but also the look and feel of the gradient cards,
"any way I can integrate much more?". Board GardenCards = the garden story told in the gradient-card style:
5 stops, each a full-bleed gradient (cards' cobalt / pink-coral / yellow-green-lilac, plus a lilac-sky blur
and a December night), the garden pieces as die-cut stickers with a white edge, white chips, sparkles,
round button, Skip on every stop. Replaces BOTH the garden journey and the three cards (5 screens, not 8).
Last stop: "Let's go" -> Name (by month). Idempotent (rewrites the board)."""
import sys, os, json, math
sys.path.insert(0, '/mnt/project-files/yib-playground/gen')
P = sys.argv[1].rstrip('/') + '/'
_src = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'gardenwalk.py')).read(); _src = _src[:_src.index("html = _page(")]
_ns = {}; _a = sys.argv; sys.argv = ['x', P]; exec(compile(_src, 'gardenwalk', 'exec'), _ns); sys.argv = _a
globals().update({k: v for k, v in _ns.items() if not k.startswith('__')})
import importlib.util as _iu
_sp=_iu.spec_from_file_location('flowers', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flowers.py'));FL=_iu.module_from_spec(_sp);_sp.loader.exec_module(FL)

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
# stop 0: every part of life (lilac): one flower with uneven petals, three petal tags
o = 0
haze = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{op}" filter="url(#gcB)"></circle>' for x, y, r, c, op in
               ((60, 120, 44, '#fff', .55), (330, 110, 36, YEL, .5), (320, 360, 40, PINK, .3), (70, 380, 30, '#fff', .5)))
S0 = (haze + stk(stem(195, GROUND - 4, 300, True) + FL.flower('star', 195, 236, [78]*8, FL.COLS8, cls='yb-gw-turn'))
      + spark(332, 300, 9, '#fff') + spark(52, 200, 7, '#fff'))
# stop 1: write a few words, pick a petal (cobalt): one seed card, one big seed dropping in
o = 390
def big(x, y, rot, c, k=1.9):
    return f'<g transform="translate({x} {y}) scale({k})">{seed(0, 0, rot, c)}</g>'
S1 = (f'<path d="M{o+195} 286 C{o+186} 340 {o+204} 380 {o+196} {GROUND-30}" stroke="#fff" stroke-opacity=".8" stroke-width="2.4" stroke-dasharray="1 9" stroke-linecap="round" fill="none"></path>'
      + stk(big(o + 196, GROUND - 22, 18, YEL) + big(o + 70, GROUND - 6, -25, PINK, 1.4) + big(o + 318, GROUND - 6, 30, SKY, 1.4)
            + sprout(o + 120, GROUND - 2) + sprout(o + 272, GROUND - 1))
      + spark(o + 340, 300, 12, YEL) + spark(o + 44, 330, 8, PINK))
# stop 2: ten seconds, whenever you like (pink): flower filling, seeds flying in
o = 780
S2 = (stk(stem(o + 195, GROUND - 4, 300, True) + FL.flower('star', o + 195, 250, [66, 50, 60, 42, 54, 62, 36, 58], FL.COLS8, cls='yb-gw-turn', hw=21, coreR=13))
      + ''.join(f'<path d="M{o+a} {b} Q{o+c} {d} {o+e} {f}" stroke="#fff" stroke-opacity=".85" stroke-width="2.2" stroke-dasharray="1 8" stroke-linecap="round" fill="none"></path>' + stk(big(o + a, b, 10, col, 1.3))
                for a, b, c, d, e, f, col in ((44, 382, 90, 300, 150, 262, YEL), (350, 396, 320, 330, 246, 276, SKY), (330, 130, 300, 170, 244, 212, '#fff')))
      + spark(o + 52, 120, 14, YEL) + spark(o + 348, 250, 9, '#fff'))
# stop 3: December night: full bloom, dotted ring, two scores, a recap card
o = 1170
lens = [98, 84, 92, 66, 100, 88, 80, 94]
lights = ''.join(f'<circle cx="{o+x}" cy="{y}" r="3.4" fill="{YEL}"></circle><circle cx="{o+x}" cy="{y}" r="9" fill="{YEL}" opacity=".25"></circle>' for x, y in ((270, 396), (320, 388), (368, 378)))
def score(x, y, n):
    return (f'<g transform="translate({x} {y})"><circle r="17" fill="#fff"></circle>'
            f'<text text-anchor="middle" dy="6.5" style="font-family:\'Instrument Serif\',serif;font-size:21px" fill="{INK}">{n}</text></g>')
S3 = (f'<path d="M{o+200} 398 Q{o+290} 404 {o+380} 376" stroke="#fff" stroke-opacity=".5" stroke-width="1.4" fill="none"></path>' + lights
      + f'<circle cx="{o+195}" cy="226" r="114" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="0.1 10"></circle>'
      + stk(stem(o + 195, GROUND - 4, 330, True) + FL.flower('star', o + 195, 226, lens, FL.COLS8, cls='yb-gw-open', hw=24, coreR=15))
      + score(o + 232, 112, 8) + score(o + 262, 282, 4)
      + spark(o + 340, 70, 8, '#fff') + spark(o + 60, 120, 6, '#fff') + f'<circle cx="{o+330}" cy="130" r="16" fill="#fff" opacity=".9"></circle><circle cx="{o+338}" cy="124" r="14" fill="#2A2470"></circle>')
# stop 4: garden (yellow-green-lilac) + a sealed hope packet
o = 1560
S4 = (stk(tulip(o + 36, 322, ORG) + daisy(o + 92, 278) + dots4(o + 146, 318, COB)
      + stem(o + 204, GROUND - 2, 252, True) + FL.flower('star', o + 204, 238, [48]*8, FL.COLS8, hw=13, coreR=9)
      + lav(o + 262, 300)) + spark(o + 340, 120, 14, PINK) + spark(o + 40, 150, 10, COB))
CHIP = "font-family:Archivo,sans-serif;font-size:14px;font-weight:700;border-radius:999px;padding:6px 11px;white-space:nowrap"
def tag(x, y, t, c):
    return (f'<span style="position:absolute;left:{x}px;top:{y}px;display:flex;align-items:center;gap:6px;background:#fff;color:{INK};{CHIP};box-shadow:0 4px 12px rgba(23,20,43,.12)">'
            f'<span style="width:9px;height:9px;border-radius:50%;background:{c}"></span>{t}</span>')
SEEDCARD = (f'<div style="position:absolute;left:{390+26}px;top:96px;width:338px;box-sizing:border-box;background:#fff;color:{INK};border-radius:24px;padding:16px 16px 14px;display:flex;flex-direction:column;gap:12px;box-shadow:0 14px 30px rgba(23,20,43,.2)">'
            f'<span style="font-family:Archivo,sans-serif;font-weight:700;font-size:12px;letter-spacing:.06em;color:#4A4560">PLANT A SEED</span>'
            f'<span style="font-family:Archivo,sans-serif;font-weight:600;font-size:20px;display:flex;align-items:center">Kopi with Ma before work<span style="width:2px;height:22px;background:{COB};margin-left:2px"></span></span>'
            f'<span style="display:flex;gap:6px;align-items:center"><span style="background:{ORG};color:#fff;{CHIP}">Family</span><span style="background:rgba(23,20,43,.07);{CHIP}">Work</span><span style="background:rgba(23,20,43,.07);{CHIP}">Friends</span>'
            f'<span style="flex:1"></span><span style="background:{INK};color:#fff;{CHIP};padding:8px 14px">Plant it</span></span></div>')
RECAP = (f'<div style="position:absolute;left:{1170+12}px;top:352px;width:174px;box-sizing:border-box;transform:rotate(-3deg);background:#fff;color:{INK};border-radius:16px;padding:10px 12px;box-shadow:0 10px 24px rgba(0,0,0,.25)">'
         f'<div style="font-family:Archivo,sans-serif;font-weight:700;font-size:11px;letter-spacing:.06em;color:#4A4560">HIGH OF THE YEAR</div>'
         f"<div style=\"font-family:'Instrument Serif',serif;font-size:17px;line-height:1.1\">Passed my driving test</div></div>")
PACKET = (f'<div style="position:absolute;left:{1560+296}px;top:330px;width:70px;height:92px;transform:rotate(7deg);background:{PAPER};border-radius:8px 8px 10px 10px;box-shadow:0 10px 22px rgba(23,20,43,.22);overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px">'
          f'<span style="position:absolute;left:0;right:0;top:0;height:16px;background:repeating-linear-gradient(90deg,{PINK} 0 8px,#FF7A9A 8px 16px)"></span>'
          f"<span style=\"margin-top:12px;font-family:Archivo,sans-serif;font-stretch:125%;font-weight:900;font-size:24px;color:{INK}\">+1</span>"
          f'<span style="font-family:Archivo,sans-serif;font-weight:700;font-size:10px;letter-spacing:.06em;color:#4A4560">SEALED</span></div>')
CH = (tag(84, 118, 'Love', PINK) + tag(262, 150, 'Family', ORG) + tag(282, 270, 'Friends', SKY)
      + SEEDCARD + RECAP + PACKET)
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
        f'<p style="margin:0;text-align:center;{F_B};font-size:14px;color:{INK}">Free, no account. Your year stays on this phone.</p></div></sc-if>'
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
    ('A check-in for every part of your life.', 'By December, most of the year is a blur. Note what happens as you go, and see how your year really went.'),
    ('Write a few words. Pick a petal.', 'Something happened? Note it in one line and tag the part of life it touched. Good days and hard ones.'),
    ('Ten seconds, whenever you like.', 'No streaks. Plant when something happens and your flower fills, so you see where your year is going.'),
    ('In December, wrap up your year.', 'Score each petal from 1 to 10, then get a recap of your highs and lows, in your own words.'),
    ('Plant hopes. Grow a garden.', '{{KEEP}}'),
]
JS = ("renderVals(){const s=this.state||{};const set=(o)=>this.setState(o);const N=5;const c=Math.max(0,Math.min(N-1,s.c||0));\n"
      "const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;\n"
      "const MO=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];\n"
      "const td=(G&&G.today)||'10 Feb';const mi=Math.max(0,MO.indexOf((td.split(' ')[1]||'Feb').slice(0,3)));\n"
      "const KEEP=mi===11?'It’s December, so wrap up this year first. Then plant hopes for the year ahead, and every year adds a flower.':mi===0?'Wrap up last year from memory, or start fresh. Then plant hopes, and every year adds a flower.':'Choose what a +1 looks like for each petal, sealed till next December. Every year adds a flower.';\n"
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
