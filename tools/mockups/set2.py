from mocks import *
OUT = '/tmp/mk/'
SEEDS = [2, 3, 3, 0, 1, 2, 1, 2]
def along(i, d, off=10):
    a = math.radians(i*45 + off); return d*math.sin(a), -d*math.cos(a)
def dotsA(L):
    out = ''
    for i, n in enumerate(SEEDS):
        for k in range(n):
            x, y = along(i, 36 + k*15, -2); out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="#fff" stroke="{INK}" stroke-opacity=".25"></circle>'
    return out
def star(x, y, r, c):
    pts = ' '.join(f'{x + (r if j%2==0 else r*.45)*math.sin(math.radians(j*36)):.1f},{y - (r if j%2==0 else r*.45)*math.cos(math.radians(j*36)):.1f}' for j in range(10))
    return f'<polygon points="{pts}" fill="{c}" stroke="{INK}" stroke-width="1.2"></polygon>'
def crinkle(x, y, r, c):
    pts = ' '.join(f'{x + (r if j%2==0 else r*.78)*math.sin(math.radians(j*24)):.1f},{y - (r if j%2==0 else r*.78)*math.cos(math.radians(j*24)):.1f}' for j in range(15))
    return f'<polygon points="{pts}" fill="{c}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"></polygon>'
FEEL = [['calm', 'excited'], ['excited', 'calm', 'heavy'], ['calm', 'calm', 'excited'], [], ['heavy'], ['excited', 'calm'], ['calm'], ['excited', 'heavy']]
def shapesB(L):
    out = ''
    for i, fs in enumerate(FEEL):
        for k, f in enumerate(fs):
            x, y = along(i, L + 16 + k*0, 10 + (k - (len(fs)-1)/2)*11)
            c = PET[i][1]
            out += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{c}" stroke="{INK}" stroke-width="1.2"></circle>' if f == 'calm' else star(x, y, 8.5, c) if f == 'excited' else crinkle(x, y, 7.5, c))
    return out
def wheel(kind):
    cx, cy = 195, 390; L = 96
    dots = dotsA(L) if kind == 'A' else ''
    extra = shapesB(L) if kind == 'B' else ''
    svg = f'<svg width="390" height="844" style="position:absolute;left:0;top:0">{DEFS}{flower_svg(cx, cy, [L]*8, heart=12, w=34, dots=dots, extra=extra)}</svg>'
    sub = 'Each dot is a seed you planted. Tap a petal to see them.' if kind == 'A' else 'Each seed keeps its feeling: round for calm, starry for excited, crinkled for heavy.'
    leg = ''
    if kind == 'B':
        leg = (f'<svg width="390" height="40" style="position:absolute;left:0;top:640px">'
               f'<circle cx="92" cy="20" r="6.5" fill="{SKY}" stroke="{INK}" stroke-width="1.2"></circle>{star(182, 20, 8.5, YEL)}{crinkle(276, 20, 7.5, LIL)}</svg>'
               + ''.join(f'<span style="position:absolute;left:{x}px;top:652px;{BODY};font-size:14px;color:{MUTED}">{t}</span>' for x, t in ((104, 'calm'), (196, 'excited'), (290, 'heavy'))))
    else:
        leg = f'<div style="position:absolute;left:24px;right:24px;top:644px;text-align:center;{BODY};font-size:15px;color:{MUTED}">Seeds never change a petal’s length. Only your score does.</div>'
    body = title('Wheel of Life', sub) + svg + leg + NAV('Wheel')
    return phone(body)
def plant():
    box = (f'<div style="position:absolute;left:20px;right:20px;top:150px;background:#fff;border-radius:24px;padding:18px 18px 16px;box-shadow:0 6px 18px rgba(23,20,43,.08)">'
           f'<div style="{SERIF};font-style:italic;font-size:24px;color:{INK}">Kopi with Ma before work</div>'
           f'<div style="display:flex;gap:8px;margin-top:14px;flex-wrap:wrap">'
           + ''.join(f'<span style="border-radius:999px;padding:6px 12px;{BODY};font-size:14px;font-weight:700;{st}">{t}</span>' for t, st in
                     (('Family', f'background:{CORAL};color:#fff'), ('Love', f'background:#F6F4FA;color:{INK}'), ('Food', f'background:#F6F4FA;color:{INK}')))
           + f'</div><div style="margin-top:16px;height:54px;border-radius:999px;background:{INK};color:#fff;display:flex;align-items:center;justify-content:center;{BODY};font-weight:700;font-size:17px">Plant it</div></div>')
    return phone(title('Hi Mei,') + box + f'<div style="position:absolute;left:24px;top:480px;{BODY};font-weight:800;font-size:19px;color:{INK}">Lately</div>' + NAV('Home'))
def landing():
    cx, cy = 195, 330; L = 70
    trail = f'<path d="M195 120 C250 150 300 220 {cx+56} {cy-30}" stroke="{INK}" stroke-opacity=".35" stroke-width="2" stroke-dasharray="1 8" stroke-linecap="round" fill="none"></path>'
    pill = (f'<div style="position:absolute;left:105px;top:86px;transform:scale(.55) rotate(-4deg);transform-origin:center;opacity:.45;background:#fff;border-radius:999px;padding:8px 16px;{SERIF};font-style:italic;font-size:22px;color:{INK};white-space:nowrap">Kopi with Ma before work</div>')
    svg = f'<svg width="390" height="844" style="position:absolute;left:0;top:0">{DEFS}{trail}{flower_svg(cx, cy, [L]*8, heart=10, w=26)}<ellipse cx="{cx+56}" cy="{cy-30}" rx="6" ry="9" fill="{CORAL}" stroke="#fff" stroke-width="2"></ellipse></svg>'
    toast = (f'<div style="position:absolute;left:40px;right:40px;top:480px;text-align:center"><div style="{DISP};font-weight:900;font-size:26px;color:{INK}">Planted on Family.</div>'
             f'<div style="{BODY};font-size:15px;color:{MUTED};margin-top:8px">Under a second, one light buzz,<br>then the flower rests.</div></div>')
    return phone(pill + svg + toast + NAV('Home'))
for nm, h in (('seed-1-plant', plant()), ('seed-2-land', landing()), ('seed-A', wheel('A')), ('seed-B', wheel('B'))):
    render(page(h), OUT + nm + '.png', 390, 844, 1)
