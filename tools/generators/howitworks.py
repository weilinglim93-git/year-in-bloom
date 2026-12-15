"""Board HowItWorks: what Year in Bloom is + the words it uses. Opened from an (i) beside the
avatar on every home. Adds the board to canvas.json (Home row). Idempotent."""
import sys, os, json
D = sys.argv[1]
A = "font-family:'Archivo',sans-serif"
PET = 'M12 3c4 3 6 7 4.5 11S12 21 12 21s-3-3-4.5-7S8 6 12 3z'
ROWS = [('#FF4FB0', 'Seed', 'A moment you save. A few words is enough.'),
        ('#18B26B', 'Plant', 'Saving a seed. Any day you like, no streaks.'),
        ('#FF9A3C', 'Petal', 'One part of your life, like Family or Health.'),
        ('#2445FF', 'Wheel of Life', 'All your petals together. You score each one in December, and in June if you like.'),
        ('#B69CFF', 'Hope', 'What you wish for a petal next year. Sealed till your wrap.'),
        ('#4CC2FF', 'Wrap', 'Your December look back. It ends in a recap card you can keep.')]
src = open(os.path.join(D, 'WheelIntro.dc.html')).read()
head = src[:src.index('<div style="width:390px;height:844px;')].replace('<title>What’s a Wheel of Life?</title>', '<title>How Year in Bloom works</title>')
rows = ''.join(
    f'<div style="display:flex;gap:12px;align-items:flex-start"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" style="flex:none;margin-top:1px"><path d="{PET}" fill="{c}" stroke="#17142B" stroke-width="1.4"></path></svg>'
    f'<div style="display:flex;flex-direction:column;gap:2px"><span style="{A};font-weight:800;font-size:15px">{w}</span><span style="{A};font-size:14px;line-height:1.35;color:#4A4560">{d}</span></div></div>'
    for c, w, d in ROWS)
body = ('<div style="width:390px;height:844px;position:relative;overflow:hidden;background:#F4F6FC;color:#17142B">'
        '<div style="position:absolute;left:16px;right:16px;top:18px;height:44px;display:flex;align-items:center;justify-content:space-between"><a href="HomeC.dc.html" aria-label="Close" data-back="1" style="width:44px;height:44px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;color:#17142B"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 6l12 12M18 6L6 18"></path></svg></a>'
        f'<span style="{A};font-weight:700;font-size:16px">How it works</span><span style="min-width:44px"></span></div>'
        '<div style="position:absolute;left:0;right:0;top:72px;bottom:104px;overflow-y:auto;padding:0 24px 8px;display:flex;flex-direction:column;gap:14px">'
        f'<h1 style="margin:0;{A};font-stretch:125%;letter-spacing:-.02em;font-size:28px;line-height:1.05;font-weight:900">What’s Year<br>in Bloom?</h1>'
        f'<div style="{A};font-size:15px;line-height:1.4">A free memory companion. Save the moments of your year in a few words, and see them bloom into a recap in December.</div>'
        f'<div data-yb-how="1" style="display:flex;flex-direction:column;gap:12px;background:#fff;border-radius:22px;padding:16px 18px">{rows}</div>'
        f'<div style="{A};font-size:13px;line-height:1.4;color:#4A4560;text-align:center">No account needed. Your year stays on your phone.</div>'
        '</div>'
        f'<div style="position:absolute;left:24px;right:24px;bottom:30px"><a href="HomeC.dc.html" data-back="1" class="yb-btn" style="display:block;text-align:center;background:#17142B;color:#fff;{A};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none">Got it</a></div>'
        '</div>\n</x-dc>\n<script src="./support.js"></script>\n<script type="text/x-dc" data-dc-script data-props=\'{"$preview": {"width": 390, "height": 844}}\'>\nclass Component extends DCLogic {\nrenderVals(){return {};}\n}\n</script>\n</body>\n</html>\n')
open(os.path.join(D, 'HowItWorks.dc.html'), 'w').write(head + body)  # always rewritten
# (i) beside the avatar on every home
INFO = ('<a href="HowItWorks.dc.html" aria-label="How it works" data-yb-info="1" style="width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:rgba(255,255,255,.85);color:#17142B;'
        "font-family:'Instrument Serif',serif;font-style:italic;font-size:21px;text-decoration:none;box-shadow:inset 0 0 0 1px rgba(23,20,43,.1)\">i</a>")
for b in ('HomeC', 'HomeEmpty', 'HomeJune', 'HomeSaved', 'DecHome', 'DecHomeNew', 'JanHome', 'JanHomeNew', 'NewYearHome'):
    p = os.path.join(D, b + '.dc.html'); t = open(p).read()
    if 'data-yb-info' in t: continue
    a = t.index('<a href="Settings.dc.html" aria-label="Settings"'); z = t.index('</a>', a) + 4
    t = t[:a] + '<span style="display:flex;align-items:center;gap:8px">' + INFO + t[a:z] + '</span>' + t[z:]
    open(p, 'w').write(t); print(b, ': (i) added')
c = json.load(open(os.path.join(D, 'canvas.json'))); bd = c['boards']; k = 'HowItWorks.dc.html'
if k not in bd:
    y = bd['HomeC.dc.html']['y']; x = max(v['x'] + v.get('w', 390) for v in bd.values() if isinstance(v, dict) and v.get('y') == y) + 80
    bd[k] = {'h': 844, 'w': 390, 'is_interactive': True, 'x': x, 'y': y, 'title': 'Home, how it works (the (i) button)'}
    if isinstance(c.get('order'), list) and k not in c['order']: c['order'].append(k)
    json.dump(c, open(os.path.join(D, 'canvas.json'), 'w'), ensure_ascii=False, separators=(',', ':')); print('canvas: added', x, y)
