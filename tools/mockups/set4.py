from mocks import *
OUT = '/tmp/mk/'
TITLE, NAME = 'The Year I Said Yes', 'Mei Tan'
LENS = [s*9 for _, _, s, _ in PET]
def cover(kind):
    w, h = 270, 400
    if kind == 1:   # riso stamp: their own petal shape, big, overprinted
        art = (f'<svg width="{w}" height="{h}" style="position:absolute;left:0;top:0">'
               f'<g style="mix-blend-mode:multiply" opacity=".9">{flower_svg(150, 170, LENS, heart=10)}</g>'
               f'<g transform="translate(8 6)" opacity=".35" style="mix-blend-mode:multiply">{flower_svg(150, 170, LENS, heart=10)}</g></svg>')
        return (f'<div style="position:relative;width:{w}px;height:{h}px;background:#FFF3D6;overflow:hidden;border-radius:6px 14px 14px 6px;box-shadow:0 14px 30px rgba(23,20,43,.18)">{art}'
                f'<div style="position:absolute;left:22px;right:22px;top:276px;{SERIF};font-size:34px;line-height:1;color:{INK}">{TITLE}</div>'
                f'<div style="position:absolute;left:22px;bottom:16px;{BODY};font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:{INK}">{NAME}</div></div>')
    if kind == 2:   # colour bands: one band per petal, as thick as its score
        tot = sum(s for _, _, s, _ in PET); y = 0; bands = ''
        for _, c, s, _ in PET:
            hh = s / tot * h; bands += f'<div style="position:absolute;left:0;right:0;top:{y:.1f}px;height:{hh+1:.1f}px;background:{c}"></div>'; y += hh
        return (f'<div style="position:relative;width:{w}px;height:{h}px;overflow:hidden;border-radius:6px 14px 14px 6px;box-shadow:0 14px 30px rgba(23,20,43,.18)">{bands}'
                f'<div style="position:absolute;left:18px;right:18px;top:110px;background:{PAPER};padding:18px 16px;border-radius:4px">'
                f'<div style="{SERIF};font-size:32px;line-height:1;color:{INK}">{TITLE}</div><div style="margin-top:14px;{BODY};font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:{INK}">{NAME}</div></div></div>')
    # 3: ink paperback with the seeds of the year scattered like a pattern
    import random; random.seed(4); seeds = ''
    for k in range(46):
        x, y, r = random.uniform(10, w-10), random.uniform(10, 250), random.uniform(-60, 60); c = PET[k % 8][1]
        seeds += f'<ellipse cx="0" cy="0" rx="4.5" ry="7.5" fill="{c}" transform="translate({x:.0f} {y:.0f}) rotate({r:.0f})"></ellipse>'
    return (f'<div style="position:relative;width:{w}px;height:{h}px;background:{INK};overflow:hidden;border-radius:6px 14px 14px 6px;box-shadow:0 14px 30px rgba(23,20,43,.25)">'
            f'<svg width="{w}" height="{h}" style="position:absolute;left:0;top:0">{seeds}</svg>'
            f'<div style="position:absolute;left:22px;right:22px;top:270px;{DISP};font-weight:900;font-size:27px;line-height:1.02;color:#fff">{TITLE}</div>'
            f'<div style="position:absolute;left:22px;bottom:16px;{SERIF};font-style:italic;font-size:18px;color:{YEL}">by {NAME}</div></div>')
def screen(kind):
    dots = ''.join(f'<span style="width:{22 if i==kind else 8}px;height:8px;border-radius:999px;background:{INK if i==kind else "rgba(23,20,43,.2)"}"></span>' for i in (1, 2, 3))
    names = {1: 'Riso stamp', 2: 'Colour bands', 3: 'Seed print'}
    body = (f'<div style="position:absolute;left:0;right:0;top:34px;text-align:center;{BODY};font-size:14px;font-weight:600;color:{MUTED}">Your recap · last card</div>'
            f'<div style="position:absolute;left:24px;right:24px;top:70px;text-align:center;{DISP};font-weight:900;font-size:28px;line-height:1.05;color:{INK}">Your year,<br>as a book</div>'
            f'<div style="position:absolute;left:60px;top:170px">{cover(kind)}</div>'
            f'<div style="position:absolute;left:0;right:0;top:596px;display:flex;justify-content:center;gap:6px">{dots}</div>'
            f'<div style="position:absolute;left:0;right:0;top:618px;text-align:center;{BODY};font-size:14px;color:{MUTED}">{names[kind]} · swipe for another cover</div>'
            f'<div style="position:absolute;left:24px;right:24px;bottom:96px;height:58px;border-radius:999px;background:{INK};color:#fff;display:flex;align-items:center;justify-content:center;{BODY};font-weight:700;font-size:17px">Save cover</div>'
            f'<div style="position:absolute;left:0;right:0;bottom:50px;text-align:center;{BODY};font-size:15px;font-weight:700;color:{COB}">Story · Square · Wallpaper</div>')
    return phone(body)
for k in (1, 2, 3):
    render(page(screen(k)), OUT + f'book-{k}.png', 390, 844, 1)
