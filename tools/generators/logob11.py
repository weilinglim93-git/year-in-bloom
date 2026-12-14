"""Other ways for the flower to meet the stem (after 'just touching is slightly weird')."""
import math, random
from common import *
import logob9 as L9
import logob10 as L10

IVORY, NAVY = L9.IVORY, L9.NAVY
BR = L9.BRANCH


def petals(cx, cy, rv, a0, a1, n, lobe=.6, seed=5):
    """n round petals between angle a0 and a1 (clockwise), as arcs between valley points"""
    rnd = random.Random(seed)
    P = lambda a, r: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    step = (a1 - a0) / n
    x0, y0 = P(a0, rv)
    d = f'M{x0:.1f} {y0:.1f} '
    for i in range(n):
        jit = rnd.uniform(-3, 3) if i < n - 1 else 0
        x2, y2 = P(a0 + (i + 1) * step + jit, rv * (rnd.uniform(.95, 1.05) if i < n - 1 else 1))
        r = rv * lobe * rnd.uniform(.97, 1.07)
        d += f'A{r:.1f} {r * rnd.uniform(.93, 1.04):.1f} {rnd.uniform(-15, 15):.0f} 1 1 {x2:.1f} {y2:.1f} '
    return d, P(a0, rv)


def svg(inner, bg, s=.9, ox=60, oy=49):
    return (f'<svg viewBox="0 0 100 100" aria-hidden="true" style="width:100%;height:100%;display:block"><rect width="100" height="100" fill="{bg}"></rect>'
            f'<g transform="translate(50 50) scale({s}) translate(-{ox} -{oy})">{inner}</g></svg>')


def st(d, ink, w, extra=''):
    return f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}></path>'


dot = lambda x, y, r, c: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"></circle>'


def one_line(bg=COB, ink=IVORY, accent=PINK, small=False):
    """A: one stroke. The stem runs down, swings round at the foot and becomes the petals."""
    w = 8.5 if small else 4.6
    cx, cy, rv = 64, 63, 15
    fl, (sx, sy) = petals(cx, cy, rv, 125, 485, 5, seed=7)
    stem = f'M35.5 6 C36.3 30 36.8 56 36.7 74 C36.6 86 47 90 {sx:.1f} {sy:.1f}'
    return svg(st(stem, ink, w) + st(BR, ink, w) + st(fl, ink, w) + dot(cx, cy, 6.5 if small else 4.8, accent), bg, ox=61)


def half(bg=COB, ink=IVORY, accent=PINK, small=False):
    """B: half bloom. The flower's heart sits on the stem; petals open to the right only."""
    w = 8.5 if small else 4.6
    cx, cy, rv = 36.6, 66, 17
    fl, _ = petals(cx, cy, rv, -90, 90, 3, lobe=.62, seed=3)
    stem = 'M35.5 6 C36.3 30 36.8 60 36.6 86'
    return svg(st(stem, ink, w) + st(BR, ink, w) + st(fl, ink, w) + dot(cx, cy, 6.5 if small else 5.2, accent), bg, ox=49, oy=47)


def stalk(bg=COB, ink=IVORY, accent=PINK, small=False):
    """C: own little stalk. A short second branch near the foot carries the flower, echoing the Y."""
    w = 8.5 if small else 4.6
    cx, cy, rv = 66, 60, 14
    fl, (sx, sy) = petals(cx, cy, rv, 180, 540, 5, seed=11)
    stem = 'M35.5 6 C36.3 30 36.8 60 36.6 86'
    sk = f'M36.6 82 C41 78 46 70 {sx:.1f} {sy:.1f}'
    return svg(st(stem, ink, w) + st(BR, ink, w) + st(sk, ink, w) + st(fl, ink, w) + dot(cx, cy, 6.5 if small else 4.6, accent), bg, ox=62)


def front(bg=COB, ink=IVORY, accent=PINK, small=False):
    """D: flower in front. It overlaps the stem, and the stem breaks where it passes behind the petals."""
    w = 8.5 if small else 4.6
    cx, cy, rv = 53, 66, 16
    fl, _ = petals(cx, cy, rv, 180, 540, 5, seed=5)
    gap = 3.2 if small else 2.4
    stem = 'M35.5 6 C36.3 30 36.8 56 36.7 70'
    # knock the stem out under the flower with a bg-coloured fat stroke of the petals, then draw the petals
    knock = st(fl, bg, w + gap * 2) + f'<path d="{fl}Z" fill="{bg}"></path>'
    return svg(st(stem, ink, w) + st(BR, ink, w) + knock + st(fl, ink, w) + dot(cx, cy, 6.5 if small else 4.8, accent), bg, ox=58)


