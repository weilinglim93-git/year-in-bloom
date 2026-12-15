#!/usr/bin/env python3
"""The mark's special moments in the app (her pick, 15 Dec, from board LogoPlaces). Idempotent.
- SplashFirst: the first open only, on cobalt; waits for Begin. Later opens go straight to Home (her call).
- RecapLoading: the flower turns like a windmill, "Gathering your 2026...".
- RecapA: last slide before the card, the mark + "See you next December."
- HomeEmpty: default how-it-works steps on the first Home (her ask: default instructions matter).
Run from the gen folder: python3 markpass.py <projdir>
"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from common import wordmark, theme_bg, COB, PINK, INK, BODY, SERIF
    from logob11 import g1_bal as M, IVORY
    from logob10 import tile
    from logob11 import almonds2, BR3, st, svg
    import math

def spin_mark(ink=INK, accent=PINK, bg='none', dur='2.4s'):
    """The mark with its flower turning like a windmill (loading)."""
    w = 3.6
    cx, cy, L, ain = 62.5, 61, 19.5, 135
    fl = almonds2(cx, cy, L, [ain + 36 + i * 72 for i in range(5)])
    e = (cx + 4 * math.cos(math.radians(ain)), cy + 4 * math.sin(math.radians(ain)))
    stem = f'M35.5 7 C36.3 28 36.8 50 36.7 64 C36.6 76 42 79 {e[0]:.1f} {e[1]:.1f}'
    spin = f'<g>{st(fl, ink, w)}<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="{dur}" repeatCount="indefinite"></animateTransform></g>'
    return svg(st(stem, ink, w) + st(BR3, ink, w) + spin + f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{accent}"></circle>', bg, ox=59, oy=45)


P = sys.argv[1].rstrip('/') + '/'
def rd(n): return open(P + n, encoding='utf-8').read()
def wr(n, t): open(P + n, 'w', encoding='utf-8').write(t)

H = "font-family:'Archivo',sans-serif"
SER = "font-family:'Instrument Serif',serif;font-weight:400"

def page(title, inner, js='renderVals(){return {};}', css=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="/_blob/1d1515087925aa691153fe82ff4d3cd9">
<link rel="stylesheet" href="/_blob/57e3beb5402d265fa6ed392784ed1fb3">
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Instrument+Serif:ital@0;1&family=Bricolage+Grotesque:opsz,wght@12..96,200..800&display=swap">
<style>
body{{margin:0;background:#FAF7F0}}
a{{color:#2445FF}}
{css}/*yb-mark*/</style>
</helmet>
{inner}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview": {{"width": 390, "height": 844}}}}'>
class Component extends DCLogic {{
{js}
}}
</script>
</body>
</html>
'''

def wmk(col, px):
    return wordmark(col).replace("font-size:16px", f"font-size:{px}px").replace("width:15px;height:15px", f"width:{px*.93:.0f}px;height:{px*.93:.0f}px")

def boards():
    spin = tile(lambda: spin_mark(), 132, '0')
    js = "renderVals(){const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;return {yr:String((G?(G.year||2027):2027)-1)};}"
    load = (f'<a href="RecapA.dc.html" data-yb-loading style="display:block;width:390px;height:844px;position:relative;overflow:hidden;background:#FFF2F7;color:#17142B;text-decoration:none">'
            f'{theme_bg("spring", 0, 50, still=False)}'
            f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px">{spin}'
            f'<span style="{SER};font-style:italic;font-size:32px">Gathering your {{{{ yr }}}}…</span></div></a>')
    wr('RecapLoading.dc.html', page('Recap loading', load, js=js))

    cj = json.load(open(P + 'canvas.json'))
    b = cj['boards']
    b.pop('Splash.dc.html', None)
    if 'Splash.dc.html' in cj['order']: cj['order'].remove('Splash.dc.html')
    if os.path.exists(P + 'Splash.dc.html'): os.remove(P + 'Splash.dc.html')
    b['RecapLoading.dc.html'] = {"h": 844, "w": 390, "is_interactive": True, "x": 9180, "y": 6250, "title": "Recap loading: the flower turns"}
    for n, after in [('RecapLoading.dc.html', 'RecapA.dc.html')]:
        if n not in cj['order']:
            cj['order'].insert(cj['order'].index(after), n)
    json.dump(cj, open(P + 'canvas.json', 'w'), ensure_ascii=False)

def signoff():
    n = 'RecapA.dc.html'; t = rd(n)
    if '{{ s_bye }}' in t: return
    t = t.replace("if(type)keys.push('type');keys.push('card');", "if(type)keys.push('type');keys.push('bye');keys.push('card');", 1)
    t = t.replace("['title','words','seeds','noseeds','wheel','hard','who','type','card'].forEach", "['title','words','seeds','noseeds','wheel','hard','who','type','bye','card'].forEach", 1)
    assert "keys.push('bye')" in t and "'type','bye','card'" in t, 'RecapA keys'
    b = 'return Object.assign(r,'
    i = t.index(b)
    t = t[:i] + ("const _nh=G?Object.values(G.hopes||{}).filter(x=>(x||'').trim()).length:6;const _lt=G?!!(G.letter||'').trim():true;"
                 "r.byeSub=(G&&!G.planted)?'Your card is next. Then plant a few hopes for '+(G.year||2027)+'.':(_lt&&_nh?'Your letter and '+_nh+(_nh===1?' hope is':' hopes are')+' sealed until then.':_nh?'Your '+_nh+(_nh===1?' hope is':' hopes are')+' sealed until then.':_lt?'Your letter is sealed until then.':'Keep planting seeds till then.');") + t[i:]
    mark = tile(lambda: M(bg='none', ink=INK), 116, '0')
    slide = ('<sc-if value="{{ s_bye }}" hint-placeholder-val="{{ false }}"><div data-yb-bye="1" style="position:absolute;inset:0"><div style="position:absolute;left:28px;right:28px;top:200px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:20px">'
             f'<div class="yb-rise">{mark}</div>'
             f'<div class="yb-rise2" style="{SER};font-size:50px;line-height:1">See you next <i>December.</i></div>'
             f'<div class="yb-rise3" style="{H};font-size:17px;line-height:1.45;color:#4A4560">{{{{ byeSub }}}}</div></div></div></sc-if>')
    a = '<sc-if value="{{ s_card }}"'
    assert a in t
    t = t.replace(a, slide + a, 1)
    wr(n, t)

def howto():
    n = 'HomeEmpty.dc.html'; t = rd(n)
    if 'data-yb-howto' in t: return
    m = re.search(r'Your first seed goes here', t)
    assert m, 'HomeEmpty empty state'
    step = lambda num, a, b: (f'<div style="display:flex;gap:14px;align-items:flex-start"><span style="flex:none;width:30px;height:30px;border-radius:50%;background:#17142B;color:#fff;{H};font-weight:800;font-size:15px;display:flex;align-items:center;justify-content:center">{num}</span>'
                              f'<span style="display:flex;flex-direction:column;gap:2px"><span style="{H};font-weight:800;font-size:16px">{a}</span><span style="{H};font-size:15px;line-height:1.35;color:#4A4560">{b}</span></span></div>')
    box = (f'<div data-yb-howto="1" style="display:flex;flex-direction:column;gap:14px;text-align:left;width:100%;box-sizing:border-box;background:#fff;border-radius:24px;padding:18px 18px 16px">'
           f'<span style="{H};font-weight:700;font-size:14px;color:#4A4560">How it works</span>'
           + step(1, 'Plant a seed', 'A few words about a moment. A single word is enough.')
           + step(2, 'It grows your petals', 'Each seed lands on a part of your life.')
           + step(3, 'Wrap it in December', 'Your year, played back to you, to keep.')
           + '</div>')
    s = t.rfind('<svg', 0, m.start())
    k = t.find('No catching up needed. A single word is enough.', m.end())
    assert s > 0 and k > 0
    k2 = t.find('</div>', k) + len('</div>')
    c = t.rfind('gap:10px;padding:26px 10px">', 0, s)
    if c > 0 and s - c < 60:
        t = t[:c] + 'gap:12px;padding:4px 0 10px">' + t[c + len('gap:10px;padding:26px 10px">'):]
        s = t.rfind('<svg', 0, t.find('Your first seed goes here'))
        k = t.find('No catching up needed. A single word is enough.'); k2 = t.find('</div>', k) + len('</div>')
    t = t[:s] + box + t[k2:]
    wr(n, t)

def splash_first():
    import random
    rnd = random.Random(7)
    PET = 'M50 51C72 34.87 70.78 17 50 7C29.22 17 28 34.87 50 51Z'
    cols = ['#FF4FB0', '#4CC2FF', '#FFE14D', '#FFF4DE', '#FF9A3C', '#B69CFF']
    petals = []
    for i in range(12):
        s = rnd.randint(22, 50)
        while True:
            x = rnd.randint(-10, 370); y = rnd.randint(-40, 820)
            if not (30 < x + s / 2 < 360 and 230 < y + s / 2 < 620) and not (90 < x + s / 2 < 300 and 720 < y + s / 2 < 830):
                break
        r = rnd.randint(0, 359)
        d = rnd.uniform(9, 16); dl = -rnd.uniform(0, 12); c = cols[i % len(cols)]; o = rnd.uniform(.8, 1)
        petals.append(f'<svg viewBox="26 4 48 50" aria-hidden="true" class="yb-float" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s*1.04:.0f}px;opacity:{o:.2f};--r:{r}deg;animation-duration:{d:.1f}s;animation-delay:{dl:.1f}s"><path d="{PET}" fill="{c}"></path></svg>')
    mark = tile(lambda: M(bg='none', ink=IVORY), 190, '0')
    css = ('@keyframes ybOpen{0%{opacity:0;transform:scale(.5) rotate(-30deg)}60%{opacity:1;transform:scale(1.05) rotate(4deg)}100%{transform:scale(1) rotate(0)}}'
           '@keyframes ybUp{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}'
           '@keyframes ybFloat{0%{transform:translate(0,0) rotate(var(--r))}50%{transform:translate(14px,-26px) rotate(calc(var(--r) + 40deg))}100%{transform:translate(0,0) rotate(var(--r))}}'
           '@keyframes ybGlow{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(18px,-14px) scale(1.08)}}'
           '@keyframes ybPulse{0%,100%{box-shadow:0 0 0 0 rgba(255,244,222,.45)}50%{box-shadow:0 0 0 12px rgba(255,244,222,0)}}'
           '.yb-open{animation:ybOpen 1.2s cubic-bezier(.2,.8,.2,1) both}.yb-up{animation:ybUp .7s ease-out both}'
           '.yb-float{animation:ybFloat 12s ease-in-out infinite}.yb-glow{position:absolute;border-radius:50%;filter:blur(50px);animation:ybGlow 14s ease-in-out infinite}'
           '.yb-begin{animation:ybUp .7s 1.3s ease-out both,ybPulse 2.4s 2.2s ease-in-out infinite}')
    inner = (f'<div data-yb-first style="width:390px;height:844px;position:relative;overflow:hidden;background:{COB};color:#FFF4DE">'
             '<div class="yb-glow" style="width:340px;height:340px;left:-120px;top:-90px;background:#FF4FB0;opacity:.55"></div>'
             '<div class="yb-glow" style="width:320px;height:320px;right:-140px;top:300px;background:#4CC2FF;opacity:.55;animation-delay:-5s"></div>'
             '<div class="yb-glow" style="width:300px;height:300px;left:-60px;bottom:-140px;background:#B69CFF;opacity:.5;animation-delay:-9s"></div>'
             '<div class="yb-grain" style="position:absolute;inset:0;opacity:.5"></div>'
             + ''.join(petals) +
             '<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;padding-bottom:90px">'
             f'<div class="yb-open">{mark}</div><div class="yb-up" style="animation-delay:.6s">{wmk(IVORY, 32)}</div>'
             f'<div class="yb-up" style="animation-delay:.9s;{SER};font-style:italic;font-size:26px;color:#FFF4DE;text-align:center;line-height:1.15">The highs, the lows,<br>the in-betweens.</div></div>'
             f'<a href="WelcomeB.dc.html" data-yb-begin class="yb-begin" style="position:absolute;left:50%;bottom:70px;margin-left:-90px;width:180px;height:58px;border-radius:999px;background:#FFF4DE;color:{COB};{H};font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center;gap:10px;text-decoration:none">Begin'
             '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"></path></svg></a></div>')
    wr('SplashFirst.dc.html', page('First open', inner, css=css))
    cj = json.load(open(P + 'canvas.json'))
    cj['boards']['SplashFirst.dc.html'] = {"h": 844, "w": 390, "is_interactive": True, "x": 3760, "y": 2500, "title": "First open only: waits for a tap, then the welcome"}
    if 'SplashFirst.dc.html' not in cj['order']:
        cj['order'].insert(cj['order'].index('WelcomeB.dc.html'), 'SplashFirst.dc.html')
    json.dump(cj, open(P + 'canvas.json', 'w'), ensure_ascii=False)

boards(); splash_first(); signoff(); howto()
print('markpass ok')
