import os
"""One petal shape everywhere: the logo's pointed almond.
Any petal drawn as a tall ellipse (ry > rx) becomes an almond with the same length and fullness, but pointed at both ends."""
import re, math

ROUND = .10  # 10% rounder tips (she chose this on 14 Dec)


def soft(bx, by, tx, ty, half, r=ROUND):
    """the logo almond, base pointed, tip softened by r; half-width grows by r"""
    dx, dy = tx - bx, ty - by
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; px, py = -uy, ux
    P = lambda a, s: (bx + ux * a + px * s, by + uy * a + py * s)
    half = half * (1 + r)
    k = min(1, 2.6 * r)
    out = f'M{bx:.2f} {by:.2f}'
    for sg in (1, -1):
        Q = P(.55 * L, sg * 2 * half)
        B, T = ((bx, by), (tx, ty)) if sg == 1 else ((tx, ty), (bx, by))
        c1 = (B[0] + 2 / 3 * (Q[0] - B[0]), B[1] + 2 / 3 * (Q[1] - B[1]))
        c2 = (T[0] + 2 / 3 * (Q[0] - T[0]), T[1] + 2 / 3 * (Q[1] - T[1]))
        tc = P(.98 * L, sg * half * 1.05)
        if sg == 1:
            c2 = (c2[0] * (1 - k) + tc[0] * k, c2[1] * (1 - k) + tc[1] * k)
        else:
            c1 = (c1[0] * (1 - k) + tc[0] * k, c1[1] * (1 - k) + tc[1] * k)
        out += f'C{c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {T[0]:.2f} {T[1]:.2f}'
    return out + 'Z'

ELL = re.compile(r'<ellipse cx="([-\d.]+)" cy="([-\d.]+)" rx="([\d.]+)" ry="([\d.]+)"([^>]*?)(/?)>(</ellipse>)?')
TEAR_OLD = 'M10 1C16 8 18 18 10 29C2 18 4 8 10 1z'
TEAR_NEW = 'M10 29Q-4.6 13.6 10 1Q24.6 13.6 10 29z'
REV = re.compile(r'd="M(\d+) (\d+) C ([\d.]+) ([\d.]+), ([\d.]+) ([\d.]+), \1 ([\d.]+) C [^"]*?z"')


def alm(cx, base, tip, half):
    """almond from base (cx,base) to tip (cx,tip), max half-width about `half`"""
    return soft(cx, base, cx, tip, half)
    L = base - tip
    my = base - .55 * L
    w = 2 * half
    return f'M{cx:g} {base:g}Q{cx - w:.2f} {my:.2f} {cx:g} {tip:g}Q{cx + w:.2f} {my:.2f} {cx:g} {base:g}Z'


def _ell(m):
    cx, cy, rx, ry = map(float, m.group(1, 2, 3, 4))
    if ry <= rx * 1.15:
        return m.group(0)  # round things (clouds, dots) stay round
    rest = m.group(5)
    return f'<path d="{alm(cx, cy + ry, cy - ry, rx)}"{rest}></path>'


def _rev(m):
    cx, cy = float(m.group(1)), float(m.group(2))
    hw = cx - float(m.group(3))
    tip = float(m.group(7))
    return f'd="{alm(cx, cy, tip, min(hw * .65, .2 * (cy - tip)))}"'


BQ_OLD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'design', 'assets', 'bq.svg')).read()


def almondize(html):
    html = html.replace(BQ_OLD, bouquet(BQ_OLD))
    html = ELL.sub(_ell, html)
    html = html.replace(TEAR_OLD, TEAR_NEW)
    html = REV.sub(_rev, html)
    return html


import math
G = re.compile(r'(<g class="yb-fl">)(.*?)(</g>)', re.S)
CIR = re.compile(r'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="([\d.]+)"([^>]*)>(</circle>)?')


def alm2(bx, by, tx, ty, half):
    return soft(bx, by, tx, ty, half)
    dx, dy = tx - bx, ty - by
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; px, py = -uy, ux
    mx, my = bx + ux * .55 * L, by + uy * .55 * L
    w = 2 * half
    return (f'M{bx:.1f} {by:.1f}Q{mx + px * w:.1f} {my + py * w:.1f} {tx:.1f} {ty:.1f}'
            f'Q{mx - px * w:.1f} {my - py * w:.1f} {bx:.1f} {by:.1f}Z')


def _flower(m):
    cs = list(CIR.finditer(m.group(2)))
    if len(cs) < 4:
        return m.group(0)
    core = cs[-1]
    cx, cy = float(core.group(1)), float(core.group(2))
    out = ''
    for c in cs[:-1]:
        px, py, r = float(c.group(1)), float(c.group(2)), float(c.group(3))
        d = math.hypot(px - cx, py - cy); ux, uy = (px - cx) / d, (py - cy) / d
        tip = (cx + ux * (d + r * 1.2), cy + uy * (d + r * 1.2))
        out += f'<path d="{alm2(cx, cy, tip[0], tip[1], r * .74)}"{c.group(4)}></path>'
    return m.group(1) + out + core.group(0) + m.group(3)


def bouquet(svg):
    return G.sub(_flower, svg)
