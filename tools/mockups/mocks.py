import sys, math; sys.path.insert(0, '/root/yibgen/mock'); from kit import *
MUTED = '#4A4560'
PET = [('Work & study', COB, 8, 2), ('Family', CORAL, 9, 3), ('Friends', SKY, 6, 3), ('Money', YEL, 4, 0),
       ('Health', GRN, 3, 1), ('Fun & leisure', LIL, 8, 2), ('Love', ORG, 7, 1), ('Personal growth', PERI, 7, 2)]
NAV = lambda act: ('<div style="position:absolute;left:16px;right:16px;bottom:14px;height:76px;border-radius:26px;background:rgba(255,255,255,.92);display:flex;justify-content:space-around;align-items:center;box-shadow:0 2px 0 rgba(23,20,43,.04)">'
    + ''.join(f'<div style="{BODY};font-size:14px;font-weight:600;color:{COB if t==act else INK};text-align:center"><div style="font-size:20px;line-height:1">{i}</div>{t}</div>'
              for t, i in (('Home', '⌂'), ('Seeds', '⚘'), ('Wheel', '⊕'), ('Recap', '✧'))) + '</div>')
def glowbg(kind):
    if kind == 'soft':
        g = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:{c};opacity:{o};filter:blur({b}px)"></div>'
                    for x, y, s, c, o, b in ((200, -90, 300, YEL, .5, 50), (-90, 520, 240, '#FFD6EC', .6, 46), (260, 600, 200, SKY, .28, 40)))
        g += f'<svg width="390" height="844" style="position:absolute;left:0;top:0">{DEFS}{blurfl(30,150,28,LIL,SKY,.45)}{blurfl(372,470,30,CORAL,YEL,.4)}{blurfl(40,700,24,SKY,LIL,.35)}</svg>'
        return g
    return ''
def phone(inner, bg=PAPER, extra=''):
    return f'<div style="position:relative;width:390px;height:844px;overflow:hidden;background:{bg};border-radius:0">{extra}{inner}</div>'
def page(inner, w=390, h=844):
    return f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>body{{margin:0}}*{{box-sizing:border-box}}</style></head><body>{inner}</body></html>'
def title(t, sub=''):
    return (f'<div style="position:absolute;left:24px;right:24px;top:28px"><div style="{DISP};font-weight:900;font-size:30px;line-height:1.02;color:{INK}">{t}</div>'
            + (f'<div style="{BODY};font-size:16px;line-height:1.4;color:{INK};margin-top:10px">{sub}</div>' if sub else '') + '</div>')
def label(x, y, t, sub=''):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;transform:translate(-50%,-50%);background:#fff;border-radius:999px;padding:5px 11px;{BODY};font-size:13px;font-weight:700;color:{INK};white-space:nowrap;box-shadow:0 2px 6px rgba(23,20,43,.06)">{t}'
            + (f'<span style="font-weight:500;color:{MUTED}"> · {sub}</span>' if sub else '') + '</div>')
def flower_svg(cx, cy, lens, ring=None, heart=12, w=None, dots=None, extra=''):
    ps = ''.join(swirl(0, 0, i*45, L, (w or max(L*.38, 20)), PET[i][1]) for i, L in enumerate(lens))
    r = (f'<circle r="{ring}" fill="none" stroke="{MUTED}" stroke-opacity=".38" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0.1 10"></circle>' if ring else '')
    return f'<g transform="translate({cx} {cy})">{r}{ps}{dots or ""}<circle r="{heart+4}" fill="{PAPER}"></circle><circle r="{heart}" fill="{PINK}"></circle>{extra}</g>'
