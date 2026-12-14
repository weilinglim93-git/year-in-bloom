"""The final mark: G1 balanced."""
from common import *
import logob9 as L9
from logob11 import g1_bal as M
from logob10 import tile

IVORY, NAVY = L9.IVORY, L9.NAVY
DISPW = f"{DISP};font-weight:900"
P = lambda t, c='#3C3752': f'<p style="margin:0;{BODY};font-size:15px;line-height:1.5;color:{c}">{t}</p>'
H = lambda t: f'<span style="{BODY};font-weight:800;font-size:20px">{t}</span>'
lab = lambda t: f'<span style="{BODY};font-size:12px;font-weight:600;color:#5C5670">{t}</span>'
card = lambda inner, extra='': f'<div style="background:#fff;border-radius:28px;padding:26px 30px;display:flex;flex-direction:column;gap:16px;{extra}">{inner}</div>'

hero = tile(M, 400, '88px', 'box-shadow:0 18px 44px rgba(60,50,110,.2)')
CW = [('Cobalt', dict()), ('Ivory', dict(bg=IVORY, ink=NAVY)), ('Ink', dict(bg=INK)), ('One colour', dict(bg='#FFFFFF', ink=INK, accent=INK))]
cw = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px">{tile(lambda k=k: M(**k), 130, "29px", "box-shadow:0 0 0 1px #E6E1EF")}{lab(n)}</div>' for n, k in CW)
SZ = [(180, '40px', 'App Store'), (120, '27px', 'Home, large'), (60, '14px', 'Home'), (40, '9px', 'Spotlight'), (29, '7px', 'Settings'), (16, '3px', 'Favicon')]
sz = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;justify-content:flex-end">{tile(lambda s=s: M(small=s <= 40), s, r)}{lab(f"{t} · {s}px")}</div>' for s, r, t in SZ)

spec = [('Y', 'The stem and its one arm.'), ('I', 'The stem on its own.'), ('b', 'The stem turns up at the foot and ends in the flower’s heart. Five pointed petals, evenly spaced like a windmill.'),
        ('Core', 'One pink dot, the only colour in the line work.')]
sp = ''.join(f'<div style="display:flex;gap:14px;align-items:baseline"><span style="{DISPW};font-size:22px;width:64px;flex:none;color:{COB}">{k}</span>{P(t)}</div>' for k, t in spec)
rules = P('Line: one even weight, round ends, 3.6% of the tile (6.2% at 40px and below so it holds). '
          'Colours: cobalt #2445FF, ivory #FFF6E6, pink #FF4FB0. Keep the mark inside the middle 80% of the tile. No fills, no outlines, no shadows on the mark.')

wm = lambda col: wordmark(col).replace("font-size:16px", "font-size:30px").replace("width:15px;height:15px", "width:28px;height:28px")
lock = (f'<div style="background:{PAPER};border-radius:22px;padding:24px;display:flex;align-items:center;gap:16px">{tile(M, 68, "16px")}{wm(INK)}</div>'
        f'<div style="background:{COB};border-radius:22px;padding:24px;display:flex;align-items:center;gap:16px">{tile(lambda: M(bg=IVORY, ink=NAVY), 68, "16px")}{wm(IVORY)}</div>')
ph = lambda fn, n: f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px">{tile(fn, 58, "13px")}<span style="{BODY};font-size:11px;font-weight:600;color:#fff">{n}</span></div>'
home = ph(M, 'Year in Bloom') + ''.join(f'<div style="width:58px;height:58px;border-radius:13px;background:rgba(255,255,255,{a})"></div>' for a in (.35, .25, .3, .3, .25, .35, .3))

body = f'''<div style="width:1600px;min-height:1340px;background:{PAPER};padding:56px 60px;box-sizing:border-box;color:{INK}">
<h1 style="margin:0;{DISPW};font-size:44px">Year in Bloom: the mark</h1>
<p style="margin:10px 0 26px;{BODY};font-size:18px;line-height:1.5;color:#3C3752;max-width:1180px">Your one-line Y · I · b, final. One stroke makes the Y, the I and the b, and the flower’s pink heart is the one pop of colour.</p>
<div style="display:flex;gap:22px">
<div style="background:#fff;border-radius:28px;padding:40px;display:flex;align-items:center;justify-content:center">{hero}</div>
<div style="flex:1;display:flex;flex-direction:column;gap:22px">{card(H('How it’s built') + sp)}{card(H('Rules') + rules)}</div></div>
<div style="display:flex;gap:22px;margin-top:22px">{card(H('Colourways') + f'<div style="display:flex;gap:22px">{cw}</div>')}{card(H('Every size') + f'<div style="display:flex;gap:22px;align-items:flex-end">{sz}</div>', 'flex:1')}</div>
<div style="display:flex;gap:22px;margin-top:22px">
<div style="flex:1;background:#fff;border-radius:28px;padding:26px 30px;display:flex;flex-direction:column;gap:14px">{H('With your wordmark')}{lock}</div>
<div style="width:520px;border-radius:28px;overflow:hidden;position:relative;padding:26px;display:flex;flex-direction:column;gap:14px">{theme_bg('spring', 0, 30, still=True)}<span style="position:relative;{BODY};font-weight:800;font-size:20px">On a home screen</span><div style="position:relative;display:grid;grid-template-columns:repeat(4,1fr);gap:14px;background:rgba(23,20,43,.55);border-radius:22px;padding:18px;align-items:start">{home}</div></div></div></div>'''
if __name__ == '__main__':
    open('out/project/LogoFinal.dc.html', 'w').write(page('Year in Bloom: the mark', body, w=1600, h=1340))
    print('ok')
