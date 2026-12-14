"""Where the mark appears in the app: a few special moments only (her ask, 14 Dec)."""
from common import *
from logob11 import g1_bal as M
from logob10 import tile
from logob11 import IVORY, NAVY, almonds2, BR3, st, svg
import math
GREY = '#5C5670'

wmk = lambda col, px=16: wordmark(col).replace("font-size:16px", f"font-size:{px}px").replace("width:15px;height:15px", f"width:{px*.93:.0f}px;height:{px*.93:.0f}px")
H = lambda t: f'<span style="{BODY};font-weight:800;font-size:22px">{t}</span>'
P = lambda t: f'<p style="margin:0;{BODY};font-size:15px;line-height:1.5;color:#3C3752">{t}</p>'
phone = lambda inner, bg: f'<div style="width:330px;height:714px;border-radius:44px;overflow:hidden;position:relative;background:{bg};box-shadow:0 0 0 8px #17142B,0 20px 50px rgba(23,20,43,.18);flex:none">{inner}</div>'

def spin_mark(ink=INK, accent=PINK, bg='none', dur='2.4s'):
    """The mark with its flower turning like a windmill (loading)."""
    w = 3.6
    cx, cy, L, ain = 62.5, 61, 19.5, 135
    fl = almonds2(cx, cy, L, [ain + 36 + i * 72 for i in range(5)])
    e = (cx + 4 * math.cos(math.radians(ain)), cy + 4 * math.sin(math.radians(ain)))
    stem = f'M35.5 7 C36.3 28 36.8 50 36.7 64 C36.6 76 42 79 {e[0]:.1f} {e[1]:.1f}'
    spin = f'<g>{st(fl, ink, w)}<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="{dur}" repeatCount="indefinite"></animateTransform></g>'
    return svg(st(stem, ink, w) + st(BR3, ink, w) + spin + f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{accent}"></circle>', bg, ox=59, oy=45)

# 1 opening screen
splash = phone(f'''<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px">
{tile(lambda: M(bg=COB), 150, '0')}
{wmk(IVORY, 26)}</div>
<div style="position:absolute;left:0;right:0;bottom:40px;text-align:center;{BODY};font-size:14px;color:rgba(255,246,230,.7)">The flower opens, then Home</div>''', COB)

# 2 recap share card, stamp in the corner
card = phone(f'''{theme_bg('spring', 1, 55, still=True)}
<div style="position:absolute;left:28px;right:28px;top:70px;bottom:120px;border-radius:30px;background:rgba(255,255,255,.72);backdrop-filter:blur(16px);padding:26px 24px;display:flex;flex-direction:column;gap:14px">
<span style="{BODY};font-weight:700;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:{GREY}">Jun’s 2026</span>
<span style="{SERIF};font-size:44px;line-height:1">Full, tender, <i>brave.</i></span>
<span style="{BODY};font-size:15px;line-height:1.45">Penang food trip · new role · Ah Ma’s 90th</span>
<span style="{BODY};font-size:15px;color:{GREY}">The Free Spirit · 2027: rest</span>
<div style="margin-top:auto">{wmk(INK, 17)}</div></div>
<div style="position:absolute;left:28px;right:28px;bottom:44px;height:52px;border-radius:999px;background:{INK};color:#fff;display:flex;align-items:center;justify-content:center;{BODY};font-weight:700;font-size:16px">Share your card</div>''', '#FFF2F7')

# 3 the letter's wax seal
seal = f'''<div style="position:relative;width:96px;height:96px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FF7CC6,{PINK} 55%,#D92E8D);box-shadow:0 6px 16px rgba(217,46,141,.35),inset 0 0 0 5px rgba(255,255,255,.18);display:flex;align-items:center;justify-content:center">{tile(lambda: M(bg='none', ink=IVORY, accent=COB, small=True), 74, '50%')}</div>'''
letter = phone(f'''{theme_bg('winter', 1, 50, still=True)}
<div style="position:absolute;left:24px;right:24px;top:120px;height:330px;border-radius:22px;background:{IVORY};box-shadow:0 12px 30px rgba(23,20,43,.12);overflow:hidden">
<svg viewBox="0 0 282 330" style="position:absolute;inset:0;width:100%;height:100%" aria-hidden="true"><path d="M0 0 L141 150 L282 0" fill="none" stroke="rgba(23,20,43,.12)" stroke-width="1.5"></path></svg>
<div style="position:absolute;left:0;right:0;top:104px;display:flex;justify-content:center">{seal}</div>
<div style="position:absolute;left:0;right:0;bottom:34px;text-align:center;display:flex;flex-direction:column;gap:4px"><span style="{SERIF};font-style:italic;font-size:26px">To next-December me</span><span style="{BODY};font-size:14px;color:{GREY}">Sealed 14 Dec 2026 · opens at your 2027 wrap</span></div></div>
<div style="position:absolute;left:24px;right:24px;bottom:44px;height:52px;border-radius:999px;background:{INK};color:#fff;display:flex;align-items:center;justify-content:center;{BODY};font-weight:700;font-size:16px">Seal it and make my recap</div>''', '#EEF2FF')

loading = phone(f'''{theme_bg('spring', 0, 50, still=True)}
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px">
{tile(lambda: spin_mark(), 120, '0')}
<span style="{SERIF};font-style:italic;font-size:28px">Gathering your 2026…</span></div>''', '#FFF2F7')

lastslide = phone(f'''{theme_bg('winter', 1, 55, still=True)}
<div style="position:absolute;left:0;right:0;top:56px;display:flex;justify-content:center;gap:6px">{''.join(f'<span style="width:{30 if i==6 else 22}px;height:4px;border-radius:2px;background:rgba(23,20,43,{.8 if i<=6 else .2})"></span>' for i in range(7))}</div>
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;padding:0 30px;text-align:center">
{tile(lambda: M(bg='none', ink=INK), 110, '0')}
<span style="{SERIF};font-size:44px;line-height:1">See you next <i>December.</i></span>
<span style="{BODY};font-size:16px;line-height:1.45;color:{GREY}">Your letter and 6 hopes are sealed until then.</span></div>
<div style="position:absolute;left:28px;right:28px;bottom:44px;display:flex;gap:10px"><div style="flex:1;height:52px;border-radius:999px;background:rgba(255,255,255,.85);display:flex;align-items:center;justify-content:center;{BODY};font-weight:700;font-size:16px">Play again</div><div style="flex:1;height:52px;border-radius:999px;background:{INK};color:#fff;display:flex;align-items:center;justify-content:center;{BODY};font-weight:700;font-size:16px">Save card</div></div>''', '#EEF2FF')

def hdr(left, note):
    return f'''<div style="display:flex;flex-direction:column;gap:12px;width:330px"><div style="height:200px;border-radius:30px;overflow:hidden;position:relative;background:#FFF7FB;box-shadow:0 0 0 1px #E6E1EF">{theme_bg('spring', 0, 45, still=True)}
<div style="position:absolute;left:22px;right:22px;top:24px;display:flex;justify-content:space-between;align-items:center">{left}<span style="width:36px;height:36px;border-radius:50%;background:{COB};color:#fff;display:flex;align-items:center;justify-content:center;{BODY};font-weight:800;font-size:15px">W</span></div>
<div style="position:absolute;left:22px;top:88px;display:flex;flex-direction:column;gap:2px"><span style="{BODY};font-size:16px">Hi Jun,</span><span style="{SERIF};font-size:34px;line-height:1">What’s <i>blooming</i></span></div></div>{P(note)}</div>'''
headers = (hdr(wmk(INK, 16), '<b>Wordmark (now, my pick).</b> Says the name and shows the flowers.')
  + hdr(tile(lambda: M(bg='none', ink=INK, small=True), 34, '0'), '<b>Mark alone.</b> At this size the line reads as a squiggle.')
  + hdr(f'<span style="display:flex;align-items:center;gap:8px">{tile(lambda: M(bg="none", ink=INK, small=True), 30, "0")}{wmk(INK, 15)}</span>', '<b>Both.</b> Clear, but busier, and it repeats the flower.'))

col_ = lambda ph, t, d: f'<div style="display:flex;flex-direction:column;gap:18px;width:330px">{ph}<div style="display:flex;flex-direction:column;gap:6px;padding-top:8px">{H(t)}{P(d)}</div></div>'
body = f'''<div style="padding:56px 64px;display:flex;flex-direction:column;gap:36px">
<div style="display:flex;flex-direction:column;gap:8px"><span style="{DISP};font-weight:900;font-size:44px">Where the mark lives</span>{P('The wordmark stays in the headers. The mark only shows up at a few special moments, so it reads as a stamp, not branding. It stays off buttons, empty states and the save animation.')}</div>
<div style="display:flex;gap:56px;align-items:flex-start">
{col_(splash, '1 · Opening screen', 'One second on cobalt, matching the app icon. The flower opens, then Home.')}
{col_(letter, '2 · The letter’s seal', 'The letter to next-December you closes with the mark as a wax seal. It breaks open at your next wrap.')}
{col_(loading, '3 · Loading', 'While the recap is made, the flower turns like a windmill.')}
{col_(lastslide, '4 · Recap sign-off', 'The last slide: the mark, and see you next December.')}
</div>
<div style="display:flex;gap:56px;align-items:flex-start">{col_(card, 'Share card: wordmark only', 'Your pick. No stamp, the wordmark carries it.')}<div style="display:flex;flex-direction:column;gap:18px"><span style="{DISP};font-weight:900;font-size:28px">Top-left of Home: which one?</span><div style="display:flex;gap:30px">{headers}</div></div></div>
<div style="{BODY};font-size:15px;color:#3C3752">Also: Help and about shows the mark above the version.</div></div>'''
open('out/project/LogoPlaces.dc.html', 'w').write(page('Where the mark lives', body, w=1660, h=1960))
print('ok')
