from mocks import *
LOGO = b64('/mnt/project-files/yib-brand/Final logo/More versions/2 Logo with name/Logo with name, side by side, transparent, dark text.png')
OUT = '/tmp/mk/'
def pf(cx, cy, lens, k, line=False):
    if line:
        ps = ''.join(swirl(0, 0, i*45, L, max(L*.38, 10), 'none').replace('fill="none"', f'fill="none" stroke="{INK}" stroke-width="{2/k:.2f}" stroke-linejoin="round"') for i, L in enumerate(lens))
        return f'<g transform="translate({cx} {cy}) scale({k})">{ps}<circle r="8" fill="{PINK}"></circle></g>'
    ps = ''.join(swirl(0, 0, i*45, L, max(L*.38, 10), PET[i][1]) for i, L in enumerate(lens))
    return f'<g transform="translate({cx} {cy}) scale({k})">{ps}<circle r="10" fill="{PAPER}"></circle><circle r="7" fill="{PINK}"></circle></g>'
def stemL(x, y0, y1, line):
    c = INK if line else GRN
    return f'<path d="M{x} {y0} C{x+3} {(y0+y1)/2} {x-3} {(y0+y1)/2+8} {x} {y1}" stroke="{c}" stroke-width="{2 if line else 3}" fill="none" stroke-linecap="round"></path>'
def budL(x, y, line):
    if line:
        return f'<path d="M{x} {y-16} q13 11 0 24 q-13 -13 0 -24Z" fill="none" stroke="{INK}" stroke-width="2"></path><circle cx="{x}" cy="{y-3}" r="3" fill="{PINK}"></circle>'
    return f'<path d="M{x} {y-16} q13 11 0 24 q-13 -13 0 -24Z" fill="{PERI}"></path><path d="M{x} {y+8} q-10 -2 -10 -12 q8 2 10 12Z M{x} {y+8} q10 -2 10 -12 q-8 2 -10 12Z" fill="{GRN}"></path>'
def garden(years, line):
    GY = 190
    gnd = (f'<path d="M10 {GY} C120 {GY-6} 250 {GY+4} 342 {GY-3}" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round"></path>' if line else
           f'<defs><linearGradient id="g3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE6CF"></stop><stop offset="1" stop-color="#FAF7F0" stop-opacity="0"></stop></linearGradient></defs>'
           f'<path d="M0 {GY-4} C120 {GY-14} 250 {GY} 352 {GY-8} V{GY+36} H0Z" fill="url(#g3)"></path>')
    shapes = {'two years ago': [44, 30, 38, 26, 40, 34, 30, 36], 'last year': [36, 46, 40, 30, 28, 44, 38, 42]}
    items = years + ['this year']
    n = len(items); xs = [int(46 + i * (260 / max(1, n - 1))) for i in range(n)] if n > 1 else [176]
    out = gnd
    for x, nm in zip(xs, items):
        if nm == 'this year':
            out += stemL(x, GY - 2, 130, line) + budL(x, 122, line)
        else:
            out += stemL(x, GY - 2, 96, line) + pf(x, 84, shapes[nm], .78, line)
        out += f'<text x="{x}" y="{GY+26}" text-anchor="middle" style="{BODY};font-size:13px;font-weight:700" fill="{MUTED}">{nm}</text>'
    return out
def recap(years, line):
    card = (f'<div style="position:absolute;left:16px;right:16px;top:96px;height:300px;border-radius:28px;background:{"#fff" if line else "rgba(255,255,255,.55)"};overflow:hidden">'
            + ('' if line else ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:{c};opacity:{o};filter:blur({b}px)"></div>' for x, y, s, c, o, b in ((200, -60, 220, YEL, .55, 40), (-60, 160, 180, '#FFD6EC', .6, 40))))
            + f'<div style="position:absolute;left:20px;top:18px;{DISP};font-weight:900;font-size:24px;color:{INK}">Your garden</div>'
            + f'<div style="position:absolute;left:20px;top:52px;{BODY};font-size:15px;color:{MUTED}">' + ('Your first flower opens in December.' if not years else 'One flower for every year you wrap. Tap one to replay it.') + '</div>'
            + f'<svg width="358" height="230" style="position:absolute;left:0;top:70px">{garden(years, line)}</svg></div>')
    head = (f'<div style="position:absolute;left:24px;right:24px;top:30px;display:flex;justify-content:space-between;align-items:center">'
            f'<img src="{LOGO}" style="height:30px"><span style="background:{INK};color:#fff;border-radius:999px;padding:5px 10px;{BODY};font-weight:700;font-size:14px">2027</span></div>')
    rows = (f'<div style="position:absolute;left:24px;top:420px;{BODY};font-weight:800;font-size:19px;color:{INK}">This year</div>'
            + ''.join(f'<div style="position:absolute;left:16px;right:16px;top:{y}px;height:68px;border-radius:20px;background:#fff;display:flex;align-items:center;padding:0 18px;gap:14px">'
                      f'<span style="width:36px;height:36px;border-radius:50%;background:{c}"></span><span><span style="{SERIF};font-style:italic;font-size:22px;color:{INK}">{t}</span><br><span style="{BODY};font-size:14px;font-weight:600;color:{INK}">{s}</span></span></div>'
                      for y, c, t, s in ((456, '#E6F6EC', 'My year so far', '24 seeds, month by month'), (534, '#E3F4FF', 'My hopes', 'Sealed till your December wrap.'))))
    return phone(head + card + rows + NAV('Recap'))
for nm, h in (('garden-A1', recap([], False)), ('garden-A3', recap(['two years ago', 'last year'], False)), ('garden-B1', recap([], True)), ('garden-B3', recap(['two years ago', 'last year'], True))):
    render(page(h), OUT + nm + '.png', 390, 844, 1)