now = lambda **k: L10.c_pink(**k)
IDEAS = [('Now', 'Just touching', now),
         ('A', 'One line', one_line), ('B', 'Half bloom', half), ('C', 'On its own stalk', stalk), ('D', 'Flower in front', front)]


# ---- after the panel: grown-up petals (narrow, pointed, open strokes), smaller flower, longer Y arm, thinner line ----
BR2 = 'M36.4 36 C41 25 49 14 61 5'


def almonds(cx, cy, L, angs, wid=.3, r0=3.2, seed=4):
    rnd = random.Random(seed)
    d = ''
    for a in angs:
        a += rnd.uniform(-4, 4)
        l = L * rnd.uniform(.93, 1.05)
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        p = (-u[1], u[0])
        b = (cx + u[0] * r0, cy + u[1] * r0)
        t = (cx + u[0] * l, cy + u[1] * l)
        m = .55 * l
        W = l * wid * rnd.uniform(.9, 1.1)
        c1 = (cx + u[0] * m + p[0] * W, cy + u[1] * m + p[1] * W)
        c2 = (cx + u[0] * m - p[0] * W, cy + u[1] * m - p[1] * W)
        d += f'M{b[0]:.1f} {b[1]:.1f} Q{c1[0]:.1f} {c1[1]:.1f} {t[0]:.1f} {t[1]:.1f} Q{c2[0]:.1f} {c2[1]:.1f} {b[0]:.1f} {b[1]:.1f} '
    return d


def g_stalk(bg=COB, ink=IVORY, accent=PINK, small=False):
    """G1: the stem swings up at the foot into the flower's heart; five narrow petals open around it."""
    w = 6.2 if small else 3.6
    cx, cy, L = 61, 63, 18.5
    fl = almonds(cx, cy, L, [171, 243, 315, 27, 99], wid=.4, r0=4)
    stem = f'M35.5 6 C36.3 30 36.8 60 36.7 78 C36.6 90 48 90 {cx - 2.9:.1f} {cy + 2.9:.1f}'
    return svg(st(stem, ink, w) + st(BR2, ink, w) + st(fl, ink, w) + dot(cx, cy, 4.6 if small else 3.4, accent), bg, ox=55, oy=47)


def g_fan(bg=COB, ink=IVORY, accent=PINK, small=False):
    """G2: the heart sits on the stem; four narrow petals fan out to the right, like the bowl of a b."""
    w = 6.2 if small else 3.6
    cx, cy, L = 36.8, 66, 21
    fl = almonds(cx, cy, L, [-68, -23, 22, 67], wid=.38, r0=4.4, seed=9)
    stem = 'M35.5 6 C36.3 30 36.8 60 36.7 87'
    return svg(st(stem, ink, w) + st(BR2, ink, w) + st(fl, ink, w) + dot(cx, cy, 4.6 if small else 3.6, accent), bg, ox=48, oy=47)


def g_side(bg=COB, ink=IVORY, accent=PINK, small=False):
    """G3: the flower stands free on the stem's right, one petal reaching back to the stem."""
    w = 6.2 if small else 3.6
    cx, cy, L = 56, 65, 18.5
    fl = almonds(cx, cy, L * 1.05, [180, 252, 324, 36, 108], wid=.4, r0=4, seed=2)
    stem = 'M35.5 6 C36.3 30 36.8 60 36.7 87'
    return svg(st(stem, ink, w) + st(BR2, ink, w) + st(fl, ink, w) + dot(cx, cy, 4.6 if small else 3.4, accent), bg, ox=53, oy=47)


GROWN = [('G1', 'Stem into the heart', g_stalk), ('G2', 'Fan on the stem', g_fan), ('G3', 'Petal reaches back', g_side)]


DISPW = f"{DISP};font-weight:900"
from logob10 import tile
lab = lambda t: f'<span style="{BODY};font-size:12px;font-weight:600;color:#5C5670">{t}</span>'
test = lambda el, t: f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;justify-content:flex-end">{el}{lab(t)}</div>'
P = lambda t: f'<p style="margin:0;{BODY};font-size:15px;line-height:1.45;color:#3C3752">{t}</p>'

R1 = [('Now', 'Just touching', now, 'Reads clearly, but it’s two things kissing, not one mark. The touch point looks unresolved.'),
      ('A', 'One line', one_line, 'The stem becomes the flower in one stroke, so it feels drawn. Knots up a little at small sizes.'),
      ('B', 'Half bloom', half, 'The most letter-like to one panellist, but round lobes also read as a “B”, a “3” or a cloud.'),
      ('C', 'On its own stalk', stalk, 'Turns into a botanical sprig. The b goes.'),
      ('D', 'Flower in front', front, 'Two of three said this is the cutest: a flower lollipop. The b is lost.')]
r1 = ''.join(f'<div style="display:flex;flex-direction:column;gap:10px;width:250px">{tile(fn, 170, "38px")}<span style="{BODY};font-weight:800;font-size:16px">{k} · {n}</span>{P(t)}</div>' for k, n, fn, t in R1)

