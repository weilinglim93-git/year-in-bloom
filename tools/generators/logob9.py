"""Y·I·b, redrawn from her 'sleek monogram' board: calligraphic thick-thin line (broad-nib), branch = Y,
stem = I, a five-petal open flower sitting on the stem = b, one closing loop (the December wrap)."""
from common import *
import math, random

DISPW = f"{DISP};font-weight:900"
IVORY = '#FFF6E6'
NAVY = '#1B2470'


def flower(cx=61, cy=61, rv=16, n=5, start=180, lobe=.6, seed=5, sweep=1):
    """five round petals drawn in one pass as arcs between valley points; starts and ends at the stem"""
    rnd = random.Random(seed)
    P = lambda a, r: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    step = 360 / n
    angs = [start + i * step + (rnd.uniform(-4, 4) if 0 < i < n else 0) for i in range(n + 1)]
    rads = [rv * (rnd.uniform(.94, 1.06) if 0 < i < n else 1) for i in range(n + 1)]
    x0, y0 = P(angs[0], rads[0])
    d = f'M{x0:.1f} {y0:.1f} '
    for i in range(n):
        x2, y2 = P(angs[i + 1], rads[i + 1])
        r = rv * lobe * rnd.uniform(.96, 1.08)
        d += f'A{r:.1f} {r * rnd.uniform(.92, 1.05):.1f} {rnd.uniform(-20, 20):.0f} 1 {sweep} {x2:.1f} {y2:.1f} '
    return d, P(angs[-1], rads[-1])


STEM = 'M35.5 6 C36.3 28 36.8 58 36.2 84 C36 89 39 92.5 42.5 91 C45.5 89.5 44 85.5 41 87.5'
BRANCH = 'M36.2 29 C40 21 46 13 55 5.5'
FL, END = flower()


def nib(d, col, w, ang=-38, h=1.5, k=7):
    """broad-nib pen: the same path stamped along the nib, so strokes go thick and thin by direction"""
    a = math.radians(ang)
    out = ''
    for i in range(k):
        t = -h + 2 * h * i / (k - 1)
        out += f'<path d="{d}" transform="translate({t * math.cos(a):.2f} {t * math.sin(a):.2f})" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"></path>'
    return out


