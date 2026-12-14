"""Y·I·b, line only: one even line (no calligraphy, no fill), with a core at the centre of the flower."""
from common import *
import logob9 as L9

DISPW = f"{DISP};font-weight:900"
IVORY, NAVY = L9.IVORY, L9.NAVY
FL, STEM, BRANCH = L9.FL, L9.STEM, L9.BRANCH
SMALL_STEM = 'M35.5 6 C36.3 28 36.8 58 36.2 87'
CX, CY = 61, 61


def core_svg(kind, ink, accent, r):
    if kind == 'ring':
        return f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="{ink}" stroke-width="{r * .62:.1f}"></circle>'
    if kind == 'dot':
        return f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="{ink}"></circle>'
    if kind == 'pink':
        return f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="{accent}"></circle>'
    if kind == 'yellow':
        return f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="{YEL}"></circle>'
    return ''


def mark(bg=COB, ink=IVORY, core='pink', accent=PINK, w=4.6, small=False, dx=5):
    w = 8.5 if small else w
    paths = [FL, SMALL_STEM, BRANCH]
    st = lambda d: f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"></path>'
    lines = st(paths[1]) + st(paths[2]) + f'<g transform="translate({dx} 0)">' + st(paths[0])
    s = .88 if small else .9
    return (f'<svg viewBox="0 0 100 100" aria-hidden="true" style="width:100%;height:100%;display:block"><rect width="100" height="100" fill="{bg}"></rect>'
            f'<g transform="translate(50 50) scale({s}) translate(-{59 + dx / 2} -49)">{lines}{core_svg(core, ink, accent, 6.5 if small else 4.8)}</g></g></svg>')


def c_ring(**k): return mark(core='ring', **k)
def c_dot(**k): return mark(core='dot', **k)
def c_pink(**k): return mark(core='pink', **k)
def c_yellow(**k): return mark(core='yellow', **k)


V = [
    ('1', 'Open ring', c_ring, 'An ivory ring, like the little “0” in your sketch. The lightest touch.'),
    ('2', 'Ivory dot', c_dot, 'A solid dot in the line colour. One colour only, calm and classic.'),
    ('3', 'Pink dot', c_pink, 'A pink centre: the only colour in the mark, so it pops without any fill.'),
    ('4', 'Yellow dot', c_yellow, 'A yellow centre, like a real flower’s heart. Sunnier, a little more playful.'),
]
PICK = '3'


def tile(fn, px, radius, extra='', **kw):
    return f'<div style="width:{px}px;height:{px}px;border-radius:{radius};overflow:hidden;flex:none;{extra}"><div style="width:100px;height:100px;transform:scale({px/100});transform-origin:0 0">{fn(**kw)}</div></div>'