G = [('G1', 'Stem into the heart', g_stalk, 'One line: the stem swings up at the foot and ends in the flower’s heart. The b is the whole gesture, nothing just touches.'),
     ('G2', 'Fan on the stem', g_fan, 'The heart sits on the stem and four petals fan out as the bowl. The most typographic, the least flower.'),
     ('G3', 'Petal reaches back', g_side, 'The flower stands on its own, and one petal reaches back to the stem, so the join looks meant.')]
PICK = 'G1'
gc = ''
for k, n, fn, why in G:
    tg = f'<span style="{BODY};font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#fff;background:{PINK};padding:4px 10px;border-radius:999px">My pick</span>' if k == PICK else ''
    tests = (test(tile(fn, 60, '14px'), 'Home') + test(tile(lambda fn=fn: fn(small=True), 29, '7px'), 'Settings') + test(tile(lambda fn=fn: fn(small=True), 16, '3px'), 'Favicon')
             + test(tile(lambda fn=fn: fn(bg=IVORY, ink=NAVY), 60, '14px'), 'On ivory'))
    gc += f'''<div style="background:#fff;border-radius:28px;padding:26px;display:flex;flex-direction:column;gap:16px;align-items:center">
{tile(fn, 280, '62px', 'box-shadow:0 12px 32px rgba(60,50,110,.16)')}
<div style="align-self:stretch;display:flex;flex-direction:column;gap:6px"><div style="display:flex;align-items:center;gap:10px"><span style="{DISPW};font-size:19px">{k}</span><span style="{BODY};font-weight:800;font-size:18px">{n}</span>{tg}</div>{P(why)}</div>
<div style="align-self:stretch;display:flex;gap:10px;align-items:flex-end;justify-content:space-between">{tests}</div></div>'''

panel = [('Does it look childish?', 'A little: 3, 3 and 3.5 out of 5 from the three panellists (a brand identity designer, an app icon designer and a design-literate target user). Not babyish, but “sticker daisy” more than monogram.'),
         ('Why', '1. Fat, round, equal petals: the clip-art daisy shape. 2. The flower is too big, about half the tile, so the letters become a twig next to a daisy. 3. A heavy round-ended line plus a perfectly round dot in the dead centre reads as a button.'),
         ('Also flagged', 'The short Y arm makes it read as a “k”. Two of three also said the flower o’s in the wordmark are the most childish thing on the board.')]
pc = ''.join(f'<div style="flex:1;display:flex;flex-direction:column;gap:8px"><span style="{BODY};font-weight:800;font-size:17px;color:#fff">{h}</span><span style="{BODY};font-size:15px;line-height:1.5;color:rgba(255,255,255,.9)">{t}</span></div>' for h, t in panel)

body = f'''<div style="width:1600px;min-height:1500px;background:{PAPER};padding:56px 60px;box-sizing:border-box;color:{INK}">
<h1 style="margin:0;{DISPW};font-size:44px">Flower meets stem, and a panel</h1>
<p style="margin:10px 0 26px;{BODY};font-size:18px;line-height:1.5;color:#3C3752;max-width:1180px">“Just touching” felt slightly off, so here are other ways for the flower to meet the stem. Then a panel of three judged whether the mark looks childish, and a grown-up round answers what they said.</p>
<div style="background:{INK};border-radius:28px;padding:28px 32px;display:flex;gap:34px">{pc}</div>
<div style="background:#fff;border-radius:28px;padding:26px 30px;margin-top:22px;display:flex;flex-direction:column;gap:18px"><span style="{BODY};font-weight:800;font-size:20px">Round 1: five ways to meet the stem</span><div style="display:flex;gap:30px">{r1}</div></div>
<div style="margin-top:22px;display:flex;flex-direction:column;gap:14px"><span style="{BODY};font-weight:800;font-size:20px">Round 2, after the panel: narrow pointed petals, smaller flower, longer Y arm, thinner line</span>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px">{gc}</div></div>
<div style="margin-top:22px;background:{COB};color:#fff;border-radius:28px;padding:28px 32px;{BODY};font-size:18px;line-height:1.5"><b style="font-size:20px">My pick: G1, stem into the heart.</b><br>Nothing just touches any more: the stem itself turns up and becomes the flower, so the b is one gesture, which was your one-stroke idea. The pointed petals and thinner line take it from sticker to drawing. Trade-off: the flower is quieter at favicon size than the round one.</div></div>'''
if __name__ == '__main__':
    open('out/project/LogoB11.dc.html', 'w').write(page('Flower meets stem', body, w=1600, h=1500))
    print('ok')