def mark(bg=COB, ink=IVORY, fill=PINK, small=False, loop=True):
    paths = [FL, STEM if not small else 'M35.5 6 C36.3 28 36.8 58 36.2 87', BRANCH]
    if small:
        lines = ''.join(f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"></path>' for d in paths)
    else:
        lines = ''.join(nib(d, ink, 2.6) for d in paths)
    blob = f'<path d="{FL} Z" fill="{fill}" transform="translate(3.2 2.6)"></path>' if fill else ''
    s = .9 if not small else .88
    return (f'<svg viewBox="0 0 100 100" aria-hidden="true" style="width:100%;height:100%;display:block"><rect width="100" height="100" fill="{bg}"></rect>'
            f'<g transform="translate(50 50) scale({s}) translate(-59 -49)">{blob}{lines}</g></svg>')


def hero(**k): return mark(**k)
def plain(**k): return mark(fill=None, **k)
def tiny(**k): return mark(small=True, **k)
def paper(**k): return mark(bg=IVORY, ink=NAVY, **k)


V = [
    ('Hero', 'Calligraphic line + pink bloom', hero, 'The app icon. Ivory line with a slight thick-thin, as if drawn with a broad pen, and pink coloured in slightly off behind the flower.'),
    ('Line', 'Line only', plain, 'The same mark without the pink, for one-colour uses: stamps, the splash screen, engraving.'),
    ('Paper', 'Navy on ivory', paper, 'For print, stickers and the recap card, close to your original pen sketch.'),
    ('Small', 'Small-size version', tiny, 'For Settings, notifications and the browser tab: a heavier, even line, no loop, so the b and flower survive at 16 to 32 px.'),
]
NOTES = [('Y', 'the stem and one branch'), ('I', 'the stem, the thread of days'), ('b', 'five open petals, sitting on the stem, form the bowl'), ('the loop', 'one small closing curl: the December wrap')]


def tile(fn, px, radius, extra='', **kw):
    return f'<div style="width:{px}px;height:{px}px;border-radius:{radius};overflow:hidden;flex:none;{extra}"><div style="width:100px;height:100px;transform:scale({px/100});transform-origin:0 0">{fn(**kw)}</div></div>'


lab = lambda t: f'<span style="{BODY};font-size:12px;font-weight:600;color:#5C5670">{t}</span>'
test = lambda el, t: f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;justify-content:flex-end">{el}{lab(t)}</div>'
notes = ''.join(f'<div style="display:flex;gap:14px;align-items:baseline"><span style="{DISPW};font-size:22px;min-width:118px">{a}</span><span style="{BODY};font-size:17px;color:#3C3752">{b}</span></div>' for a, b in NOTES)
sizes = (test(tile(hero, 120, '27px'), '120 px') + test(tile(hero, 60, '14px'), 'Home 60') + test(tile(tiny, 40, '9px'), 'Spotlight 40')
         + test(tile(tiny, 29, '7px'), 'Settings 29') + test(tile(tiny, 16, '3px'), 'Favicon 16')
         + test(f'<div style="filter:grayscale(1) contrast(1.15)">{tile(hero, 60, "14px")}</div>', 'Tinted') + test(tile(hero, 60, '50%'), 'Circle'))
heroc = f'''<div style="background:#fff;border-radius:28px;padding:34px 36px;display:flex;align-items:center;gap:48px">
{tile(hero, 280, '62px', 'box-shadow:0 14px 36px rgba(60,50,110,.18)')}
<div style="display:flex;flex-direction:column;gap:16px"><span style="{BODY};font-weight:800;font-size:22px">How it reads: Y · I · b, Year In Bloom</span>{notes}
<div style="display:flex;gap:18px;align-items:flex-end;margin-top:12px">{sizes}</div>
<span style="{BODY};font-size:14px;color:#5C5670">From 40 px down, the small-size version takes over: same mark, heavier line, no loop.</span></div></div>'''
cards = ''
for k, name, fn, why in V:
    cards += f'''<div style="background:#fff;border-radius:28px;padding:24px;display:flex;flex-direction:column;gap:14px">
{tile(fn, 160, '36px')}<div style="display:flex;flex-direction:column;gap:6px"><span style="{BODY};font-weight:800;font-size:18px">{name}</span><p style="margin:0;{BODY};font-size:15px;line-height:1.45;color:#3C3752">{why}</p></div></div>'''
wm = lambda col: wordmark(col).replace("font-size:16px", "font-size:30px").replace("width:15px;height:15px", "width:28px;height:28px")
lock = f'''<div style="background:{PAPER};border-radius:22px;padding:24px;display:flex;align-items:center;gap:16px">{tile(hero, 68, "16px")}{wm(INK)}</div>
<div style="background:{COB};border-radius:22px;padding:24px;display:flex;align-items:center;gap:16px">{tile(paper, 68, "16px")}{wm(IVORY)}</div>'''
ph = lambda fn, n: f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px">{tile(fn, 58, "13px")}<span style="{BODY};font-size:11px;font-weight:600;color:#fff">{n}</span></div>'
home = ph(hero, 'Year in Bloom') + ''.join(f'<div style="width:58px;height:58px;border-radius:13px;background:rgba(255,255,255,{a})"></div>' for a in (.35, .25, .3))

body = f'''<div style="width:1600px;min-height:1400px;background:{PAPER};padding:56px 60px;box-sizing:border-box;color:{INK}">
<h1 style="margin:0;{DISPW};font-size:44px">Y · I · b, redrawn</h1>
<p style="margin:10px 0 26px;{BODY};font-size:18px;line-height:1.5;color:#3C3752;max-width:1180px">Your sleek-monogram idea, drawn as real artwork: a slight thick-thin line, five open petals sitting on the stem (no knots), one closing loop, your app’s cobalt, and a heavier version for small sizes.</p>
{heroc}
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:22px">{cards}</div>
<div style="display:flex;gap:22px;margin-top:22px">
<div style="flex:1;background:#fff;border-radius:28px;padding:26px 30px;display:flex;flex-direction:column;gap:14px"><span style="{BODY};font-weight:800;font-size:18px">With your wordmark</span>{lock}<span style="{BODY};font-size:14px;color:#5C5670">A fine line next to your heavy wordmark is a deliberate contrast: the mark whispers, the name speaks.</span></div>
<div style="width:420px;border-radius:28px;overflow:hidden;position:relative;padding:26px;display:flex;flex-direction:column;gap:14px">{theme_bg('spring', 0, 30, still=True)}<span style="position:relative;{BODY};font-weight:800;font-size:18px">On a home screen</span><div style="position:relative;display:grid;grid-template-columns:repeat(4,1fr);gap:14px;background:rgba(23,20,43,.55);border-radius:22px;padding:18px;align-items:start">{home}</div></div></div></div>'''
if __name__ == '__main__':
    open('out/project/LogoB9.dc.html', 'w').write(page('Y · I · b, redrawn', body, w=1600, h=1400))
    print('ok')
