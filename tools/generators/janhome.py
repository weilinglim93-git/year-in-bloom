"""January home for a new user, the designer's rework (15 Dec, her "wrap last year looks ugly"):
one full-width ink bar "Wrap last year" in the hero (Home C proportions), "Start fresh" as a white row
under the hero, and a calm two-row nudge card (Plant a seed · Monthly, Your Wheel of Life · June,
Nudge me / Not now). No loose paragraph. Board: JanHomeNew. Idempotent."""
import sys, os, re
D = sys.argv[1]
A = "font-family:'Archivo',sans-serif"
S = "font-family:'Instrument Serif',serif;font-style:italic;font-weight:400"
def one(t, a, b):
    assert t.count(a) == 1, (a[:70], t.count(a)); return t.replace(a, b)
p = os.path.join(D, 'JanHomeNew.dc.html'); t = open(p).read()
if 'data-yb-janhome' in t: print('JanHomeNew: already'); sys.exit()
t = one(t, '>Wrap last year, or start fresh.</div>', '>Look back on 2026 first.</div>')
a = t.index('<a href="DecWords.dc.html" class="yb-btn"'); m = t.index('<a href="Petals.dc.html" class="yb-btn"', a); z = t.index('</a>', m) + 4
fresh = t[m:z]
arrow = fresh[fresh.index('<svg'):fresh.rindex('</svg>') + 6]
bar = ('<a href="DecWords.dc.html" class="yb-btn" aria-label="Wrap last year, 2026, from memory" data-yb-janhome="1" style="position:absolute;left:14px;right:14px;bottom:14px;height:62px;display:flex;align-items:center;justify-content:space-between;'
       f'background:#17142B;border-radius:22px;padding:0 18px 0 20px;color:#fff;text-decoration:none;{A};font-weight:700;font-size:17px">Wrap last year' + arrow + '</a>')
t = t[:a] + bar + t[z:]
CHEV = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="#4A4560" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"></path></svg>'
BLOOM = ('<svg viewBox="0 0 40 40" width="30" height="30" aria-hidden="true">' + ''.join(
    f'<path d="M20 20C16.5 15 17 8 20 4c3 4 3.5 11 0 16z" fill="#FF4FB0" stroke="#17142B" stroke-width="1.2" transform="rotate({k*72} 20 20)"></path>' for k in range(5))
    + '<circle cx="20" cy="20" r="4.2" fill="#FFE14D" stroke="#17142B" stroke-width="1.2"></circle></svg>')
ROW = (f'<a href="Petals.dc.html" class="yb-btn" data-yb-slot="nudge" aria-label="Start fresh, set up 2027. You can wrap 2026 later from Recap." style="height:76px;box-sizing:border-box;display:flex;align-items:center;gap:14px;background:#fff;border-radius:20px;padding:0 16px 0 12px;text-decoration:none;color:#17142B">'
       f'<span style="width:52px;height:52px;border-radius:16px;background:#FFF2F7;display:flex;align-items:center;justify-content:center;flex:none">{BLOOM}</span>'
       f'<span style="flex:1;display:flex;flex-direction:column;gap:2px;min-width:0"><span style="{A};font-weight:800;font-size:17px">Start fresh</span><span style="{A};font-weight:500;font-size:14px;color:#4A4560">Wrap 2026 later, from Recap.</span></span>{CHEV}</a>')
STK_SEED = ('<svg viewBox="0 0 64 64" aria-hidden="true" style="width:40px;height:40px;overflow:visible;flex:none"><path d="M32 6a13 13 0 0 1 13 13 13 13 0 0 1 0 26 13 13 0 0 1-26 0 13 13 0 0 1 0-26A13 13 0 0 1 32 6z" fill="#18B26B" stroke="#fff" stroke-width="3" stroke-linejoin="round"></path>'
            '<g transform="translate(18.4 18.4) scale(1.13)" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20v-8M12 12c0-4-3-6-7-6 0 4 3 6 7 6zM12 14c0-3 2.5-5 6-5 0 3-2.5 5-6 5z"></path></g></svg>')
STK_WHEEL = ('<svg viewBox="0 0 64 64" aria-hidden="true" style="width:40px;height:40px;overflow:visible;flex:none"><circle cx="32" cy="32" r="26" fill="#2445FF" stroke="#fff" stroke-width="3"></circle>'
             '<g transform="translate(18.4 18.4) scale(1.13)" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18M12 3v18M3 12h18"></path></g></svg>')
def item(stk, label, when):
    return (f'<div style="height:44px;display:flex;align-items:center;gap:12px">{stk}<span style="flex:1;{A};font-weight:600;font-size:16px">{label}</span>'
            f'<span style="{S};font-size:21px">{when}</span></div>')
NUDGE = ('<div data-yb="nudge" data-yb-keep="1" style="background:#fff;border-radius:24px;padding:18px;display:flex;flex-direction:column">'
         f'<span style="{A};font-weight:800;font-size:17px;line-height:22px">Want a gentle nudge?</span>'
         '<div style="display:flex;flex-direction:column;gap:8px;margin-top:12px">' + item(STK_SEED, 'Plant a seed', 'Monthly') + item(STK_WHEEL, 'Your Wheel of Life', 'June') + '</div>'
         '<div style="display:flex;gap:10px;margin-top:16px;height:46px">'
         f'<a href="Nudges.dc.html" style="flex:1;display:flex;align-items:center;justify-content:center;background:#2445FF;color:#fff;border-radius:16px;{A};font-weight:700;font-size:16px;text-decoration:none">Nudge me</a>'
         f'<a href="#" data-yb="nudge-off" style="width:116px;display:flex;align-items:center;justify-content:center;background:#F3EFE6;color:#17142B;border-radius:16px;{A};font-weight:700;font-size:16px;text-decoration:none">Not now</a></div></div>')
old = re.search(r'<div style="position:absolute;left:20px;right:20px;top:344px;display:flex;flex-direction:column;gap:10px"><p[^>]*>New here\?.*?</p></div>', t, re.S).group(0)
t = one(t, old, '<div style="position:absolute;left:20px;right:20px;top:344px;display:flex;flex-direction:column;gap:16px">' + ROW + NUDGE + '</div>')
open(p, 'w').write(t); print('JanHomeNew: designer rework')