def almonds2(cx, cy, L, angs, wid=.36, r0=4, jit=1.5, seed=4):
    rnd = random.Random(seed)
    d = ''
    for a in angs:
        a += rnd.uniform(-jit, jit)
        l = L * rnd.uniform(.97, 1.03)
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        p = (-u[1], u[0])
        b = (cx + u[0] * r0, cy + u[1] * r0)
        t = (cx + u[0] * l, cy + u[1] * l)
        m, W = .55 * l, l * wid
        d += (f'M{b[0]:.1f} {b[1]:.1f} Q{cx + u[0] * m + p[0] * W:.1f} {cy + u[1] * m + p[1] * W:.1f} {t[0]:.1f} {t[1]:.1f} '
              f'Q{cx + u[0] * m - p[0] * W:.1f} {cy + u[1] * m - p[1] * W:.1f} {b[0]:.1f} {b[1]:.1f} ')
    return d


def g1_fix(bg=COB, ink=IVORY, accent=PINK, small=False, n=5, L=19.5, cx=61, cy=60, sweep=True):
    """G1 refined: no dip below the flower (no hook), even petals, a slightly bigger flower, optically centred."""
    w = 6.2 if small else 3.6
    ain = 135  # the stalk comes in from the lower left
    gap = 360 / n
    angs = [ain + gap / 2 + i * gap for i in range(n)] if n == 5 else [ain + gap / 2 + i * gap for i in range(n - 1)]
    fl = almonds2(cx, cy, L, angs)
    e = (cx + 4 * math.cos(math.radians(ain)), cy + 4 * math.sin(math.radians(ain)))
    stem = f'M35.5 6 C36.3 28 36.8 50 36.7 64 C36.6 80 44 84 {e[0]:.1f} {e[1]:.1f}'
    return svg(st(stem, ink, w) + st(BR2, ink, w) + st(fl, ink, w) + dot(cx, cy, 4.6 if small else 3.5, accent), bg, ox=59, oy=45)


g1_six = lambda **k: g1_fix(n=6, **k)


def g1_branch(bg=COB, ink=IVORY, accent=PINK, small=False):
    """G1 with no hook: the stem runs straight to its foot; the flower's stalk leaves it like the Y arm, mirrored low."""
    w = 6.2 if small else 3.6
    cx, cy, L, ain = 61, 61, 18.5, 140
    angs = [ain + 36 + i * 72 for i in range(5)]
    fl = almonds2(cx, cy, L, angs)
    e = (cx + 4 * math.cos(math.radians(ain)), cy + 4 * math.sin(math.radians(ain)))
    stem = 'M35.5 6 C36.3 30 36.8 60 36.7 86'
    sk = f'M36.7 80 C42 79 49 74 {e[0]:.1f} {e[1]:.1f}'
    return svg(st(stem, ink, w) + st(BR2, ink, w) + st(sk, ink, w) + st(fl, ink, w) + dot(cx, cy, 4.6 if small else 3.5, accent), bg, ox=58, oy=46)


def g1_bend(bg=COB, ink=IVORY, accent=PINK, small=False):
    """G1 with no hook: the stem bends gently into the flower's heart, no dip below it."""
    w = 6.2 if small else 3.6
    cx, cy, L, ain = 58, 66, 18.5, 150
    angs = [ain + 36 + i * 72 for i in range(5)]
    fl = almonds2(cx, cy, L, angs)
    e = (cx + 4 * math.cos(math.radians(ain)), cy + 4 * math.sin(math.radians(ain)))
    stem = f'M35.5 6 C36.3 28 36.8 48 36.8 60 C36.8 70 42 73 {e[0]:.1f} {e[1]:.1f}'
    return svg(st(stem, ink, w) + st(BR2, ink, w) + st(fl, ink, w) + dot(cx, cy, 4.6 if small else 3.5, accent), bg, ox=56, oy=46)


BR3 = 'M36.4 33 C40.5 24 47.5 15 57.5 7'


def g1_bal(bg=COB, ink=IVORY, accent=PINK, small=False):
    """G1 balanced: even windmill, foot tucked above the lowest petal (no hook), slightly shorter Y arm, flower a touch bigger."""
    w = 6.2 if small else 3.6
    cx, cy, L, ain = 62.5, 61, 19.5, 135
    angs = [ain + 36 + i * 72 for i in range(5)]
    fl = almonds2(cx, cy, L, angs)
    e = (cx + 4 * math.cos(math.radians(ain)), cy + 4 * math.sin(math.radians(ain)))
    stem = f'M35.5 7 C36.3 28 36.8 50 36.7 64 C36.6 76 42 79 {e[0]:.1f} {e[1]:.1f}'
    return svg(st(stem, ink, w) + st(BR3, ink, w) + st(fl, ink, w) + dot(cx, cy, 4.6 if small else 3.5, accent), bg, ox=59, oy=45)
