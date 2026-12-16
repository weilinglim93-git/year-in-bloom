from mocks import *
OUT = '/tmp/mk/'; os.makedirs(OUT, exist_ok=True)
def pos(cx, cy, R, i, off=12):
    a = math.radians(i*45 + off); return cx + min(R*.78, 120)*math.sin(a)*1.0, cy - R*math.cos(a)
def wheel_tab(style):
    cx, cy = 195, 400
    svg = f'<svg width="390" height="844" style="position:absolute;left:0;top:0">{DEFS}{flower_svg(cx, cy, [96]*8, heart=12, w=34)}</svg>'
    seeds = [2, 3, 3, 0, 1, 2, 1, 2]
    labs = ''.join(label(*pos(cx, cy, 158, i), PET[i][0], (f'{seeds[i]} seed' + ('s' if seeds[i] != 1 else '')) if seeds[i] else '') for i in range(8))
    body = (title('Wheel of Life', 'No scores yet. Your petals get their scores in your December wrap.') + svg + labs
            + f'<div style="position:absolute;left:0;right:0;top:640px;text-align:center;{BODY};font-size:15px;color:{MUTED}">Tap a petal’s name to see its seeds</div>' + NAV('Wheel'))
    return phone(body, extra=glowbg(style))
def shape(style):
    cx, cy = 195, 410
    lens = [s*13.5 for _, _, s, _ in PET]
    svg = f'<svg width="390" height="844" style="position:absolute;left:0;top:0">{DEFS}{flower_svg(cx, cy, lens, ring=138, heart=13)}</svg>'
    labs = ''.join(label(*pos(cx, cy, 166, i), PET[i][0], str(PET[i][2])) for i in range(8))
    body = (f'<div style="position:absolute;left:24px;right:24px;top:22px;text-align:center;{BODY};font-size:14px;font-weight:600;color:{MUTED}">Your wrap · 3 of 4</div>'
            + title('<br>Your shape', 'Longer petal, higher score. Uneven is normal.') + svg + labs
            + f'<div style="position:absolute;left:24px;right:24px;top:640px;{SERIF};font-style:italic;font-size:20px;text-align:center;color:{INK}">The dotted ring is a full ten.</div>'
            + f'<div style="position:absolute;left:24px;right:24px;bottom:28px;height:62px;border-radius:999px;background:{INK};color:#fff;display:flex;align-items:center;justify-content:center;{BODY};font-weight:700;font-size:18px">Next</div>')
    return phone(body, extra=glowbg(style))
for nm, fn in (('A-wheel', lambda: wheel_tab('flat')), ('B-wheel', lambda: wheel_tab('soft')), ('A-shape', lambda: shape('flat')), ('B-shape', lambda: shape('soft'))):
    render(page(fn()), OUT + 'pin-' + nm + '.png', 390, 844, 1)