lab = lambda t: f'<span style="{BODY};font-size:12px;font-weight:600;color:#5C5670">{t}</span>'
test = lambda el, t: f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;justify-content:flex-end">{el}{lab(t)}</div>'
cards = ''
for k, name, fn, why in V:
    tg = f'<span style="{BODY};font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#fff;background:{PINK};padding:4px 10px;border-radius:999px">My pick</span>' if k == PICK else ''
    tests = (test(tile(fn, 60, '14px'), 'Home') + test(tile(lambda: fn(small=True), 29, '7px'), 'Settings') + test(tile(lambda: fn(small=True), 16, '3px'), 'Favicon')
             + test(tile(lambda: fn(bg=IVORY, ink=NAVY), 60, '14px'), 'On ivory'))
    cards += f'''<div style="background:#fff;border-radius:28px;padding:26px;display:flex;flex-direction:column;gap:16px;align-items:center">
{tile(fn, 230, '52px', 'box-shadow:0 12px 32px rgba(60,50,110,.16)')}
<div style="align-self:stretch;display:flex;flex-direction:column;gap:6px"><div style="display:flex;align-items:center;gap:10px"><span style="{DISPW};font-size:19px">{k}</span><span style="{BODY};font-weight:800;font-size:18px">{name}</span>{tg}</div><p style="margin:0;{BODY};font-size:15px;line-height:1.45;color:#3C3752">{why}</p></div>
<div style="align-self:stretch;display:flex;gap:10px;align-items:flex-end;justify-content:space-between">{tests}</div></div>'''
gaps = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px">{tile(lambda d=d: c_pink(dx=d), 150, "34px")}<span style="{BODY};font-weight:800;font-size:16px">{t}</span><span style="{BODY};font-size:14px;color:#5C5670;text-align:center;max-width:200px">{n}</span></div>' for d, t, n in [(0, 'Overlapping', 'The stem cuts through the petals. Busy.'), (5, 'Just touching (now)', 'The petals kiss the stem: still clearly a b, nothing crossed.'), (10, 'Small gap', 'Reads as a stem next to a flower, so the b starts to go.')])
gapc = f'<div style="background:#fff;border-radius:28px;padding:26px 30px;margin-top:22px;display:flex;align-items:center;gap:44px"><div style="max-width:330px;display:flex;flex-direction:column;gap:10px"><span style="{BODY};font-weight:800;font-size:20px">How close to the stem?</span><span style="{BODY};font-size:16px;line-height:1.5;color:#3C3752">The flower has to touch the stem, or the b turns into a stem plus a flower. It doesn’t have to overlap, so it now just touches.</span></div><div style="display:flex;gap:34px">{gaps}</div></div>'
wm = lambda col: wordmark(col).replace("font-size:16px", "font-size:30px").replace("width:15px;height:15px", "width:28px;height:28px")
lock = f'''<div style="background:{PAPER};border-radius:22px;padding:24px;display:flex;align-items:center;gap:16px">{tile(c_pink, 68, "16px")}{wm(INK)}</div>
<div style="background:{COB};border-radius:22px;padding:24px;display:flex;align-items:center;gap:16px">{tile(lambda: c_pink(bg=IVORY, ink=NAVY), 68, "16px")}{wm(IVORY)}</div>'''
ph = lambda fn, n: f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px">{tile(fn, 58, "13px")}<span style="{BODY};font-size:11px;font-weight:600;color:#fff">{n}</span></div>'
home = ph(c_pink, 'Year in Bloom') + ''.join(f'<div style="width:58px;height:58px;border-radius:13px;background:rgba(255,255,255,{a})"></div>' for a in (.35, .25, .3))

body = f'''<div style="width:1600px;min-height:1520px;background:{PAPER};padding:56px 60px;box-sizing:border-box;color:{INK}">
<h1 style="margin:0;{DISPW};font-size:44px">Y · I · b, line only, with a core</h1>
<p style="margin:10px 0 26px;{BODY};font-size:18px;line-height:1.5;color:#3C3752;max-width:1180px">One even line, no calligraphy, no fill and no hook. The flower now has a centre. Four ways to draw it, each tested at home-screen, Settings and favicon size (small sizes use the heavier line), and on ivory.</p>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:20px">{cards}</div>{gapc}
<div style="display:flex;gap:22px;margin-top:22px">
<div style="flex:1;background:#fff;border-radius:28px;padding:26px 30px;display:flex;flex-direction:column;gap:14px"><span style="{BODY};font-weight:800;font-size:18px">With your wordmark</span>{lock}</div>
<div style="width:420px;border-radius:28px;overflow:hidden;position:relative;padding:26px;display:flex;flex-direction:column;gap:14px">{theme_bg('spring', 0, 30, still=True)}<span style="position:relative;{BODY};font-weight:800;font-size:18px">On a home screen</span><div style="position:relative;display:grid;grid-template-columns:repeat(4,1fr);gap:14px;background:rgba(23,20,43,.55);border-radius:22px;padding:18px;align-items:start">{home}</div></div></div>
<div style="margin-top:22px;background:{COB};color:#fff;border-radius:28px;padding:28px 32px;{BODY};font-size:18px;line-height:1.5"><b style="font-size:20px">My pick: 3, the pink dot.</b><br>The line stays one calm colour and the pink centre is the single pop: it is where your eye lands, like the heart of the year. A solid dot also holds up better than an open ring at small sizes, where the ring closes up.</div></div>'''
if __name__ == '__main__':
    open('out/project/LogoB10.dc.html', 'w').write(page('Y · I · b, line only', body, w=1600, h=1520))
    print('ok')
